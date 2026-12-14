# OpenTsumego Open Benchmark Suites

Open, reproducible Go Tsumego & Endgame verification benchmarks used to evaluate proof accuracy, Ko discrimination, forbidden-move rejection, and Chinese/Japanese rule sensitivity.

Explore interactive solutions on **[TsumegoLab OpenTsumego Benchmarks](https://tsumegolab.com/open/benchmarks)** or open [`../web_studio/index.html`](../web_studio/index.html) offline.

## Suites Included

| File | Puzzles | Coverage |
| :--- | :---: | :--- |
| [`golden_15.json`](./golden_15.json) | **15** | Life & Death (unconditional live/kill), Direct Capture, Capturing Race (Semeai), Tesuji, Ko-Kill, Ko-Live, Trade-Ko, and Benson (1976) Pass-Alive |
| [`endgame_suite.json`](./endgame_suite.json) | **4** | Chinese vs Japanese rules endgame valuation, sente/gote/reverse-sente classification, and boundary point calculation |

## Evaluation Criteria (`golden_15.json`)

Each puzzle specifies strict verification assertions:
- **First Move Accuracy**: Primary move must match the ground-truth optimal set.
- **Ko Proof Accuracy**: Must distinguish unconditional life/death from true Ko (`is_ko = true/false`).
- **Zero Forbidden Moves**: Known losing trap moves must never appear as accepted (`ok`) branches.
- **Unframed 19×19 Input**: All positions are evaluated on clean 19×19 local shapes without requiring hand-crafted walls.

## OpenTsumego Reference Results

| Metric | Raw KataGo Analysis (Baseline) | OpenTsumego |
| :--- | :---: | :---: |
| First Move Accuracy | ~10 / 15 | **15 / 15 (100%)** |
| True Ko vs Non-Ko Proof | Often misses single-side ko threats | **15 / 15 (100%)** |
| Zero Forbidden Branches | Frequent tenuki / blunder branches | **15 / 15 (100%)** |
| Strict Full Pass | — | **15 / 15 (100%)** |

Want to practice these and **21,000+ verified 9k–9d puzzles** interactively? Visit **[tsumegolab.com](https://tsumegolab.com)**.
