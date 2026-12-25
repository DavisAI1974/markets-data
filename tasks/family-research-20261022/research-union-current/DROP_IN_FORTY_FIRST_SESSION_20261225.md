#run mattpocock-skills to stay focused and finish quickly

Forty-first session. THERE IS NO START PAGE. Markets, markets-data and paper-trading-platform are on branch `claude/laughing-cray-cy70xi`
(Markets `a46a1c1` or later; markets-data its tip; paper-trading-platform `43bd591`).

READ FIRST, IN THIS ORDER, AND NOTHING ELSE WHOLE (my rule of 2026-12-25, NOTHING IS DONE TWICE): (1) THE LEDGER,
`research-union-current/WHAT_IS_DONE_AND_IS_NOT_DONE_AGAIN.md`: what is done and is not done again, where every output is kept, the next free
run number. (2) This page. (3) Markets `CLAUDE.md`, the standing rules of the research: THE FOUR JOBS, THE TRADING PLAN FIRST, NOTHING IS DONE
TWICE, and NO HARDCODED TICK TIMES, AND NOTHING IS OBSERVATION. (4) Of `research-union-current/ALL_RESEARCH_IN_ONE_PLACE.md` (THE ONLY FILE
USED FOR RESEARCH RESULTS) only the entries of the job at hand: N-20 (with its list (e)), H-17, S-18, H-16, X-04. (5)
`root-redesign-20261116/ROOT_GAMEPLAN_DECISIONS.md`, "## Fortieth session", whole. (6) `paper-trading-20261123/tickets-44-20261124/44.md`, its
last section only ("The first lane's failures after builder 1004's fixes").

NOTHING TESTED IN THE FORTIETH SESSION IS TESTED AGAIN UNLESS IT CHANGES. Every check, reading, run and count of that session is in THE LEDGER
with the commit it was made on: it is NOT run, read or counted again. Whether something changed is read from git in one command (`git diff <the
ledger's commit>..HEAD -- <the file>`), never by doing the thing again to see; when it did change, only the changed part is done again. THAT
COVERS, AS THEY STAND: the suite's first lane and every check file reviewer 1006 ran at Markets `34b3363` (the same tree as `fe68eb3` but for
one line); `test_run_record.py` and `test_run_plan.py` on `247ba58`; the 265 correcting lines of the run record (written ONCE; never run
again); reviewers 996, 997, 1000, 1002, 1005 and 1006 and their counts; every part of auditor 998's report; scout 999's list; the price tables
from the end of the start's own event (N-20) and reviewer 1002's count of them cell for cell.

SET UP: put this session's branches on top of the branches named above. THE ONLY GIT COMMANDS THAT TOUCH A REMOTE: `git fetch -q origin <the
one named branch>` and `git push origin HEAD:<this session's branch>`; a file placed on the daily files is one new commit on a
`root-rows-<trade day>` branch pushed by its name without force. NEVER a fetch or a pull without the branch's name; NEVER
`--filter=blob:none` on markets-data. NEVER FETCH OR OPEN ANYTHING OF TRADE DAY 2023-10-18: it is the test, kept unseen. A NEW MACHINE HOLDS
NOTHING of `/home/user/out` or `/home/user/wt`: everything a session needs is on the daily files or in git (the ledger says where); give
`pip install httpx matplotlib anthropic` at the start. AWS is not available: no AWS tool is called.

THE MACHINE AND THE CHECKS (my word of 2026-12-25: "Run the small checks side by side to shorten the queue"; the ledger's line THE MACHINE'S
LOCKS, AMENDED): 15 GB of memory, 4 cores, about 6 GB of disk free at the close (read the free disk before anything that writes more than
1 GB; write nothing large). A check command whose peak was read under 2,000 MB takes NO lock and runs beside the others while 6,000 MB is
free, each with its own temporary folder, AT MOST FOUR AT ONCE (auditor 998: nine at once ran each two to three times slower). A command over
2,000 MB or never measured (`test_ingest_decisions` 2,787 MB, `test_live_platform` 3,924 MB, `test_research_ends` 5,087 MB) runs alone through
the locks. EVERY BRIEF SAYS: an agent's own script runs under `/home/user/out/bin/peak` from its first try; every check and reading command
carries `GIT_OPTIONAL_LOCKS=0` (a check's `git status` in markets-data met a commit's index lock); a long command is started in the background
and the reply ended, never a `sleep` or `until` loop; a check is never made to pass by asserting less. A TASK WIDENED MORE THAN ONCE GOES TO A
FRESH RUN WITH A SHORT BRIEF, not to the same agent by message (builder 995, sent on six times, passed three limits and re-wrote its whole
context after every wait). A BUILDER RUNS ITS WHOLE HEAVY CHECK FILE ONCE, ON ITS TIP, BEFORE IT HANDS BACK, and only the changed checks (`-k`) before each commit
(builder 993 ran its whole file nine times: 3,365 s running and about 4,264 s waiting on the lock, of 16,787 s); nothing is pushed with a
check unrun all the same. EACH USUAL COMMAND'S PEAK IS READ ONCE BEFORE THE AGENTS START, so the small ones are known to be small.
`test_run_plan.py` (468 to 1,227 s) and `test_ingest_artifacts.py` (590 to 885 s) decide when a set of checks ends: why they are slow is
not measured yet. EVERY LINE OF THE RUN RECORD IS WRITTEN WITH MARKETS AT OR AFTER `247ba58` (older code puts the old start back).

