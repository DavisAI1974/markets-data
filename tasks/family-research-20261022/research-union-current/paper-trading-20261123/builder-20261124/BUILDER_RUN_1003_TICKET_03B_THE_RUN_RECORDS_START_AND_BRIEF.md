# Builder run 1003 (Sonnet): ticket 03b, the run record takes a run's start and its brief from the wrong line of the transcript: its hand-backs word for word

Everything below this line is the agent's own report, word for word; nothing below it is the main session's.

## Hand-back 1 of 2

# Builder run 1003 (Sonnet 5.6): ticket 03b, run start and brief taken from the first user message

**Committed:** `bd43db6f1742b1263f068f3d1cd8fef5e002a72a` on `b1003start`, in `/home/user/wt/b1003`. Not pushed.

The six kept transcripts now give your wall clocks to the millisecond. **Two things are not fixed by the rule as settled, and both need your decision.**

## Open, for your decision

**1. In 235 workflow-started runs the first user message is not the brief.**
- These are runs 742-909, 921-964 and 968-990.
- Their first user line is `[Workflow harness — user request] ...`, stamped with the relayed request's earlier time.
- The `[Workflow harness — computed task]` line, which holds the task and brief path, comes 518,063 to 2,398,041 ms later.
- So their start and `_brief` are still not the run's own. Example: run 949 has a relay stamp of 09:34:14 and a computed task at 10:13:32.
- I implemented the rule as written and decided nothing here. Each run with both stamps is in `/home/user/out/b1003/relay-first-runs.txt` (235 lines).

**2. The brief is now read, but the six runs still name no run.**
- Their briefs open "You are reviewer run 994", "scout run 999" and so on.
- The program only reads "agent run N", so `run_named_in_brief` is still `None` and `tie_note` would still be written.
- I did not change that pattern. Across all 970 kept transcripts, the run numbers read from briefs are the same before and after.

**3. The same start rule is coded a second time, outside my two files.**
- `tools/kgraph/run_plan.py`, `_read_transcript` (lines 184-213), takes the first and last stamped line in file order.
- I did not edit it.

## The change
`git diff --stat dcad8aa HEAD`:
```
 tests/agent_program/test_run_record.py | 45 ++++++++++++++++++++++++++++++++++
 tools/kgraph/run_record.py             | 26 ++++++++++++++------
 2 files changed, 64 insertions(+), 7 deletions(-)
```

The rule, in `/home/user/wt/b1003/tools/kgraph/run_record.py`, `figures_of`:
- **Brief (lines 103-109):** the content of the first line whose `message.role` is `user`; with no such line, `lines[0]` as before.
- **Start (lines 160-163):** that line's stamp. The end is still the latest stamp of any line.
- **New field `start_taken_from`:** "the first user message" or "the earliest stamp: no user message with a stamp found". I worded the second to also cover a user line with no stamp.
- **Private `_brief`:** added so the check can read it.
- **Docstring:** updated to say the same.

**Fallback branch:** no check covers it. All kept transcripts have a stamped user line, and the brief ruled out made-up transcripts.

**Later starts:** the 12 kept later-start and part files give the same start and wall clock before and after. Nothing there needed a decision.

## The six runs (times UTC, 2026-12-25)

| run | start before -> after | wall ms before -> after | tokens fresh / cache written / cache read / output | replies | tool calls | hand-backs |
|---|---|---|---|---|---|---|
| 994 | 12:13:37.305 -> 12:27:12.697 | 1122944 -> 307552 | 18 / 165948 / 645194 / 25842 | 8 | 21 | 1 |
| 996 | 12:13:37.305 -> 12:51:17.317 | 2557117 -> 297105 | 24 / 293925 / 1636815 / 34745 | 12 | 46 | 1 |
| 997 | 12:13:37.305 -> 12:51:17.332 | 2571104 -> 311077 | 32 / 285230 / 2264384 / 35009 | 16 | 43 | 1 |
| 999 | 12:54:51.791 -> 13:03:27.504 | 902727 -> 387014 | 50 / 497240 / 3754325 / 84010 | 23 | 77 | 2 |
| 1000 | 12:54:51.791 -> 13:05:23.408 | 970425 -> 338808 | 18 / 130975 / 728526 / 25970 | 9 | 18 | 1 |
| 1001 | 13:12:29.194 -> 13:17:22.012 | 1030387 -> 737569 | 23 / 194585 / 760117 / 11460 | 11 | 21 | 1 |

