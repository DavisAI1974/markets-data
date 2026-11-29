# Reviewer run 233 (Opus): ticket 14, the rest of piece 6

Everything below this line is the agent's own report, word for word; nothing below it is the main session's.

## Hand-back 1 of 1

# Reviewer run 233 (Opus): ticket 14, the rest of piece 6

**What I read.** I read all three items, with no checks run and no put-backs. Markets HEAD is 793c5af.
1. signal_packet.py in 547e59b, diff lines 225-578 (the end of the diff). I checked each line I raise against HEAD.
2. test_decider_loop.py as 78d1f92 and then 1e9a7c5 left it. No later commit touches it.
3. test_stage5a_context.py as 53d46c9 left it. No later commit touches it.

**What each does (done-line).**
1. Adds a question mode to `build`: the state at the signal, earlier question rows, the state's own layers, and a list of stored planes not placed. `leakage_check` checks these too.
2. Runs replay over all 217 opening signals of run 0f33fec4, a `--dry` wrapper that starts nothing, the file proposer's refusals, and the control-file guard.
3. Checks the session context against a copy of the real graph: section shares, restated rules first, a date on every line, by-words fill, and foot counts.

**Findings**
- signal_packet.py HEAD :1328 and :1361-1363 (after-the-fact kept out). If no journal question row matches a `q:` line's sequence, nothing is reported. The case: a `q:12` line with received at or before the moment and any text passes when the journal has no question row with signal_sequence 12. Called without `journal_rows`, no earlier_q line is compared at all.
- signal_packet.py HEAD :1308-1320 with :1220. `state_sha256` is only computed in `build`. `leakage_check` never recomputes it from `pk["state"]`, so the tick test reads the times that `build` copied out of the same state. The case: swap `pk["state"]` for another tick's state, keep `question_state`, and the check still passes. This is a separate point from run 183's :307 point.
- signal_packet.py HEAD :1206 and :1326. State layers are stored with no `rows`, so the leaves that are not shown are never in `every` and are never checked. The whole state still reaches the decider as state.json, and that includes `settlement`.
- test_decider_loop.py :193-204 (no made-up data). `answer()` writes invented answer.json and usage.json files (`run:0901`, 1 model call, 10 tokens) and program texts. They are not real records with a `# change:` comment. The other inputs: the journal comes from the branch tip `origin/paper-runs/0f33...` (:48), the graph is a copy of the working `graph/` (:60), and the platform is whatever `/home/user/paper-trading-platform` holds. None is pinned to a named commit.
- test_decider_loop.py :264 and :280. The refusal cases call `_apply_file` directly, so the proposer's own entry path is not exercised for them. No case covers linecache, urllib.request or io.FileIO.
- test_stage5a_context.py :93 (never loosen a check). `assert cid in reached` became `or cid in by_words`. Lines 94-95 add the "(by words)" mark test. Inputs: the real graph, copied from the working `graph/` (:251), and real claim ids. Nothing is made up.
- test_stage5a_context.py :311 and :318 are strict xfails. At 6,000 tokens, the session start does not show where the keys are named, and it does not show "never deploy the phone page during a run".

**Beyond the ticket**
- Only 10 of 408 columns reach a decider, and planes are only listed. Both are ticket 38's own work.
- planes_named finds files by matching the date string in the name (UTC clock day vs trade day). They are listed, not read.
- Budget cuts (STATE_SHARE, per-layer shares, rules ordered by restatement count) are counted in the foot and cut. That is budgeted graph context.
- :383 and :400 check only the first 40 and first 30 items.
- PRESENT (:243) is read from the working tree, but the clone is built from HEAD.

**Open after this read**
- For the builder: signal_packet.py :1328/:1361-1363; :1308-1320 (recompute the sha); :1206/:1326; test_decider_loop.py :193-204, :48, :60; test_decider_loop.py :264/:280; test_stage5a_context.py :93.
- For the main session: whether the xfails at :311 and :318 stand as they are; the platform change 28d4dbb is still not read.
- What code cannot hold: running without `--dry` needs Greg's go, and nothing in code enforces that. The dry test (:108-136) only proves that `--dry` starts nothing.

Tool calls: 9 of 22 (Grep 1, Bash 8), plus this hand-back.
