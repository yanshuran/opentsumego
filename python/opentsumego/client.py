"""Persistent JSON-RPC client for the native C++20 OpenTsumego engine."""

from __future__ import annotations

import json
from pathlib import Path
import subprocess
import threading
from typing import Any, Iterable

from .models import SolveResult


class OpenTsumegoEngine:
    """Thread-safe wrapper around `opentsumego serve` (keeps GPU neural model warm)."""

    def __init__(
        self,
        executable: str | Path,
        model_path: str | Path,
        home_data_dir: str | Path | None = None,
    ) -> None:
        self.executable = Path(executable)
        self.model_path = Path(model_path)
        self.home_data_dir = Path(home_data_dir) if home_data_dir else None
        self._lock = threading.Lock()
        self._proc: subprocess.Popen[str] | None = None
        self._req_counter = 0

    def start(self) -> OpenTsumegoEngine:
        with self._lock:
            self._ensure_started()
        return self

    def close(self) -> None:
        with self._lock:
            if self._proc is not None:
                if self._proc.poll() is None:
                    try:
                        if self._proc.stdin is not None:
                            self._proc.stdin.write('{"action":"quit"}\n')
                            self._proc.stdin.flush()
                        self._proc.wait(timeout=3)
                    except Exception:
                        self._proc.kill()
                if self._proc.stdin is not None:
                    self._proc.stdin.close()
                if self._proc.stdout is not None:
                    self._proc.stdout.close()
            self._proc = None

    def __enter__(self) -> OpenTsumegoEngine:
        return self.start()

    def __exit__(self, exc_type: Any, exc: Any, tb: Any) -> None:
        self.close()

    def _ensure_started(self) -> None:
        if self._proc is not None and self._proc.poll() is None:
            return
        if not self.executable.exists():
            raise FileNotFoundError(f"OpenTsumego executable not found: {self.executable}")
        if not self.model_path.exists():
            raise FileNotFoundError(f"Model file not found: {self.model_path}")
        cmd = [str(self.executable), "serve", "--model", str(self.model_path)]
        if self.home_data_dir and self.home_data_dir.exists():
            cmd.extend(["--home", str(self.home_data_dir)])
        self._proc = subprocess.Popen(
            cmd,
            stdin=subprocess.PIPE,
            stdout=subprocess.PIPE,
            stderr=subprocess.DEVNULL,
            text=True,
            encoding="utf-8",
            bufsize=1,
        )

    def raw_call(self, payload: dict[str, Any]) -> dict[str, Any]:
        with self._lock:
            self._ensure_started()
            assert self._proc is not None and self._proc.stdin is not None and self._proc.stdout is not None
            self._req_counter += 1
            req = dict(payload)
            req.setdefault("id", f"py_{self._req_counter}")
            self._proc.stdin.write(json.dumps(req, ensure_ascii=False) + "\n")
            self._proc.stdin.flush()
            line = self._proc.stdout.readline()
            if not line:
                raise RuntimeError("opentsumego serve process exited unexpectedly")
            resp = json.loads(line)
            if "error" in resp:
                raise RuntimeError(f"OpenTsumego error: {resp['error']}")
            return resp

    def solve(
        self,
        *,
        black_stones: list[str],
        white_stones: list[str],
        board_size: int = 19,
        first_player: str = "B",
        rules: str = "chinese",
        task_type: str = "auto",
        budget: int = 140,
        detect_first_player: bool = False,
        auto_normalize_color: bool = False,
        puzzle_id: str = "",
    ) -> SolveResult:
        """Solve a Go position given GTP (e.g. 'Q18') or SGF ('qb') coordinates."""
        payload: dict[str, Any] = {
            "boardSize": board_size,
            "firstPlayer": first_player,
            "rules": rules,
            "taskType": task_type,
            "initialBlack": black_stones,
            "initialWhite": white_stones,
            "budget": budget,
            "detectFirstPlayer": detect_first_player,
            "autoNormalizeColor": auto_normalize_color,
        }
        if puzzle_id:
            payload["id"] = puzzle_id
        return SolveResult.from_dict(self.raw_call(payload))

    def solve_sgf(
        self,
        sgf: str,
        *,
        rules: str = "chinese",
        task_type: str = "auto",
        budget: int = 140,
        detect_first_player: bool = False,
        auto_normalize_color: bool = False,
        puzzle_id: str = "",
    ) -> SolveResult:
        """Solve directly from an SGF FF[4] string."""
        payload: dict[str, Any] = {
            "sgf": sgf,
            "rules": rules,
            "taskType": task_type,
            "budget": budget,
            "detectFirstPlayer": detect_first_player,
            "autoNormalizeColor": auto_normalize_color,
        }
        if puzzle_id:
            payload["id"] = puzzle_id
        return SolveResult.from_dict(self.raw_call(payload))

    def solve_batch(self, requests: Iterable[dict[str, Any]]) -> list[SolveResult]:
        """Solve a sequence of raw request dicts sequentially over the warm GPU daemon."""
        return [SolveResult.from_dict(self.raw_call(req)) for req in requests]
