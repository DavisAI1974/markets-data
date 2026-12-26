# Reviewer run 1025 (Opus), ticket 50: the short read of job A's eight mend commits (`37d6335..ed53197`)

Its plan and brief: `run-plans/run-1025.json`, `run-plans/briefs-s41-20261225/run-1025.md`. Its reading scripts and their outputs: `run-1025-files/` beside this file. The hand-back, word for word:

# Reviewer run 1025 (Opus): ticket 50, the short read of job A's eight mend commits (`37d6335..ed53197`)

**MAY JOB A (the seven commits and these eight) BE BROUGHT IN: YES, as it stands.** The fault reviewer 1022's no rested on is mended, and I found no new one in the eight commits. Before a run in which every named exit is tried, a builder must change point 1 of the list. That fault is older than job A.

My scripts and outputs are in `/home/user/out/r1025/`. File names without a folder are in `/home/user/wt/b1015/tools/decider/` or `tests/agent_program/`.

## 1. A-a (`5a69a50`): a firing is only the rule's own action
**Measured with the committed function on kept run 9c738b13 (`rows13.py`, output `rows13.txt`):**
- **The 13 real rows** (sequences 66, 109, 471, 499, 619, 783, 2076, 3176, 3177, 3588, 3595, 3674, 3754): with the row or with none, every form that reads the signals says the same, for a long and for a short. None says up, down, close or stay because of the row.
- **The 217 real openings still speak:** 123 buys say up, 94 sells say down. CX13's one "suspend additions" says "no reading", because its file does not say its kind.
- **The word matches the engine:** `engine.manage` journals a manager's firing with its file's `when_confirmed` (`rulebook.py:95`).

**"Stay" for CX05 and CX06 with only a non-firing row: right as it is.**
- It is the entry's registered saying ("close where the rule fired ..., stay where it did not"). The row that did not fire stays visible in the reading.
- Every picking tests for "close" alone, so "stay" and "no reading" do the same thing. Only the disposition's words differ, and it cannot matter to a close.

**The changed rows are marked.** `test_decider_carried.py:517` says `rule` only, for both rows.

**`test_p9` does NOT cover a manager's firing as the builder says.**
- On its 50 ticks the rules-say table holds two CX firings: CX01 at place 7438 and CX14 at place 7469. CX14's kind is not said, so it speaks for nothing.
- CX05, CX06, CX11 and CX12 do not fire in those 50 ticks, nor anywhere in the half hour (`p9.py`).
- So no committed check would notice if `_own_action` returned "open" for every manager. That is from reading; I did not put the line back.
- The code itself is right. One real row with `rule` and `action` changed gives close for CX05 and CX06 on "exit", and stay for CX11 and CX12 on "hold", for the long I asked about. "Open", "not scored" and "release warning" make none of them speak.

