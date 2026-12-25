# Reviewer run 1017 (Opus), tickets 50 and 42: two short reads of the wiring: job B's proposal before it is built, job C's four commits

Its plan and brief: `run-plans/run-1017.json`, `run-plans/briefs-s41-20261225/run-1017.md`. The hand-back, word for word:

# Reviewer run 1017 (Opus): tickets 50 and 42, two short reads: job B's proposal, job C's four commits

**MAY JOB B BE BUILT AS PROPOSED: YES**, with one line of the proposal taken out because it cannot be built (the extra cut in `playback_cuts`, B1) and the small additions of B2 to B6. The module itself needs no change.

**MAY JOB C's FOUR COMMITS (`722a8feb`, `e891e82c`, `e0334d47`, `2428df4e`) BE BROUGHT IN: YES.** Nothing in them has to be undone. Four small mends go on top (C-a to C-d). At 19:59Z the builder's `test_decider` slices and `test_outcome` had no end line yet, so its hand-back is still needed before they go in.

I ran no check file and opened no raw tape. My two reading scripts are in `/tmp/claude-0/s/551349009823/scratchpad/`: `r1017.py` (468 MB, 10.7 s) and `g.py`. They read stored rows and wrote nothing of the calculation.

---

# PART 1: job B

## 1. Is the count strict at the tick
Yes.
- **Same expression as `flow_peak`.** The proposed `while window[0][0] + FLOW_SPAN_NS <= received` is `root/calcs/flow_peak.py:102`. A trade is inside exactly when `now - 20 s < t <= now`.
- **Two ticks of one nanosecond.** Ticks are fed one at a time in tape order, so the first tick's row cannot hold the second.
- **A received time that goes backwards** is refused, as at `flow_peak.py:96-99`.

I measured the counts by whole columns, by place, on every tick of the three research trade days, against the stored `calc-flow_peak`. I also ran the proposed class on the first 60,000 ticks of each:

| Trade day | Ticks | Side's count zero where its size is not, or the reverse (bought, sold, no side) | Count above size | Class against column, 60,000 ticks |
|---|---|---|---|---|
| 2023-10-02 | 819,783 | 0, 0, 0 | 0, 0, 0 | 0 differ |
| 2023-10-03 | 878,671 | 0, 0, 0 | 0, 0, 0 | 0 differ |
| 2023-10-17 | 845,246 | 0, 0, 0 | 0, 0, 0 | 0 differ |

The received time never goes backwards on any of the three.

## 2. The gate, and importing from `flow_peak`
- With no `READS`, `part2.stream` (`root/part2.py:69-74`) gives it `part2.gated`, which goes through `tape.for_calculations()`. The module opens nothing.
- `tests/root/test_tape.py` searches the module's whole text, docstring included, for words such as `parquet`, `pyarrow`, `Path`, `glob`, `.records` and `read_table`. The docstring must not use them.
- Importing the span and the codes from `flow_peak` is right. It is the existing pattern (`peak_story`, `turn_peaks`, `in_play`, `chain_peaks`), and an own copy could drift.

## 3. The main session's four answers
- **(i) The refusal of 2023-10-18 stays out of `calculate()`: right.** It leaves one thing open for the main session's own full run.
  - `part2.run` always calls `tape.read_week` (`root/part2.py:135`). For 2023-10-17 that loads the raw file of UTC clock day 2023-10-17, which holds the first two hours of trade day 2023-10-18.
  - The builder writes that "the gate never passes them". That is not so. `BUILT_TRADE_DAYS` (`root/tape.py:198`) includes 2023-10-18, so `tape.for_calculations()` does pass those ticks. Only the label test in `part2.gated` (`root/part2.py:65`) keeps them from the calculation.
  - Adding `READS` would not avoid it: the week is still read, and `same_ticks` walks it.
  - So the full run on 2023-10-17 loads those hours into memory, and none reaches the calculation. The main session should decide this knowingly before it starts the run.
