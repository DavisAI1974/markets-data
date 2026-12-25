# Reviewer run 1022 (Opus), tickets 50 and 42: the read of job A's seven commits and of job C's four mends, before they are brought in

Its plan and brief: `run-plans/run-1022.json`, `run-plans/briefs-s41-20261225/run-1022.md`. Its reading scripts and their outputs: `/home/user/out/r1022/` on the session's machine (kept beside this file in `run-1022-files/`). The hand-back, word for word:

# Reviewer run 1022 (Opus): tickets 50 and 42, the read of job A's seven commits and job C's four mends

**MAY JOB A's SEVEN COMMITS BE BROUGHT IN: NO, not as they stand.** I found no leak past a tick in anything carried. The no rests on one fault:
- **Where:** `tools/decider/closing_pieces.py:553` (`_opening_says`). The line is older than these commits. It did nothing until `e1d5b8f` carried the signal rows and `dfa185b` / `20694ae` handed them to every hold call and start.
- **What it does:** it reads every journal signal row of a rule that is not a "close" as the rule FIRING. The engine also journals "print observed", "price response unresolved", "not scored" and "release warning", all with the trade's side.
- **What changes:** one commit on top, in `closing_pieces.py`, with a check. Section 3 has the cases.
- **In the same builder pass:** the made-up signal rows of `test_decider_carried.py` and its untrue docstring (section 8).

**MAY JOB C's FOUR MENDS BE BROUGHT IN: YES**, all four as they stand.

# PART 1, JOB A (`37d6335`)

## 1. The guard and the labelling (`row_deciders.py`)

| Carried field | Declared place | What it was made from |
|---|---|---|
| `opened_tick`, `opened_before_tick`, `origin_tick`, `before_tick` | the tick's own place | that stored tick |
| `ticks_held`, `line_signs_since_opening`, `hold_state_seen_since_origin` | the tick being read | the snapshot of that same tick (`:335`, `:432`), never a later one |
| `hump_at_origin` | the origin's place | the line's latest read at the origin's own tick |
| `hump_at_origin_ended_at` | the read's own moment and place | the first read since the origin with another sign (`:441-442`); one after the tick cannot be in the list |
| `opening_of_parent` | the parent's opening tick | the parent's opening row |
| `signals_now` | the latest place among the rows | see below |

- I found no carried value made from anything later than its declared place.
- **Timer signals: the labelling is right.** `session.step` pulls the next row (so `on_message` has already run), then fires timers with `expiry < received` (`session.py:558-563`), then makes the hold calls (`:585`), then `engine.tick` (`:601`). A timer row labelled with row k is therefore known before the hold call at k+1.
- A timer whose expiry EQUALS the tick's received time fires inside `engine.tick` (`engine.py:219`), after that tick's hold call. It is labelled with that tick and read at the next hold call.
- **A decider at tick T cannot be handed a signal written at or after T's hold call.** The list is cut at that call.
- **Two small gaps, neither reachable in a stretch today:**
  - `:459` drops signal rows with no place from the place check but still hands them over. The guard's own rule is that a thing with no place is refused.
  - Timers fired after the last row (`paper_from_rows.py:272`) are labelled one row too early. No hold call follows them.
- No opening is ever made by a timer in today's engine (`engine.py:179-212` only closes and ends observations). The timer-start path is exercised by the checks only.

## 2. The start
- **Including the start's own row is right.** The question asked is that very signal, and without its own row `rule_X_opening` and `other_side_of_CL06_start` would say "no reading" at their own starts. Nothing later is added.
- Every entry piece is read from the start's tick, the tick before, and rows journaled at that tick up to its own. The readings are made in `on_event`, before the order gate, and `ask` reuses the same readings.
- **A fact to know:** two rules starting on one tick do not see each other equally. In the 50-row check run CL10 and CL11 both start at position 7473. CL11's reading holds CL10's start; CL10's does not hold CL11's. That follows journal order and is not a leak.
- `starts.jsonl` holds every start and `signals.jsonl` stays one line a question: this fits the plan.

