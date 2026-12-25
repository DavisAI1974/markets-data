# Reviewer run 1012 (Opus), tickets 50 and 42: the one read of the wiring build plan before any builder starts

The plan it read: `tickets-44-20261124/WIRING_BUILD_PLAN_20261225.md` at markets-data `6199283f`. Its plan and brief: `run-plans/run-1012.json`, `run-plans/briefs-s41-20261225/run-1012.md`. The hand-back, word for word:

# Reviewer run 1012 (Opus): tickets 50 and 42, the one read of the wiring build plan

**MAY THE BUILDERS START ON THIS PLAN: NO, not as written.** They may start once the numbered list at the end is written into the plan. These five stop a builder, or would build a wrong thing:

1. **C3 and his answer 4 rest on something that is not so.** CL01 and CL02 DO arm in a run by `paper_from_rows`. The kept run from stored rows, `9c738b13`, journaled 5 CL01 openings and 12 CL02 openings. It was a run of 32 rules.
2. **Job B's three size columns already exist and are strict.** `calc-flow_peak` holds them at every tick, and 0 ticks differ from the line's own strict figure. Only `trades_20s` is new.
3. **A3 as written stops every close.** The platform refuses any option that says "up" or "down", and a refused call leaves the trade open.
4. **A4 and D1 read the end of the hump from the line's sign at ticks.** That misses ends that fall between ticks, so D1's check cannot come out equal on about two starts in three.
5. **D1 takes "a hump begun on a trade" from fact layers that arrive only after the hump has ENDED**, and it has no exit question for a trade that was never ordered.

Paths below: `M/` = `/home/user/wt/r1007/` (Markets `a46a1c1`), `P/` = `/home/user/wt/b423-platform/` (platform `43bd591`), `R/` = `/home/user/markets-data/tasks/family-research-20261022/research-union-current/`. The plan is `R/paper-trading-20261123/tickets-44-20261124/WIRING_BUILD_PLAN_20261225.md`.

I ran four reading scripts of my own on stored rows of the three research trade days and on two kept trials, all under `peak`. No check file, rule run, stretch, decider or paper session was run.

---

## JOB C first, because it corrects what Greg was told

**C3 (plan lines 88-89; plan page lines 72-73 and 87).**
- The words "a run from stored rows is 30 rules" are true of `feed_rows.py` alone. That feeder hands `entered_levels` as `{}` (`M/tools/decider/feed_rows.py:345`, `:438-441`).
- `paper_from_rows.py:228` does not use that feeder for its messages. It uses `RowFeed`, which puts each stored row through the platform's own `MboTape.apply` (`M/tools/decider/row_feed.py:170-196`).
- `MboTape.apply` makes `entered_levels` from the carried book (`P/paper_platform/feed.py:86`, `:104`), and the CL rules read it there (`P/paper_platform/cl_facts.py:174`).
- Measured in `R/paper-trading-20261123/trials-20261129/30-minute-test-from-the-sheet-9c738b138d67400ab24718466c34041f/events.jsonl.gz`: CL01 opens 5, CL02 opens 12.
- The stored starts of `ends-20261225/starts/` hold them too:

| Trade day | CL01 | CL02 |
|---|---|---|
| 2023-10-02 | 257 | 359 |
| 2023-10-03 | 298 | 235 |
| 2023-10-17 | 399 | 346 |

- Failing case: C3 built as written puts a false sentence in the run's header, summary and README.
- His answer 4 was given on that premise, so it goes back to him as a correction. No column is needed either way. The sentence stays true, and stays, in `feed_rows.HEADER`.

**C1.**
- Checks that use `--first` without a go: `test_row_feed_run.py` (158, 166, 183, 436), `test_closing_options.py` (78), `test_feed_rows.py` (329-353, 445-447, 488). The last two are job A's files too.
- `read_go` needs non-empty `his_words` and `given_by` (`P/paper_platform/answers.py:340`, `:360`).
- With a go the stretch is whole, and nothing in the go limits it to 50 rows. A check's go file is therefore a working go for a whole stretch. The plan says "marked as a check's" but not what the program does with the mark.
- Failing case: a check's go file left on disk and passed by hand opens a full run.

**C2.** Compare the parsed date, not the text. `date.fromisoformat` also takes `20231018`. The refusal has to stand before `load_engine`, `RowFeed` and any `mkdir`.