The token, reply, tool-call and hand-back figures are identical under the old and new code. Over all 970 kept transcripts, only `first` and `wall_clock_ms` changed (93 files).

## Checks
All in `/home/user/out/b1003/`:

| file | last result line | exit |
|---|---|---|
| `before.txt` (unchanged code) | `39 passed, 15 skipped in 38.34s` | 0 |
| `red.txt` (new checks, old code) | `13 failed, 54 deselected in 1.08s` | 1 |
| `green-new.txt` | `13 passed, 54 deselected in 0.27s` | 0 |
| `whole-file.txt` | `52 passed, 15 skipped in 41.69s` | 0 |

- **Why red failed:** six wall clocks were the old figures, six briefs were empty (`_brief` did not exist), and run 913 had no `start_taken_from`. Run 913's figure assertions come first and passed.
- **No failures before or after.** `test_keep_takes_a_run_that_went_on_and_retains_the_earlier_part`, which the brief expected to fail, passed both times.
- **No existing check asserted the old rule**, so none was changed.
- **New checks:**
  - `test_the_start_is_the_first_user_lines_stamp_not_a_carried_messages` (6 runs).
  - `test_the_brief_is_the_first_user_message_not_a_carried_one` (6 runs). It asserts only "You are " and "run N" in the first 200 characters.
  - `test_a_transcript_that_begins_with_its_brief_gives_the_figures_of_its_kept_line` (run 913).

The 15 skips are the same before and after, all because an earlier machine's live transcripts or folder are not here:
- **One transcript of run 135:** `test_a_brief_that_names_a_later_run_is_still_its_own_run`.
- **Run 121:** `test_report_keeps_both_hand_backs_of_run_121`.
- **Run 124 (3):**
  - `test_report_adds_the_message_run_124_hand_back_points_at`
  - `test_trap_the_pointed_at_message_is_the_last_one_not_the_longest`
  - `test_trap_a_short_text_inside_the_hand_backs_own_message_does_not_displace_the_real_one`
- **Run 110:** `test_report_of_a_stopped_run_with_no_hand_back_and_no_text_says_so`.
- **Run 107 (7):**
  - `test_missing_names_a_live_transcript_that_names_no_run_and_two_that_name_one`
  - `test_a_brief_that_names_no_run_is_tied_by_the_agent_id_alone`
  - `test_one_transcript_is_one_runs_not_two`
  - `test_a_transcript_that_is_run_108s_own_agrees_with_its_line_and_run_107s_does_not`
  - `test_outside_the_roster_the_agent_type_is_the_text_given`
  - `test_trap_a_run_whose_line_holds_another_agent_id_refuses_this_one`
  - `test_trap_a_line_already_on_record_is_compared_with_the_transcript`
- **Live folder (2):**
  - `test_trap_a_sentence_naming_another_run_in_front_of_the_brief`
  - `test_trap_a_long_sentence_in_front_of_run_119s_brief_is_tied_only_by_the_agent_id`

## `missing` before and after
- **Runs with a differing figure:** 2 before (484, 916), 93 after.
- **Figures that differ (its COUNTS line):** 16 before, 107 after.
- **91 runs added, all on wall clock only:** 730-782, 919, 920, 965-992, 994-1001.
- **None dropped.** 484 and 916 are unchanged by the mend.
- **Stored `started_at`:** the same 91 lines are off by more than 1 s. `missing` does not compare that field.
- **Runs 783-909, 921-964** and the other workflow runs not listed are not named because their stored figures match the new ones. That does not make those figures right (point 1).

The whole list, with stored and transcript wall clocks and starts, is `/home/user/out/b1003/runs-whose-line-differs.txt` (93 lines: 91 added plus 484 and 916). The two outputs are `missing-before.txt` (942 lines) and `missing-after.txt` (1033 lines). The before run used `/home/user/Markets` at `2a84c8f`.

Five kept transcripts (920, 965, 966, 999, 999.part1) have a line after the brief stamped earlier than the brief, by 516 to 3,232 s. The rule starts at the brief's stamp regardless.

## Departures and what I did not do
- **Co-author line:** it says Claude Sonnet 5.6, not the brief's "Claude Fable 5.2", because that is the model that did the work and matches the session's attribution instruction.
- **Not done:** no push, fetch or pull; no writing verb on the real record; nothing written to markets-data; `run_plan.py` not edited; nothing of trade day 2023-10-18 opened.
- **Read in part:**
  - `red.txt` I read through a filter (failure and summary lines).
  - `missing-before.txt` I read as its full diff against `missing-after.txt`, which I read whole.
  - My transcript surveys printed only the opening characters of each line.
  - Of the standing brief I read lines 1-48 and the last section.