## 3. The options
- 58 options a hold call: the 13, then the exit and hold forms. No name twice; entry forms are kept apart. The 13 entries' text is byte for byte as at `2428df4` (I compared the source).
- **The platform-refusal check can fail.** A refused call is journaled with no options and outcome "refused", which the check would catch, and it also proves an entry form is refused. Its close comes from one changed saying (232 of 232 real calls stayed). `test_a5` has closes that come from the pieces' own sayings.

**THE FAULT, measured with the committed code:**
- **Kept run 9c738b13:** 13 signal rows carry a side and are neither an opening, a close nor a manager's own action. 11 of them make an entry form say "up" or "down". Example: sequence 109, `CX01 not scored buy`, read as "CX01 fired ... speaks for up".
- **The builder's own 50-row check run:** all 6 times `rule_CX01_opening` spoke at a hold call, it was reading a "print observed" row. None was a firing.
- **For CX05 and CX06 (exit kind):** a "print observed" row makes `rule_CX05_opening (exit)` say CLOSE. I showed this with one real row and only the rule's name changed. That option can be named as the exit that closes, so it would close trades on a print.
- **For CX11 and CX12 (hold kind):** a "release warning" says "stay", the opposite of its meaning.
- **What should hold:** a firing is only the rule's own action. That is "open", or for a manager its file's `when_confirmed`: exit (CX05, CX06), hold (CX11, CX12), suspend additions (CX13, CX14). The other rows may stay in the reading under their own names.
- **Its check:** the real rows of 9c738b13 listed above. `test_p9` cannot see the fault, because it only makes rows with the right action.

## 4. The two new exit pieces against N-20
I ran the real `Driver.advance`, `on_event`, `hold_state` and the pieces' own functions on trade day 2023-10-02, over all 819,783 ticks and 71,220 reads. The script is `/home/user/out/r1022/a4.py`, its output `a4.txt`; peak 680 MB. Entry readings were left out. The start rows are made from the stored starts.

| Kind | Starts | Hump end: first close = first tick at or after the stored end's moment | No hump at the origin, both say so | Hold state end, same tick | Neither has a hold state end |
|---|---|---|---|---|---|
| CL14 | 5,646 | 5,498 | 148 | 5,646 | 0 |
| CL17 | 1,434 | 1,381 | 53 | 1,428 | 6 |
| hump begun on a trade | 2,326 | 2,326 | 0 | 2,324 | 2 |

- No start differs in either piece.
- **The honest difference:** N-20 stores the last tick at or before a hump end that has no tick. The piece closes one tick after that stored tick at 3,722 (CL14), 936 (CL17) and 1,372 (hump) starts, and at the stored tick itself at 1,776, 445 and 954.
- **The exit state (piece 16) is NOT counted from the origin.** At 163 of CL17's 1,434 starts it says close earlier than N-20's exit state, which begins the tick after the origin. The other CL17 starts, and all of CL14 and hump-on-trade, agree. Job D must know this.

## 5. The pickings
- `picking_as_run_9c738b13` is unchanged in source and is the default.
- None can close on "stay" or "no reading": each tests for "close" alone.
- A wrong name is refused when the driver is set up.
- **When the named exit never says close,** the trade is held to the end of the stretch. The platform's `stop` then flattens it as an administrative close, marked `trade_data` false, with no hold call.
- **Three cases to know before "a run each":**
  - `stop_end_of_the_stretch` can never say close. It needs a tick at or after the end, and the feed stops before it.
  - `rule_X_close (exit)` closes only rule X's own trades.
  - `hump_of_the_line_has_ended (exit)` never closes a trade with no hump at its origin.