- **(ii) The recount function and its `CALC_CHECKS` entry: right.** `part2.run` calls `CALC_CHECKS[name]` at line 164.
- **(iii) Only `-k test_calculation_code_cannot_read_the_tape_itself`: right.** The `receipts` fixture and three other checks loop over all four trade days or read the week of the 18th.
- **(iv) Raw tape for the week of 2023-10-02 only, stored rows for the other two: right.** That week is the raw files 20231001 and 20231002.

## 4. The checks
**B1. The extra playback cut cannot be built as written.**
- `checks.playback_cuts(name, full, tables)` (`root/checks.py:1960`) receives positions and values only. This calculation's values hold no received time and it keeps no table, so the function cannot find two trades of one nanosecond.
- Leave `playback_cuts` alone. The new calculation then falls through to `{}`, and `part2.playback` still cuts at the middle tick.
- The cut inside a nanosecond belongs in the check file, where the builder's check 5 already has it.

**B2. Check 4 (program starts) gives the strict figure, but two things are missing as described.**
- A fresh counter fed only rows inside the 20 seconds never drops a trade. Feed it from further back (for example 40 seconds before) so trades leave as well.
- Beyond the 8 starts inside the first 60,000 ticks, the proposal names nothing to compare with. At all 26, 28 and 33 starts it must assert two things: the counter equals a direct count by place, and the whole-nanosecond count is larger by exactly the later trades.

Reading `crypto-ng-tick-program-trades` in the check only is right: the plan orders it, and the module never sees it.

**B3. Stored rows hold `action` and `side` as text, the tape as bytes.** `flow_peak.TRADE` is `b'T'`. Stored rows must be encoded before `tick()`, or every count stays zero.

**B4. The edge at exactly 20 seconds can be checked on real tape.**
- Leaving it to the shared expression is honest: there are 0 such ticks on the three days, by the builder's own measure.
- The same line can still be exercised with no made-up record. In the check, set `flow_peak.FLOW_SPAN_NS` to the real gap between a real trade and a real later tick. I did this with one pair a trade day, and the class gave the open-edge count each time:

| Trade day | The class | A closed edge would give |
|---|---|---|
| 2023-10-02 | (0,0,0) | (0,0,1) |
| 2023-10-03 | (0,1,0) | (0,2,0) |
| 2023-10-17 | (0,0,1) | (0,1,1) |

- Words for the check file: "At 20 seconds no real tick falls exactly on the edge on the three research trade days (0, 0, 0). The edge is checked with the span set to a real gap between two real records; the trades and ticks are unchanged."

**B5. Check 6 runs the recount only on output that agrees.** Add one case in the separated section, with a `# change:` comment: a real output slice with one cell changed by one is refused.

Checks 1, 2, 3 and 5 can each fail.

**B6. Two lines of text.**
- `root/DECLARED_CONSTANTS.md` gives even modules without a number their own section. This one should say "No number is written into it" and that the span is `flow_peak`'s.
- The calculation list in `root/run.py`'s docstring can name it.

## 5. Placing the layer
**What the proposal names is right:** the known-at entry, `SPLIT` (4, 0, 0), and +4 on `TOTALS`.

