# Builder run 1010 (Sonnet), ticket 44 failure 2: the known-at entries proposed again; and, on Greg's word of the same day, the stored program's own columns

Its plan and brief: `run-plans/run-1010.json`, `run-plans/briefs-s41-20261225/run-1010.md`; the messages sent to it: `run-plans/briefs-s41-20261225/run-1010-messages-as-sent.md`. Working copy `/home/user/wt/b1010`, branch `b1010knownat`, commit `0c03230` (local, nothing pushed, NOTHING PLACED). Its files: `builder-20261124/run-1010-files/`. The hand-back, word for word:

BUILDER RUN 1010, HAND-BACK. Part A is the brief's proposal; Part B is your addition on the program's columns.

**Ready for a reviewer: yes, both parts. Not ready to place or merge.** `test_live_platform.py` is still red on commit `0c03230`, and `test_known_at.py` passes only with a scratch copy of the source file. Nothing is placed or pushed, I wrote nothing into markets-data, the daily files or planes.git, and nothing of trade day 2023-10-18 was opened.

## Read these first
1. **The red check.** `test_live_platform` fails with `ValueError: budget 12000 tokens is below the fixed part of the packet (47633 characters short)`.
   - It failed twice (before and after the 165 new files; the first shortfall was 40,623). I did not change the budget or the check.
   - With the budget raised to 100,000 in my own uncommitted script (`diag_budget.py`), every other assertion in that check passes. The text is 95,632 characters, about 23,900 tokens.
   - The list of receipt and picture paths alone is 53,522 characters, more than the 48,000 that 12,000 tokens allow. So the entries are not the only cause.
   - Any packet built with the daily files at a budget below about 23,900 raises this. At the base it could not be built at all (`KnownAtError`).
   - Your choice: raise the budget in the check and in the callers, or change what `signal_packet.py` puts in its foot (not my file to change, and dropping names would cut against the no-cut rule).
2. **The daily files moved while I worked.** At 18:03 to 18:04 UTC each branch gained 165 files under `afterwards/ends-20261225/` (N-20 points 4 and 5). I redid the proposal to include them. Tips used: `b89cd4c`, `e59e2d8`, `4591581`, unchanged at 19:55 UTC.
3. **`price_step` (R2 cannot be fully shown).** It is in the in-packet columns of the research-cases price and starts layers. `tools/decider/research_cases.py:1009-1012` computes it over the whole trade day's prices, so from later ticks (in practice the constant 1000000). I kept it in because R2 says exactly as 1004 proposed.
4. **Reviewer 1006 was wrong on one point.** The four `research-cases-starts-*` layers are parquet, not CSV, so their in-packet columns do reach a packet. `research-cases.csv` and `research-cases-price.csv` are CSV and do not.

## Part A counts
| Trade day | Layers that had no entry | Columns | afterwards | tick | known |
|---|---|---|---|---|---|
| 2023-10-02 | 559 | 36,757 | 35,264 | 187 | 1,306 |
| 2023-10-03 | 558 | 36,710 | 35,227 | 187 | 1,296 |
| 2023-10-17 | 668 | 40,467 | 38,974 | 187 | 1,306 |
| Union | 675 | 41,193 | 39,700 | 187 | 1,306 |

- There are 682 change entries. All 675 layers are under `afterwards/`; none is beside the rows or mixed.
- R1 covers everything except R2 and R3. `calc-research_together-found-on` is afterwards, on Greg's "split".
- **Proof (`proof.py`, EXIT 0, 413 MB):** every column is placed exactly once (38,416 / 38,323 / 42,126 columns over 622 / 618 / 731 layers, 0 errors). The module's 738 layers equal the three days' union, and module and JSON agree. Every in-packet parquet layer builds with 0 no-time rows.

**R2 exceptions** (1,306 `research-steps` columns, and the named `research-cases*` columns keyed at start tick):
- `research-steps`: stored values of the step line's own tick (`root/research_steps.py:11-24`); its leakage rule is proved on every value laid in play (`:174-181`, `:240-245`).
- `research-cases.csv`: the trade's own start (`research_cases.py:294-307`, `:321-333`); N-03's cell from pieces read at the start tick, ST-03's from the tick before.
- `research-cases-price.csv`: the row of start tick k (`:1094-1113`, `:1262-1268`), except `price_step` above.
- The four starts layers: the row of start tick k (`:1398-1412`, `:1429-1431`, with `:1348-1395`), except `price_step`.

