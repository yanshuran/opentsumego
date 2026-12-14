"""Typed data models for OpenTsumego JSON-RPC responses."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any


@dataclass(frozen=True)
class KoProof:
    is_ko: bool
    attacker_local_pts: float
    defender_local_pts: float
    local_pts_delta: float
    value_delta: float

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> KoProof:
        return cls(
            is_ko=bool(d.get("isKo", False)),
            attacker_local_pts=float(d.get("attackerLocalPts", 0.0)),
            defender_local_pts=float(d.get("defenderLocalPts", 0.0)),
            local_pts_delta=float(d.get("localPtsDelta", 0.0)),
            value_delta=float(d.get("valueDelta", 0.0)),
        )


@dataclass(frozen=True)
class EndgameResult:
    category: str
    category_zh: str
    swing_points: float
    effective_move_value: float
    attacker_best_pts: float
    defender_best_pts: float
    attacker_followup_threat: float
    defender_followup_threat: float
    attacker_best_move: str
    defender_best_move: str

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> EndgameResult:
        return cls(
            category=str(d.get("category", "")),
            category_zh=str(d.get("categoryZh", "")),
            swing_points=float(d.get("swingPoints", 0.0)),
            effective_move_value=float(d.get("effectiveMoveValue", 0.0)),
            attacker_best_pts=float(d.get("attackerBestPts", 0.0)),
            defender_best_pts=float(d.get("defenderBestPts", 0.0)),
            attacker_followup_threat=float(d.get("attackerFollowupThreat", 0.0)),
            defender_followup_threat=float(d.get("defenderFollowupThreat", 0.0)),
            attacker_best_move=str(d.get("attackerBestMove", "")),
            defender_best_move=str(d.get("defenderBestMove", "")),
        )


@dataclass(frozen=True)
class DifficultyRating:
    rank: str
    score: float
    surprise_bits: float
    trap_prior_ratio: float
    proof_depth: int
    proof_nodes: int
    involves_ko: bool

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> DifficultyRating:
        return cls(
            rank=str(d.get("rank", "")),
            score=float(d.get("score", 0.0)),
            surprise_bits=float(d.get("surpriseBits", 0.0)),
            trap_prior_ratio=float(d.get("trapPriorRatio", 0.0)),
            proof_depth=int(d.get("proofDepth", 1)),
            proof_nodes=int(d.get("proofNodes", 0)),
            involves_ko=bool(d.get("involvesKo", False)),
        )


@dataclass(frozen=True)
class SolvedBranch:
    status: str  # "ok" | "fail"
    label: str
    moves: list[str]
    stop_reason: str
    comment: str

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> SolvedBranch:
        return cls(
            status=str(d.get("status", "")),
            label=str(d.get("label", "")),
            moves=[str(m) for m in d.get("moves", [])],
            stop_reason=str(d.get("stop_reason", "")),
            comment=str(d.get("comment", "")),
        )


@dataclass
class SolveResult:
    id: str
    status: str
    task_type: str
    category: str
    category_zh: str
    core_explanation_zh: str
    rules: str
    komi: float
    board_size: int
    first_player: str
    recommended_first_player: str
    color_swapped: bool
    first_player_reason: str
    best_move: str
    ok_firsts: list[str]
    depth: int
    stop_reason: str
    elapsed_sec: float
    ko_proof: KoProof
    endgame: EndgameResult | None
    difficulty: DifficultyRating
    branches: list[SolvedBranch]
    sgf: str
    raw: dict[str, Any] = field(repr=False, default_factory=dict)

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> SolveResult:
        eg = d.get("endgame")
        return cls(
            id=str(d.get("id", "")),
            status=str(d.get("status", "")),
            task_type=str(d.get("taskType", "")),
            category=str(d.get("category", "")),
            category_zh=str(d.get("categoryZh", "")),
            core_explanation_zh=str(d.get("coreExplanationZh", "")),
            rules=str(d.get("rules", "chinese")),
            komi=float(d.get("komi", 7.5)),
            board_size=int(d.get("board_size", 19)),
            first_player=str(d.get("firstPlayer", "B")),
            recommended_first_player=str(d.get("recommendedFirstPlayer", d.get("firstPlayer", "B"))),
            color_swapped=bool(d.get("colorSwapped", False)),
            first_player_reason=str(d.get("firstPlayerReason", "")),
            best_move=str(d.get("best_move", "")),
            ok_firsts=[str(m) for m in d.get("ok_firsts", [])],
            depth=int(d.get("depth", 1)),
            stop_reason=str(d.get("stop_reason", "")),
            elapsed_sec=float(d.get("elapsed_sec", 0.0)),
            ko_proof=KoProof.from_dict(d.get("koProof", {})),
            endgame=EndgameResult.from_dict(eg) if isinstance(eg, dict) else None,
            difficulty=DifficultyRating.from_dict(d.get("difficulty", {})),
            branches=[SolvedBranch.from_dict(b) for b in d.get("branches", [])],
            sgf=str(d.get("sgf", "")),
            raw=d,
        )