## 6. The other sides and the claims
- **Both quotes are verbatim** in line 844. The CL06 quote is clean.
- **The CL15 quote** begins with CL06's figures for 2023-10-03 and 2023-10-17, and holds CL15's for 2023-10-02 only. It says nothing false, but a reader of the graph can take CL06's numbers for CL15's. A truer quote is lines 844 to 845 from "and CL15 up (722/252/1,012;" to "767/236/1,300)", if the registration takes a two-line quote. I did not try it.
- **The mechanism text says less than the record.** Line 848 has CL06 and CL15 against in BOTH directions at the end of the hump; the text says "up" only. At the end of the hold state only "up" is on record.
- **What changed in the texts:** 64 rule entries, in `exact_claim` and the first falsifier: "at this tick" became "in the signal rows the reading holds". 13 are unchanged in text. That is truer. A revision keeps the old line, so nothing is lost.
- **For the registration (main session):**
  - The graph holds 76 of the 77 old claims. `line_and_dipole_both_against_at_the_start` is not there under its key.
  - The code commit and file hash change on every claim, so all 76 would be revised, not 64.
  - Only run:0489 may revise them. Under run:1015 the 76 would be refused. Under run:0489 the new ones would be credited to 489, because the proposer is fixed as "builder run 489" (`closing_pieces.py:800`, `:887`).
  - The cited line numbers match the file now and will move when it grows.

## 7. Nothing fixed, nothing ranked, no cost
I found none in a new piece, picking or record text. Picking the exit state when both it and the give-back say close is the plan's own wording.

## 8. The checks
- **Nothing is asserted less.** 77 became 82 and 13+64 became 13+5+64, which are the counts of what is registered.
- **Both second failures were mended in the code, not in the checks:** `file:line` was added to the column notes, and the two quotes were lengthened. The one change to the register check's fixture adds the second cited file at its own commit.
- **The harness signal rows are MADE UP, not rows of a kept run.** `_signal` (`test_decider_carried.py:57`) writes the rule (CL11, CL07), side, trade id, sequence and reason. Only the received time and tick are real, and the timer cases change the received time too.
  - The file's docstring says rule and side are "the rules-say table's own words at that real tick". That holds only for the first A6 check.
  - `_close_on` also writes a rule's close at every tick.
- **What should be there:** the real openings and closes of run 9c738b13. The hump tick 8037 lies inside that run's half hour. A row changed for a timer or a manager case then says so.
- The driver's figures under these rows are still right; my count in section 4 reaches the same ends from the stored starts.

## Size, a measured fact for job D and the run
- One hold call is about 50 KB in the journal and about 44 KB in `holds.jsonl` (58 options, 50-row run). `Driver.holds` and `Driver.rows` keep all of it in memory to the end.
- Run 9c738b13 had 457,304 open trade-ticks in 2,271 rows, with up to 342 trades open at once.
- **Projection, not a measurement:** at that count, about 23 GB of journal and 20 GB of holds, on a machine with 16 GB of memory and 9.5 GB of free disk. The number of open trades under another picking will differ. The half-hour run does not fit as it is written now.

# PART 2, JOB C's MENDS (`449cad8`)
- **Point 7 (`4327f59`): answered.** Case, leading and doubled spaces are all known, with a check for each form.
- **Point 8 (`e7df8c8`): answered.** `build_session` refuses `go=None` before the engine loads. `test_gate_on_rows` has its go and keeps every assertion.
- **Point 9 (`ed3dc4c`): answered.** A datetime, the text and anything unreadable are refused.
- **Point 10 (`449cad8`): answered.** The digest line is held by its source text; absent sources fail.
- **The three choices, I confirm all:**
  - `--first` below 1 refused: a negative number would pass a go's rows.
  - A go for `feed_rows`: the plan's C1 names it.
  - The 60-second warm-up for a check: it is the older, tighter limit.
