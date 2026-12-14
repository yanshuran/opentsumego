"""OpenTsumego Python SDK.

Provides a zero-dependency, typed Python client for the native C++20
OpenTsumego engine (NN-df-pn AND-OR + Benson + Unilateral Ko + Endgame).
"""

from .client import OpenTsumegoEngine
from .models import (
    DifficultyRating,
    EndgameResult,
    KoProof,
    SolvedBranch,
    SolveResult,
)

__all__ = [
    "OpenTsumegoEngine",
    "SolveResult",
    "SolvedBranch",
    "KoProof",
    "EndgameResult",
    "DifficultyRating",
]

__version__ = "0.4.0"
