#run mattpocock-skills to stay focused and finish quickly

Fortieth session. THERE IS NO START PAGE. Markets and markets-data are on branch `claude/sharp-franklin-ym3kc7` (Markets `2a84c8f` or later;
markets-data its tip); paper-trading-platform is unchanged on `ccr-b719bb19-vz3udq` (`65ad7b6`).

READ FIRST, IN THIS ORDER, AND NOTHING ELSE WHOLE (my rule of 2026-12-25, NOTHING IS DONE TWICE): (1) THE LEDGER,
`research-union-current/WHAT_IS_DONE_AND_IS_NOT_DONE_AGAIN.md`: what is done and is not done again, where every output is kept, the next free
run number (993). (2) This page. (3) Markets `CLAUDE.md`, the standing rules of the research: THE FOUR JOBS, THE TRADING PLAN FIRST, NOTHING
IS DONE TWICE, and the amendment of 2026-12-25 on the program's starts. (4) Of `research-union-current/ALL_RESEARCH_IN_ONE_PLACE.md` (THE ONLY
FILE USED FOR RESEARCH RESULTS) only the entries of the job at hand: S-18, N-18, N-20, H-16, ST-06 MADE AGAIN, X-04, and ST-03 OPENED with
N-19. (5) `root-redesign-20261116/ROOT_GAMEPLAN_DECISIONS.md`, "## Thirty-ninth session", only from my word "just focus on the trades that we
can already predict" to its end.

NOTHING TESTED IN THE THIRTY-NINTH SESSION IS TESTED AGAIN UNLESS IT CHANGES (my word at its close: "nothing is retested that we already
tested in this session unless it changes"). Every check, reading, run and count of that session is in THE LEDGER with the commit it was made
on: it is NOT run, read or counted again. Whether something changed is read from git in one command (`git diff <the ledger's commit>..HEAD --
<the file>`), never by doing the thing again to see; when it did change, only the changed part is done again. THAT COVERS, AS THEY STAND: the
five layers check files and `test_research_cases.py` (30 passed at Markets `c10bc3f`, the same two files as `35cfc17`); the graph's readers
(all 672 pieces loaded) and the graph's check; the START run, the layers of the historic trades, the stacking for START (made from `d7fe0a7`),
the cases, the plan tables and the price tables (all on the daily files); reviewers 920's and 992's reads and their counts; every audit of
auditor 965; scouts 967's and 991's reports. A count already in the one file (S-18, H-16, ST-06 MADE AGAIN, ST-03 OPENED) is not counted again:
new work is laid on it.

SET UP: put this session's branches on top of the branches named above. THE ONLY GIT COMMANDS THAT TOUCH A REMOTE: `git fetch -q origin <the
one named branch>` and `git push origin HEAD:<this session's branch>`; a file placed on the daily files is one new commit on a
`root-rows-<trade day>` branch pushed by its name without force, on my word of 2026-12-02 and of the thirty-ninth drop-in. NEVER a fetch or a
pull without the branch's name; NEVER `--filter=blob:none` on markets-data. NEVER FETCH OR OPEN ANYTHING OF TRADE DAY 2023-10-18: it is the
test, kept unseen. THE MACHINE: 15 GB of memory, about 250 GB of disk of which the checkouts take most (23 GB was free at the close): a command
that may peak over 4 GB runs alone under both locks (`flock /home/user/tmp-pytest/heavy.lock flock /home/user/tmp-pytest/research.lock`);
read the free disk before anything that writes more than 1 GB; commit records at once. A NEW MACHINE HOLDS NOTHING of `/home/user/out` or
`/home/user/wt`: everything a session needs is on the daily files or in git (the ledger says where). AWS is not available: no AWS tool is called.

MY WORDS THAT SET THE WORK (2026-12-25): "just focus on the trades that we can already predict and get a functioning trading plan going with
the hundreds of trades that we are good with. That and finish any tickets to get the new agent plan finish so we can start trading ASAP";
"We want to know when to start a trade. That's essential ... by predict I mean when to start it, how long to hold and when to exit"; "Yes,
use the exhaustion starts if the price table shows they carry"; "And we did new calcs that aren't based on crypto".

WHERE IT STANDS (the one file has it whole; PROVISIONAL AND GROSS; each trade day its own):
- START, IN PRICE (S-18, read by reviewer 992): THE STORED PROGRAM'S EXHAUSTION STARTS DO NOT CARRY in the program's direction: the quote leans
  AGAINST them at every fixed mark on all three trade days, and no more than after any trade hitting the same side; they are
  still a valid piece tested in paper trades (my word at the close). THE STARTS WHERE BOTH QUOTES GO WITH THE TRADE on all three trade days, up and down: the rules CL14 and CL17 (beyond every
  moved-along count, and still after overlapping fires are taken out), CL04, CL07, and the second step of a trade leg. Hump starts lean with
  the trade but hardly more than like trades. The stored best prices at a start stand BEFORE the start trade's own effect: a count is made from
  the end of the start's own event.
- START, BEFORE THE FIRST STEP (ST-06 MADE AGAIN from the mended program): about nine in ten of the exceptions of the quote's runs are moved by
  nothing laid; the picture of the first stacking stands.
- HOLD (H-16, read by reviewer 920): the line and dipole sides with the tape's speed SO FAR carry from one trade day to the others, about seven
  in ten between the short and the long third. ST-03's stored unexplained list was made with only the first twenty pieces (ST-03 OPENED; N-19).
- EXIT: X-04 as it stood; in price it is mixed on the program's starts.

MY TWO WORDS AT THE CLOSE (2026-12-25; Markets `CLAUDE.md`, the rule NO HARDCODED TICK TIMES, AND NOTHING IS OBSERVATION): "We don't want
hardcoded tick times. The rule has always been letting the data decide that. And nothing is observation. We test everything in papertrades and
let that be the decider." SO: no fixed count of ticks, tape trades or seconds is a start, a hold or an exit anywhere (the 50th to 800th tick
marks of S-18 are carried into nothing; results are counted to ends the data gives); and every piece, the program's own starts and endings
among them, is a valid piece tested in paper trades whichever way a count leans.

