Kept word for word by the main session from builder run 1119's hand-back (fifty-first session, 2026-12-29 UTC); the report begins on the next line.

# Builder run 1119

**Context and CLAUDE.md.** My context was not compacted. It carried the current `CLAUDE.md` (header "Updated 2026-07-14, Session 93", with the standing rules up to 2026-12-27, including the `crypto_ng` amendment), not the 2026-11-16 one. So I did not read the byte copy.

**Result.** B-1 to B-9 and B-11 are made. B-6 and B-9 are held by reading only, and B-11 leaves some words typed. One commit, `87dca37`, on `claude/vigilant-fermat-km9xtf`, not pushed. Every step is green on 2023-10-03 and 2023-10-17. Compare differences are 0, NOT MADE is empty in all three layers, and every parquet file builder 1113 wrote holds the same table.

Line numbers below are of `87dca37`. FEED = `/home/user/Markets/tools/decider/real_time_feed.py`, CMP = `/home/user/Markets/tools/decider/real_time_compare.py`, PKG = `/home/user/Markets/root_real_time`, CHK = `/home/user/Markets/tests/agent_program/test_real_time_feed.py`.

## The mends

**B-1, the go's runs and the pin**
- (i) FEED:170-188 `take_a_run` counts `go_id` and mode over every `*.runs.jsonl` in the go's folder. It locks the folder itself and writes the line beside the go file as before. Held by CHK:~168-173: a copy of a used go under another name is refused and writes no record.
- (ii) FEED:117-135 `committed_go`, called at FEED:161. It is one call, `git -C <folder> rev-parse --show-toplevel HEAD HEAD:./<name>`, with `GIT_*` removed from the environment and `GIT_OPTIONAL_LOCKS=0`. The folder must be `<work tree>/paper-trading/go`, and the file's blob hash must equal HEAD's.
- The header's `go` gains `committed: {work_tree, head, path, blob}` for a go that is not a check's (FEED:479-481). A check's go is recorded as before.
- Held by CHK:182 `test_b1_b2_a_go_that_is_no_checks_is_held_to_git`: no work tree, untracked, a lower `paper-trading/go`, and changed after commit are refused; committed and unchanged is read.
- **Before the next real go:** it must be committed in markets-data (a local commit is enough).
- **What the mend does not close:** a go copied into another work tree's `paper-trading/go` and committed there counts from zero. So does a fresh checkout whose record files were never committed.

**B-2, a trader's go names its file of stacks**
- FEED:165-166, inside `read_run_go`, so before any row is read.
- Held by the same test, through `read_run_go` only. The pin was not loosened and no trader was built.