**A sibling fault, older than job A and not made by these commits: `closing_pieces.py`, `_close_says`.**
- It looks only for the action "close". CX11, CX12, CX13 and CX14 journal their own ending as "exit" (`engine.manage`, from `rulebook.management`).
- With such a row for the trade itself, `rule_CX11_close` and `rule_CX13_close` say "stay ... own written close is not in the signal rows" (`cx.py`: one real row with rule, action and the trade id's last part changed).
- The platform's own `rule_close` option would say close there, because `paper_execution.instructions` keeps "exit" too.
- The decider-call plan gives all four managers trades of their own. So `rule_CX11_close (exit)` to `rule_CX14_close (exit)`, picked as the named exit, would never close.
- Trade day 2023-10-02 holds 230, 206, 174 and 137 closes of CX11 to CX14 in the rules-say table. For CX13 and CX14 that count includes release warnings.
- `test_p9` cannot see it, because it writes every close with the action "close".

## 2. A-b (`90b1bf8`): the rows are real
- **File:** markets-data `05085359`, `.../paper-trading-20261123/trials-20261129/30-minute-test-from-the-sheet-9c738b138d67400ab24718466c34041f/events.jsonl.gz` (5,666 rows, 449 of them signals).
- **Every changed field of a journal row is marked** `# change:` (lines 145, 229, 517, 571).
- **The docstring is true with one gap:** it says the written hold questions are marked the same way. Only `_platform_question` is (line 360); `_asks`, `_ask` and the two CX05 questions are not. Words only.
- **Nothing is asserted less.**
  - The reading order of signals is now held over 599 ticks instead of three.
  - Both sides of CL06 and CL15 are read at real starts.
  - The two ends are read on at least 32 real openings.
  - A hold call at the opening's own tick is no longer laid. The platform never makes one.
- **One softness:** the new `kept` fixture SKIPS if the commit is not in the checkout. Job C's point 10 settled that absent sources fail.

## 3. A-c (`2537230`)
- **CL15's quote is verbatim** in lines 844 to 845 and holds CL15's own three figures. I ran the graph's own quote check on markets-data HEAD: all 100 cited grounds of the 82 claims match.
- **Both mechanisms agree with line 848.** Line 844 has only "up" for the end of the hold state.

## 4. A-d (`8e4b108`, `ed53197`): can a signal row reach the driver with no place
**Not in a run from stored rows of the three research trade days.** A row gets no place in two ways:
- no tick is in hand and none stood before it; or
- a timer fires and the message before was not the gate's. ONE such message is enough, not the two the builder names.

What I read and measured (`places.py`, all three trade days):

| Trade day | Rows the gate does not pass | Of them between two gate rows |
|---|---|---|
| 2023-10-02 | 887 | 0 |
| 2023-10-03 | 826 | 0 |
| 2023-10-17 | 912 | 0 |

- **First row of the trade day:** there is no message of the gate's before it, but no hump exists yet, so no timer is due (`engine.next_expiry_ns`).
- **First row of a stretch:** the warm-up ticks stand before it, so a place exists.
- **A timer inside the day:** the message before is always the gate's. Kept run 9c738b13 has 6 timer rows (CL07 closes), all of this kind.
- **After 17:00:** the first row after it still finds the last tick. The engine then ends, so nothing more is journaled there. Calls with no tick in hand do not reach the refusal.

**If a feed ever holds such a message inside the day**, the raise would end the run (`session.step`: `stop("failure")`, then raise). A vendor snapshot at 20:00 Eastern on a live feed is the case I can name. This driver does not run on such a feed today.

**The one way, exactly:** the driver keeps the last tick the gate handed and the one before it. In `_signal`, where the chosen tick is None, the row takes that last tick (and an opening takes it as its opening tick). This is the label a timer row already gets: known after that tick and before the next hold call. The refusal stays as the guard. It could then fire only for a row before any tick, which no trade's cursor covers. This is not needed before bringing job A in.

## 5. A-f (`b7a3ae8`)
**The edge is right.** I ran 1022's count again with the committed `mark_before_the_origin` (`a4m.py`, trade day 2023-10-02, all 819,783 ticks):

| Kind | Starts | First exit-state close taken at N-20's tick | Neither has one | Differ |
|---|---|---|---|---|
| CL17 | 1,434 | 1,433 | 1 | 0 (163 before the mend) |
| CL06 | 8,650 | 8,632 | 18 | 0 |

- 163 trades had a close said and not taken: the same count as 1022's.
- `picking_as_run_9c738b13` and piece 16's saying are not in the diff. The default picking never calls the marking.

**A trade with no carried opening cannot arise in a run.** A manager's trade is made from its parent's "open" signal (`paper_execution.instructions`), and the driver has journaled that signal first. If it did arise, it could not close on a reading from before its own start, because a hold call is asked only while contracts are held and reads the tick in hand. It could close before its own exchange event had ended. The builder's choice may stand.

**The check's real start is a fair case and is marked** (`received` only). The row keeps its old position and quotes; the driver does not use them for its place.

**To know:** under exit-state-or-give-back, a give-back that says close at or before the origin IS taken. That is as directed.

## 6. The cuts (`45866a0`)
- **All five are given whole and I found nothing that depended on them.** The longest mechanism went from 952 to 1,110 characters.
- **`_rule_quote` (up to 12 words): not a cut in the sense of the rule.** It is a quotation for a ground. The rule and its commit stand beside it, and the entry now carries the file's own words whole. Leave it.
- **`row_deciders.py:667` (first ten places): this IS a cut.** The count is given, but the other places are written nowhere, and `after_stretch.py:113` passes the ten on. What should hold: every difference is written whole (place, column, stored, platform), in a file of its own or in the header. Not a reason to hold job A.

## 7. Words, and anything fixed, ranked or costed
- The two docstrings (`641caaf`) are true.
- I found no fixed count, no ranking and no cost in the eight commits.

## 8. For the registration
**What would be written: 82 claim lines.** 76 are revisions and 6 are new:
- the two ends and the three other sides (job A);
- `line_and_dipole_both_against_at_the_start`, made by run 489, renamed, put back by run 918 and never registered since.

**Texts against the graph (76 old claims):** code commit and file hash change on all.

| Count | What else changed |
|---|---|
| 62 | exact claim, falsifiers, mechanism and grounds |
| 2 (CX13 and CX14 openings) | the same, and the hypothesis |
| 2 | mechanism and grounds |
| 10 | grounds only |

**What these eight commits changed again since `37d6335`:** 66 of 82. All 64 rule entries have a new falsifier, 34 of them a new mechanism too. CL06's and CL15's other sides also changed.

**Under which run:**
- The 76, only under `run:0489`; any other run is refused.
- The both-against piece, truthfully under `run:0489` too. It is 489's own.
- The 5 of job A under `run:1015`. That run is not in the graph yet, so its line is written and `ingest_agent_runs` run first.

**The kept command cannot do this today.** It always registers all 82 under one run, and it never hands the run to `claims()`, so the proposer stays "builder run 489".

**The exact way without a code change:**
1. Call `claims(platform, code_commit=..., artifact_sha256=..., rule_commit=..., run=N)` twice, with N 489 and N 1015.
2. Write the claim files of the 77 from the first and of the 5 from the second.
3. Register each with `python3 -m tools.kgraph.defend register --claim-file <file> --run run:0489` or `--run run:1015`.

I read this path in the code; I did not try it.

**The better way, for a builder:** `register-claims` takes the entries to register and passes its own run's number to `claims()`.

**When:** once, after job D and points 1 to 4 below are in. Every change to `closing_pieces.py` changes the hash in all 82. Check the quotes against HEAD on the same day.

# THE LIST: Open after this read

**A builder must still change (none holds job A back)**
1. `closing_pieces.py`, `_close_says`: a manager's own ending is "exit" for CX11 to CX14. For CX05 and CX06 "exit" is their firing, not a close. Needed before a run in which each named exit is tried. The check: a real row with the changes marked, and `test_p9`'s closes written with the action the engine uses.
2. A check that a manager's own action speaks: real ticks of 2023-10-02 where the rules-say table has CX05, CX06 (21 each), CX11 (247) and CX12 (245) firing.
3. `row_deciders.py:667` and `after_stretch.py:113`: every difference place, not ten.
4. `register-claims`: which entries, and the run's own number as proposer.
5. `row_deciders.py`, `_signal`: the last gate tick as the place, as in section 4. Before any live feed.
6. `test_decider_carried.py`: the `kept` fixture fails instead of skipping; the written questions `_asks` and `_ask` are marked.

**To tell builder 1019 (job D)**

7. The eight commits stand as cherry-picked; nothing in them is to be undone.
8. Laid lines of `rule_CX11_close (exit)` to `rule_CX14_close (exit)` never close until point 1 is in. The header says so, or they are laid after it.
9. A laid trade that calls a picking directly must call `co.mark_before_the_origin(entries, state)` first. With it, CL17's 1,434 and CL06's 8,650 starts agree with N-20.

**The main session**

10. Bring job A in; correct the record's line that `test_p9` covers a CX05 or CX11 firing.
11. The registration as in section 8, once, after the builder's points.

**Greg:** nothing from this read.

# What I read, and my counts
- **Whole:** my brief, the common head, the plan, review 1022, the message to the builder, its second hand-back, and all eight commits line by line.
- **In part:**
  - Standing brief: "Every agent", "A reviewer" and the last section.
  - `row_deciders.py`: from line 255.
  - `closing_pieces.py`: from line 505.
  - `closing_options.py`: from line 395.
  - `paper_from_rows.py`: from line 60.
  - `row_feed.py`: from line 20.
  - Platform `session.py`, `engine.py`, `paper_execution.py`, `rulebook.py`, `feed.py`: the stretches these points rest on.
  - `defend.py`, `test_closing_options.py`, `test_closing_pieces_register_claims.py`: the parts named above.
- **Run by me:** no check file and no run of any kind. Eight reading scripts of my own.
  - Behind the heavy lock: `a4m.py` (peak 707 MB), `places.py` (374 MB) and `rows13.py` (93 MB).
  - NOT behind the lock, though never measured before: `p9.py`, `cx.py`, `cl.py`, `reg.py` and `quotes.py`. Peaks were 68 to 216 MB. The brief asks for the lock the first time; I did not take it for these.
- Nothing of trade day 2023-10-18 was opened and no AWS tool was called. Nothing was edited, committed or fetched, and `/home/user/wt/b1019` was only read by `git log`.
- **Against `run-1025.json`:** about 40 tool calls of 100, all Bash, this hand-back apart. My last clock reading was 23:58:25 UTC. I did not read the clock at my start and cannot see my token total.