**Not covered by the plan.** `lay_cl_signals.py` and `rules_say.py` also drive stored rows through the rules' code. The plan should say whether C1 and C2 reach them.

---

## JOB A

**A1, leakage.** What each carried thing rests on:

- **Opening tick.** At a timer signal the driver's `tick` is already the NEXT row, because `on_message` runs before the timers fire; `ask` uses `prev_tick` for it. The plan names this for the opening tick. It must say the same for the start of the signs and the tick count.
- **The guard.** `AtTick.__post_init__` guards only `opened_tick` and `opened_before_tick`. `signals_now`, `line_signs_since_opening`, `ticks_held` and the new "hold state seen" field are unguarded, and the guard is skipped when `tick` is None.
- **`signals_now` is empty of this tick's signals during a hold.**
  - `session.step` calls `execution.market(message)`, where the hold calls are made, BEFORE `_apply(engine.tick(...))` writes the tick's signals.
  - "The journal's signal rows written at this tick" is therefore always empty at a hold call.
  - Failing case: a rule fires against the trade at tick k. The rule entries say "no such signal" at k, and the row is never read at k+1 either, because by then it is not "this tick's".
  - This is not a leak; it is a reading that is silently never made. The causal form is "the signal rows journaled since the hold call before".
- **`signals_now` at a start.** Signals are journaled one at a time and `ask` runs inside `record`. A start sees only its own signal and those journaled before it at the same tick, so the reading depends on journal order.
- **A manager's trade** (`<parent>/<manager>`) has no opening signal line of its own (`M/tools/decider/row_deciders.py`, `hold`). The plan gives it no opening tick.

**A2.** `read_by_kind(state, "entry", rules=True, thirteen=False)` exists and is callable as written. The readings sit inside `Decider.ask`, which D2 makes unreachable for most rules (see D2).

**A3, stops every close.**
- `P/paper_platform/paper_execution.py:332` returns a refusal when `says` is not `close`, `stay` or `no reading`.
- `read_pieces(state, rules=True)` returns entry pieces saying `up` or `down` (`M/tools/decider/closing_options.py:34`, `closing_pieces.py:543-554`).
- Failing case: at any tick where one entry piece speaks, the whole answer is "refused" and the trade stays, whatever the exit state says.
- `read_pieces` also reads an entry's FIRST kind only. Piece 15, `step_with_the_20s_line_on_its_side`, is ("entry", "exit"), so its exit form is never read during a hold. Giving both forms repeats a name, which `:329` also refuses.

**A4, buildable, but not from the words in the plan.**
- The carried signs hold only -1 and 1, so "or a zero" cannot be read from them.
- The hump often ends between two ticks, when a trade leaves the 20 seconds. I compared the stored `hump_end` with the first tick whose line sign differs from the origin's:

| Kind, trade day 2023-10-02 | Starts | Same tick | Next tick, same quotes | Next tick, quotes differ | Later by more than one tick | No hump at the origin |
|---|---|---|---|---|---|---|
| CL14 | 5,646 | 1,776 | 2,906 | 94 | 722 | 148 |
| CL17 | 1,434 | 445 | 739 | 24 | 173 | 53 |
| Hump on a trade | 2,326 | 954 | 1,077 | 94 | 201 | 0 |

- The other two trade days have the same shape. CL14 "later by more": 863 of 5,942 on 2023-10-03 and 729 of 4,700 on 2023-10-17.
- "Next tick" is the driver being right: `research_ends.py` stores the last tick at or before the end's moment, which nobody could act on. "Later by more" is a hump end the sign at ticks does not see.
- What does see it, and is already handed: the reads of `crypto-ng-tick-line-20s` (kind `moment`, not strict, `M/tools/kgraph/known_at.py:121`).
- `crypto-ng-tick-humps` (`:125`) is strict on its end time, so a hump ended by the trade at tick k arrives only at a later nanosecond.
- For the end of the hold state, the sign at ticks is enough: 0 starts differ on the five kinds I laid (CL14, CL17, hump on a trade, hump with no trade, second leg step), all three trade days.

**A4, where the count starts.** The plan counts from the opening tick, N-20 from the origin. For CL14 the two are the same tick at every start. For CL17 the origin is later at every start (1,434, 1,222 and 1,743). The hump's end then differed at 0, 0 and 3 CL17 starts, and at 11, 6 and 8 second leg steps.

