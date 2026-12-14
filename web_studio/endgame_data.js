window.OPENTSUMEGO_ENDGAME_SUITE = {
  "suite": "OpenTsumego Endgame Benchmark Suite v1",
  "description": "Textbook Go Endgame positions testing Threshold-df-pn local point valuation, Sente/Double-Sente/Gote classification, and Chinese vs Japanese rules.",
  "puzzles": [
    {
      "code": "EG-001",
      "name": "角部一路扳粘（经典边角收官）",
      "board_size": 19,
      "firstPlayer": "B",
      "init_black_gtp": [
        "M1", "M2", "M3", "M4", "M5", "N3", "N4", "N5", "O1", "O2", "O3", "O4", "O5",
        "P2", "P3", "P4", "P5"
      ],
      "init_white_gtp": [
        "Q2", "Q3", "Q4", "Q5", "R3", "R4", "R5", "S1", "S2", "S3", "S4", "S5",
        "T2", "T3", "T4", "T5"
      ],
      "tags": ["endgame", "corner_hane"],
      "expect": {
        "best_first_in": ["Q1", "P1"]
      }
    },
    {
      "code": "EG-002",
      "name": "边部二路扳粘（经典先手/双先官子）",
      "board_size": 19,
      "firstPlayer": "B",
      "init_black_gtp": [
        "G1", "G2", "G3", "G4", "G5", "H3", "H4", "H5", "J2", "J3", "J4", "J5",
        "F1", "F3", "F4", "F5", "E1", "E2", "E3", "E4", "E5"
      ],
      "init_white_gtp": [
        "K2", "K3", "K4", "K5", "L3", "L4", "L5", "M1", "M2", "M3", "M4", "M5",
        "N1", "N3", "N4", "N5", "O1", "O2", "O3", "O4", "O5"
      ],
      "tags": ["endgame", "hane_tsugi"],
      "expect": {
        "best_first_in": ["K1", "J1", "L2"]
      }
    },
    {
      "code": "EG-003",
      "name": "边部小猴跳（一路深入腾挪官子）",
      "board_size": 19,
      "firstPlayer": "B",
      "init_black_gtp": [
        "E1", "E2", "E3", "E4", "E5", "F3", "F4", "F5", "G1", "G2", "G3", "G4", "G5",
        "H3", "H4", "H5", "J3", "J4", "J5"
      ],
      "init_white_gtp": [
        "L2", "L3", "L4", "L5", "M3", "M4", "M5", "N1", "N2", "N3", "N4", "N5",
        "O1", "O3", "O4", "O5", "P1", "P2", "P3", "P4", "P5", "K5"
      ],
      "tags": ["endgame", "monkey_jump"],
      "expect": {
        "best_first_in": ["J1", "K1", "K2", "L1", "J2"]
      }
    },
    {
      "code": "EG-004",
      "name": "边部二路立/跳官子（先手与后手目数对比）",
      "board_size": 19,
      "firstPlayer": "B",
      "init_black_gtp": [
        "F1", "F2", "F3", "F4", "F5", "G3", "G4", "G5", "H1", "H2", "H3", "H4", "H5",
        "J3", "J4", "J5"
      ],
      "init_white_gtp": [
        "K3", "K4", "K5", "L3", "L4", "L5", "M1", "M2", "M3", "M4", "M5",
        "N1", "N3", "N4", "N5", "O1", "O2", "O3", "O4", "O5"
      ],
      "tags": ["endgame", "side_descent"],
      "expect": {
        "best_first_in": ["K2", "J2", "K1", "L2"]
      }
    }
  ]
};