MY WORDS THAT SET THE WORK (2026-12-25): "just focus on the trades that we can already predict and get a functioning trading plan going with
the hundreds of trades that we are good with. That and finish any tickets to get the new agent plan finish so we can start trading ASAP";
"We want to know when to start a trade. That's essential ... by predict I mean when to start it, how long to hold and when to exit"; "We don't
want hardcoded tick times. The rule has always been letting the data decide that. And nothing is observation. We test everything in
papertrades and let that be the decider"; and in the fortieth session: "just make sure nothing is held back as observation for paper
trading"; "Take sandbox counts out"; "Save them as soon as the reviewer is done" (the price tables); "Go with your recommendation on the
figure rule and we can make those corrections in next session"; "if we have to carry some of the list to the next session that's fine".

WHERE IT STANDS AT THE CLOSE OF THE FORTIETH SESSION (PROVISIONAL AND GROSS; each trade day its own):
- N-20, THE PRICE TABLES FROM THE END OF THE START'S OWN EVENT, COUNTED ONLY TO ENDS THE DATA GIVES: MADE, READ AND ON THE DAILY FILES
  (`afterwards/ends-20261225/` on the three research trade days' branches; the code is Markets `a46a1c1`, `tools/decider/research_ends.py`;
  every kind of start K1 to K7, CL14 and CL17 among them; ends: the exit state, the end of the hold state, the end of the hump, the end of the
  move, the program's own end; both quotes together beside each alone; a guard that moves the starts along the tape). Reviewer 1002 counted
  every cell again from the stored rows (no cell differs) and read every column description to its end. THEY ARE NOT MADE AGAIN AND NOT
  COUNTED AGAIN. NOT YET ENTERED IN THE ONE FILE: what the tables show (N-20 (f) says where the data is); it is entered by the main session
  from the placed tables before it is used. NOT MADE OR NOT READ: the program's point 5, the cells on every start in price and in how long
  (code and checks only; ITS FULL RUN WAS NEVER MADE, unmeasured: both locks, read the free disk first), and its point 4, what CL14 and CL17
  are at their tick (made in half a minute, not yet read by a reviewer, not placed). Reviewer 1002's five wording points wait for a builder.
- H-17 (entered): "the tape's speed" of H-08, H-13, H-16 and ST-01 is THE SIZE TRADED in the last 20 seconds, not a number of trades; the
  stored figure is the line's last read of the start tick's nanosecond; a decider is handed the strict one. No figure changes.
- THE RUN RECORD: its starts are corrected (265 lines); the mended code is on the session branch.
- THE SUITE (ticket 44): first lane run, builder 1004's fixes in; SEVEN failures still stand, each named with whose it is on the ticket's
  page; the second lane (16 research check files) is NOT RUN.
- THE MARK OF THE ONE FILE (ticket 28): NOT DONE. The rule I was given for results does not hold (232 of 312 claims still pass with every
  figure changed by one). MY WORD: no result mark is written by a rule on digits; ONLY THE CLAIMS OF TRADE DAY 2023-10-18 ARE MARKED.
  Builder 995's eighteen commits are NOT on the session branch: they are kept as patches
  (`paper-trading-20261123/builder-20261124/RUN_995_b995marks_2a84c8f..59e7561.mbox`, and `LEFT_UNCOMMITTED_RUN_995_ON_59e7561.patch`).

THE ORDER OF THE WORK:
1. THE PLAN PAGE, PUT TO ME BEFORE ANY WIRING IS BUILT (one page): from the placed tables of N-20, each kind of start against each end in
   price, each trade day its own, a lean found on one trade day tried on the others, the HOLD piece of H-16 and the EXIT state of X-04 on
   CL14 and CL17 from the event's end; EVERY piece offered to the deciders, none held back as observation. Beside it THE WIRING LIST (scout
   991's report says where the code stands): the opening tick, the ticks held and the lines' signs carried to the decider; the PIECES and
   RULES registers handed to the decider at a start and during a hold; a column for the tape's speed so far at every tick (H-17: it is size
   traded; the strict one); the platform's question beyond `rule_close` and `give_back`; the state-hash fault (ticket 42); the refusal of
   2023-10-18 and the 50 rows without my go in `paper_from_rows.py`; the row feed's missing book; CL01 and CL02 cannot arm from stored rows.
   ITS FIRST STEP: the cells with a lean are the program's point 5, whose full run was never made: a reviewer reads points 4 and 5
   (Markets `7b710e4`, `a146d9e`), then that run is made once, measured, and placed beside the tables.
   Then tickets 50 and 42 on top of the platform's `43bd591` (42's real paced run, its token and the Pushover keys are mine).