**A5.**
- When the exit state and the give-back both say close, exactly one entry may be "picked" (`paper_execution.py:349`). The plan does not say which.
- `Driver.hold` writes the constant `co.PICKING_IN_FORCE`, so the name in force has to become a value of the driver.
- The option of the run program puts job A into `paper_from_rows.py`, which is job C's file.
- What it does, for Greg to know: ticket 50's record has the give-back closing on the first tick back from small highs. With OR, the exit state mostly decides trades that never showed a profit. His words were "ended at the exit state, the give-back beside it". OR is one reading of "beside"; the other is that the give-back is only journaled.

**A6.** Buildable. The program's own starts stay "no reading" because of `known_at.py:139`. Answer 3 is therefore delivered for two of its three, as the plan says. The CL06 and CL15 pieces depend on `signals_now` having the meaning above.

---

## JOB B

- `calc-flow_peak` already holds, at every tick, `flow_bought_20s`, `flow_sold_20s` and `flow_no_side_20s` (`M/root/calcs/flow_peak.py:33-35`). It is already placed as kind `tick`, in the packet (`known_at.py:33`), and the walk already hands it.
- Measured: bought plus sold there, against the 20-second line's last read at or before the tick's own received time AND place.

| Trade day | Ticks compared | Differ | Program starts | Differ |
|---|---|---|---|---|
| 2023-10-02 | 819,783 | 0 | 1,794 | 0 |
| 2023-10-03 | 878,671 | 0 | 1,895 | 0 |
| 2023-10-17 | 845,246 | 0 | 1,672 | 0 |

- Building `size_bought_20s`, `size_sold_20s` and `size_traded_20s` makes the same figures a second time, against "NOTHING IS DONE TWICE".
- `trades_20s` is not in any `calc-` column I looked at. The plan must say whether trades with no side are counted: more than half of all ticks (462,648 of 820,670 on 2023-10-02) have such size inside their 20 seconds.
- The test set is worded too narrowly. H-17's 11 | 11 | 9 are starts where the WORD changes. The figure itself differs at 26 | 28 | 33, and those are the starts that test strictness.
- `root/research_columns.py` does not refuse 2023-10-18 itself. A new writer should.

---

## JOB D

**D1.**
- **Starts.** Trade-leg and quote-run steps are readable at their tick (`calc-move_steps-facts`, kind `known`, `known_at.py:79`). A hump's BEGINNING is not: both hump layers are kind `end`, strict (`:125-128`). It has to come from the line's own reads, as in A4.
- **Origin.** Causal and buildable. The row's stored `ends_exchange_event` flag equals the event's last row at every row (0 of 820,670, 879,497 and 846,158 differ). The plan should name that column; otherwise the end is known only one event later.
- **Exits.**
  - O1, O2 and O2b read `question["rule_close"]`, `question["give_back"]` and the venue's position (`closing_options.py:183-213`). A laid trade has none of these.
  - The plan must say, for a laid trade, what the question holds, the side's words (`AtTick.long` tests "long", not "buy" or "up"), what its open profit is read against, and which exits say "no reading".
- **The check.**
  - Exit state and end of the hold state: sound. From the stored origin, the signs at ticks gave the stored tick at every start of the five kinds I laid, all three trade days.
  - End of the hump: not sound as "equal" (table under A4). It must compare against the first tick at or after the end's moment, and results only where the quotes are the same.
  - A stretch cuts off ends that the stored file has later in the trade day. Those must be compared as "open at the end".
  - CX starts inside a stretch can differ from the stored ones. The stored table walked the whole trade day; the session clears its open ideas at every warming row, and a CX rule is blocked while its own idea stands.
- **Not laid.** He answered "every kind of start". Nothing stops a hump begun with no trade from being laid at the first tick after its moment: that tick IS N-20's own start for it (2,133, 2,163 and 1,911 starts). Leaving it out is narrower than his answer. The program's starts are truly blocked by `known_at.py:139`.

**D2.**
- `answers_off` has no argument. It is an empty set at `P/paper_platform/session.py:229`, filled only by a `rule_off` answer (`:1109`). The run program must set it on the session itself, and the plan should say so.
- A rule in `answers_off` never reaches the decider (`:426`). Failing case: A2's readings are missing for every start of the other 30 rules, which are most of the starts being laid.
- The managers' orders on a CL14 or CL17 trade stop only if the managers' own names are in the set (`:440-441`). In run `9c738b13` CX05, CX11 and CX13 each have 160 order rows. "Orders on CL14 and CL17 only" needs all 30 other names in the set.
- "The seven conditions do not skip a start of the list" is a new reading of answer 1. It should be told to him as one.

