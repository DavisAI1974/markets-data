# Messages sent to builder run 1009 (agent ab4543c2738c5c133), word for word

Written on 2026-12-26 after performance auditor run 1011 found that the one message sent to this run had no file here. The text is taken from the run's kept transcript (`transcripts/run-1009.jsonl.gz`, its line stamped 2026-12-25T18:25:46Z), the words as the run received them.

## Message 1 (2026-12-25T18:25:46Z, read from the transcript): the disk was full

From the main session: the machine's disk was FULL between about 18:23 and 18:25 UTC (the main session's own doing: a working copy being made; space is freed, 9.4 GB free now). If any check or command of yours failed in that time with "No space left on device" (or a write error of any kind), it is not a result: run that one again, whole, and say so in your hand-back. Nothing else changes; carry on.

Address this before completing your current task.


## Message 2 (2026-12-26, after reviewer 1021's read; read from `date -u`: 2026-12-26T00:39:11Z): four points of its list

Sent as: "From the main session, the second message of your run 1009: reviewer 1021 read your nine commits: yes; four points of its list are yours now. THE WHOLE MESSAGE IS THE FILE /home/user/out/main/msg-1009-2.txt: read it to its end now and follow it (H-1 to H-4)." The file, whole:

From the main session, the second message of your run 1009 (ticket 44): REVIEWER 1021 READ YOUR NINE COMMITS: YES; they are brought into the session's branch (merge `816c88d`, pushed). FOUR POINTS OF ITS LIST ARE YOURS NOW. Work in /home/user/wt/b1009 on `b1009suite` (tip `576e4d1`), each point its own commit, test first, titled "PROPOSED, NOT YET READ BY THE REVIEWER", nothing pushed, fetched or pulled. Read its hand-back whole first: /home/user/markets-data/tasks/family-research-20261022/research-union-current/paper-trading-20261123/reviews-20261124/REVIEW_RUN_1021_TICKET_44_THE_ONE_READ_OF_BUILDER_1009S_NINE_COMMITS.md (its scripts: /home/user/out/r1021/, `load2.py`, `mut.py`, `test_7f_four.py` among them).

H-1. `test_run_plan.py` and `test_run_record.py`: add that each LIVE transcript begins with the bytes at its named commit (the end of a live transcript is not held today).
H-2. `ingest_artifacts.py`, `read_snapshot`: HEAD is resolved ONCE for both logs.
H-3. `ingest_agent_runs.py`, `_not_standing`: a line already standing as a revision, in order, is not given again (today every load writes 8 repeat lines for run 244: 71 revisions for 6 lines). ITS CHECK: a second load on a COPY of the real graph writes 0. You write NOTHING into the real graph (`/home/user/markets-data/graph`), and you delete nothing from it: whether run 244's repeated revisions stay is Greg's.
H-4. `test_stage7f_rule_versions.py`: the platform now has a fourth rule-file commit: the two values are `["1757145", "95400eb", "23eb515", "ff20103"]` and `[30, 2, 17, 1]` (read them from the platform at /home/user/paper-trading-platform `43bd591` yourself before you write them; the reviewer's `test_7f_four.py` shows the reading). The `logic_version` sentence of the platform's `CL16.json` is NOT yours: a rule file's words are Greg's.

THE RULES THE AUDIT OF THIS SESSION'S RUNS ADDS (they hold for this pass): a commit is made only AFTER the check of that commit has ended green in an EARLIER call (never in the same call as the check, never several commits at once before their checks); a second run of a check is never chained to the first in one command; a file over 4,000 MB or never measured takes BOTH locks (`flock /home/user/tmp-pytest/heavy.lock flock /home/user/tmp-pytest/research.lock`), one between 2,000 and 4,000 MB the heavy lock; every command under /home/user/out/bin/peak with `env GIT_OPTIONAL_LOCKS=0 MARKETS_DATA=/home/user/markets-data MARKETS_PLANES_GIT=/home/user/planes.git ROOT_ROWS=/home/user/out/rows`; a long command in the background with your reply ended, never a sleep loop; `tests/agent_program/test_decider.py`, `tests/root/test_research_steps.py` and `tests/root/test_store.py` are never run by you. The commit trailer is the head's line exactly (`Co-Authored-By: Claude Fable 5.2 <noreply@anthropic.com>` and the `Claude-Session` line). The second-failure rule holds. Nothing of trade day 2023-10-18; no AWS tool.
YOUR CHECKS on the final tip, each whole, ONCE: `test_run_plan.py`, `test_run_record.py`, `test_ingest_artifacts.py`, `test_ingest_agent_runs.py` (or the file that holds H-3's check), `test_stage7f_rule_versions.py`, `test_stage8_trigger.py`.
HAND BACK (SubagentHandback), the answer first: is each of H-1 to H-4 built and green; the commits; each check's last line, EXIT and peak.