**B-3, the flow line**
- PKG/door.py:127-129 counts (c) and (d) under the name `flow300`.
- door.py:237: `end()` now also makes the flow line's reads of trades leaving after the last tick. No member uses them. Without this the cut tape could not hold the new file.
- FEED:301 writes `real-time-inside-reads-flow300-<N>.parquet`. CMP:559 names it under a new `not_compared`.
- Held by CHK (the file exists and is named). (c) and (d) are 0 for all lines on both days (header counts equal 1113's), so the counting itself never ran.

**B-4, where a case is attached**
- CMP:98-125 `finish`: a label that names a line gets that line's earliest case. Any other label gets the earliest case of any line, under `counted_case_of_the_lists_second_thing_of_any_line_at_or_before_it`.
- One `first_difference` over all sections.
- The line is taken from the key at CMP:210 (order fault) and CMP:410 (doubled b1 row). The doubled-tick rows of `values line20` are still typed `line20`: their key holds no line.
- Held by CHK:402-440. The run with trades left out has 0 counted cases, so the attachment is tested by **handing the compare's `Report` one case at the place of a real difference**. It is not a case counted by a run.

**B-5, when a row was handed**
- CMP:277-293, a new section `when handed`. Held by CHK: `rows_held` equals the rows given, 0 differences, one more row on the doubled copy.

**B-6, ten counts**
- CMP:41 and :505 use `stack_trader.COUNT_NAMES`; the brief cites its lines 48-49. `stack_compare.py` and `stack_trader.py` are unchanged.
- **By reading only.** It needs a trader run.

**B-7, what is named**
- Stored closes columns outside the five: CMP:273.
- Stored ticks with no made value: CMP:334-336, `stored_ticks_with_no_made_value`. Named only, not a difference.
- A call whose origin was not made: a difference (column `origin`) plus `calls_whose_origin_was_not_made`, CMP:469.
- Absent against empty: `columns_absent_from_a_row` (CMP `values`, :132 on).
- The printed line now gives every section's figures, the not-made lists and `not_compared`.
- Held by CHK:~441-478 on scratch copies: one stored column repeated under another name, one made tick left out, one origin row left out, one made column dropped.

**B-8, memory**
- door.py:24-25 and :187-188 make the column names once; before, every handed row built about 327 new name strings.
- The same sharing is in PKG/members.py:51, PKG/wide.py (`intern`) and FEED:317-318 and :334-335.
- FEED:345-360 lets a layer's rows go once their file is written.
- **Memory, whole-day run:** 4,199.6 to 2,043.5 MB (2023-10-03) and 3,940.2 to 1,971.1 MB (2023-10-17). Seconds went 188 to 162 and 169 to 149, with the two chains side by side both times.
- **What is still held:** the words of every start and call are kept to the end, because the written facts and the checks read them. `call["wide_words"]` is kept because `test_widening_3a.py:116-145` reads it. I did not measure how much each change contributed.

**B-9, a header where the writing fails**
- FEED:506-516: the header names `stop` (or `stop_while_writing` after an earlier stop) and `facts_written`, and the exit is 1.
- **By reading only.**

**B-11, text and guards**
- `__init__.py` docstring and the `book.py` comment rewritten.
- The `assert` in `wide.py` is now a `RealTimeRootError`.
- Taken from `root/` names: `LEAVING`, `A_TRADE`, `NONE_YET` (new in `names.py`), `WITH[-1]`, and `AT_THE_ORIGIN_WORDS[NO_LIFE]` for "no life at the quote".
- **Left typed, because `root/` types them inline:**
  - "the first read", "the other side", "zero or empty"
  - "with the trade and still standing", "with the trade and gone"
  - "life at the quote"
  - "in the first second after 18:00", "after it"
  - "true" and "false" in `_truth`
- `members.py` line 1 is untouched.
- **B11 of review 1103** (the wall held by content): nothing done.

## Checks and runs

All outputs are under `/home/user/out/r1119/outputs/`, named `<step>-<N>.txt`. Seconds and MB are peak's figures, shown as 2023-10-03 | 2023-10-17.

| Step | Result | Seconds | MB |
|---|---|---|---|
| `test_text.py` (once) | 4 passed | 0.5 | 64 |
| facts-only run | exit 0 | 162.8 \| 149.2 | 2,043 \| 1,971 |
| compare (second run) | 0 differences | 17.8 \| 16.7 | 2,206 \| 2,080 |
| not-made | all three empty, run not stopped | 0 | 13 |
| same-facts (M-c) | exit 0 | 0.7 \| 0.7 | 717 \| 772 |
| `test_widening_1` | 4 passed | 93.5 \| 77.5 | 2,996 \| 2,880 |
| `test_widening_2` | 2 passed | 82.3 \| 65.5 | 1,641 \| 1,622 |
| `test_widening_3a` | 4 passed | 93.0 \| 72.8 | 2,175 \| 2,103 |
| `test_widening_3b` | 4 passed | 106.3 \| 81.9 | 2,020 \| 1,947 |
| `test_slices_1_2` | 9 passed | 98.6 \| 80.0 | 2,504 \| 2,256 |
| `test_slices_3_4` | 6 passed | 106.1 \| 84.9 | 2,278 \| 2,163 |
| `test_slice_5` | 3 passed | 102.7 \| 77.1 | 2,195 \| 2,164 |
| `test_real_time_feed` | 11 passed | 649.8 \| 591.6 | 5,461 \| 5,049 |
| `test_real_time_cut_tape` | 5 passed | 542.2 \| 525.5 | 2,978 \| 2,806 |

**Order, and what went red**
- **Failing first (2023-10-03 only).** The new checks on the unmended code gave 3 failed (`failing-first-20231003.txt`): the copied go ran, the uncommitted go was read, and `first_difference` was absent. The B-3, B-5 and B-7 assertions sit after that line, so they were never seen red. That red run also showed one assertion of mine was wrong (stored ticks on the cut wall), which I corrected before the mends.
- **One red after the mends.** `test_b1_b2_b5_b6` failed on both days. The cause was my compare: the stored research columns also hold the rows outside the trade day (826 | 912), and I named them as ticks. The mend keeps only rows that pass the tape gate.
- **What I ran again.** From the compare on: compare, not-made, same-facts, feed check, then cut tape, which had not been reached (`run-again.sh`, a changed script). The package checks ran before that one compare-only mend. None of them imports the compare, so they were not run again.
- The first run's feed-check outputs are kept as `*.before-*`, and its compares as `compare-<N>.first-run`.

## Compare counts (made = stored in every row section)

| | 2023-10-03 | 2023-10-17 |
|---|---|---|
| stack-calls | 7,158 | 6,413 |
| stack-lines | 30,659 | 28,593 |
| stack-closes | 273,065 | 253,846 |
| when handed, rows held | 310,882 | 288,852 |
| reads line20 / line60 | 78,454 / 78,446 | 61,425 / 61,421 |
| values, ticks per line | 878,671 | 845,246 |
| humps | 7,158 | 6,413 |
| starts | 23,501 | 22,180 |
| fitting calls | 7,158 | 6,413 |

On both days: 0 differences in every section; `first_difference` is none; NOT MADE is empty; `stored_ticks_with_no_made_value` is empty; no column is absent; no call lacks an origin. The only `not_compared` entry is the flow reads file.

## Step M-c, against builder 1113's facts

Each of these has the same columns, types and rows, value for value, on both days. Row counts are 2023-10-03 | 2023-10-17.

| File | Rows |
|---|---|
| `inside-b1` | 28,236 \| 26,493 |
| `inside-calls` | 7,158 \| 6,413 |
| `inside-calls-at-the-origin` | 7,158 \| 6,413 |
| `inside-humps` | 7,158 \| 6,413 |
| `inside-reads-line20` | 78,454 \| 61,425 |
| `inside-reads-line60` | 78,446 \| 61,421 |
| `inside-starts` | 23,501 \| 22,180 |
| `inside-starts-at-the-origin` | 23,501 \| 22,180 |
| `inside-values` | 878,671 \| 845,246 |
| `stack-calls` | 7,158 \| 6,413 |
| `stack-closes` | 273,065 \| 253,846 |
| `stack-lines` | 30,659 \| 28,593 |

The one new file is `inside-reads-flow300`. No compare figure that existed before differs. The header's `given`, `counts`, row counts, `whole_run` and `go` are the same.

## Changed lines in old checks
- `tests/root_real_time/test_text.py:21`. Removed: `"root.fitting_walk": {"A_TRADE", "AT_ORIGIN", "FLIPS", "LEAVING", "NO_LIFE", "NOT_FLIPS", "NOT_HERE"},`. Added the same line with `"NONE_YET"`.
- CHK `write_go`: the signature gains `given_by`. Removed: `def write_go(path: Path, runs: dict, day: dt.date = TRADE_DAY, **more) -> Path:` and `go_id=..., given_by="a check of the build", his_words="none: a check's go",`.
- No old assertion was removed or loosened.

## Never exercised
- A go that is not a check's going through `main()`, so **the header's `committed` key has never been written by a run**.
- The trader mode, including B-2 through `main()`, and the trades part with its ten counts (B-6).
- A failure while writing, and `stop_while_writing` (B-9).
- Flow line (c) and (d), and a case attached from a real count.
- The order fault of the keys, a doubled b1 row, a doubled stored row.
- A column absent on the stored side.
- Two runs contending for the folder lock.
- A broken line in a record of runs. It would end in a traceback, not a `Stop`.

## Found wrong
- **Mine:** the first version of B-7's stored ticks (above).
- **Review B-7:** a stored column holding a value row is not the same as a stored tick; the research columns carry non-tick rows.
- I found nothing else wrong in section (B) or the brief.

## Departures
- **Diff before writing:** it could not be shown and waited on; the diff is in the file below.
- **Not read through:** I did not read the finished diff. Printed to screen it was saved as "Output too large" (45.2 KB) and I saw only its preview. The edits were exact replacements and the checks ran on them.
- **Limits file:** my first combined command came back cut and showed only the end of `run-1119.json`. I read it whole only at the end of the run.
- **Audit 1116:** I read lines 85-114 only (block (f) and what follows); the brief asked for block (f).
- **Read beyond the brief's list:**
  - `members.py`, `calls.py`, `test_text.py` and `test_real_time_cut_tape.py`, whole.
  - `test_widening_3a.py`, lines 55-150.
  - `names.py`.
  - `stack_trader.py`, lines 45-52, by a `sed` range.
  - Searches of `root/*.py` for the typed words, and of the check files for readers of the words.
- **Retries:** no unchanged command was run again after failing.
- **Scratch:** `/home/user/out/r1119/scratch` is deleted. Nothing of 2023-10-02, 2023-10-18 or 2023-10-16 was opened, `planes.git` was not looked at, no trader was run and no go file was made outside a check's scratch.

**Tool count:** 51, counted from my calls: Bash 31, Read 19, SubagentHandback 1.

## Commit and diff

```
87dca37 PROPOSED, NOT YET READ BY THE REVIEWER: the widened real-time ROOT: the review's should-mends B-1 to B-9 and B-11; no value made is changed [skip ci]
 root_real_time/__init__.py                 |   9 +-
 root_real_time/book.py                     |   4 +-
 root_real_time/door.py                     |  11 ++-
 root_real_time/members.py                  |   4 +-
 root_real_time/names.py                    |   2 +-
 root_real_time/wide.py                     |  33 ++++---
 tests/agent_program/test_real_time_feed.py | 142 ++++++++++++++++++++++++++++-
 tests/root_real_time/test_text.py          |   2 +-
 tools/decider/real_time_compare.py         | 121 ++++++++++++++++++------
 tools/decider/real_time_feed.py            | 107 ++++++++++++++++------
 10 files changed, 351 insertions(+), 84 deletions(-)
```

- Diff against `a186b1e`: `/home/user/out/r1119/outputs/diff-against-a186b1e.diff` (860 lines).
- `stack_trader.py` sha256 is still `59adbf49deac0315be65722293f76c47141aab7d3488f19c1d6e8f114f500062`.
- Run scripts, left in place: `/home/user/out/r1119/run-checks.sh`, `run-again.sh`, `same_facts.py`, `names_check.py`.
