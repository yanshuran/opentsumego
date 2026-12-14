<div align="center">

# OpenTsumego

**Interactive 19×19 Go Tsumego Proof Studio · Python SDK · JSON-RPC Spec · Open Benchmarks**

[English](./README.md) | [简体中文](./README_ZH.md)

[![Open Live Proof Studio (21k+ Puzzles)](https://img.shields.io/badge/⚡_Live_Proof_Studio-tsumegolab.com%2Fopen%2Fplayground-8b5cf6?style=for-the-badge)](https://yanshuran.github.io/opentsumego/)
[![Try Live Puzzles](https://img.shields.io/badge/Play_21%2C000%2B_Puzzles-tsumegolab.com-10b981?style=for-the-badge)](https://tsumegolab.com)
[![Online Proof Demo](https://img.shields.io/badge/Live_Proof_Demo-%2Fopen%2Fplayground-3b82f6?style=for-the-badge)](https://tsumegolab.com/open/playground)
[![Tsumego Game](https://img.shields.io/badge/Tsumego_Rush-%2Fgame-f59e0b?style=for-the-badge)](https://tsumegolab.com/en/game)
[![License: MIT](https://img.shields.io/badge/License-MIT-slate.svg?style=for-the-badge)](./LICENSE)

</div>

---

**OpenTsumego** powers **[TsumegoLab.com](https://tsumegolab.com)** — an adaptive Go (Baduk / Weiqi) tsumego training platform with 21,000+ puzzles (9k–9d), Glicko-2 calibration, and 6-language support.

> **Open-Source vs. Proprietary Scope**
> This repository publishes our **MIT-licensed** developer tools & open standards:
> - **Interactive Web Studio (`web_studio/`)**: Zero-dependency 19×19 cutaway & full-board goban viewer with move numbers, ownership heatmap overlays, AND-OR variation tree playback, SGF viewer/export, and offline Golden 15 + Endgame proofs.
> - **Python SDK (`python/`) & JSON-RPC Spec (`docs/protocol.md`)**: Clean typed client and line-delimited JSON-RPC + SGF FF[4] schema for Go tsumego & endgame solvers.
> - **Reproducible Benchmarks (`benchmarks/`)**: 15-puzzle Golden Regression Suite (`golden_15.json`) covering Ko-Kill, Ko-Live, Trade-Ko, Benson (1976) pass-alive, Semeai, Tesuji, plus 4-puzzle Chinese/Japanese Endgame suite (`endgame_suite.json`).
>
> *Note: The proprietary native C++20 solver core (`NN-df-pn`) and 21,000+ puzzle database remain closed-source and power **[tsumegolab.com](https://tsumegolab.com)** directly. No C++ source or prebuilt engine binaries are distributed in this repo.*

---

## Try It Online (No Setup Required)

| Destination | What You Get | Link |
| :--- | :--- | :--- |
| **TsumegoLab Training** | 21,000+ verified puzzles (9k–9d), free guest play, Glicko-2 rank calibration | **[tsumegolab.com](https://tsumegolab.com)** |
| **Live Proof Playground** | Interactive browser demo of Golden 15 Ko, Benson, and 7-move Semeai proofs | **[tsumegolab.com/open/playground](https://tsumegolab.com/open/playground)** |
| **Tsumego Game Arena** | 3-Min Puzzle Rush & 3-Heart Survival guest challenge | **[tsumegolab.com/en/game](https://tsumegolab.com/en/game)** |
| **Architecture & Benchmarks** | 6-stage NN-df-pn pipeline & full benchmark metrics | **[tsumegolab.com/open](https://tsumegolab.com/open)** |

---

## Benchmark Highlights (`golden_15.json`)

Standard full-board MCTS engines optimize global winrate and frequently struggle on unframed 19×19 local problems (playing away / tenuki, missing unilateral ko threats, or misclassifying two-eye unconditional life as seki).

| Dimension | Raw KataGo Analysis (Baseline) | OpenTsumego C++20 Engine |
| :--- | :--- | :--- |
| **Search Paradigm** | Full-board winrate MCTS | **Batched NN-df-pn (AND-OR proof DAG)** |
| **Unframed 19×19** | Frequently tenukis without handcrafted frames | **Dynamic local-box & active-zone locking** |
| **Ko Proof** | Sensitive to komi & missing external ko threats | **2-pass unilateral Ko proof ($\Delta \ge 7.0$ local pts)** |
| **Unconditional Life** | Slow convergence on clean alive shapes | **Exact Benson (1976) pass-alive cutoff** |
| **Classification & Rules** | Requires external heuristics | **9 tactical categories + CN/JP rules + 15K–7D rank** |
| **Golden 15 Strict Pass** | ~10 / 15 | **15 / 15 (100%)** |

See [`benchmarks/README.md`](./benchmarks/README.md) and [`docs/architecture.md`](./docs/architecture.md) for technical details.

---

## 30-Second Quickstart

### 1. Open Web Studio Offline (Zero Dependencies)

Double-click [`web_studio/index.html`](./web_studio/index.html) directly in Chrome / Edge / Firefox / Safari — or serve it locally:

```bash
git clone https://github.com/yanshuran/opentsumego.git
cd opentsumego
python -m http.server 8788 --directory web_studio
# Open http://localhost:8788
```

Features inside `web_studio/index.html`:
- Interactive **19×19 auto-cutaway goban** + full-board minimap toggle
- **Quiz Mode** (play Black against the verified tree) & **Study Mode** (step through winning, variation, and refuted traps with arrow keys `←` / `→`)
- **Board Edit & SGF Viewer**: paste any standard `AB[...]AW[...]PL[B/W]` SGF to inspect and export positions cleanly
- **Endgame Suite Loader**: load the 4 Chinese/Japanese endgame benchmark positions locally

### 2. Python SDK & Schema Tests

```bash
pip install -e ./python
python -m unittest discover -s python/tests -v
```

```python
from opentsumego import SolveResult

# Parse any JSON-RPC response conforming to docs/protocol.md
result = SolveResult.from_dict(payload)
print(result.category, result.best_move, result.ko_proof.is_ko, result.difficulty.rank)
```

If you operate a compatible `serve` binary implementing [`docs/protocol.md`](./docs/protocol.md), `OpenTsumegoEngine` drives it over persistent stdin/stdout JSON-RPC.

---

## Repository Structure

```text
opentsumego/
├── web_studio/
│   ├── index.html          # Standalone 19x19 cutaway goban & AND-OR proof viewer
│   ├── studio_data.js      # Offline Golden 15 verified proof trees
│   └── endgame_data.js     # Offline Endgame benchmark positions
├── python/
│   ├── pyproject.toml      # Python SDK package definition (zero runtime deps)
│   ├── opentsumego/        # Typed JSON-RPC client & SolveResult models
│   └── tests/test_sdk.py   # Offline SDK & benchmark schema verification tests
├── benchmarks/
│   ├── golden_15.json      # 15-puzzle Golden Regression Suite
│   ├── endgame_suite.json  # 4-puzzle CN/JP Endgame benchmark
│   └── README.md
├── docs/
│   ├── protocol.md         # Line-delimited JSON-RPC & SGF FF[4] specification
│   └── architecture.md     # 6-stage NN-df-pn & unilateral Ko design overview
└── LICENSE                 # MIT License
```

---

## License & Acknowledgments

- Everything in this repository (`web_studio/`, `python/`, `benchmarks/`, `docs/`) is released under the **[MIT License](./LICENSE)**.
- The proprietary OpenTsumego C++20 proof engine powering **[tsumegolab.com](https://tsumegolab.com)** utilizes David B. Benson's (1976) unconditional life algorithm and is compatible with MIT-licensed open Go neural network evaluation backends and public neural weights (such as KataGo weights).
