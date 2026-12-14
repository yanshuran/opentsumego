# OpenTsumego JSON-RPC & SGF Proof Protocol (v0.5)

This document defines the open request/response JSON-RPC schema implemented by the OpenTsumego Python SDK (`python/opentsumego/`) and Web Studio (`web_studio/`).

## 1. Line-Delimited JSON-RPC (`serve` mode)

Requests and responses are newline-delimited UTF-8 JSON objects over `stdin` / `stdout` (or HTTP `POST /api/solve`).

### Request Schema

```json
{
  "id": "TSM-00856",
  "boardSize": 19,
  "firstPlayer": "B",
  "rules": "chinese",
  "taskType": "auto",
  "initialBlack": ["na", "nb", "nc"],
  "initialWhite": ["oa", "ob", "oc"],
  "budget": 140,
  "detectFirstPlayer": true,
  "autoNormalizeColor": true
}
```

Alternatively, pass a raw SGF FF[4] string via `"sgf"`:

```json
{
  "id": "sgf_1",
  "sgf": "(;GM[1]FF[4]SZ[19]RU[japanese]KM[6.5]PL[B]AB[aq][as][bq][cq][cr][cs]AW[ao][bo][co][dp][eo][eq][er][es])",
  "rules": "japanese",
  "budget": 140
}
```

| Field | Type | Default | Description |
| :--- | :--- | :--- | :--- |
| `id` | `string` | `""` | Caller-assigned request identifier |
| `boardSize` | `int` | `19` | Go board dimension (9, 13, or 19) |
| `firstPlayer` | `"B" \| "W"` | `"B"` | Side to play first |
| `rules` | `"chinese" \| "japanese"` | `"chinese"` | Scoring ruleset (affects dame & endgame valuation) |
| `taskType` | `"auto" \| "life_death" \| "endgame"` | `"auto"` | Task classification mode |
| `initialBlack` / `initialWhite` | `string[]` | `[]` | Coordinates in SGF (`"qb"`) or GTP (`"Q18"`) format |
| `budget` | `int` | `140` | NN-df-pn node expansion budget |
| `detectFirstPlayer` | `bool` | `false` | Probe both sides to detect mislabeled White-first puzzles |
| `autoNormalizeColor` | `bool` | `false` | Swap colors to canonical Black-first if White-first is detected |

### Response Schema

```json
{
  "id": "TSM-00856",
  "status": "PROVEN_KO",
  "taskType": "life_death",
  "category": "ko_kill",
  "categoryZh": "黑先劫杀",
  "coreExplanationZh": "【黑先劫杀】黑 1.Q19 抢占急所成劫杀……",
  "rules": "chinese",
  "komi": 7.5,
  "board_size": 19,
  "firstPlayer": "B",
  "recommendedFirstPlayer": "B",
  "colorSwapped": false,
  "best_move": "Q19",
  "ok_firsts": ["Q19", "Q18"],
  "depth": 5,
  "stop_reason": "tenuki_settled",
  "elapsed_sec": 1.42,
  "koProof": {
    "isKo": true,
    "attackerLocalPts": 38.2,
    "defenderLocalPts": -36.2,
    "localPtsDelta": 74.4,
    "valueDelta": 0.94
  },
  "difficulty": {
    "rank": "4K",
    "score": 53.8,
    "surpriseBits": 1.42,
    "trapPriorRatio": 0.41,
    "proofDepth": 5,
    "proofNodes": 96,
    "involvesKo": true
  },
  "branches": [
    {
      "status": "ok",
      "label": "正解图",
      "moves": ["Q19", "T19", "S19"],
      "stop_reason": "tenuki_settled",
      "comment": "成劫杀"
    }
  ],
  "sgf": "(;GM[1]FF[4]CA[UTF-8]SZ[19]RU[chinese]KM[7.5]PL[B]...)"
}
```

## 2. Categories (9 Types)

| `category` | Description |
| :--- | :--- |
| `life_death_live` | Unconditional Life |
| `life_death_kill` | Unconditional Kill |
| `ko_live` | Live via Ko |
| `ko_kill` | Kill via Ko |
| `capturing_race` | Capturing Race (Semeai) |
| `tesuji_capture` | Capture Tesuji |
| `direct_capture` | One-Move Direct Capture |
| `tesuji_shape` | Shape / Connection / Cut Tesuji |
| `endgame` | Endgame (Yose) with Sente/Gote Point Value |

## 3. Graceful Shutdown

Send `{"action": "quit"}` on `stdin` to terminate a persistent daemon cleanly.