- **What `rows_at_most` counts: I hold it right as built.** The plan's bound is 50 rows "through the platform's session WITH A DECIDER". In the check run 7,009 ticks passed, 50 of them in the stretch; the other 6,959 seat the book and warm the lines, with no question, order or journaled trade. "Every row refused without a go" holds for the warm-up rows too. The go file and header should say so in words: "rows of the stretch; the rows before it seat and warm". If Greg means 50 rows in all, no check could seat the book.
- **Left as it is:** a check's go whose `given_by` begins another way ("check of ...") still reads as a whole-stretch go. Point 7 did not ask for more.

# THE LIST: Open after this read

**For a builder, job A's files (1015 or its successor)**
1. `closing_pieces.py:553`: a firing is only the rule's own action, with a check on the real rows of 9c738b13 (section 3). **This is what the no rests on.**
2. `test_decider_carried.py:1-7`, `:57`, `:322-324`: real journal rows in place of made-up ones, and a true docstring.
3. `closing_pieces.py:520-528`: CL15's own figures in its quote, and "both directions at the end of the hump" in both mechanisms.
4. `row_deciders.py:459`: refuse a signal row with no place instead of dropping it from the place check.
5. Words only: `row_deciders.py:524-525` and `closing_options.py:8-10` still say the picking is always run 9c738b13's.

**To tell builder 1019 (job D) now**

6. Item 1 is coming in `closing_pieces.py`. Laid lines of `rule_CX05_opening (exit)` and `rule_CX06_opening (exit)`, and rule entry readings made before it, are wrong.
7. For laid trades, read the exit state only from the tick AFTER the origin. Otherwise 163 of CL17's starts on 2023-10-02 will not match N-20. The two new pieces hold the origin themselves.
8. Do not keep the holds in memory; write each as it is made. Do not carry 58 full texts three times a call. No reading is left out. The figures are in the size section.
9. `stop_end_of_the_stretch` never says close: say so in the header, and give a trade open at the end its own line.
10. `starts.jsonl` holds a start's readings up to its own row. The laid lines read all of the tick's signals. The two will differ, and the header should say why.

**The main session**

11. Register the new claims under a run that is theirs, without re-crediting them to 489; look at the one missing old claim; do it before the research file's lines move.
12. A figure for journal, memory and disk before any run is planned.

**Greg:** nothing new must be decided from this read. The meaning of the 50 rows is put above for him to correct if he meant otherwise.

**Beyond the ticket:** older code cuts texts at a length: `closing_pieces.py:637`, `:643`, `:646`, `:826` and `row_deciders.py:226` (`problems[:3]`). His rule of 2026-12-01 lifts such cuts.

# What I read, and my counts
- **Whole:** my brief, the common head, the plan, builder 1015's brief and hand-back, builder 1013's hand-back, job A's three programs at the tip, `test_decider_carried.py`, the diffs of the two changed check files, and job C's four commits.
- **Job A's commits** were read as one diff plus the three programs, not commit by commit, except the check changes of A4 to A6.
- **In part:**
  - Standing brief: "Every agent", "A reviewer" and the last section.
  - Review 1017: from line 95 on.
  - `test_closing_options.py`: lines 1-100, some stretches and the diff.
  - `session.py`, `paper_execution.py`, `engine.py`, `feed_rows.py`, `paper_from_rows.py`, `research_ends.py`, `research_cases.py`, `defend.py`, `crypto_ng/tick.py`: the stretches these points rest on.
- **Run by me:** no check file and no run of any kind; five reading scripts of my own, one behind the heavy lock. Three of them are `kept.py`, `fired.py` and `size.py`, beside `a4.py` in `/home/user/out/r1022/`. Nothing of trade day 2023-10-18 was opened, no AWS tool was called, and nothing was edited, committed or fetched.
- **Against `run-1022.json`:** about 48 tool calls of 150 (Read 3, Bash about 45), this hand-back apart. Wall clock from 23:05:36 UTC to 23:16:42 UTC at my last reading, of 9,000 s. I cannot see my token total.
