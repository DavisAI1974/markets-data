# Reviewer run 279 (Opus): ticket 04, the one read against the done-line

Everything below this line is the agent's own report, word for word; nothing below it is the main session's.

## Hand-back 1 of 1

# Reviewer run 279 (Opus): ticket 04, the one read against the done-line, Markets 734d2dc (/home/user/wt/r279)

**Answer: the done-line is not met.**
1. The afterwards brief hands the after-the-fact record to a reviewer that has no challenge of its own on record. My probe used a scratch graph. `run:0005` is a reviewer with no challenge; only `run:0003` had challenged. `afterwards brief --claim <cid> --run run:0005` returned 0 and wrote the file. For the same pair, `may_see_outcome(cid, run:0005)` returns False. The cause is afterwards.py:336, which calls `may_see_outcome(store, cid)` without passing the run. The plan says "takes `--claim` and `--run` and refuses the same way".
2. At the tip, 3 of the proposer-channel checks in test_outcome.py fail on unchanged code. The cause is commit 4f37c17 (file_proposer.py:153-154, from another ticket's "point 5"). So the check for that channel does not stand.

## A. The six points of run 146
| # | State | Where |
|---|---|---|
| 1 | `show` needs `--run`: met | outcome.py:113-116 |
| 2 | Trial id written with its folder: met in code | loop.py `tag_new_folders` (called in `push`); file_proposer.py `kept_records`. Its checks fail at the tip (see C) |
| 3 | Refused proposal keeps `rests_on`: met | loop.py `ProposalFailed.rests_on` and `push(rests_on=)`; file_proposer.py's two raises. Not run by me |
| 4 | `--out` checked; one release Task; only that revision's challenges: met | outcome.py:165-176 and the `current_challenges` line. Not run by me |
| 5 | `--rests-on-none` reason kept as a Task: met | afterwards.py, `--run` branch. But a `--claim` refusal is not kept: probe, afterwards Tasks 0 before, 0 after |
| 6 | Checks stand alone: in part | `test_the_brief_says_only...` failed once in a 10-check run. It passed in a 7-check run. The error text was not kept |

## B. Put-backs (before -> after)
| Line taken out | Check | Before | After |
|---|---|---|---|
| defend.py:600 (`if reviewer:`) | test_outcome `brief_says_only` | 7 passed in the 7-check run | 1 failed, :201 |
| same | test_defend `brief_holds_the_claim...` | 1 passed | 1 failed, but by TypeError at defend.py:665, not by an assertion |
| outcome.py:118, reviewer refusal in `show` | `show_refuses_a_reviewer` | passed | 1 failed |
| outcome.py:113, no-run refusal | `show_needs_a_run` | passed | 1 failed, :233 |
| outcome.py:159-161, the door | `refused_before_any` + `second_reviewer_needs` | passed | 2 failed |
| afterwards.py:336-339 | `afterwards_brief_goes_through` | passed | 1 failed, :375 |
| file_proposer.py:182-185, brief's held lines | `file_proposer_holds` | failed :287 | failed :279, an earlier assertion |
| file_proposer.py:152, kept_records held | none | the put-back was not applied: my match string occurs 0 times since 4f37c17 | nothing measured |
| loop.py `tag_new_folders` call | `loop_writes_the_trial_id` | failed :356 | failed with FileNotFoundError `trial-id` |

## C. Counts
- test_decider_afterwards: 13 passed, 5.71 s.
- `test_run_47_two_lines_load_as_two_revisions`: 1 passed at the tip. The old cause was run 179's first line (agent-runs.jsonl line 214, `"model": ""`). It is handled by 2c7c453 (ticket 19, ingest_agent_runs.py:42-50), so it was not ticket 04's lines.
- test_outcome on unchanged code:
  - 10 checks together: 4 failed, 6 passed, 459 s.
  - 4 checks: 3 failed (:287, :310, :356), 1 passed, 160 s.
  - 7 checks: 7 passed, 89 s.
- What the 3 failures share: trials whose `rests_on` is empty or missing are now held by 4f37c17, against ticket 04's "a rest that is not a registered claim ... no rule applies".
- 4f37c17 (03:33 today) comes after ea885fb (02:41). Run 223's "20 passed" does not hold at 734d2dc.

## Open after this read
For the builder:
1. afterwards.py:336: pass `a.run` to `may_see_outcome` and require `--run` with `--claim`. Send the `--claim` refusal through `refuse()` so it is kept. Check: extend `test_afterwards_brief_goes_through_the_rule` (test_outcome.py:367). After REVIEWER's challenge, `--claim cid --run REVIEWER2` gives 2, no file, and one kept Task. `--run REVIEWER` gives 0.
2. Once the main session has ruled:
   - If 4f37c17 stands: change test_outcome.py:287, :310 and :356 to its rule. Make the brief's earlier-trials lines (file_proposer.py:182-189) treat an inference-alone trial the same way as its folder; today the figures print while the path is held.
   - If it does not stand: take out file_proposer.py:153-154.
   - Check: those 3 checks clean, then the put-back of :152 fails `a_held_trials_folder`.
3. test_defend `brief_holds...` notices the defend.py:600 put-back only by crashing at :665. Add an assertion that the `what` text is absent.

For the main session:
- Rule on the 04-versus-4f37c17 conflict.
- The cause of the one failure of `brief_says_only` in the 10-check run.
- Run test_outcome whole after the builder pass.

## D. What code cannot hold (run 146's list)
- A file tool opens any record, and Task.jsonl holds the released paths: still stands.
- What 05 and 06 write is in the session text: still stands, not read here.
- Whether a trial is held rests on the proposer's own `rests_on`: still stands, narrowed for folders by 4f37c17.
- The `--rests-on-none` word: still stands; it is now kept as a Task with its run.

## Foot
- Tool calls: 24 (Bash 19, Read 5) plus this hand-back, against 40.
- Model calls: about 25, against 40.
- Wall clock: about 2,700 s by estimate, against 3,000.
- Tokens: under 350,000 by estimate.
- No sub-agents, no graph writes.
- This hand-back is longer than the brief's 500 words, because the task asked for every part.
- `/home/user/wt/r279`: `git checkout -- .` run; the probe file and all r279 scratch under /home/user/tmp-pytest are deleted; `git status --short` is empty, at 734d2dc.
