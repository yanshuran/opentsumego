"""Unit and optional integration tests for the OpenTsumego Python SDK."""

from __future__ import annotations

import json
import os
from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "python"))

from opentsumego import OpenTsumegoEngine, SolveResult  # noqa: E402

EXE = Path(os.environ.get("OPENTSUMEGO_EXE", "")) if os.environ.get("OPENTSUMEGO_EXE") else None
MODEL = Path(os.environ.get("OPENTSUMEGO_MODEL", "")) if os.environ.get("OPENTSUMEGO_MODEL") else None
HOME = Path(os.environ.get("OPENTSUMEGO_HOME", "")) if os.environ.get("OPENTSUMEGO_HOME") else None


class TestOpenTsumegoSDK(unittest.TestCase):
    def test_dataclass_from_dict(self) -> None:
        sample = {
            "id": "demo",
            "status": "PROVEN_KO",
            "taskType": "life_death",
            "category": "ko_kill",
            "categoryZh": "黑先劫杀",
            "coreExplanationZh": "【黑先劫杀】测试解析",
            "rules": "japanese",
            "komi": 6.5,
            "board_size": 19,
            "firstPlayer": "B",
            "recommendedFirstPlayer": "B",
            "colorSwapped": False,
            "best_move": "Q19",
            "ok_firsts": ["Q19", "Q18"],
            "depth": 5,
            "stop_reason": "tenuki_settled",
            "elapsed_sec": 1.2,
            "koProof": {
                "isKo": True,
                "attackerLocalPts": 40.0,
                "defenderLocalPts": -35.0,
                "localPtsDelta": 75.0,
                "valueDelta": 0.9,
            },
            "endgame": None,
            "difficulty": {
                "rank": "4K",
                "score": 52.0,
                "surpriseBits": 1.4,
                "trapPriorRatio": 0.4,
                "proofDepth": 5,
                "proofNodes": 80,
                "involvesKo": True,
            },
            "branches": [
                {
                    "status": "ok",
                    "label": "正解图",
                    "moves": ["Q19", "T19", "S19"],
                    "stop_reason": "tenuki_settled",
                    "comment": "打劫",
                }
            ],
            "sgf": "(;GM[1]FF[4]SZ[19])",
        }
        r = SolveResult.from_dict(sample)
        self.assertEqual(r.category_zh, "黑先劫杀")
        self.assertTrue(r.ko_proof.is_ko)
        self.assertEqual(r.difficulty.rank, "4K")
        self.assertEqual(r.ok_firsts, ["Q19", "Q18"])

    def test_golden_benchmark_schema(self) -> None:
        golden_path = ROOT / "benchmarks" / "golden_15.json"
        data = json.loads(golden_path.read_text(encoding="utf-8"))
        puzzles = data.get("puzzles") or []
        self.assertEqual(len(puzzles), 15)
        for p in puzzles:
            self.assertIn("code", p)
            self.assertIn("init_black", p)
            self.assertIn("init_white", p)

    @unittest.skipUnless(
        EXE is not None and MODEL is not None and EXE.exists() and MODEL.exists(),
        "Set OPENTSUMEGO_EXE and OPENTSUMEGO_MODEL to run live engine integration tests",
    )
    def test_live_solve_sgf(self) -> None:
        assert EXE is not None and MODEL is not None
        with OpenTsumegoEngine(executable=EXE, model_path=MODEL, home_data_dir=HOME) as eng:
            sgf = "(;GM[1]FF[4]SZ[19]RU[japanese]KM[6.5]PL[B]AB[aq][as][bq][cq][cr][cs]AW[ao][bo][co][dp][eo][eq][er][es])"
            r1 = eng.solve_sgf(sgf, rules="japanese", budget=80, detect_first_player=True, auto_normalize_color=True)
            self.assertEqual(r1.best_move, "B2")
            self.assertEqual(r1.rules, "japanese")
            self.assertEqual(r1.category, "life_death_live")


if __name__ == "__main__":
    unittest.main(verbosity=2)
