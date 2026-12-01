# What every agent of the ticket build is held to (2026-11-24, twenty-sixth session)

A brief points here instead of repeating it. PAPER is this folder; SUB is the session's folder of live transcripts,
`/root/.claude/projects/-home-user/3e104f60-b369-56be-82d1-295b070262b0/subagents` (it is gone when the session ends:
the kept copies are in `PAPER/transcripts/`).

## Every agent
- Your limits are in your plan, `PAPER/run-plans/run-NNNN.json`, written before you started. Count your own tool calls,
  every one, by name, the hand-back apart, and report the true count. On reaching a limit: stop and return what is
  done, what is open and why.
- Bundle: several commands in one Bash call, several tool calls in one reply. You do not search for what your brief
  gives you by file and line.
- Report what you read and measured, each figure with the command it came from. No verdict words, no pass or fail.
  Speculation in its own section, labelled.
- Nothing is written into `/home/user/markets-data` or `/home/user/paper-trading-platform`, and nothing into the real
  graph, by anyone but the main session. `python3 -m tools.kgraph.extract coverage`, `ingest_*`, `defend register`
  and `defend challenge` write: on a scratch copy only.
- Checks: `MARKETS_DATA=/home/user/markets-data python3 -m pytest <files> -q -rs -p no:cacheprovider
  --basetemp=/home/user/tmp-pytest/<your run>`. The scratch folder stays OUTSIDE every git repository and is deleted
  after every run. Slow files (about five minutes): test_defend.py with test_outcome.py; test_ingest_artifacts.py
  (about four); select with `-k` while working. A check that needs an earlier machine's live transcripts is skipped
  here: name it, with its reason.
- No made-up data: a check reads real records at a named commit; a case the real record does not hold goes in the
  one separated section of its check file, as a real record with exactly the named thing changed and a `# change:`
  comment that names everything changed. Never loosen a check.

## A builder
- THE BRIEF IS THE GO. The failing check first, then only enough code; one point at a time.
- The checks run clean in a tool call BEFORE the call that commits. One commit for each point, subject beginning
  "PROPOSED, NOT YET READ BY THE REVIEWER: " and ending " [skip ci]", no emojis. Then
  `git push origin <your branch>:ccr-144315dd-pta2ze`; if refused: `git fetch origin ccr-144315dd-pta2ze &&
  git merge --no-edit FETCH_HEAD`, push again. Never force, never rebase. Push each point as it stands: a run can be
  stopped at any moment and what is not pushed is lost.
- If the same check fails a second time after one fix, stop and hand back the output, the diff and what you tried.
- Report: first line "# Builder run N (Sonnet): <tickets>, <what>"; point by point the check's name, the lines changed,
  the commit; the counts of each check file; what is open; what code cannot hold; your tool calls by name.

## AGAINST READ AFTER READ (added on Greg's word, 2026-11-24: "We keep moving around creating read after read after read")
- ONE REVIEWER READ FOR A TICKET, then one builder pass on what it finds, then the main session runs the named
  checks and marks the box. A second read only where the same check has failed twice.
- A reviewer measures a change against TWO things only: the ticket's own "shown done by" line, and the standing
  rules by name (no data layer dropped; after-the-fact kept out of what a decider reads; nothing averaged, pooled,
  capped or ranked; trade day; no made-up data; nothing replaced, only added). A point that breaks neither is not
  a point for the builder: it is one line under "beyond the ticket".