THE ORDER OF THE WORK:
1. N-20: (a) builder: the price tables made again FROM THE END OF THE START'S OWN EVENT AND COUNTED ONLY TO ENDS THE DATA GIVES (the exit
   state, the end of the hold state, the end of the hump, the end of the move, the program's own end; no fixed tick marks), both quotes together beside each alone,
   the three move kinds each its own table, a guard that moves the starts along the tape, a line for the humps left out (reviewer 992's five
   points; `tools/decider/research_cases.py`; a reviewer reads it; a builder's commit is made only after its checks ran clean in an earlier
   call, and a check that does not complete is a failure); (b) CL14 and CL17 as starts: what each is at its tick, how far the quote goes and
   for how long, a lean found on one trade day tried on the others; (c) on those starts the HOLD piece of H-16 and the EXIT state of X-04, in
   price from the event's end. (d) every piece that reads at a fixed tick (ST-02's 200th tick) listed and read again where the
   data says. That gives the pieces of a plan from start to exit, each counted in price, for the paper trades to decide between.
2. THE WIRING a plan needs (scout 991's report says where the code stands; nothing is built before the plan is put to me): the opening tick
   carried to the decider; the pieces' registers read at a start and during a hold; a column for the tape's speed so far; the platform's
   question. Tickets 50 and 42 (42's real paced run, its token and the Pushover keys are mine).
3. THE AGENT PLAN'S TICKETS still open (scout 967's list; do not read the ticket files again): 28 (the mark of the one file, after a reviewer
   has read Markets `4642599`), 44 and 45 (the close of the build), 20 and 23 (one word each from me), 48 as above. SET ASIDE on my word: 10,
   17, 29, 33, 34, 35. Held: 22, 47 (last).
4. SET DOWN WHERE IT STANDS, from the ledger, after the plan: the stacking for the job DIRECTION made again (ST-07), the third piece, N-16,
   N-17, N-19; the manifest entries; the OWED tables.

HOLDS: no run of any kind without my go (no run of the rules, the stretch, the deciders, on paper). No Frankie, Granite, pod, swarm or token
test. AWS is off limits. Nothing goes to the trunk without my word. Paused by me: the loop's run, Granite and Frankie. You say when it is time
for a new chat.

STILL MINE: the skip criteria and the loop's measure; where a CL rule's words and code differ; how the decider picks; when the test on
2023-10-18 is made; ticket 42's real paced run, its token and the Pushover keys; whether more trade days are brought in.

Agent groups stay on their tickets until complete and are updated by message. A reader is started as the agent type `scout` and states no
count. Every run is audited before a box is marked (`python3 -m tools.kgraph.auditor_called`). Nothing of a builder's is pushed with a check
unrun. A reviewer of a research program checks that the labels are right, the figures are right, nothing falls away and 2023-10-18 is refused.
Only test what has changed or been added. A time of day is written in the record only when read from `date -u` or a commit.