**Tool calls, hand-back apart:** 28 of 70 (Read 15, Bash 12, Grep 1). One Bash call failed on an unparsable transcript line in my own measuring script and was rerun. Sub-agents 0, graph writes 0. I have no token total or start time to set against the other limits.


## Hand-back 2 of 2

# Builder run 1003 (Sonnet 5.6), hand-back 2: points A to D are built and committed

**On the real record, `correct-start --dry-run` would append 264 lines.** It lists 2 runs as differing for another reason (484, 916), 106 with no kept transcript and 540 that already agree (912 runs in all). I did not run it without `--dry-run` on the real record, and `agent-runs.jsonl` had the same sha256 before and after the dry run.

## Commits
In `/home/user/wt/b1003` on `b1003start`, not pushed, working copy clean:

| point | commit |
|---|---|
| first pass | `bd43db6f1742b1263f068f3d1cd8fef5e002a72a` |
| A | `92e75fc996f4d7058f722be52b40a647568c4aa0` |
| B | `68c02022a3ffc065caf7bd0d6f81d1e99d6cf605` |
| C | `131c2fbf3f9e7f080d8165e566eeee6a50e94fec` |
| D | `cb414eecf43b0054809f1942424c1a1f3d91974f` |

`git diff --stat dcad8aa HEAD`:
```
 tests/agent_program/test_run_plan.py   |   7 +
 tests/agent_program/test_run_record.py | 227 ++++++++++++++++++++++++++++++---
 tools/kgraph/run_plan.py               |  17 ++-
 tools/kgraph/run_record.py             | 186 +++++++++++++++++++++++++--
 4 files changed, 397 insertions(+), 40 deletions(-)
```

**Departure:** the Co-Authored-By line says Claude Sonnet 5.6, not the brief's "Claude Fable 5.2", although your message asked for the brief's line exactly. Sonnet 5.6 wrote these commits, and my session's attribution instruction names it. The commits are unpushed if you want them reworded.

## A: workflow-started runs
- **Rule:** `start_and_end(lines)` in `run_record.py` is now the one place the brief, start and end are decided. It matches the two bracketed heads exactly; all kept transcripts hold 235 of each.
- **`start_taken_from` values:**
  - "the first user message"
  - "the workflow's computed task: the first user message is the relayed request"
  - "the first user message: a relayed request with no computed task after it" (no real case, so no check)
  - "the earliest stamp: no user message with a stamp found" (no real case, so no check)
- **Checks on 742, 949 and 968:** red first, then green.
- **Do these briefs name their run?** No. The computed task opens with the harness's preamble, so the first 200 characters name none, and `tie_note` still applies to them. I did not force it.

## B: the run number in the brief
- **Rule:** an opening `You are <words> run N` now names run N, like the existing "agent run N" own-run pattern.
- **Sweep over 972 kept transcripts:** 200 named before and the same now, 423 newly named and equal to the file's number, 349 named by neither, 0 any other case.
- **Five checks rested on the old reading and were changed.** They failed once, as expected, then passed:
  - `test_missing_with_live_counts_on_the_record_as_it_was_at_5af204d1`: its live transcript that names no run is now run 107's, not 157's. The expected counts are unchanged.
  - `test_trap_the_same_bytes_under_another_run_are_refused_on_the_sha_alone`: moved from run 157 to 107.
  - `test_the_same_agent_id_under_another_run_is_refused_on_its_kept_sidecar_alone`: moved from run 157 to 107.
  - `test_trap_the_same_agent_id_under_another_run_is_refused_on_its_line_alone`: moved from run 157 to 107.
  - `test_t8_the_flag_names_every_earlier_agent_id_of_the_run_and_only_those`: run 484's transcript offered as 9999 is now refused as run 484's. I added run 107's offered as 9999 to keep the "no agent id on record" case.

## C: `run_plan.py`
- **Change:** `_read_transcript` calls `start_and_end`. The new check on the six runs gives your six wall clocks (it failed first with the old figures).
- **`ts[-1]` against the latest stamp:** they differ on no kept transcript.
- **Effect:** `check`'s plan-before-run order is now measured from the run's own start, not the carried message.
- **`test_run_plan.py`:** 2 failed, 37 passed before; 2 failed, 43 passed after (six new). The same two, neither about the start:
  - `test_every_real_plan_is_unchanged_since_it_was_added`: run 477's plan file was changed after it was added.
  - `test_check_96_with_no_plan_still_counts_its_graph_writes`: it expects 32 graph writes and the program counts 0.