**D3.**
- ST-01 is placed within the start's own DIRECTION in `research_ends.py`. The plan leaves that out.
- The driver sees starts only from the stretch's beginning, because warming decisions are dropped. "So far on the trade day" is then "so far in the stretch" unless the warm-up's starts are kept.

**D4.**
- The whole book is already in the process. `RowFeed.pairs` carries `self.stream.book`, the platform's own book. `_state_at` looks for `feed.book` (`session.py:740`), and neither `Source` (`paper_from_rows.py:84-103`) nor `RowFeed` exposes one, so it is recorded as left out. Exposing it gives every level at the tick, behind the platform's own guard `_book_is_not_at` (`:782`).
- The plan's route, the stored pictures, would not serve CL14. Pictures are made at trades only, and 0 of CL14's 5,646, 5,942 and 4,700 starts have a picture at their own tick. All of CL17's do.

---

## JOB E

- **E1 is already built.** `readings_hook` puts every further reading into `question["offered"]` and the hold-call row (`P/paper_platform/paper_execution.py:398-419`), and `Driver.hold_readings` hands them. What is left is the `says` words at `:332`, which A3 needs. Ticket 50's open line is out of date.
- **E2 is a Markets change** (`M/tools/kgraph/signal_packet.py:265-267`), so job E needs a Markets working copy too.
  - Proved in reading: of the first trial's 217 questions, 0 hashes match as the door makes them and 217 match once `received_by_replay_ns` and `received_by_capture_ns` are taken out at every depth.
  - The kept journal alone cannot prove it, since it holds only the hash. The states are in `decider-mailbox.tar.gz` of `R/paper-trading-20261123/trials-20261129/30-minute-test-decider-v2-89be2dcca36f406aa4490669cadbcdaf/`.
- **E3 is largely built, not dispatched:** `P/paper_platform/run.py:256` (`--decider-mailbox`), `M/tools/decider/mailbox_git.py`, `M/.github/workflows/paced_run_decider_mailbox.yml`, and the checks `test_paced_gate.py`, `test_paced_mailbox_workflow.py`, `test_mailbox_git.py`. The plan should say what is missing after E2, or drop E3.

---

## His six answers against the plan

| Answer | In the plan |
|---|---|
| 1. Every start beside every exit; orders on CL14 and CL17 | Narrower: a hump with no trade is left out without need. The program's starts are blocked. The managers must be named off |
| 2. Ended at the exit state, give-back beside it, all exits journaled | A5 reads "beside" as OR; name it to him. A3 as written stops it working |
| 3. The other side of CL06, CL15 and the program's starts | Two of three; said in the plan |
| 4. 30 rules, said plainly | Premise wrong for `paper_from_rows`; put back to him |
| 5. Refuse without a go; refuse 2023-10-18 | Yes, with the check-go hole in C1 |
| 6. Go to build, no run | Yes |

## Standing rules

- Nothing in the plan sets a fixed count, a cut-off, a cost, a ranking or a new line, imports from `crypto_ng/`, or touches AWS or 2023-10-18.
- One wording needs a bound. The existing checks do run up to 50 stored rows through the platform's session with the decider. "No run" and "as the checks do today" both stand in the plan, so say that this is the limit.

## Checks that are missing

- A hold call with every register read, put through the platform's own `_refusal`, that ends in a close.
- A rule signal at tick k read by the hold call at k+1.
- A timer signal whose carried things begin at the row before.
- A hump that ends between two ticks and begins again on the same side.
- A check's go file refused for a stretch longer than the check's.
- `test_closing_options.py` asserts exactly 13 options (about `:97`) and 13+13+64 (about `:688`). Those figures change truthfully with A4 and A6, and the plan should say so, so that it is not read as asserting less.

## Order and files

- A and C are not side by side. Both touch `paper_from_rows.py`, `test_closing_options.py` and `test_feed_rows.py`.
- B is disjoint from both.
- D needs A, the `says` change of E1 (or A3 mended), and `trades_20s` only if D uses it. D3's size is there today.

---

# WHAT THE MAIN SESSION MENDS IN THE PLAN BEFORE A BUILDER STARTS