## R3, `calc-rules_say`: 114 shown, 0 not shown
- The column by column answer, with file and line, is `/home/user/out/b1010/r3-rules-say-columns.csv`.
- The position and time columns are the row's own.
- Fact columns are set only if the fact was made at that message, fed forward in place order.
- CL armed, fires and closes read facts at or before the tick. A CL fire is confirmed at the exchange event's last message.
- CX conditions name only p, q, t and the constants 0, A and B.
- It is stored today under `afterwards/rules-say/` on all three trade days. The thirty-sixth-session README line 7 still says 10-02 only.
- **Not done:** no truncated-feed recompute, because that would be a run of the rules. A reviewer should confirm before anything is placed, as Greg decided.

## Columns known at a tick that R1 keeps out of a packet
- The list (layer, column, label, source line) is `/home/user/out/b1010/known-at-tick-kept-out-by-R1.csv`.
- 8,448 columns in 68 layers: 3,386 known at the row's tick, 3,671 before it, 1,391 at a later tick than the row's.
- The list is not exhaustive. 582 layers (25,860 columns) have no per-column label that I read; they are named in `layers-with-no-per-column-label-read.txt`.
- The `research-combine` names rest on the writer's "at its start tick" minus 1006's groups; I did not verify them independently.

## Part B: the program's columns (proposed, not placed, not in the commit)
Each entry below replaces the `out` entry of its columns. They are in `/home/user/out/b1010/known-at-program-part-proposed.json`.

