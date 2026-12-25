# `afterwards/cases-20261225/`: THE CASES, THE PLAN TABLES AND THE PRICE TABLES, trade day 2023-10-02 (placed 2026-12-25, thirty-ninth session)

Made by Markets `tools/decider/research_cases.py` (session branch `35cfc17`; its check file 30 passed). PROVISIONAL AND GROSS: no order, fill, spread, fee
or slippage in any figure; each trade day its own. Under `afterwards/`: every table here is counted against what came after the tick; nothing here is
handed to a decider. Each part has its own READ-FIRST and table of columns.

- `A/`: one line a historic trade with what N-03, ST-01, ST-03 and ST-02 make of it (read by reviewer 920; the one research file, H-15 and H-10 CORRECTED).
- `plan/`: a lean found on one trade day tried on the others, each base in a form known at the tick, on LENGTH (read by reviewer 920; H-16).
- `price/`: the best bid's and the best ask's change after every kind of start (the stored program's starts, the moves' first and second steps, each of the
  32 rules, the hump starts). READ BY REVIEWER 992 (every line counted again from the stored rows: none differs). READ WITH S-18 OF THE ONE RESEARCH FILE:
  THESE TABLES COUNT FROM THE START TICK, whose stored best prices stand BEFORE the start trade's own effect, so the start's own step is in every figure; the
  slid results cannot guard the base `every start`; a bid table read alone can show the gap between bid and ask closing as if it were a direction; the humps
  that began on no trade have no line. The counts from the end of the start's own event, both quotes together, a fair guard and the overlap are the
  reviewer's own tables, in markets-data `paper-trading-20261123/reviews-20261124/run-992-files/`. To be made again from the event's end (N-20).

THE TABLES OF THE THREE TRADE DAYS TOGETHER are on the branch `root-rows-20231017`, `afterwards/cases-20261225/<part>/all-three-trade-days/` (kept once).

| file | bytes | sha256 |
|---|---|---|
| `afterwards/cases-20261225/A/research-cases-20231002.csv` | 1485519 | `c6da35a2a00ab64cf8f94bdc5ffda492737215f00373b3ba21be1499168137ee` |
| `afterwards/cases-20261225/price/research-cases-price-20231002.csv` | 1042932 | `377a913f529024d341f239a113bc2b2167cb606d8d3368da5d9390e1e3ee4ece` |
| `afterwards/cases-20261225/price/research-cases-starts-hump-start-20231002.parquet` | 354425 | `4c3c64ffdd40b61cefc6fb0102cf8184b0cbf550f21f42f1799b4a13e67de533` |
| `afterwards/cases-20261225/price/research-cases-starts-move-first-step-20231002.parquet` | 4442700 | `19ecca7a8cbba6225af97edb20079e434997afb36931896d4944e2c3c1d25d5d` |
| `afterwards/cases-20261225/price/research-cases-starts-move-second-step-20231002.parquet` | 1098978 | `5af05a791634a2c67f3f44c128dc57181081674ead7f9a93d5b05ecc2118e987` |
| `afterwards/cases-20261225/price/research-cases-starts-rule-opening-20231002.parquet` | 5468284 | `278c27efe8e4879a2388df08b640403ce608549968733cf902b53fd1ca92bb63` |