2. TICKET 28, by a FRESH builder with a short brief, from the patches: the program changed to mark ONLY the test-day claims; reviewer 1000's
   points (its report's "## Hand-back 2 of 2": a table row under a head that names the day is a test-day claim, 47 and 4 claims, 30 rows more
   listed; true words in the foot; "the 18th"; an option that writes only the test-day marks; a count of standing marks no longer due);
   the checks that assert result marks exist say what is true afterwards; reviewer 1006's point on `test_ingest_artifacts.py`
   (`not r["not_reached"]`) BEFORE any mark stands; the one file read into the graph at its current commit (`read_driver plan-read`);
   `claim:7a012df4d5c8` taken out of the graph by hand (1 Claim line and 6 edge lines), `python3 -m tools.kgraph manifest`, `check`; a reviewer;
   then `mark`; the audits; the box.
3. TICKET 44: the seven failures on its page, each by whose it is; the second lane; reviewer 1005's and 1006's points for the run-record and
   ingest code (a `tie_note` carried that is no longer true; `start_taken_from` not written by `append`; `_expected_basis` and `run_lines`
   must read the same lines; the transcript check reads at a named commit); the known-at entries (NOT as builder 1004 proposed them: reviewer
   1006's groups A, B and C would hand a decider something known only later); the two-reader review; the handoff. TICKET 45: readers for
   28, 42, 44, 48 and 50 at the close.
4. N-20 (d) and (e), the pieces that read at a fixed tick read again where the data says: ST-02, then H-10, H-15, H-16, X-04, piece 20.
   OWED to the one file: the figures of `claim:a617ee7ed46b`; a count of trades in the last 20 seconds as its own piece (H-17); the 44 claims
   with a figure that is not in the one file (`builder-20261124/RUN_995_owed_to_the_one_file.jsonl`).
5. SET DOWN WHERE IT STANDS, from the ledger, after the plan: the stacking for the job DIRECTION made again (ST-07), the third piece, N-16,
   N-17, N-19; the manifest entries; the OWED tables.

PUT TO ME, EACH ONE WORD: (a) which of the claims that name trade day 2023-10-18 and still stay in a session's text are kept out (319 name
it; about 97 hold a figure with that day the only date in its sentence, 116 with other days beside it; 30 table rows more carry it without
naming it); (b) whether a task posted to a paid model by the token test's trigger is "the build" (no token budget) or keeps a bound (it is
3,000 tokens in the check and 73,554 by measure today); (c) `calc-rules_say` (114 columns) and `calc-research_together-found-on` (29): known
at the tick and beside the rows, or afterwards; (d) run 486's plan, changed three times after its run started with no limit changed: held
exactly as it is; (e) whether the Codex branch of the platform is fetched so its check can run.

TICKETS: open 28, 42, 44, 45, 48, 50. SET ASIDE on my word: 10, 17, 20 (unmarked in the fortieth session), 29, 33, 34, 35. Held: 22, 47
(last). The marks of 05, 36 and 40 stand.

HOLDS: no run of any kind without my go (no run of the rules, the stretch, the deciders, on paper). No Frankie, Granite, pod, swarm or token
test. AWS is off limits. Nothing goes to the trunk without my word. Paused by me: the loop's run, Granite and Frankie. You say when it is time
for a new chat.

STILL MINE: the skip criteria and the loop's measure; where a CL rule's words and code differ; how the decider picks; when the test on
2023-10-18 is made; ticket 42's real paced run, its token and the Pushover keys; whether more trade days are brought in.

Agent groups stay on their tickets until complete. A reader is started as the agent type `scout` and states no count. Every run is audited
before a box is marked (`python3 -m tools.kgraph.auditor_called`). Nothing of a builder's is pushed with a check unrun: EVERY check file that
names the changed program is run, `test_no_figure_cuts_a_message_in_the_graph_tools.py` among them (two builders missed it). A reviewer of a
research program checks that the labels are right, the figures are right, nothing falls away and 2023-10-18 is refused, and reads every
column description to its end. A target figure given to a builder is one the main session counted the same way the builder is asked to. Only
test what has changed or been added. A time of day is written in the record only when read from `date -u` or a commit.

Stop after reading so we can discuss. I want to make sure we stay focused and efficient
