# OpenTsumego Architecture Overview

> Explore the live online proof showcase at **[tsumegolab.com/open](https://tsumegolab.com/open)** and train on 21,000+ verified puzzles at **[tsumegolab.com](https://tsumegolab.com)**.

## Why Full-Board Go Engines Struggle With Tsumego

General-purpose Go playing engines (such as raw MCTS analysis engines) optimize global full-board winrate. On clean, unframed 19×19 local problems, they suffer from four structural issues:
1. **Tenuki (playing outside the puzzle)** because empty corners look valuable globally.
2. **Missed Ko fights** when global ko-threat balance is undefined.
3. **Redundant / blunder moves** once one side is winning or losing locally.
4. **No formal stopping proof**, causing variations to either cut off prematurely or drag into irrelevant endgame dame.

## OpenTsumego 6-Stage Proof Pipeline

OpenTsumego is an independently engineered C++20 proof solver built specifically for local Go tactics, decoupling its search engine from neural evaluation backends:

1. **Symmetric First-Player Probe**
   - Probes direct captures, cut-vs-connect urgency, and local vital-point sharpness for both colors to flag mislabeled White-first positions.
2. **Local-Box & Target-Chain Specification**
   - Uses symmetric neural ownership probes to identify contested stone chains, active tactical zones, and eye-space vital points.
3. **Batched NN-df-pn (AND-OR DAG Search)**
   - Replaces full-board MCTS with proof-number / disproof-number AND-OR DAG search guided by neural policy and ownership priors (compatible with standard open Go neural network weights in `.bin.gz` format via MIT-licensed inference backends).
4. **2-Pass Unilateral Ko Proof**
   - Solves each candidate line twice — once granting infinite ko threats to the Defender, and once granting infinite ko threats to the Attacker. A verified local point swing ($\Delta \ge 7.0$) mathematically proves true Ko vs. unconditional life/death.
5. **Benson (1976) Cutoff & Clean Proof-Tree Extraction**
   - Integrates exact Benson unconditional pass-alive detection, target-capture termination, active-zone filtering, and self-atari rejection to emit concise, book-quality winning, variation, and refutation branches.
6. **9-Category Classification, Rules & Auto-Grading**
   - Classifies 9 tactical categories, supports Chinese vs. Japanese scoring for endgame sente/gote calculation, and estimates cold-start difficulty from `15K` to `7D`.

## Open vs. Proprietary Boundary

- **Open-Source (MIT License, this repository)**: Interactive 19×19 Cutaway Web Studio UI, offline proof dataset, Python SDK, JSON-RPC / SGF protocol specification, and Golden 15 + Endgame open benchmarks.
- **Proprietary (powering [TsumegoLab.com](https://tsumegolab.com))**: Native C++20 solver core implementation, cloud batch solving pipeline, and the 21,000+ calibrated puzzle database.
