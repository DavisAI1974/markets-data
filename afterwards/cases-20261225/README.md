# `afterwards/cases-20261225/`: THE CASES, THE PLAN TABLES AND THE PRICE TABLES, trade day 2023-10-03 (placed 2026-12-25, thirty-ninth session)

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
| `afterwards/cases-20261225/A/research-cases-20231003.csv` | 1505866 | `cf7177570e0b562e50f4d70912dd7174fadc2b8d5ba9b3b1559a9d5a632511ba` |
| `afterwards/cases-20261225/price/research-cases-price-20231003.csv` | 1123555 | `dfc65b45585cebe73f9c211a5faaa623bb7e91a792bfa1aa658e1cc13507cf23` |
| `afterwards/cases-20261225/price/research-cases-starts-hump-start-20231003.parquet` | 361618 | `21c991e62d2e26c146a5bee1933985f415e04d22e2b0184c0167966b575c7942` |
| `afterwards/cases-20261225/price/research-cases-starts-move-first-step-20231003.parquet` | 4767000 | `f9f37b6de4d12cffe90df267217792264784d4fcc9fa52a524c8da21517d189a` |
| `afterwards/cases-20261225/price/research-cases-starts-move-second-step-20231003.parquet` | 1081435 | `a87846f126361219b6940f6926bec6dde24d9131ee48da562bb06dab6c0af799` |
| `afterwards/cases-20261225/price/research-cases-starts-rule-opening-20231003.parquet` | 5584947 | `276a781cb83445477778048fb1549d9db23072e1e4f26886f53d08433641294c` |