1. **C3:** take it out for `paper_from_rows`. Keep the sentence for `feed_rows` alone, correct the plan page, and tell Greg that his answer 4 rested on it.
2. **B:** cut it to `trades_20s`. Name `calc-flow_peak.flow_bought_20s + flow_sold_20s` as the size. Say whether trades with no side count. Test on the 26 | 28 | 33 starts. The writer refuses 2023-10-18.
3. **A3:** choose one. Either entry pieces' readings are journaled apart from `options`, or the platform's `_refusal` first takes `up` and `down` for entry pieces (then E1 comes before A). Read the exit and hold forms by `read_by_kind`, with one unique name for each form.
4. **A1:** define `signals_now` at a hold as the signal rows journaled since the hold call before, and at a start as those journaled before it at its tick. Start every carried thing at `prev_tick` for a timer signal. Extend the guard to every carried field. Give a manager's trade its parent's opening tick, or "no reading".
5. **A4:** read the hump's end from the 20-second line's own reads handed at the tick, zero and empty included. Say what no hump at the opening gives. Say whether the count starts at the opening tick or at the origin.
6. **A5:** name which entry is picked when both say close. Say that OR is the reading taken of his "beside it", and put that to him.
7. **D1 starts:** take a hump's beginning from the line's reads. Lay the hump begun with no trade at its first tick after. Name `ends_exchange_event` as the origin's column.
8. **D1 exits:** write what a laid trade's question holds, its side words and its open profit, and which exits say "no reading".
9. **D1 check:** compare the hump's end with the first tick at or after its moment. Compare cut-off ends as open. Name how CX starts that differ are listed.
10. **D2:** say that the program sets `session.answers_off` to all 30 other names, managers included. Make the start readings outside `Decider.ask`. Name the "seven conditions do not skip" reading to him.
11. **D3:** add the direction, and say whether the warm-up's starts are kept or the placing is "so far in the stretch".
12. **D4:** replace the pictures with exposing `RowFeed`'s own book to `_state_at`.
13. **C1:** say how a check's go is held to the check's rows by the program itself. **C2:** compare the parsed date. Say whether `lay_cl_signals.py` and `rules_say.py` are covered.
14. **E:** mark E1 as built except the `says` words. Give E2 a Markets working copy and the mailbox archive as its proof. Write what remains of E3, or drop it.
15. **Order:** give `paper_from_rows.py` and the two shared check files to one job, or put C before A. B may go beside either.
16. **Checks:** add the missing ones above, and state the 50-row bound of what a builder's check may run.

---

## Read in part only

- Read whole: the brief, the head, the plan, the plan page, tickets 42 and 50, scout 991, `row_deciders.py`, `closing_options.py`, `closing_pieces.py`, `paper_from_rows.py`, `feed_rows.py`, `known_at.py`, `root/research_columns.py`.
- Read in part: `BRIEF_STANDING`, `signal_packet.py`, `research_ends.py` (to line 640 of 1,080), `research_cases.py`, `session.py`, `paper_execution.py`, `engine.py`, `answers.py`, `serve.py`, `row_feed.py`, `rules_say.py`, `flow_peak.py`, the check files, and `ALL_RESEARCH_IN_ONE_PLACE.md` (H-17 and N-20).
- D1's equality was measured for five kinds, not all 41.

## Calls and time against the plan

About 48 tool calls by my count, against 120. Tokens were not read, against 2,000,000. The first clock reading was 18:12:31 UTC and the last 18:16:47 UTC. My context was cut and carried over once, so the wall time is the harness's to say (limit 7,200 s).

## Speculation, labelled

- With about 90 readings for every open trade at every tick, the journal and the wall time may grow past what the page and the pushing hold. Run `9c738b13` spent its last 27 minutes pushing a much smaller journal.

## Open after this read

- **For the main session:** the 16 mends. To Greg: the correction to answer 4, OR against "journaled only" for the give-back, and the seven conditions not skipping. The program's own trades being `out` of a packet is already his to change.
- **For the builder:** in D4, whether `_book_is_not_at` passes at every start once the book is exposed. I read the guard and did not run it.
- **What code cannot hold:** that a claim was registered before its outcome was seen. N-20 already counted the ends A4 registers, on these three trade days, so their claims are new only for the paper test.
- **Left on disk:** four reading scripts, `a.py` to `d.py`, in `/tmp/claude-0/s/551349009823/scratchpad/`. No repository was changed.
