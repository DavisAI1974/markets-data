# The test of the real-time ROOT on trade day 2023-10-02 (fiftieth session, 2026-12-27 UTC)

One test, in three parts, each one run of `tools.decider.real_time_feed` (Markets `4c37c5e`; the tree at `1921307`, which adds `CLAUDE.md` only) over the whole trade day
(18:00 Eastern of 2023-10-01 to 17:00 Eastern of 2023-10-02; 819,783 rows of the gate, 887 rows outside it walked for the book alone). The program read a folder that held
only the trade day's 16 row files and book picture files (links to the files of `root-rows-20231002` at `16990a8`); the calculations already made were not in it.
The result is entered once, in `ALL_RESEARCH_IN_ONE_PLACE.md`, entry N-28. Gross; no fee, fill model or slippage; provisional. The stacks are fitted to this trade day:
a match repeats a known result and says nothing new about a stack.

| part | folder | go file (`paper-trading/go/`) | what it showed |
|---|---|---|---|
| the book alone | `the-book-alone/` | `go-20261227-test-of-the-real-time-root-the-book-alone-and-the-calculations-blind.json` | the book walked from the cleared book over every stored row and held to each row's own totals: no differing row; 8.6 s, 340 MB |
| the calculations, the old ones blind | `the-calculations-blind/` | the same | 23,918 lines, 7,005 calls, 114,120 closes made at the tick; the compare (`compare/`): 0 differences in every section; 123.1 s, 1,552 MB |
| the stack trader on what it made | `the-stack-trader/` | `go-20261227-test-of-the-real-time-root-the-stack-trader-on-what-it-made.json` | 7,343 trades taken and 7,343 ended by the 86 stacks; the compare with the first paper run's trades (`compare/`): 14,686 records, 205,604 values, 0 differences; 143.9 s, 1,558 MB |

Kept here: each part's header, its log and its compare; the facts made (`the-calculations-blind/real-time-*.parquet`; the trader's part made the same 12 files byte for
byte and they are not kept twice); the trader's `header.json`, `stack-trades.jsonl.gz`, `stack-pieces.json` and its empty `stack-differences.jsonl`; the script of the
first two parts. The record of the runs made under each go lies beside the go file (`<go file>.runs.jsonl`).
