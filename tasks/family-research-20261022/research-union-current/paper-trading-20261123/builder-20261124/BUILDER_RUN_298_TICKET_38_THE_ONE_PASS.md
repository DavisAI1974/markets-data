# Builder run 298 (Sonnet): ticket 38, the one builder pass

Everything below this line is the agent's own report, word for word; nothing below it is the main session's.

## Hand-back 1 of 2

# Builder run 298 (Sonnet): ticket 38, the one builder pass

Branch b298 in /home/user/wt/b298, pushed to ccr-c5bddb47-56g29o (tip 1b7365e, a merge). Each point is its own commit, all marked PROPOSED. Ticket 14's two packet-file points (serve.py, signal_packet.py) are not started: I am waiting for your message.

## Points (check, lines, commit)
1. Foot size. Commit f7f5976 (merged since, so its hash in `git log` may differ).
   - Check: `test_the_two_lines_at_earlier_signals_come_from_the_journals_own_question_rows`. It failed before (6001 tokens) and passes now.
   - Change: `signal_packet.py` around :1359. The "N of M" width per section is reserved with `_digits`, and the fixed part is sized with it.
2. Door check, `test_decider.py` around :988. Commit 834e81a/…: `test_the_door_writes_planes_afterwards_references_and_one_decision_per_line` now compares a question's new rows with its count minus the previous question's count. The sum check at `:996-998` is untouched. It passes (77.7 s).
3. `known_at.py` research-trace-first-steps is now strict. Commit 9c…/"research-trace-first-steps".
   - No real row shares a signal's nanosecond on 2023-10-02. Command: `np.intersect1d` over the 295 distinct real signal receive times and the layer's `first_step_received_ns` (104 eligible rows) gave an empty result.
   - So the case is in a new separated section at the foot of `test_decider.py`: `test_a_row_of_the_research_trace_first_steps_at_a_signals_own_nanosecond_is_not_placed_at_that_signal`. It uses a real row with a `# change:` comment, which sets its time to the signal's nanosecond and its position to the signal's minus 1.
   - The check also asserts that any real shared row is not placed.
   - It failed first on the `strict` flag, then passed.
4. `known_at.py`, `test_known_at.py`. Commit c572f49.
   - `our_book_has_this_order_the_same` now joins the strict `vendor-restatements` entry (12 in the packet, 0 afterwards).
   - `trade-legs-6pm-to-8pm-trades` now has `kind='known'` by `available_ns` and `event_end_position` for 10 columns. Its two whole-day columns stay afterwards, with the reason `root/trade_legs.py:119-120`.
   - `test_known_at.py` SPLIT is updated for the new figures and TOTALS is now (1183, 439, 37). A new check, `test_the_vendor_restatements_book_column_and_the_trade_legs_trades_are_placed_by_what_the_writers_say`, was added. Both failed before the change.
   - Because the trades table is now placed, `test_decider.py:676` went from 49 to 50 placed layers. A commented figure change, not a loosened check; it was the only failure in slice 21-28, which then passed (7/7).
5. `signal_packet.py:934`. Commit 08d609b. `plane_since_layer` now always uses `~lay.placed_mask(prev_moment, prev_position)`.
   - Check: `test_a_row_exactly_at_the_previous_moment_of_a_strict_layer_is_in_the_next_delta_and_not_the_previous`, on real `research-humps` rows with no change. It failed before (plane:research-humps:51 missing) and passes now.
6. F3 ruling. Commit 6e20f90.
   - `serve.py` has a new `afterwards_root_of(mailbox, root)`, and `Server` takes `afterwards_root`.
   - The default root is `<mailbox name>-afterwards`, beside the mailbox. It raises if either folder is inside the other. The CLI has `--afterwards-root`.
   - The two existing afterwards tests now use that location, plus a new helper `_the_mailbox_holds_no_afterwards_file_and_names_no_path_to_the_root`. It reads every file under the mailbox in 1 MB pieces, including `planes_since.json`, and asserts none holds the root's path or name and no file or folder name contains "afterwards".
   - Failed first (the file was in the old place), now passes.

## Counts
Slices of `test_decider.py` were run one at a time on tip 6e20f90, 44 checks in 7 slices:

| Slice | Result |
|---|---|
| 0-7 | 7 passed (22.6 s) |
| 7-14 | 7 passed (20.5 s) |
| 14-21 | 7 passed (4.6 s) |
| 21-28 | 6 passed, 1 failed (`test_stored_planes_hold_only_rows_known_by_the_moment...`, 50 vs 49), then 7 passed after the count was updated |
| 28-35 | 7 passed (87.9 s) |
| 35-42 | 7 passed (190.7 s) |
| 42-49 | 2 passed (10.2 s) |

- `test_live_platform.py`, whole file, on tip a669e3c: 9 passed (107.5 s).
- `test_known_at.py`, whole file: 8 passed, 1 failed. The failure is `test_the_table_is_the_one_of_the_markets_data_commit_it_names`. It compares the code's table with the JSON at `SOURCE_COMMIT` 4f228270, and that JSON does not have point 3's strict flag. I did not loosen it. It stays failing until the main session writes the new JSON, commits it, and points `SOURCE_COMMIT` at the new commit.

