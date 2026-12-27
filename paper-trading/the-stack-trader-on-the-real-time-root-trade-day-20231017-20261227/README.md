# The stack trader on the real-time ROOT, trade day 2023-10-17 (fiftieth session, 2026-12-27 UTC)

ONE run of `tools.decider.real_time_feed` (Markets `4c37c5e`; the tree at `1921307`) in the mode `with-the-trader` over the whole trade day (845,246 rows of the gate, 912
rows before it for the book alone), under `paper-trading/go/go-20261227-the-stack-trader-on-the-real-time-root-trade-day-20231017.json` (his words: "Yes go for the runs on
2023-10-03 and 2023-10-17"; "No use the new run program, that's fine"), the go file in git before the run. The stack trader's file unchanged, the first paper run's file of
86 stacks, on the calculations the real-time ROOT made at the tick from a folder holding only the trade day's row files and book picture files. No decider asked, no order,
no fill. Gross; provisional. The stacks are fitted to the three trade days: the run shows the trading at the tick, nothing new about a stack.

- THE RUN: 6,403 trades taken and 6,403 ended (12,806 records); 156.3 s, 1,584 MB. `header.json`, `real-time-header.json`, `stack-trades.jsonl.gz`, `stack-pieces.json`,
  `stack-differences.jsonl` (empty), `run-with-the-trader.txt`.
- THE CALCULATIONS AGAINST THE STORED TABLES (`compare-facts/`, `compare-the-facts.txt`): 0 differences in every section. The 12 files of facts the run wrote are byte for
  byte those of builder run 1101's whole-day run, kept under `research-union-current/scratch-kept-s50-20261227/main-session/checks-and-runs/builder-1101/facts-20231017/`, and are
  not kept twice.
- THE TRADES AGAINST THE WALK, LINE BY LINE (`compare-with-the-walk.json`, `compare-with-the-walk.txt`; `tools.decider.stack_compare`): 86 stacks, 86 equal, none differing,
  no trade taken and not ended. The walk names a call by the stored table's number and the real-time ROOT by its own, so the compare was given the run's trades with the calls'
  keys named as the stored tables name them (`trades-keys-as-stored/stack-trades.jsonl.gz`: 530 of the 12,806 records renamed by `compare-facts/key-map.json`, none
  without a stored key; `keys-as-stored.txt`); nothing else of a record is changed.
The result is entered once, in `ALL_RESEARCH_IN_ONE_PLACE.md`, entry N-28.