- A HAND-BACK IS 500 WORDS AT MOST (a scout's pointers: 900). Counts, file:line, the concrete case. No narration
  of what you ran; the transcript holds that.
- STAY UNDER 10 REPLIES: do the reading in one call, the checks in one call, the put-backs in one call.

## A reviewer
- Read-only. Put one line back to see whether a check notices; `git checkout -- .` after each, and say so.
- Report: first line "# Reviewer run N (Opus): <tickets>, <which read>"; file:line, what the code does, what the ticket
  or the rule says, the concrete case; a last section "Open after this read": for the builder (each with file:line),
  for the main session, what code cannot hold. If nothing is left for the builder, say so in those words.

## The performance auditor
- EVERY RUN IS AUDITED (Greg's rule; said again 2026-11-24: "So why no auditor for every ticket?"): a group's runs are
  audited by that group's own auditor run before any box of the group is marked. There is no "one auditor at the close".
- Inspection commands only (`git status/log/show/diff`, `rg`, `ls`, `stat`, `head`, `tail`, `wc`, `cat`, `jq`, `awk`).
- THE FIRST LINE OF YOUR REPORT IS EXACTLY `# Performance auditor run N`; each audited run's block starts at column 0
  with `## Run NNN`; no other heading begins with "## Run". Nothing is averaged or totalled across runs. The whole
  report is inside your hand-back.
- A run's transcript: SUB/agent-<id>.jsonl (never print it). A model reply carries `message.id`, `message.model`,
  `message.usage` (input_tokens, cache_creation_input_tokens, cache_read_input_tokens, output_tokens); lines sharing
  a `message.id` count once for usage (`jq -s`, group by `.message.id`, last usage of each); `tool_use` items are
  counted over every assistant line by `name`; the hand-back is a tool call named `SubagentHandback` that the run's
  line does not count. Its line: the NEWEST line for the run in PAPER/agent-runs.jsonl. Its plan:
  PAPER/run-plans/run-NNNN.json; `git -C /home/user/markets-data log --diff-filter=A --format='%h %cI' -- <file>`
  against the transcript's first timestamp.
- Under each run's heading: (1) each of the eight limits against the figure reached (for a stopped run: at the stop):
  the harness total on the line where there is one, and the transcript's four token figures separately; tool calls;
  model replies; wall clock; sub-agents; and whether the plan was in git before the first timestamp. (2) the line
  against the transcript, any difference exactly; whether the transcript holds a hand-back; each count the run's own
  report states against the transcript's count by name. (3) where the spend went: replies; cache-read share and
  cache-read per reply; tool calls per reply and by kind; the largest tool result (tool, target, characters); for a
  stopped run, what its last reply was doing; for a builder, whether the checks ran in a call before the call that
  committed, and how many commits it made.

## ADDED 2026-11-29, twenty-seventh session (session_017eY1WPiATLz5UVegZX8E8S): what is different in this session

Everything above holds, with these four things read in place of what the head and the builder's section name:
- SUB, for a run of THIS session: `/root/.claude/projects/-home-user/817e7d07-c01c-591f-88d1-fe3dfacc7632/subagents`.
- A run of an EARLIER session (run 214 and below) has no file in SUB. Its transcript is the kept copy
  `PAPER/transcripts/run-NNNN.jsonl.gz` (the file byte for byte, gzipped; read it with `zcat <file> | jq -s ...`, never
  print it); `PAPER/transcripts/run-NNNN.json` beside it names its agent id, bytes, lines and sha256.
- A builder pushes to `ccr-90468471-cjaqem` (`git push origin <your branch>:ccr-90468471-cjaqem`; if refused,
  `git fetch origin ccr-90468471-cjaqem && git merge --no-edit FETCH_HEAD`, push again).
- `/home/user/paper-trading-platform` is detached at `28d4dbb` for the checks; nothing is written into it by an agent.

THE AUDITOR GOES OUT WITH ITS SUITE (Greg, 2026-11-24: "Make fixing him.jon 1 in next chst"; the main session's way
of holding it): when a group's scout, builder or reviewer run is given its plan, the group's auditor plan is written
in the same commit, naming that run. The auditor is started as soon as the last of the runs it names has handed back
or been stopped, before the main session reads the group's box. A stopped run is audited at its stop. `python3 -m
tools.kgraph.auditor_called --data <data>` is run after each auditor's row is recorded; a group's box is looked at
only when `--ticket NN` exits 0 for each of its tickets.

## ADDED 2026-11-29, later (Greg: "If they need more to complete the jobs then give it to them. We don't want to stop just because of the limits"; "And the builders should stay on the tickets/groups until it's completed")

These two replace, for every run from here on, "On reaching a limit: stop" above and "If the same check fails a second
time ... stop" in the builder's section:
- A LIMIT IS A FIGURE YOU REPORT AGAINST, NOT A STOP. Your plan's limits are what was told to Greg before you
  started. If the job needs more, go on until your "done when" is met, and say in your report which limit you
  passed, by how much and on what. Still count your tool calls by name and report the true count.
- A BUILDER STAYS ON ITS TICKET OR GROUP UNTIL IT IS COMPLETE. Your hand-back says what is done and what is open.
  The main session answers by message to you, the same builder, with what you asked for (a package, a decision, a
  file) or with the next points of the same ticket or group, and you go on from where you are; you do not start
  over and you do not re-read what you already hold. When something only the main session can give stands in your
  way, hand back naming exactly that one thing; do not hand back for anything you can settle from the ticket, the
  plan or the code.
- What does not change: nothing through the engine or the tape; no made-up data; never loosen a check; the failing
  check first; each point pushed as it stands; the true counts in your report.

## ADDED 2026-11-29, the third time (twenty-seventh session)

- A CHECK THAT STANDS ON A REAL RECORD NAMES THE COMMIT IT READS IT AT. The records in markets-data (the graph, `agent-runs.jsonl`, kept transcripts, run plans) are added to all day. A check that reads "whatever is there now" fails the first time the record grows (three such failures on 2026-11-29). So: read the real data from git at a named markets-data commit into the check's own scratch folder (as `test_decider_loop.py` does since Markets `f7b801f`), with one comment line saying which commit and why; or assert only what stays true as the record is added to. A named commit that is not in the checkout is a SKIP that says so, never a pass. Still no made-up data.
- A WORKING COPY UNDER `/home/user/wt/` finds the platform through the link `/home/user/wt/paper-trading-platform` (it is in place). Without it 63 checks of `test_defend.py` fail for a reason that is not the code's.
- THE LONG CHECK FILES, measured today, each run alone: `test_outcome.py` about 11 minutes; `test_stage3_proposer.py` 10 to 20 minutes; `test_ingest_artifacts.py` 6 to 9 minutes; `test_decider_loop.py` 3 to 6 minutes; Start such a file ONCE, in the background, with its output to a file and a time limit above its run time; do not start a second heavy file beside it (runs side by side have been killed for memory, exit 137).
- A WORKFLOW CHANGE NAMES NO SECRET YOU HAVE NOT SEEN IN USE on the default branch's copy of that workflow. (GitHub run 9 failed on a token that is empty in the repository.)

## ADDED 2026-11-29, twenty-eighth session (session_017eY1WQL3CYTxcUTcHPohq9): what is different in this session

Everything above holds, with these read in place of what earlier sections name:
- SUB, for a run of THIS session: `/root/.claude/projects/-home-user/12f2ef02-27d9-5b3b-b967-cc8576ca5dd8/subagents`. A run of an earlier session (run 285 and below) has only its kept copy `PAPER/transcripts/run-NNNN.jsonl.gz`.
- A builder pushes to `ccr-c5bddb47-56g29o` (`git push origin <your branch>:ccr-c5bddb47-56g29o`; if refused, `git fetch origin ccr-c5bddb47-56g29o && git merge --no-edit FETCH_HEAD`, push again).
- `/home/user/paper-trading-platform` is on its branch tip (`ccr-c5bddb47-56g29o`, `de2d342`); nothing is written into it by an agent.
- A LONG CHECK IS STARTED ONCE AND WAITED FOR, NEVER POLLED (five auditors' reports of 2026-11-29: 60 to 75 percent of a builder's wall clock went on calls that only waited). Start it in the background with its output to a file, and go on with other work of your brief or end the reply; you are woken when it ends. `test_decider.py` whole has been killed for memory three times: run it in slices of seven checks, one slice at a time (the main session's slices of this session are in the brief that needs them).
- MEMORY: the machine has 15 GB. ONE heavy check file at a time over the WHOLE machine, other agents included: before a heavy file, `pgrep -af pytest`; if another is running, do other work first.
- THE DISK (found 2026-11-29, twenty-eighth session: the machine ran out of room with nine working copies): ONE working copy of Markets is 4.7 GB. A builder or reviewer removes its own working copy when its last point is pushed and its `git status --short` is empty (`git -C /home/user/Markets worktree remove /home/user/wt/<name>`), and deletes its scratch folder under `/home/user/tmp-pytest`. The main session removes a finished agent's copy after checking nothing in it is unpushed. Before a new working copy: `df -h /home/user`; under 8 GB free, say so and do not add one.
- A COMMIT ID IN A REPORT IS READ FROM GIT, NEVER WRITTEN FROM MEMORY (found 2026-11-29, twenty-eighth session: a builder's hand-back named seven commit ids that do not exist). Before the hand-back: `git log --oneline --no-merges <where you started>..HEAD`, and copy the ids from its output. The main session checks every id of a hand-back with `git cat-file -e <id>` before it writes one into a ticket file.

## ADDED 2026-11-29, twenty-ninth session (session_017eY1WNqn4qjiWrebH9RLQd): what is different in this session

Everything above holds, with these read in place of what earlier sections name:
- SUB, for a run of THIS session: `/root/.claude/projects/-home-user/38bf5851-8c58-5f97-a025-1fb659dd18eb/subagents`. A run of an earlier session (run 309 and below) has only its kept copy `PAPER/transcripts/run-NNNN.jsonl.gz`.
- A builder pushes to `ccr-588c1e7c-mzmdb6` (`git push origin <your branch>:ccr-588c1e7c-mzmdb6`; if refused, `git fetch origin ccr-588c1e7c-mzmdb6 && git merge --no-edit FETCH_HEAD`, push again).
- `/home/user/paper-trading-platform` is on its branch tip (`ccr-588c1e7c-mzmdb6`, `de2d342`); nothing is written into it by an agent. Its branches `codex/strategy-trades-and-mbo-capture` and `claude/tasty-runner` are fetched by name.
- A builder or a reviewer works in its OWN working copy, made by itself: `git -C /home/user/Markets worktree add --detach /home/user/wt/<name> <the commit its brief names>` after `df -h /home/user` (a builder then `git switch -c <name>` in it). Nothing is edited in `/home/user/Markets` itself.
- The follower's graph of ticket 43's run stays on its branch (Greg, 2026-11-29: "Leave"); it is not in the real graph and no agent brings it in.
- THERE IS NO FOLDER NAMED PAPER (found 2026-11-29, twenty-ninth session: scouts 311, 315 and 317 each spent calls on paths with a literal `PAPER/` in them; auditor run 316 counted 8 such misses in one run). PAPER in this page is shorthand for `/home/user/markets-data/tasks/family-research-20261022/research-union-current/paper-trading-20261123`. A brief from here on gives every path whole.
- A SCOUT'S SEARCH THAT COMES BACK "saved to a file" OR "omitted long line" IS NOT AN ANSWER: narrow the pattern or the path and search again (`graph/nodes/*.jsonl` lines are long: search them with a short context, `-o` and `.{0,80}` on each side).
- A WHOLE-FILE CHECK RUN STANDS ON ONE COMMIT (found 2026-11-29, twenty-ninth session, auditor run 328: a builder's 23-minute run of `test_verify.py` read a working copy the builder went on editing, so its count stands on no commit). Start a long whole-file run only when the working copy is committed, and do not edit a file that run reads until it has ended; or run it in a second working copy at the commit. The main session's own run on the tip is what a box is marked on.
- A SCOUT (Haiku) STOPS AT ITS TOOL-CALL LIMIT WHATEVER THE BRIEF SAYS (runs 311 and 323 of 2026-11-29 both handed back "stopped at the limit"). Give a scout the tool-call figure its job needs (30 to 40 for a locating job over a folder), and send it on by message, the same run, when it stops short.
- A WAIT LOOP MATCHES ITS OWN COMMAND LINE (builder run 313, 2026-11-29: `while pgrep -f "pytest tests/..."` never ended and held a run 20 minutes). Anchor the pattern (`pgrep -f "^python3 -m pytest"`), or do not wait at all for a file that takes under a minute.

## ADDED 2026-11-29, thirtieth session (session_017eY1WPt9EC5hj5UsmEc2Jg): what is different in this session

Everything above holds, with these read in place of what earlier sections name:
- SUB, for a run of THIS session: `/root/.claude/projects/-home-user/35f455fc-cd4e-5d27-80b0-b4ec51c370b6/subagents`. A run of an earlier session (run 332 and below) has only its kept copy `/home/user/markets-data/tasks/family-research-20261022/research-union-current/paper-trading-20261123/transcripts/run-NNNN.jsonl.gz`.
- A builder pushes to `ccr-6fa6aea4-gjc4jo` (`git push origin <your branch>:ccr-6fa6aea4-gjc4jo`; if refused, `git fetch origin ccr-6fa6aea4-gjc4jo && git merge --no-edit FETCH_HEAD`, push again).
- `/home/user/paper-trading-platform` is on its branch tip (`ccr-6fa6aea4-gjc4jo`, `de2d342`); nothing is written into it by an agent. Its branches `codex/strategy-trades-and-mbo-capture` and `claude/tasty-runner` are fetched by name.
- The main session's own checks write under `/home/user/checks/`; an agent's scratch folder is `/home/user/tmp-pytest/<its run>`, deleted after every run. `/home/user/scr/markets-data` is the main session's scratch copy that holds the one write into the graph before it is made on the real graph; `/home/user/rec/markets-data` is where the main session writes its records while a whole-file check reads `/home/user/markets-data`. No agent writes into any of the three.
- THE CHECKS ARE GIVEN `MARKETS_PLANES_GIT=/home/user/planes.git` beside `MARKETS_DATA` (start page AG's line): without it the checks that read the stored planes skip.
- NO AGENT STOPS A PROCESS BECAUSE OF A LIMIT (Greg, 2026-11-29, thirtieth session: "don't have agents stop processes because of limits. They can go through to finish tasks"). The line "the run stops" in a plan file is what the plan tool writes; it is not what holds. Finish the task; report each figure you passed, by how much and on what.

## ADDED 2026-11-29, thirty-first session (session_017eY1WRk7aoM3UuyCUvkuSc): what is different in this session

Everything above holds, with these read in place of what earlier sections name:
- SUB, for a run of THIS session: `/root/.claude/projects/-home-user/48ae8c39-bbd2-554b-9fd9-737edb0cdce8/subagents`. A run of an earlier session (run 355 and below, builder 335 among them) has only its kept copy `/home/user/markets-data/tasks/family-research-20261022/research-union-current/paper-trading-20261123/transcripts/run-NNNN.jsonl.gz` (the file byte for byte, gzipped: `zcat <file> | jq -s ...`, never printed), with `run-NNNN.json` beside it.
- A builder pushes to `ccr-57e9d43c-rwvpjl` (`git push origin <your branch>:ccr-57e9d43c-rwvpjl`; if refused, `git fetch origin ccr-57e9d43c-rwvpjl && git merge --no-edit FETCH_HEAD`, push again).
- `/home/user/paper-trading-platform` is on its branch tip (`ccr-57e9d43c-rwvpjl`, `de2d342`); nothing is written into it by an agent. Its branches `codex/strategy-trades-and-mbo-capture` and `claude/tasty-runner` are fetched by name.
- The main session's own checks write under `/home/user/tmp/` and `/home/user/out/`; an agent's scratch folder is `/home/user/tmp-pytest/<its run>`, deleted after every run. `/home/user/scr/markets-data` is the main session's scratch copy that holds a write into the graph before it is made on the real graph; `/home/user/rec/markets-data` is where the main session writes its records while a whole-file check reads `/home/user/markets-data`. No agent writes into any of the three.
- BEFORE A HEAVY CHECK FILE: `pgrep -af "^python3 -m pytest"`. The main session runs whole files of its own through this session (`test_verify.py`, `test_ingest_decisions.py`, then the whole suite on the scratch copy, about an hour). While one is running, do other work of your brief first; if nothing else is left, wait for it in one call (`while pgrep -f "^python3 -m pytest" >/dev/null; do sleep 20; done`), never by polling.
- NO AGENT STOPS A PROCESS BECAUSE OF A LIMIT (his words again at the start of this session: "those agents stay on the tickets until they are completed. They can go through the limits to complete tasks").
- ONLY WHAT IS NEW OR CHANGED IS TESTED (Greg, 2026-11-29, thirty-first session: "We should only be testing new changes or additions. We shouldn't be rerun things if they haven't changed"). An agent runs the checks of the code it changes and of the check file it writes or changes, and no other check file. A check whose code and whose input have not changed since its last recorded run is not run again: its saved count stands, named with the commit it was run on. A whole file is run once on the committed tip when the work on that file is done, not before and not twice.

## ADDED 2026-11-29, thirty-second session (session_017eY1WPpA7XsLacsURzVynU): what is different in this session

Everything above holds, with these read in place of what earlier sections name:
- SUB, for a run of THIS session: `/root/.claude/projects/-home-user/462f31fb-8fab-52fd-ae78-f461a9bd7df1/subagents`. A run of an earlier session (run 395 and below) has only its kept copy `/home/user/markets-data/tasks/family-research-20261022/research-union-current/paper-trading-20261123/transcripts/run-NNNN.jsonl.gz` (the file byte for byte, gzipped: `zcat <file> | jq -s ...`, never printed), with `run-NNNN.json` beside it.
- A builder pushes to `ccr-81b67877-w00f5n` (`git push origin <your branch>:ccr-81b67877-w00f5n`; if refused, `git fetch origin ccr-81b67877-w00f5n && git merge --no-edit FETCH_HEAD`, push again). Never force, never rebase. Never the trunk.
- `/home/user/paper-trading-platform` is on its branch tip (`ccr-81b67877-w00f5n`, `de2d342`). Its branches `codex/strategy-trades-and-mbo-capture` and `claude/tasty-runner` are fetched by name. An agent does not edit it in place: a builder whose brief names a change on the platform's side makes its own working copy of it (`git -C /home/user/paper-trading-platform worktree add --detach /home/user/wt/<name>-platform de2d342`).
- The main session's own checks write under `/home/user/tmp/` and `/home/user/out/`; an agent's scratch folder is `/home/user/tmp-pytest/<its run>`, deleted after every run. No agent writes into either, nor into `/home/user/scr/` or `/home/user/rec/`.
- THE KEPT FILES OF THE 30 MINUTE TEST are unpacked by the main session, outside git, at `/home/user/out/trial30-kept/` (the folder of `trials-20261129/` byte for byte, with `decider-mailbox.tar.gz` unpacked beside it under `mailbox/`). They are read, never changed. NOTHING GOES THROUGH THE ENGINE OR THE TAPE: no trial is started by an agent, no `trial_with_decider` without `--dry`.
- BEFORE A HEAVY CHECK FILE: `pgrep -af "^python3 -m pytest"`; one heavy file at a time over the whole machine.
- ONLY WHAT IS NEW OR CHANGED IS TESTED, and NO AGENT STOPS A PROCESS BECAUSE OF A LIMIT (his words again at the start of this session: "Don't test things that haven't changed and keep agent group on tickets until completed").

## ADDED 2026-11-29, thirty-third session (session_017eY1WQLVjVycxk3Y7SBxSZ): what is different in this session

Everything above holds, with these read in place of what earlier sections name:
- SUB, for a run of THIS session: `/root/.claude/projects/-home-user/9952404b-b333-5150-bd81-af2f82d7bd4c/subagents`. A run of an earlier session (run 418 and below) has only its kept copy `/home/user/markets-data/tasks/family-research-20261022/research-union-current/paper-trading-20261123/transcripts/run-NNNN.jsonl.gz` (the file byte for byte, gzipped: `zcat <file> | jq -s ...`, never printed), with `run-NNNN.json` beside it.
- A builder pushes to `ccr-3809c430-7fecp0` (`git push origin <your branch>:ccr-3809c430-7fecp0`; if refused, `git fetch origin ccr-3809c430-7fecp0 && git merge --no-edit FETCH_HEAD`, push again). Never force, never rebase. Never the trunk. The same branch name in the platform's repository for a change on the platform's side.
- `/home/user/paper-trading-platform` is on its branch tip (`ccr-3809c430-7fecp0`, `de2d342`). Its branches `codex/strategy-trades-and-mbo-capture` and `claude/tasty-runner` are fetched by name. An agent does not edit it in place: a builder whose brief names a change on the platform's side makes its own working copy of it (`git -C /home/user/paper-trading-platform worktree add --detach /home/user/wt/<name>-platform de2d342`).
- The main session's own checks write under `/home/user/tmp/` and `/home/user/out/`; an agent's scratch folder is `/home/user/tmp-pytest/<its run>`, deleted after every run. No agent writes into either, nor into `/home/user/scr/` or `/home/user/rec/`.
- NEVER fetch into `/home/user/markets-data` with `--filter=blob:none` (it made the checkout a partial clone in the thirty-second session). To see another branch's files, `git -C /home/user/markets-data show <ref>:<path>` on a ref already fetched by name, or a separate scratch clone outside the checkout.
- THE STORED ROWS OF TRADE DAY 2023-10-02 are on the machine: `/home/user/planes.git`, branch `root-rows-20231002` (`360fdaa`). The checks are given `MARKETS_PLANES_GIT=/home/user/planes.git` beside `MARKETS_DATA=/home/user/markets-data`.
- NOTHING GOES THROUGH THE ENGINE OR THE TAPE, and NO RUN OF THE STRETCH (trade day 2023-10-02, 18:30 to 19:00 Eastern) is made by an agent: a builder's checks use at most the first 50 rows of the stretch and keep no decision, order, fill or trade as a result. The run of the whole stretch is the main session's, on his go.
- THE NUMBER OF TICKET 49 IS NOT WRITTEN ANYWHERE by an agent: not in code, not in a report, not in a hand-back. Where a report must point at a place that held it, it says "[figure deleted]".
- BEFORE A HEAVY CHECK FILE: `pgrep -af "^python3 -m pytest"`; one heavy file at a time over the whole machine.
- ONLY WHAT IS NEW OR CHANGED IS TESTED, and A BUILDER STAYS ON ITS TICKET OR GROUP UNTIL IT IS DONE (his words again at the start of this session: "Only test what has changed or added and keep agents on the ticket until it's completed"). A LIMIT IS A FIGURE REPORTED AGAINST, NOT A STOP; no agent stops a process because of a limit.

## ADDED 2026-11-29, thirty-fourth session (session_017eY1WQFfGmkeTySop4tgWc): what is different in this session

Everything above holds, with these read in place of what earlier sections name:
- SUB, for a run of THIS session: `/root/.claude/projects/-home-user/15294eac-f6bf-53fb-acff-b23737f586f0/subagents`. A run of an earlier session (run 435 and below) has only its kept copy `/home/user/markets-data/tasks/family-research-20261022/research-union-current/paper-trading-20261123/transcripts/run-NNNN.jsonl.gz` (the file byte for byte, gzipped: `zcat <file> | jq -s ...`, never printed), with `run-NNNN.json` beside it.
- A builder pushes to `ccr-df71820c-op1hut` (`git push origin <your branch>:ccr-df71820c-op1hut`; if refused, `git fetch origin ccr-df71820c-op1hut && git merge --no-edit FETCH_HEAD`, push again). Never force, never rebase. Never the trunk. The same branch name in the platform's repository for a change on the platform's side.
- `/home/user/paper-trading-platform` is on its branch tip (`ccr-df71820c-op1hut`, `5334617`); Markets at `289c6ce`. The platform's branches `codex/strategy-trades-and-mbo-capture` and `claude/tasty-runner` are fetched by name. An agent does not edit either checkout in place: a builder makes its own working copies (`git -C /home/user/Markets worktree add --detach /home/user/wt/<name> <commit>`; `git -C /home/user/paper-trading-platform worktree add --detach /home/user/wt/<name>-platform <commit>`), keeps the link `/home/user/wt/paper-trading-platform` in place, and removes its copies when its last point is pushed.
- THE BRIEFS OF THIS SESSION ARE IN GIT AS SENT: `/home/user/markets-data/tasks/family-research-20261022/research-union-current/paper-trading-20261123/run-plans/briefs-s34-20261129/` (`head.md` is the common head; `run-NNNN.md` the run's own). The copies an agent is pointed at are under `/home/user/out/briefs/`, byte for byte the same.
- THE WORK STAYS ON THE SAME 30 MINUTES (Greg, 2026-11-29: "Let's stick with the same 30 minutes and really refine things without tuning specifically before moving on to different days"): trade day 2023-10-02, 18:30:00 to 19:00:00 Eastern, received nanoseconds 1696199400000000000 to 1696201200000000000. THE REST OF THAT TRADE DAY AND THE OTHER THREE TRADE DAYS ARE HELD BACK UNSEEN: no agent opens a stored row file, ticket 48's table or a count of anything outside the half hour. The receipt of ticket 48's run covers the whole trade day: it is read for column names only.
- REFINE, DO NOT TUNE: no figure is chosen because it scores well on this half hour; a rule rests on its mechanism and its registered claims.
- HOW MANY STEPS ARE LEFT IN A MOVE is never handed to a decider; it is laid against a call afterwards only.
- The main session's own checks write under `/home/user/tmp/` and `/home/user/out/`; an agent's scratch folder is `/home/user/tmp-pytest/<its run>`, deleted after every run. No agent writes into either, nor into `/home/user/scr/` or `/home/user/rec/`.
- THE STORED ROWS OF TRADE DAY 2023-10-02: `/home/user/planes.git`, branch `root-rows-20231002` (`360fdaa`); the checks are given `MARKETS_PLANES_GIT=/home/user/planes.git` beside `MARKETS_DATA=/home/user/markets-data`.
- NOTHING GOES THROUGH THE ENGINE OR THE TAPE, and NO RUN OF THE STRETCH is made by an agent: a builder's checks use at most the first 50 rows of the stretch and keep no decision, order, fill or trade as a result.
- The deleted figure (the crypto flow cut-off, ticket 49) is not written anywhere by an agent; where a report must point at a place that held it, it says "[figure deleted]". A ticket's own number is written as usual.
- BEFORE A HEAVY CHECK FILE: `pgrep -af "^python3 -m pytest"`; one heavy file at a time over the whole machine.
- ONLY WHAT IS NEW OR CHANGED IS TESTED, and A BUILDER STAYS ON ITS TICKET OR GROUP UNTIL IT IS DONE (his words again at the start of this session: "Only test what has changed or added and keep agents on the ticket until it's completed"). A LIMIT IS A FIGURE REPORTED AGAINST, NOT A STOP; no agent stops a process because of a limit.

## ADDED 2026-11-30, thirty-fifth session (session_017eY1WSpyJf6gvSjePFgPsM): what is different in this session

Everything above holds, with these read in place of what earlier sections name:
- SUB, for a run of THIS session: `/root/.claude/projects/-home-user/1eebdbe6-1ceb-5de4-9580-eb8b228e764e/subagents`. A run of an earlier session (run 449 and below) has only its kept copy `/home/user/markets-data/tasks/family-research-20261022/research-union-current/paper-trading-20261123/transcripts/run-NNNN.jsonl.gz` (the file byte for byte, gzipped: `zcat <file> | jq -s ...`, never printed), with `run-NNNN.json` beside it.
- A builder pushes to `ccr-0fa81926-0jqgdu` (`git push origin <your branch>:ccr-0fa81926-0jqgdu`; if refused, `git fetch origin ccr-0fa81926-0jqgdu && git merge --no-edit FETCH_HEAD`, push again). Fast-forward or merge only. The trunk is left alone. The same branch name in the platform's repository for a change on the platform's side.
- `/home/user/paper-trading-platform` is on its branch tip (`ccr-0fa81926-0jqgdu`, `3714776`); Markets at `2f6a1f0`. An agent works in its own working copies under `/home/user/wt/` (made by itself, removed when its last point is pushed), keeps the link `/home/user/wt/paper-trading-platform` in place, and edits neither checkout in place.
- THE BRIEFS OF THIS SESSION ARE IN GIT AS SENT: `/home/user/markets-data/tasks/family-research-20261022/research-union-current/paper-trading-20261123/run-plans/briefs-s35-20261130/` (`head.md` is the common head; `run-NNNN.md` the run's own). The copies an agent is pointed at are under `/home/user/out/briefs/`, byte for byte the same.
- WHAT THE BUILD IS FOR (Greg, 2026-11-29: "There are a bunch of different options that the agents pick from and nothing is dropped"; "the multi option, no strategy dropped applies to all and not just the closing"): MANY OPTIONS THE DECIDERS PICK FROM AT THE TICK, NONE DROPPED, EVERY DECISION RECORDED, for everything a decider answers (openings, takes and skips, the hold, the close). An option not picked is recorded with its disposition. Nothing built narrows a set of options to one. The 32 rules are the starting strategies; the rest are built by research on what the trade day's sheet already holds: LOOK AT WHAT IS STORED (the sheet, the run's kept journal, the rule files) before anything new is written.
- THE WORK STAYS ON THE SAME 30 MINUTES: trade day 2023-10-02, 18:30:00 to 19:00:00 Eastern, received nanoseconds 1696199400000000000 to 1696201200000000000. The rest of that trade day and the other three trade days are HELD BACK UNSEEN. Ticket 48's table is kept on markets-data `research-steps-20231002` (`c373dcb`); the main session's copy outside git is `/home/user/out/t48/research-steps-20231002.parquet`; an agent that reads it puts the filter on `step_line.known_received_time_ns` as the file is opened. THE RESEARCH READ OF THE HALF HOUR is `/home/user/markets-data/tasks/family-research-20261022/research-union-current/paper-trading-20261123/item48-20261129/RESEARCH_READ_20231002_1830_1900.md` with its files beside it.
- REFINE, DO NOT TUNE. HOW MANY STEPS ARE LEFT IN A MOVE is laid against a call afterwards only.
- The main session's own checks write under `/home/user/tmp/` and `/home/user/out/`; an agent's scratch folder is `/home/user/tmp-pytest/<its run>`, deleted after every run; a builder's scratch copy of the record, where its brief names one, is under `/home/user/scr/<its run>/`.
- THE STORED ROWS OF TRADE DAY 2023-10-02: `/home/user/planes.git`, branch `root-rows-20231002` (`360fdaa`); the checks are given `MARKETS_PLANES_GIT=/home/user/planes.git` beside `MARKETS_DATA=/home/user/markets-data`.
- THE MAIN SESSION ALONE runs anything through the engine, the tape or the stretch, and only on his go: a builder's checks use at most the first 50 rows of the stretch and keep no decision, order, fill or trade as a result.
- The deleted figure (the crypto flow cut-off, ticket 49) is written "[figure deleted]" where a report must point at a place that held it. A ticket's own number is written as usual.
- BEFORE A HEAVY CHECK FILE: `pgrep -af "^python3 -m pytest"`; one heavy file at a time over the whole machine.
- ONLY WHAT IS NEW OR CHANGED IS TESTED, and A BUILDER STAYS ON ITS TICKET OR GROUP UNTIL IT IS DONE (his words again at the start of this session: "Only test what has changed or added and keep agents on the ticket until it's completed"). A LIMIT IS A FIGURE REPORTED AGAINST, NOT A STOP. A BUILDER PUSHES A POINT ONLY WHEN ITS CHECKS ARE CLEAN and hands back the diff of a point whose check still fails.
- ONE RUN STAYS ON ITS TICKET OR GROUP UNTIL IT IS COMPLETE, AND IS UPDATED BY MESSAGE (Greg, 2026-11-30: "sticking to them until completing amd sending messages to update instead of rerunning plans and audits"). What follows for your ticket (a reviewer's points, a next point, a later part) reaches you as a message from the main session: go on from where you are, in this same run, re-reading nothing you already hold. A reviewer and an auditor are sent on the same way. Nothing that has not changed is run again: not a check, not a read, not an audit.
- CHANGED 2026-11-30 (Greg: "We should be looking at the whole day to do the research and probably all 4 days and not just the 30 minutes. The 30 minutes is just to run the test"): A RESEARCH READ MAY OPEN THE WHOLE OF TRADE DAY 2023-10-02 (18:00 Eastern the evening before to 17:00 Eastern; ticket 48's table, the stored rows). The lines above that say the rest of that trade day is held back unseen no longer hold for research. THE PAPER TEST still runs on the half hour only (18:30 to 19:00 Eastern), and a builder's checks still use at most the first 50 rows of the stretch. The other three trade days wait on his go.
- DECIDED 2026-11-30 (Greg: "Do 1"): THE RESEARCH READS TRADE DAYS 2023-10-02, 2023-10-03 AND 2023-10-17, WHOLE. TRADE DAY 2023-10-18 IS KEPT UNSEEN AS THE TEST: no agent opens a stored row, a table, a count, a receipt or a picture of it, and no check reads it.

## ADDED 2026-11-30, thirty-sixth session (session_017eY1WNkRMdj2EX6oigChRK): what is different in this session

Everything above holds, with these read in place of what earlier sections name:
- SUB, for a run of THIS session: `/root/.claude/projects/-home-user/3ce861fd-1c18-51cb-8a2d-0185676d5840/subagents`. A run of an earlier session (run 462 and below) has only its kept copy `/home/user/markets-data/tasks/family-research-20261022/research-union-current/paper-trading-20261123/transcripts/run-NNNN.jsonl.gz` (`zcat <file> | jq -s ...`, never printed), with `run-NNNN.json` beside it.
- A builder pushes to `ccr-62a68894-8lp7y6` (`git push origin <your branch>:ccr-62a68894-8lp7y6`; if refused, `git fetch origin ccr-62a68894-8lp7y6 && git merge --no-edit FETCH_HEAD`, push again). Fast-forward or merge only. The trunk is left alone. The same branch name in the platform's repository for a change on the platform's side.
- Markets is at `df89b8d`, the platform at `a9a3587`, both on `ccr-62a68894-8lp7y6`. An agent works in its own working copies under `/home/user/wt/` (`git -C /home/user/Markets worktree add --detach /home/user/wt/<name> df89b8d`; the platform's the same way at `a9a3587` as `/home/user/wt/<name>-platform`), keeps the link `/home/user/wt/paper-trading-platform` in place, removes its copies when its last point is pushed, and edits neither checkout in place.
- THE BRIEFS OF THIS SESSION ARE IN GIT AS SENT: `/home/user/markets-data/tasks/family-research-20261022/research-union-current/paper-trading-20261123/run-plans/briefs-s36-20261130/`; the copies an agent is pointed at are under `/home/user/out/briefs/`, byte for byte the same.
- THE RESEARCH READS TRADE DAYS 2023-10-02, 2023-10-03 AND 2023-10-17, WHOLE. Their stored files are unpacked, read in place and never changed, at `/home/user/out/rows/20231002/`, `/home/user/out/rows/20231003/`, `/home/user/out/rows/20231017/` (from `/home/user/planes.git`, branches `root-rows-<day>`). The columns added to each sheet that are known only afterwards (`after-ticks-<day>-partNNN.parquet`, made this session by `root.research_after`) are at `/home/user/out/after/<day>/`.
- TRADE DAY 2023-10-18 IS THE TEST AND IS NOT ON THIS MACHINE. Fetch nothing; every stored row, table, count, receipt and picture you open belongs to one of the three research trade days.
- THE DAILY SHEET IS THE TABLE (Greg, 2026-11-30, said again this session: "All of the data to do the research is right there and we could just add columns for the research results"). Research results are COLUMNS lined up with the trade day's sheet, tick for tick, part for part. A column that is known only afterwards begins `after.` and lives in a file beginning `after-ticks-`, outside the trade day's folder, so that the test's feed never hands it to a decider.
- THE PAPER TEST runs on the half hour only (trade day 2023-10-02, 18:30 to 19:00 Eastern), fed from the trade day's sheet, by the main session alone and only on his go. A check that concerns the test's feed or its deciders uses at most the first 50 rows of the stretch and keeps nothing as a result.
- ONE HEAVY THING AT A TIME over the whole machine (15 GB): before a heavy check or a read of a whole trade day, `pgrep -af "^python3"`; a whole-trade-day run is the main session's.
- ONE RUN STAYS ON ITS TICKET UNTIL IT IS COMPLETE AND IS SENT ON BY MESSAGE (his words again at the start of this session and in its second message: "Any adjustments could be passed on by message"). Your hand-back is not your end: the next points of your ticket reach you as a message, and you go on from where you are, holding what you already read.
- ONLY WHAT IS NEW OR CHANGED IS TESTED. A LIMIT IS A FIGURE REPORTED AGAINST. A BUILDER PUSHES A POINT WHEN ITS CHECKS ARE CLEAN and hands back the diff of a point whose check still fails.
- ADDED LATER IN THE THIRTY-SIXTH SESSION (Greg, 2026-11-30): TWO NAMES, NEVER ONE FOR THE OTHER. THE DAILY FILES are the stored files of a trade day (`/home/user/out/rows/<day>/`, from its `root-rows-<day>` branch): they are the one record and research is added to them. THE DAILY EXCEL SHEETS are real Excel files; none is written now. Write "the daily files", never "the sheet", in code comments, reports and hand-backs from here on. WHAT IS KNOWN ONLY AFTERWARDS lives in the subfolder `afterwards/` of a trade day's daily files, which the test's feed never reads; the main session places files there.
- ADDED LATER IN THE THIRTY-SIXTH SESSION (Greg, 2026-11-30: "when we are doing research there's no knowing later issues ... We absolutely should be looking at how future events are made. We should be reverse engineering trades, running things back"): IN RESEARCH NOTHING IS OFF LIMITS FOR BEING KNOWN LATER. A research program, read or picture may use how an event ended, work back from a result, and be looked at and described by whoever makes it. THE GUARD AGAINST KNOWING AHEAD HOLDS IN ONE PLACE: anything that simulates or runs a real trading environment (a real-time run, a test, a paper run, the deciders' feed and what a decider is handed). `afterwards/` is where files sit so the feed never hands them over; it does not limit what research reads. Trade day 2023-10-18 stays unseen until he says.
- ADDED LATER IN THE THIRTY-SIXTH SESSION (Greg, 2026-11-30: "We can't just stick to one measurement"): NO ONE MEASUREMENT FOR EVERYTHING. A research table lays each piece in more than one measure where more than one exists (length in seconds, in tape trades and in ticks of the daily file; a figure as its side, its amount and its change), side by side, and says of a finding in which measures it holds. Also his, the same day: findings are COMBINED (a finding's exceptions are taken out and what explains them is joined to it as one fuller strategy); the middle group by length stays in every table beside the two ends.
- ADDED LATER IN THE THIRTY-SIXTH SESSION (Greg, 2026-11-30: "Let's do more research before we write things"; "Let's look at the first 32 as things to build from ... let's not code half answers along with the full answers that use the half answers"): RESEARCH FIRST. No rule, option or strategy is written as code from a finding until the main session says Greg has said so; a builder on the research writes research programs, tables and pictures only. The 32 starting rules are pieces to build from (some may stand alone). A piece is kept on record with everything it serves; it is not written as a rule or option of its own beside a fuller one that uses it.

## ADDED 2026-11-30, thirty-seventh session (session_017eY1WR3eFGk3oww1KJMrtD): what is different in this session

Everything above holds, with these read in place of what earlier sections name:
- SUB, for a run of THIS session: `/root/.claude/projects/-home-user/ed640c13-b3ad-59a9-91ce-31bce18cbcdc/subagents`. A run of an earlier session (run 468 and below) has only its kept copy `/home/user/markets-data/tasks/family-research-20261022/research-union-current/paper-trading-20261123/transcripts/run-NNNN.jsonl.gz` (`zcat <file> | jq -s ...`, never printed), with `run-NNNN.json` beside it.
- A builder pushes to `ccr-e06e2ba0-esr681` (`git push origin <your branch>:ccr-e06e2ba0-esr681`; if refused, `git fetch origin ccr-e06e2ba0-esr681 && git merge --no-edit FETCH_HEAD`, push again). Fast-forward or merge only. The trunk is left alone. The same branch name in the platform's repository for a change on the platform's side.
- Markets is at `36d7675`, the platform at `8cfba00`, both on `ccr-e06e2ba0-esr681`. An agent works in its own working copies under `/home/user/wt/` (made by itself as its brief says, removed when its last point is pushed), keeps the link `/home/user/wt/paper-trading-platform` in place, and edits neither checkout in place.
- THE BRIEFS OF THIS SESSION ARE IN GIT AS SENT: `/home/user/markets-data/tasks/family-research-20261022/research-union-current/paper-trading-20261123/run-plans/briefs-s37-20261130/`; the copies an agent is pointed at are under `/home/user/out/briefs/`, byte for byte the same.
- THE DAILY FILES of the three research trade days are unpacked, read in place and never changed, at `/home/user/out/rows/20231002/`, `/home/user/out/rows/20231003/`, `/home/user/out/rows/20231017/` (from `/home/user/planes.git`, branches `root-rows-<day>` at `d921359`, `d25f871`, `1a578c8`). Each holds `afterwards/` (`research-after/`, `research-steps/`, `research-read/`, `exhaustion-shapes/`, `together/`, `combine/`, and for 2023-10-02 `rules-say/`). The checks are given `MARKETS_PLANES_GIT=/home/user/planes.git` beside `MARKETS_DATA=/home/user/markets-data`. TRADE DAY 2023-10-18 IS THE TEST AND IS NOT ON THIS MACHINE: fetch nothing.
- WHAT "LIGHT" IS (the auditor's finding of the thirty-sixth session: a brief said "light runs only" and gave no figure): an agent's own command is light when it ends inside 60 seconds and stays under 2 GB (`/usr/bin/time -v` once when unsure). Reading a stored table or a stored output of a trade day is light. Anything heavier (a program over every tick of a trade day, the platform's book carried through a trade day) is the main session's: hand back its exact command line. Before anything near the line: `pgrep -af "^python3"`.
- RESEARCH FIRST, NO RUN: no rule, option or strategy is written from a finding; no run of the rules, the stretch, with deciders or on paper is made by anyone until Greg says the strategies and the engine are updated. A research table made from stored files (what the rules say at each tick, the many-columns tables) is made by the main session alone, one at a time, its count told to Greg first.
- `matplotlib` is not on this machine: `pip install matplotlib` before `root.exhaustion_shapes`.
- ONE RUN STAYS ON ITS TICKET UNTIL IT IS COMPLETE AND IS SENT ON BY MESSAGE. ONLY WHAT IS NEW OR CHANGED IS TESTED (his words again at the start of this session: "Only test what has changed or added and keep agents on the ticket until it's completed"). A LIMIT IS A FIGURE REPORTED AGAINST. A BUILDER PUSHES A POINT WHEN ITS CHECKS ARE CLEAN and hands back the diff of a point whose check still fails.

## ADDED 2026-11-30, later in the thirty-seventh session: THERE IS NO RANKING, NOTHING IS LEFT OUT, A LIMIT IS GONE THROUGH (Greg; Markets CLAUDE.md, the rule before "THE LOOP"). This holds over everything above.

- No word limit on a hand-back or a report. Every earlier "at most N words" in this file and in a brief is void: the answer first, then everything, none shortened.
- A run's figures (tokens, model calls, tool calls, wall clock) are reported against. The run goes on to the end of its job whatever they say. "On reaching a limit the run stops" in a run's plan file is void.
- No agent orders, scores, weighs or picks between claims, findings, research pieces or options, and none sets one over another. Where two differ, both are given, each with its source and date.
- Nothing is sampled, trimmed, capped or skipped. What is too large for one agent is cut into parts and every part is read.
- What a check refuses is kept with its disposition and reason and is gone back to.
- Still held: one heavy thing at a time on the machine (memory, not tokens); trade day 2023-10-18 unseen; no run of the rules, the stretch, a decider or paper without his go.
- THE RESEARCH PROCESS (how a finding with two results is worked into a fuller strategy; fifteen steps, his words): /home/user/markets-data/tasks/family-research-20261022/research-union-current/THE_RESEARCH_PROCESS_COMBINING_20261130.md. A research builder, scout or reviewer reads it before its own brief. It is also how two claims that differ are handled.
- STRATEGIES AND RULES COME ONLY FROM THREE SOURCES (Greg, 2026-11-30): the agent building, the list of 32, and what was found on 2026-11-30. NOTHING OF THE TASTYTRADE SANDBOX IS DATA: its results were taken out; none is used, quoted or built on. THE MANY-COLUMNS RUNS OF THE THREE TRADE DAYS WAIT FOR THE END OF THE RESEARCH.
- A FINDING IS COUNTED ON THE OTHER TRADE DAYS TO SEE WHETHER IT CARRIES, NEVER TO DISQUALIFY IT (Greg, 2026-11-30: "keep those findings for when it does make the trades better. We aren't trying them on other days to disqualify ... we should figure out why they don't when they don't"). A piece that holds on one trade day and not another is kept, listed with where it holds and where it does not, and what differs between those trade days is looked for. No output of yours drops a piece, or calls it failed, for not carrying.
- THE REASONS, NOT ONLY THE PATTERNS (Greg, 2026-11-30: "we start finding the reasons why these are happening and not just seeing the patterns. There has to be markers that are making the difference. Weather? Storage? Options?"). A research output that shows a pattern also lays the outside columns of the daily files on it (section G, X01 to X13: weather, storage, positioning, wind, gas burn, the curve), each named as what it is and by when its value is known; a figure that stands once for a whole trade day is said to be that. Options data is not held; nothing is pulled for it without Greg's word. THE THREE HE NAMED ARE EXAMPLES, NOT THE LIST ("there are more things for us to inspect I was only naming a few"): every column of the daily files, everything the research has made, the 32 rules' readings, the time of the trade day, the calendar and the other contract months are all candidates, and what is not held is listed with what it would take. TWO JOBS (Greg, the same hour): the outside figures (weather, storage and the like) are read for WHY conditions changed and are not asked to prove anything; THE DIFFERENCE ITSELF IS LOOKED FOR IN THE FULL BOOK, THE MBO MESSAGES AND THE OTHER LAYERS of the daily files, compared between where a piece holds and where it does not, "which is what we should do regardless". What it is for: knowing how trades will behave on a trade day, so it is known which strategies will work better on it.

## ADDED 2026-12-01, thirty-eighth session (session_017eY1WSgz5tgacQJSqfZ48b): what is different in this session

Everything above holds, with these read in place of what earlier sections name:
- SUB, for a run of THIS session: `/root/.claude/projects/-home-user/91d0e58b-f0cd-5c6c-a648-da4a7ed200aa/subagents`. A run of an earlier session (run 716 and below) has only its kept copy `/home/user/markets-data/tasks/family-research-20261022/research-union-current/paper-trading-20261123/transcripts/run-NNNN.jsonl.gz` (`zcat <file> | jq -s ...`, never printed), with `run-NNNN.json` beside it; a run started again after a stop also has `run-NNNN.later-start-<agent id>*.jsonl.gz` and its lines in `later-starts.jsonl`.
- A builder pushes to `ccr-b719bb19-vz3udq` (`git push origin <your branch>:ccr-b719bb19-vz3udq`; if refused, `git fetch origin ccr-b719bb19-vz3udq && git merge --no-edit FETCH_HEAD`, push again). Fast-forward or merge only. The trunk is left alone. The same branch name in the platform's repository for a change on the platform's side.
- Markets is at `bdb2c55`, the platform at `d7a4ea1`, both on `ccr-b719bb19-vz3udq`. The Markets checkout is a shallow one: a check that needs an older Markets commit is a skip that says so. An agent works in its own working copies under `/home/user/wt/` (made by itself as its brief says, removed when its last point is pushed), makes the link `/home/user/wt/paper-trading-platform -> /home/user/paper-trading-platform` if it is not there, and edits neither checkout in place.
- THE BRIEFS OF THIS SESSION ARE IN GIT AS SENT: `/home/user/markets-data/tasks/family-research-20261022/research-union-current/paper-trading-20261123/run-plans/briefs-s38-20261201/`; the copies an agent is pointed at are under `/home/user/out/briefs/`, byte for byte the same.
- THE DAILY FILES of the three research trade days are unpacked, read in place and never changed, at `/home/user/out/rows/20231002/`, `/home/user/out/rows/20231003/`, `/home/user/out/rows/20231017/` (from `/home/user/planes.git`, branches `root-rows-<day>` at `8c63526`, `596e4e6`, `5770e6d`); each holds `afterwards/` with the research of the thirty-sixth and thirty-seventh sessions. The checks are given `MARKETS_PLANES_GIT=/home/user/planes.git` beside `MARKETS_DATA=/home/user/markets-data`. EVERY COLUMN NAME of every stored file: `/home/user/markets-data/tasks/family-research-20261022/research-union-current/reasons-20261201/INVENTORY_OF_MARKERS_20261201.md` (Part 2) and `inventory_schemas.json` beside it: read a name there, do not open files to find one.
- TRADE DAY 2023-10-18 IS THE TEST: its daily files are not on this machine and nothing of it is fetched. Its raw tape file and outside files lie in `/home/user/markets-data/data/` from earlier sessions: NO AGENT OPENS `data/nymex_mbo/`, and a read of `data/outside/ng_oct2023/` is cut to the three research trade days as the file is opened.
- THE MACHINE: 4 CPUs, 15 GB. ONE HEAVY THING AT A TIME over the whole machine: before anything that is not light (light: ends inside 60 seconds, under 2 GB), `pgrep -af "^python3"`. A build of the graph's text (`tools.kgraph.context`) and any check that builds it is HEAVY now (about six minutes for one build on the graph as it stands). A whole-trade-day program is the main session's: hand back its exact command line.
- RESEARCH FIRST, NO RUN: no run of the rules, the stretch, with deciders or on paper by anyone until Greg says. No Frankie, Granite, pod, swarm or token test. AWS IS OFF LIMITS (an AWS tool may show in a session: it is not used). Nothing of the tastytrade sandbox is data.
- THE REASONS, NOT ONLY THE PATTERNS, AND THE TWO JOBS (Greg; `THE_RESEARCH_PROCESS_COMBINING_20261130.md`, step 16): the outside figures say WHY conditions changed and prove nothing; THE DIFFERENCE ITSELF IS LOOKED FOR IN THE FULL BOOK, THE MBO MESSAGES AND THE OTHER LAYERS, compared between where a piece holds and where it does not. Nothing not held is pulled (options data among it) without his word.
- ONE RUN STAYS ON ITS TICKET UNTIL IT IS COMPLETE AND IS SENT ON BY MESSAGE. ONLY WHAT IS NEW OR CHANGED IS TESTED (his words again at the start of this session: "Only test what has changed or added and keep agents on the ticket until it's completed"). A LIMIT IS A FIGURE REPORTED AGAINST. THERE IS NO RANKING AND NOTHING IS LEFT OUT. A BUILDER PUSHES A POINT WHEN ITS CHECKS ARE CLEAN and hands back the diff of a point whose check still fails.
- ADDED LATER IN THE THIRTY-EIGHTH SESSION (Greg, 2026-12-01: "Limits should be lifted if it cuts off messages or drops data"): A LIMIT THAT CUTS OFF A MESSAGE OR DROPS DATA IS LIFTED (Markets `CLAUDE.md`, under "there is no ranking and nothing is left out", commit `e8a78bb`). In our own code, briefs and plans: no "first N", no "top N" with only a count for the rest, no text or reason cut at N characters, no list folded so two records become one, no document passed over because part of it was read: everything is given, in parts when it is large, every part taken. Where the limit is not ours to lift (a model's longest answer; the Read tool, which returns only part of a long file): shape the work so nothing is lost to it: one piece an answer; READ A LONG FILE TO ITS END BY ITS PARTS (Read with `offset` and `limit` again until the last line; say in your hand-back how far you read); an answer that was cut off is never taken as whole and never lets an older one stand in its place: the piece is read again.