| Layer | Columns | Kind |
|---|---|---|
| program-trades | `trade`, `side`, `turn`, `turn_received_ns`, `onset_position_on_tape`, `onset_received_ns`, `onset_read_20s`, `program_dive_depth`, `program_lean_flip`, `seconds_from_the_open_to_the_onset` | tick (time `onset_received_ns`, pos `onset_position_on_tape`) |
| program-trades | `ended`, `end_position_on_tape`, `end_received_ns`, `length_seconds`, `program_swing_bps`, `program_lean_close` | afterwards |
| program-trades | `program_open_px`, `program_close_px`, `program_close_maker`, `program_gross_bps`, `program_net_bps` | stays out (fill rule and fees) |
| tape-trades | `starts_program_trade`, `ends_program_trade` | tick (added to the layer's existing tick entry) |
| tape-trades | `program_trade_under_way` | afterwards |
| turns | `program_trade` | afterwards |

(Layer names are prefixed `crypto-ng-tick-`.)

**Proof of each**
- **(a) Start fixed at its onset tick.** Turns are marked by a forward walk (`crypto_ng/tick.py:133-155`). A start is the first trade on the other side after a turn, provided no next turn is marked at or before it (`:196-209`). Whether a turn is held by an earlier fill or wait is settled by its mark.
- **(b) End by a trade: known at that trade** (`:202-205`, `:218-224`). So `ends_program_trade` is known at its row.
- **(b) End by the wait running out: not known at `end_received_ns`.** It is decided at the later of the 30-second cap and the next turn mark (`:217-229`). It has no tick and reaches no packet column. There are 99 / 116 / 129 such ends on the three days, of which 33 / 31 / 33 were decided after their stored end time (up to 108 s later). To hand those to a decider, a new column with the deciding tick would be needed.
- **`program_trade_under_way` uses later information.** It differs from what was decided by that row on 27 / 24 / 8 sided tape trades, always empty where a trade was still open (`root/crypto_ng_tick.py:465-473`).
- **(c) Fill rule and fees** (`tick.py:179-184`, `:200`, `:215`, `:223-227`). The open price also uses a half spread taken over the whole trade day (`:105-111`, `crypto_ng_tick.py:402`).
- **(d) The rest.** Dive depth and lean flip read the lean at or before the turn (`tick.py:234-238`). Swing and lean close need the end.
- **Check on stored files (`program_known_at.py`, 269 MB):** walking forward reproduces the starts (1,794 / 1,895 / 1,672) and the trade ends (1,695 / 1,779 / 1,543) at every row, with 0 differing. It takes the stored turn marks as given.
- **Tried in memory only (`program_entries.py`, EXIT 0):** the three layers split 10/6/5, 10/1 and 9/2 (in packet / afterwards / out), with 0 no-time rows.

**If Part B is placed, `test_known_at.py` needs edits.** It treats every change dated 2026-12-25 or later as a new layer, and its split figures and its program-columns-out test cover these three layers.

## The commit
`0c03230` on `b1010knownat` (base `a46a1c1`): `/home/user/wt/b1010/tools/kgraph/known_at.py` and `tests/agent_program/test_known_at.py`, tree clean.
- **Test changes:** split figures and totals for the new layers, a new three-day check that every column is placed once, `.py` added to the no-columns file kinds, and a `MARKETS_KNOWN_AT_SCRATCH` override.
- **Attribution:** the brief asked for the Fable 5.2 line. I used the Sonnet 5.6 line from the harness's attribution reminder.

**What you must do for `test_known_at` to pass without the scratch:** add the 682 changes from `known-at-entries-proposed.json` to `KNOWN_AT_TABLE_38_20261129.json` in markets-data, commit it, and set `SOURCE_COMMIT`. Without that it fails one test (I last saw it before the 165 files: `573 == 63`).

## Checks
All files are `/home/user/out/b1010/test_*-1.txt`.

| File | Last line | EXIT | Peak MB |
|---|---|---|---|
| `test_known_at` (scratch; same tree as committed) | 10 passed in 59.20s | 0 | 256 |
| `test_live_platform` | **1 failed, 8 passed** | **1** | 6,670 |
| `test_no_figure_cuts_a_message` | 3 passed | 0 | 46 |
| `test_feed_rows` | 19 passed, 11 skipped | 0 | 3,930 |
| `tests/root/test_research_steps` | 33 passed in 561.08s | rc=0 (no EXIT line) | 11,917 |
| `test_decider_v2` | 19 passed | 0 | 750 |
| `test_reviewer_912_points` | 12 passed | 0 | 245 |
| `test_research_layers` | 55 passed | 0 | 1,560 |
| `test_research_layers_moves` | 41 passed | 0 | 3,722 |
| `test_research_layers_stack` | 15 passed | 0 | 4,645 |
| `test_row_feed_run` | 26 passed, 1 skipped | 0 | 3,925 |
| `test_stage5b_packet` | 9 passed | 0 | 81 |

- **Skips:** the 11 in `feed_rows` are because `/home/user/wt/paper-trading-platform` is at `43bd591` while the checks stand on `de2d342`. The one in `row_feed_run` is a kept record not on this machine.
- **`test_decider.py` was not completed by me**, on your instruction, because of its memory use; you run it. One earlier attempt, before the commit, was killed by the machine (rc=-9, 13,281 MB) after 25 passes and one `F`, with no traceback, so the cause of that `F` is unknown.
- **Interruptions:** I stopped my own lane shell twice (to redo the proposal, and to remove `test_decider`); no running test was stopped by me. No output shows a disk-full error from the 18:23 to 18:25 window.

## Read only in part
- `research_cases.py` and `research_steps.py` (ranges only), and `root/book.py`.
- The layer label tables and READ-FIRST files, at the lines cited.
- Read whole: `rules_say.py`, `row_feed.py`, the platform files behind R3, `crypto_ng/tick.py` and `root/crypto_ng_tick.py`.

My session's working directory was switched to other worktrees during the run; I used absolute paths to b1010 throughout and wrote nothing in them.

## Figures against plan
- **Tool calls:** 105 before this hand-back (Bash 80, Read 20, Write 3, Grep 2), plan 200.
- **Tokens:** about 2.1M of input, cache-write and output, plus 14.3M of cache reads (16.4M in all), plan 3M.
- **Wall clock:** about 9,300 s (17:20 to 19:55 UTC), plan 10,800.

All outputs are in `/home/user/out/b1010/`; the table of Part A is `known-at-entries-proposed.csv`.
