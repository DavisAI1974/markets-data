# Reviewer run 433 (Opus): ticket 48, the one read of builder 432's diff

Everything below this line is the agent's own report, word for word; nothing below it is the main session's.

## Hand-back 1 of 1

# Reviewer run 433 (Opus): ticket 48, the one read of builder 432's diff (91f2325, 7ad07b6, f60bbf6; tip fe06303)

Files: /home/user/Markets/root/research_steps.py, /home/user/Markets/tests/root/test_research_steps.py. I opened no rows. I read footers only, in /home/user/tmp-pytest/433, which is deleted.

**1. Values worked out.** The table copies stored values, plus after.steps_left and after.next (:117-123). The counts add three things the done-line does not name:
- :427 builds a side word with `sided` from the two scale lines.
- :429 collapses a list into a set, so repeats at one step count once. It also writes the word "empty" where a value is null.
- :422 puts the string 'none' among the integer steps-left values.

**2. Facts only at their own placing tick.** This leaves out facts that were placed earlier and still stand at the step. The stored columns that say a fact still stands:
- calc-move_steps-facts: `fact`=ended keyed on (move, direction, move_start_position). From the footers, the 45,340 step lines all have `steps_in_all` null, and 33,128 lines have `step` null.
- calc-leg_peaks-facts: `fact`, `leg_number`.
- calc-quote_runs-facts: `fact`, `quote`, `run_start_position`.
- calc-turn_peaks-facts: `fact`, `peak_number`, `move_ended_position`.
- calc-chain_peaks-facts: `peak_known_position` up to `known_position`, `ended_by`.
- calc-resting-facts: `turn`, `earlier_turn_position`.
- peak-lives: `known_received_time_ns` up to `end_received_time_ns`.

To hold "everything in play", the done-line needs each item whose opening key is at or before the step and whose closing key is after it.

**3. Leakage.**
- For tick layers with no time column (:196), the key compared is the tick's own key, so :219 can never find a later one. This covers the per-tick calc-* files and book-pictures.
- step_line.* (:311) and rows.* (:324-337) have no per-value compare, and they are not in values_checked (:370).
- A stop raises before mkdir (:393), so nothing is written.
- Nothing from the afterwards group reaches in-play. step_line.steps_in_all is null on every step line.

**4. Join.** :303-304 stops the run if any step's position is a tick the gate leaves out. A per-tick row at a position the gate leaves out is counted at :214 under the receipt name `rows_not_known_by_the_last_tick` (:372), which is the wrong name for it.

**5. Not laid.** The 8 `*-open-at-the-end` layers, dipoles-pinned and trade-legs legs/stretches are kept `afterwards` by the table (known_at.py:103-117, :161, :163-165), so leaving them out matches it. native-episodes is not: the table places it at a tick (kind `end`, `emitted_at_recv_ns`, known_at.py:159), and it is left out only for its file type (:344-346).

**6. Check file.**
- It copies only part000 of each layer (:42).
- The bent cases at :171-178 and :187-193 change code or a constant and sit outside the separated section. They do not make up data.
- Loose holds: :206 (`>=`), :159 (`at is None or`), :109.
- No check covers book-pictures values or the receipt name at :214.
- Because no check was run failing before the code existed, it cannot be shown that the 12 checks other than :171, :187 and :219 can fail at all.

**7. Memory and time.**
- The whole step table is held as Python lists (:89-92).
- Every gated tick is held as a list (:131-134).
- Each fact file's placing columns are read whole (:192-205).
- Each file's columns are read whole before `.take` (:245).
- Every output column is held until :391.
- The counts at :427-429 read each string column again.
- The gate is walked about 12 times: once at :132, then 11 chunks of 40 for 408 columns (:325).
- Speculation: book-pictures at about 147 rows a step comes to about 6.7M values per column over a trade day. Memory well above the 1.15 GB measured on 200 lines is likely.

## Open after this read
**For the builder:**
- The fact layers lay only rows placed at the step's own tick; earlier facts that still stand are absent (:225-262; point 2).
- No per-value key compare for rows.*, step_line.* and the time-less tick layers (:196, :311, :324-337).
- native-episodes is not laid (:344-346).
- The receipt name at :214/:372.
- The three derived count forms (:422, :427, :429).
- The whole table is held in memory (:309-391).

**For the main session:**
- Builder 432 ran checks while /home/user/out/RUN_IN_PROGRESS was present (its own report, item 2).
- The leakage gate (`odcore/leakage.py`) was not run; whether he wants it is his call.

**What code cannot hold:** whether a check can fail without a recorded red run. I did not check whether `layer_files` finds every stored layer, because no line range was given to me.

Tool calls: Read 4, Bash 9, SubagentHandback 1. Limits: 30 tool calls, 400,000 tokens, 45 min.
