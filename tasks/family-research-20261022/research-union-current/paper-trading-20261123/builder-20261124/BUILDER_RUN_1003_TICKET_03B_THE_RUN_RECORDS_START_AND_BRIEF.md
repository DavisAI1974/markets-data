# Builder run 1003 (Sonnet): ticket 03b, the run record's start and brief taken from the run's own first message: its hand-backs word for word

Everything below this line is the agent's own report, word for word; nothing below it is the main session's.

## Hand-back 1 of 1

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