## What the known-at JSON must say (the main session writes it)
- `research-trace-first-steps`: placed strictly before the signal's nanosecond. The `changes` entry's `placed` must contain "STRICTLY" (reviewer run 286 F1, `root/research_trace.py:8-11, :162-177`).
- `vendor-restatements.our_book_has_this_order_the_same`: moved from afterwards to the strict entry by `received_time_ns` (`root/rows.py:225-228`, `book.py:198-209`, `store.py:149-154`).
- `trade-legs-6pm-to-8pm-trades`: kind `known`, time `available_ns`, position `event_end_position`, for all columns except `stretch_ordinal_from_6pm` and `overlapping_leg_ordinals_from_6pm`. Those two stay afterwards because they come from the rule functions run over the whole trade day (`root/trade_legs.py:119-120`).
- The module docstring says an entry is only added to. Points 3 and 4 change existing entries, as the brief asked, so the JSON should record each with its date and run.

## Open, and what code cannot hold
- The F3 ruling is built and held. Code cannot hold what a live decider opens outside its mailbox, or whether it can guess the sibling path `<mailbox>-afterwards`. The root name is not written into any mailbox file.
- Not placed: `research_threads.py` b against z, and `rows.py` sections D and E.

Tool calls: Bash 38, Read 1 (the brief files), Write 0, Edit 0 (edits were done through Bash scripts), Monitor 1 (not available). Two plain-text replies ended while I waited on background runs. I passed no plan limit.

## Hand-back 2 of 2

# Builder run 298 (Sonnet): ticket 14's packet-file points, and the known-at table's commit

Branch b298 in /home/user/wt/b298, pushed to ccr-c5bddb47-56g29o (my last commit b266cd9, already on the branch; other builders have pushed since). Working copy left for you to remove. My scratch folders `/home/user/tmp-pytest/b298*` are removed.

## A. The known-at table's commit
- `SOURCE_COMMIT` in `tools/kgraph/known_at.py` now points at markets-data `f17a096a`. One commit.
- `test_known_at.py`: 9 passed, including the check that failed before.

## B. Ticket 14's packet-file points
**Built, each with its check failing first.** The three `signal_packet.py` points share one commit, not one each, because the checks and code overlap in the same function.

1. `signal_packet.py:307` (run 183), state `known_at` asserted, not derived.
   - The lines of the state (`data_at_signal` and the `state_layers` heads) now take the state's own `known_at_tape_ns` (`state_known_at`, basis "the state's own known_at_tape_ns"). They no longer take the moment build passed in.
   - A state of another tick now shows on every one of its lines.
   - Check: `test_a_line_of_the_state_is_known_at_the_states_own_time_not_the_moment_given_to_it`.
2. `leakage_check`, `signal_packet.py` :1308-1320 and :1206/:1326 (run 233), state not recomputed.
   - The check now reads `pk["state"]` again. It recomputes `state_sha256`, compares `known_at_tape_ns` with the copy `build` made, and recounts the leaves of every state layer against `pk["layers"]`. This covers the leaves not shown in the text.
   - Check: `test_the_leak_check_recomputes_the_digest_and_the_counts_of_the_state_it_is_handed`.
3. `signal_packet.py` :1328 and :1361-1363 (run 233), earlier question line with no journal row.
   - With `journal_rows` given, a `q:` line whose sequence no question row has is now a breach.
   - Check: `test_an_earlier_question_line_with_no_question_row_in_the_journal_is_a_breach`.
4. `serve.py:261`/`:347` (run 183), questions and decisions with no record. This got its own commit, b266cd9, together with the next point.
   - An unreadable or not-a-question `question.json`, or an unreadable `decision.json`, is recorded as one line in `<mailbox>/unreadable.jsonl` for each state of the file (size and mtime).
   - No answer is made for it, because it may be half written.
   - Check: `test_a_question_or_a_decision_that_is_not_readable_is_recorded_once_for_each_state_of_the_file`.
5. `serve.py` `by_program` (run 183), rejected program output not kept.
   - It now writes `decision.rejected.json` with the reason, the decision if it parsed, and the program's stdout and stderr. `run_program` takes an optional `raw` dict for this.
   - Check: `test_a_rejected_program_answer_is_kept_beside_the_question_as_the_decider_files_are` (2 cases).

**Not built, needs a named decision.**
- `serve.py` BRIEF, "Say skip when the packet gives no ground to take", against `file_proposer.py` RULES, "the answer is take". The decision for the main session or Greg: which default stands when the packet gives no ground, skip or take. I did not touch either text.
- Giving up on a `decision.json` that is permanently not JSON, so the platform stops waiting. Today it stays unanswered and is now recorded. The decision: after how long, if at all, an unreadable decision is answered skip.
- `leakage_check` called without `journal_rows`. It still compares no `earlier_q` line, because without the rows there is nothing to compare against. To change that, the decision is whether a call without rows should be a breach when `earlier_q` lines exist. The callers' contract would change.

**Not held by code (speculation, labelled).**
- Whether `settlement` in the state tick is after-the-fact for an earlier signal on the same trade day. It cannot be read from the packet or the code. The state now carries its own time, but `settlement`'s meaning is the platform's.

## Counts (on my tip, which holds all the points)
`test_decider.py`: 50 checks in 8 slices, one at a time, each run once. All passed.

| Slice | Count |
|---|---|
| 0-7 | 7 passed |
| 7-14 | 7 passed |
| 14-21 | 7 passed |
| 21-28 | 7 passed |
| 28-35 | 7 passed |
| 35-42 | 7 passed |
| 42-49 | 7 passed |
| 49-56 | 1 passed |

Whole files:
- `test_known_at.py`: 9 passed.
- `test_live_platform.py`: 9 passed (115 s).
- `test_decider_loop.py`: 30 passed (838 s).

No failures.

## Tool calls
This continuation was Bash 14, Read 0, with the final hand-back apart. For the whole run, Bash was about 55. I did not count the Read I used on the brief at the start.