**Not named in the proposal:**
- `test_decider.py:676` asserts `len(by_entry) == 50`; it becomes 51.
- `test_known_at.py:205` also asserts `doc["layers_counted"] == 63`, so the source JSON's own count changes.
- 64 layers and (1187, 439, 37) hold only on today's base. If builder 1010's 675 entries are placed first, count again.
- **`test_known_at.py` is already red** on the moved daily files, independently of this work (builder 1013's tip: 1 passed, 8 errors, on a `.py` file under `afterwards/`). It cannot show this placing until 1010's part is settled.

**What the builder did not read:**
- **`signal_packet.py:488`** (`planes_named`) only lists names from the rule texts' READS. **`:823`** (`plane_order`) puts any `calc-` layer after the rows. Neither breaks.
- **`PlaneLayer.__init__` (`signal_packet.py:668`) raises `KnownAtError` for a layer with no entry, and the whole packet fails.** So the entry goes in before the files, or in the same step. `Walk` in `feed_rows.py` does not break: it names such a layer in `not_handed`.
- **A row's text** is at most 91 characters, under the 110 of `PLANE_ROW_CHARS`, so nothing is cut.
- **The research programs of `tools/decider`** read layers by fixed name (`research_layers.py:88`: four calculations). `root/research_steps.py` takes every placed layer, so a future run would lay the three columns too. Nothing breaks.
- **`ingest_det.rootrows`** will make a `CalcOutput` node from `CALC-trade_counts-<day>.json`. `test_every_calculation_and_read...` then needs the layer on the branch.

---

# PART 2: job C

`test_decider.py` is as it was at `a46a1c1`: the diff is empty.

## 6. C1, the go file
**The two commands.** With no go, `main` and `run` refuse before the engine is loaded or a folder made. `argparse` abbreviations do not get round it.

**Where the run stops.** The program holds it. `rows_to_run` takes the smaller of `--first` and `rows_at_most`. `end_of_first` turns that into the received time of row N+1, and both `RowFeed` and the walk stop before it. Rows sharing that nanosecond are left out, so it stops at N or fewer, never more. `feed_rows.run` also counts.

**One way is left to pass rows through the session without a go.**
- `pr.build_session(..., go=None)` followed by `pr.run_session(...)`.
- `tests/agent_program/test_gate_on_rows.py:46-55` does exactly this with a decider, 12 rows, in four checks (P9 twice, S3, and the end-to-end one). It is older than these commits and was not in the plan's list.
- The plan's bound [m16] says rows go through the session "only through a check's own go file".
- `fr.run(Walk, Feeder)` is also called directly in `test_feed_rows.py` (lines 280 and 372). That is the engine alone, not the session.

**A slip in `given_by` turns a check's go into a whole-stretch go.** `go_limits` (`feed_rows.py:635`) uses `startswith("a check")`. With no `rows_at_most`, I measured:
- `"a check of x"`: refused.
- `"A check of x"`, `" a check of x"` and `"a  check of x"`: each accepted as a go for the whole stretch.

**The changed checks assert nothing less.** I read each against its old form.
- `header["go"] is None` became the full go with its sha256.
- The old cases without a go are kept and more are added.
- The checks that used `--first` keep every assertion and are given a go.

**A gap that is not the commits' doing.** At platform `43bd591`, 11 checks of `test_feed_rows.py` skip, because `PLATFORM_COMMIT` there is `de2d342`. Three of them are go checks (lines 341, 479, 515). The builder's `test_zz_b1013_pin` (40 passed) is not in its commits, and I could not see what it holds. The new stop-at-its-rows checks do run without the pin.

## 7. C2, trade day 2023-10-18
- **All four commands refuse on the parsed date first,** before the engine, a row, a path or a folder. ISO week forms (`2023-W42-3`, `2023W423`) parse to the same date and are refused too.
- **It is also refused inside** `lay()`, `write_table()` and `RulesSay()`.
- **What slips through, by direct call only:** `refuse_the_test_day` compares with `==`. A `datetime.datetime(2023, 10, 18)` or the text `"2023-10-18"` passed to those functions goes past it (measured). The commands always pass a `date`.
- **The parts below the commands do not refuse by themselves:** `Walk`, `Feeder`, `count_rows`, `end_of_first`, `RowFeed`, `gate_places`, `build_session`.
- **Outside the four programs:** `seat_pictures.py` and `seat_proof.py` also take a trade day and hold no refusal of 2023-10-18.

## 8. C4, the state hash
- **The mirror is the platform's own.** The two fields, every depth, lists, sorted keys and separators are the same as `session.py:125-134` and `:668`. The one difference is `allow_nan=False`, which cannot matter for a state the platform already accepted.
- **Measured from git in memory with the committed code:** 217 questions, 217 journal rows, 217 match. The kept states hold 31,449 `received_by_replay_ns`, all inside a list (`mbo_window.messages[]`), so the list branch is really exercised.
- **The archive is read from git in memory,** never unpacked.
- **The check notices** a change of the two fields or of `_without_wall_clock`. It does not notice a change of the digest line itself (`session.py:668`: separators, sorting, algorithm), because the 217 kept hashes are old.
- **Both checks skip** when their source is absent: the kept commit for one, the platform checkout for the other.
- `serve.py:89` and `signal_packet.py:1472` and `:1612` all call this one function. I found no second copy of the hash.

---

# The list

**Tell builder 1014 before it builds**
1. Do not add a cut to `playback_cuts`; keep the same-nanosecond cut in the check file (B1).
2. Check 4: feed from before the 20 seconds, and compare with a direct count by place at every one of the 26, 28 and 33 starts (B2).
3. Encode stored `action` and `side` to bytes (B3), and keep the forbidden words out of the module's docstring.
4. Check the edge with the span set to a real gap, with the words given (B4).
5. The recount refuses a real slice with one cell changed (B5).
6. The `DECLARED_CONSTANTS.md` section and the `root/run.py` docstring (B6).

**Builder 1013, on top of its four commits**

7. (C-a) `given_by`: strip, fold case and join repeated spaces before the "a check" test, with a check for each form above.
8. (C-b) `build_session` refuses `go=None`, and `test_gate_on_rows.py` is given a check's go. This needs the main session's word, because that file was not in its brief.
9. (C-c) `refuse_the_test_day` also refuses a `datetime` and the date as text.
10. (C-d) The hash check also holds the digest line of the platform's `_ask_decider` (for example by its source text), and fails rather than skips where its sources are absent.

**The main session**

11. Decide the full run of `trade_counts` on 2023-10-17 knowing that `part2.run` loads the raw file with the first two hours of trade day 2023-10-18 (section 3, i).
12. Place the known-at entry before or with the files; change `test_decider.py:676` and `layers_counted`; settle the order with builder 1010's entries.
13. Give the words for `LAID_OUT`: his go to build, with its date and record.
14. Decide on the old platform pin in `test_feed_rows.py` (11 checks skip).
15. Wait for builder 1013's `test_decider` and `test_outcome`. Its three red files so far fail outside its change:
    - `test_known_at`: a `.py` file under `afterwards/`.
    - `test_live_platform`: `calc-research_together-found-on` has no entry.
    - `test_ingest_decisions`: a run id in the context text. The ledger already has 1 failed, 23 passed.

**Greg:** nothing new from this read.

**Beyond the ticket:** `seat_pictures.py` and `seat_proof.py` without the refusal; the check name `..._anything_but_first_fifty_or_fewer` no longer says what it checks.

# What I read, and my counts
- **Whole:** my brief, the common head, the build plan, 1014's hand-back, `flow_peak.py`, `part2.py`, `tape.py`, `test_flow_peak.py`, `test_tape.py`, the four commits' diffs, `paper_from_rows.py`, `lay_cl_signals.py`, `row_feed.py` and the new hash check.
- **In part:**
  - Standing brief: lines 1-26, 38-54 and 324 to the end.
  - `root/checks.py`: lines 255-385 and 1940-2009.
  - `feed_rows.py`: not lines 61-224 at `2428df4`; I read 62-222 at `a46a1c1`, which these commits do not touch.
  - `rules_say.py`: not lines 121-194.
  - `signal_packet.py`: lines 440-560 and 640-900 at `a46a1c1`, and the changed part.
  - `test_known_at.py`: from line 1 to the layer-with-no-entry check; nothing after it.
  - Stretches of `known_at.py`, `test_decider.py`, `test_feed_rows.py`, `test_row_feed_run.py`, `test_gate_on_rows.py`, `research_layers.py`, `research_steps.py`, `ingest_det.py`, `DECLARED_CONSTANTS.md` and builder 1010's hand-back.
  - The platform's `session.py` and `answers.py`: the named parts.
- **Tool calls:** 36, this hand-back apart (Read 2, Bash 34), against 120. I cannot see my token total.