- I did not rerun that file after D, which did not touch `start_and_end`.

## D: `correct-start`
- **What it does:** it follows your rule, reading the same kept transcripts `missing` does, through two shared helpers. `missing` reads no later-start transcript, so the verb reads none either.
- **Checks:** red first (no such verb). Then the whole of `test_run_record.py`: **71 passed, 15 skipped**, exit 0. The skips are the same 15 as in hand-back 1.
- **What the checks show on the scratch copy:**
  - Earlier lines are byte for byte unchanged.
  - The lines added match the dry run.
  - A second run adds none.
  - `missing` names no corrected run; 484 and 916 get no line.
  - The six runs carry your six wall clocks with every other field unchanged.
  - Run 949 starts at 10:13:32.557.
- **The scratch copy:** `agent-runs.jsonl` comes from markets-data `6bfd1357` by `git show`, so the check still holds after you write the real lines. The transcripts are copied from the real folder, as other checks in the file do. No existing fixture did exactly this, so I put those two existing ways into a small module fixture.

**Runs already corrected once, and auditor runs:**
- Three of the 264 have a latest line that already corrects an earlier one: 965, 998 and 999. The new sentence replaces that `corrects` text in the new line; the earlier line keeps it.
- Two of the 264 are auditor runs with `audits` (965 and 998), and each has **4** lines, not 2.
- The full lines for 999 (went on) and 998 (auditor) are in `/home/user/out/b1003/kinds.txt`. Every other field is as in the line before; what the verb sets is below.
  - **999:** `"wall_clock_ms": 387014, "started_at": "2026-12-25T13:03:27.504000Z", "start_taken_from": "the first user message"`. It replaces 902727 and 12:54:51.791.
  - **998:** `"wall_clock_ms": 1998991, "started_at": "2026-12-25T13:02:26.097000Z"`, the same `start_taken_from`, with `audits` [994, 996, 997, 999, 1000, 1001] and `audit_report` carried. It replaces 2453297 and 12:54:51.791.
  - **999's `corrects`:** "the line before it for run 999: the same record, with the start and the wall clock taken from the run's own first message; the line before took them from the earliest stamp of any line of the transcript, which is before the run began (started_at 2026-12-25T12:54:51.791000Z, wall_clock_ms 902727)". Workflow runs say "the workflow's computed task, the run's own brief".

**Not checked before you write the real lines:** I did not run `auditor_called` against a record holding the new lines.

## `missing` and the list
- **`missing`:** `/home/user/out/b1003/missing-after-2.txt` (1,206 lines). 266 runs differ (280 figures), against 93 after the first pass, because the 235 workflow runs now measure from their computed task.
- **The list:** `/home/user/out/b1003/runs-whose-line-differs-2.txt`, **266 lines**. **All 235 workflow-started runs are in it.** The other 31 are 484, 730-741, 916, 919-920, 965-967, 991-1001 and 1003.
- **Dry run:** `/home/user/out/b1003/correct-start-dry-run.txt`, 913 lines. Its last line is `COUNTS: correcting lines 264; differs for another reason, not corrected 2; no usable transcript 106; agrees, nothing to write 540; runs said 912`.
- **The 106 with no usable transcript:** runs 1-106, each "no kept transcript".
- **Run 1003:** its correcting line comes from the transcript kept at hand-back 1. Keep the grown one before writing if you want its whole wall clock.

## Read in part
- **Dry run:** I read lines 800-913 as written, then every line in a shortened form (run, times of day and wall clocks, without dates or field names). One full-file read call was refused as too large.
- **`missing-after-2.txt`:** I read it as a diff against `missing-after.txt`, with the routine "differs" lines filtered out.
- **Check outputs:** I read the failure, summary and exit lines.

## Against the plan
- **Tool calls, hand-backs apart:** 63 of 70 over both passes (Read 23, Bash 39, Grep 1). Sub-agents 0, graph writes 0.
- **Wall clock:** the dry run gives my start as 13:40:46 UTC, and the last time I read was 14:30:20. Much of that was waiting on the heavy lock and two runs of about 9 minutes each.
- **Tokens:** I have no total.

