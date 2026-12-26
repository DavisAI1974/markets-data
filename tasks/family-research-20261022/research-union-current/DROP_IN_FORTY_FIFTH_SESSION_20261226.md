#run mattpocock-skills to stay focused and finish quickly

Forty-fifth session. THERE IS NO START PAGE. Markets, markets-data and paper-trading-platform are on branch `claude/wonderful-bohr-545m2r` (Markets
`561f761` or later; markets-data its tip; paper-trading-platform `7cf28a1`). `research-union-current/` below is markets-data
`tasks/family-research-20261022/research-union-current/`.

READ FIRST, IN THIS ORDER, AND NOTHING ELSE WHOLE (my rule of 2026-12-25, NOTHING IS DONE TWICE): (1) THE LEDGER,
`research-union-current/WHAT_IS_DONE_AND_IS_NOT_DONE_AGAIN.md`, from the line "THE FORTY-FOURTH SESSION'S MACHINE IS SET UP" to its end. (2) This
page. (3) Markets `CLAUDE.md`, the standing rules of the research. (4) `research-union-current/GAMEPLAN_THE_BIGGER_SWINGS_20261226.md`, WHOLE. (5) Of
`research-union-current/ALL_RESEARCH_IN_ONE_PLACE.md` (THE ONLY FILE USED FOR RESEARCH RESULTS) only the entries of the job at hand: for job 0, BS-06,
N-23, N-24, then BS-03, BS-04, BS-05, N-21, N-22, and X-04, H-03, H-07, D-01, PT-01, PT-02 (section G holds BS-06's whole counts: read it by the cell
you need, not whole). (6) `research-union-current/root-redesign-20261116/ROOT_GAMEPLAN_DECISIONS.md`, the lines of the forty-second, forty-third and
forty-fourth sessions: HOW THIS RESEARCH IS READ and what I decided, in my words. (7)
`research-union-current/architect-options-20261226/READ-FIRST.md`, then the architect's page beside it: OPTIONS, never answers (he looked at all three
research trade days before anything was registered). (8) THE AGENT BUILD DOCUMENTS, named in the next paragraph: BEFORE ANYTHING IS BUILT.

THE AGENT BUILD DOCUMENTS ARE READ BEFORE ANYTHING IS BUILT (my word of 2026-12-26: "Make sure you have next chat read the new agent build
docks also before building anything so we stay focused"). Read them for THEIR PURPOSE AND ADVANTAGES, not their build steps ("They are
probably out of date as far as what is built but I want you to read the purpose and advantages"): Markets `tools/README_AGENT_PROGRAM.md`;
`research/kalshi/frankie_boss/CLAUDE_ARCH_PLAN_GRAPH_ENGINEERING_ADOPTION_20261123.md`; `tools/decider/programs/README.md` and
`decider_v2.md`; `tools/decider/BUILD_NOTES.md`; `tools/ratchet/programs/platform_decider.md` and `platform_exit.md`; the head words of
`tools/decider/closing_options.py`, `closing_pieces.py` and `row_deciders.py`; markets-data
`research-union-current/THE_RESEARCH_PROCESS_COMBINING_20261130.md`; `paper-trading-20261123/tickets-44-20261124/PLAN_50_THE_CLOSING_OPTIONS_20261130.md`,
`README.md`, `GROUPS.md` and `WIRING_BUILD_PLAN_20261225.md`. Say in the first message, in a few lines, what they say the build is for; then
every step is built as an option the agents pick from, never as an answer.

HOW THE RESEARCH IS READ (my words of 2026-12-26; they hold for every count and every report to me): "There is no right or wrong answers in
this portion. There is only why and how"; "we don't want to count anything 'right' or 'wrong'. We want explains it. That's it. And something
might only explain 1 of them"; start with the ones that went our way and set them aside ("we're good on those"), then stack, add and caveat
on the rest toward 10 of 10; what cannot be explained becomes the conditions not to trade in or to leave fast ("We'll figure it out when we
get to that point"); "Anything that goes further is better". A report to me says what stood and what came; it is never a verdict. THE AGENT
SYSTEM: "Nothing gets dropped or ranked in it. Everything is there to select from and they pick the best option": research gives explained
options with their conditions, each with its counts as its record, never a gate. Nothing is dropped from a picture or the data because one
graph is easy for me to read.

MY WORDS OF THE FORTY-FOURTH SESSION THAT HOLD FROM NOW: "We don't need to leave room for the bail. We want to get in as low or high as possible."
(the start AT THE LOW or the high stays; a start that waits is only laid beside it as an option). ON THE NATURAL GAS LOOK-AHEAD TIME: "we have to calc
it for nat gas. We would use the same steps though, just not with crypto"; "if you don't find it then we recalc it but disregard the earlier findings
you referenced and start fresh. Do not let your original findings influence a new calc if needed"; "In regards to the look ahead time, nothing else"
(the fresh start holds for the look-ahead time only; everything else found stands).

NOTHING TESTED IN THE FORTY-SECOND, THE FORTY-THIRD OR THE FORTY-FOURTH SESSION IS TESTED AGAIN UNLESS IT CHANGES (`git diff <the ledger's
commit>..HEAD -- <the file>`). THE SHORT RUN IS NOT MADE AGAIN. THE EXITS TABLES ARE NOT MADE AGAIN. THE TABLES OF STEP 6, PART 1, ARE NOT MADE AGAIN
(they are on the daily files, `afterwards/swing-lows/`). THE OLD HANDOFFS ARE NOT SEARCHED AGAIN FOR THE LOOK-AHEAD FIGURE (the ledger says where it
was looked for).

SET UP: put this session's branches on top of the branches named above. THE ONLY GIT COMMANDS THAT TOUCH A REMOTE: `git fetch -q origin <the one named
branch>` and `git push origin HEAD:<this session's branch>`; a file placed on the daily files is one new commit on a `root-rows-<trade day>` branch
pushed by its name without force. NEVER a fetch or a pull without the branch's name; NEVER `--filter=blob:none` on markets-data. NEVER FETCH OR OPEN
ANYTHING OF TRADE DAY 2023-10-18: it is the test, kept unseen. A NEW MACHINE HOLDS NOTHING of `/home/user/out` or `/home/user/wt`: the daily files are
unpacked again from the `root-rows-<trade day>` branches of the three research trade days (tips `14bfad7`, `99b1220`, `20a323d`; the ledger's set-up
lines say how, 1 to 3 minutes); give `pip install httpx matplotlib anthropic` at the start. A NEW MARKETS WORKING COPY IS MADE WITHOUT `artifacts/`.
AWS is not available: no AWS tool is called (one is offered by the session; it is not used).

THE MACHINE AND THE CHECKS: 16 GB of memory, 4 cores. THE LOCK RULE: a command read under 2,000 MB takes no lock and runs beside others
while 6,000 MB is free, at most four at once, each its own temporary folder; over 2,000 MB or never measured, the heavy lock (`flock
/home/user/tmp-pytest/heavy.lock`); over 4,000 MB, both (then `flock /home/user/tmp-pytest/research.lock`). MEASURED OVER 2,000 MB (the heavy
lock): `tests/root/test_swing_candidates.py` (2,236 MB), `tests/root/test_swing_rides.py` (2,696 MB). MEASURED UNDER 2,000 MB IN THE
FORTY-THIRD SESSION (no lock): `tests/root/test_swing_bails.py` (35 s, 642 MB), `python3 -m root.swing_bails` (7 s, 399 MB),
`tests/agent_program/test_exits_at_the_quote.py` (11 s, 434 MB), `tests/agent_program/test_exits_from_holds.py` (261 s, 418 MB; it unpacks
12 GB onto the disk); AND IN THE FORTY-FOURTH (no lock): `tests/root/test_swing_lows.py` (18 to 24 s, 1,209 MB at most; `RESEARCH_DAY=<trade day
without dashes>`), `python3 -m root.swing_lows` (6 to 7 s, 566 MB at most). THE FILES MEASURED OVER 4,000 MB are as the forty-second session's page lists them. EVERY BRIEF SAYS: an agent's own
script runs under `/home/user/out/bin/peak`, a short inline read too; no `sleep`; a long command is started in the background and the reply
ended; a background command's output file is not read before its completion notice; an agent's own new script is "never measured" and takes
the heavy lock the first time; a check's exit code is read from the check's own command, never through a pipe; an edit and a check are never
chained in one command; a commit only after its check ended green in an EARLIER call; a check is never made to pass by asserting less;
`export GIT_OPTIONAL_LOCKS=0` is the FIRST LINE of every command, a plain read too; a check that takes the heavy lock and a script beside it
are both started in the background; a review that cites a file it saw only in part says which lines it saw; AND WHAT THE FORTY-THIRD AND
FORTY-FOURTH SESSIONS' AUDITS SAY THE NEXT BRIEFS CARRY (the common head `paper-trading-20261123/run-plans/briefs-s44-20261226/head.md` holds the
forty-third's; the ledger's closing line holds the forty-fourth's six). A LONG JOB IS SEVERAL SHORT RUNS. A RUN WHOSE TRANSCRIPT IS KEPT IS
NOT RESUMED: a mend after its read is a NEW run with its own plan. A PLAN'S TOKEN LIMIT IS ON THE TRANSCRIPT'S SUM. NEVER MORE THAN FOUR
AGENTS AT ONCE. A plan and a brief are committed before an agent starts. The next free run number is in the ledger's closing line (1048 at
this page's writing). THE NEXT AUDIT IS A NEW AUDITOR RUN.

HOLDS: no run of any kind without my go; each paper run under a go file of its own that holds my words; before each run say how many trades
it will make a line for. No Frankie, Granite, pod, swarm or token test. AWS is off limits. Nothing goes to the trunk without my word. STILL
MINE: the skip criteria and the loop's measure; where a CL rule's words and code differ; how the decider picks; when the test on 2023-10-18
is made; ticket 42's real paced run, its token and the Pushover keys; whether more trade days are brought in. You say when it is time for a
new chat.

WHERE IT STANDS AT THE CLOSE OF THE FORTY-FOURTH SESSION (PROVISIONAL AND GROSS; each trade day and each way its own; price is the trade prints and,
beside them, the settled quote; the dipole is the stored 60-second line and the exhaustion the stored 20-second line; NO FEE, FILL OR COST IS IN ANY
RESEARCH FIGURE):
- THE BIGGER SWINGS, STEPS 1 TO 5 AND STEP 6, PART 1, ARE BUILT, CHECKED ON THE REAL TAPE, READ BY REVIEWERS, PLACED ON THE DAILY FILES AND ENTERED
  (BS-01, BS-02b, BS-03, BS-04, BS-05, BS-06). STEP 6, PART 1 (`root/swing_lows.py`; `afterwards/swing-lows/`): one line for every low (every "a new
  price" candidate), read from print to print and at the settled quote (the last row of an exchange event), with the level at the end of the low's own
  event, four starts (at the low; the first print above; a higher low; back over after a break) and two bails each (the print bail, the quote bail),
  EVERY ONE AN OPTION with its record, and the families the lines stand in. IT IS NOT A PIECE: nothing is registered from it.
- WHAT STOOD IN IT (BS-06; counted by the program and again by its check): AT THE LOW, from print to print, more lows went one and two steps than a
  price with no lean gives on all six cells; AT THE SETTLED QUOTE, where the bid still stood at the low, fewer did at every distance on all six (the
  bid is gone before it has risen a step more often than not). WHERE THE LEVEL STILL STOOD when the low's event ended, more lows printed 1 to 10 steps
  above than a price with no lean gives on all six; where it was gone, fewer on nearly all. THE STARTS THAT WAIT went one and two steps at the settled
  quote on more starts than a price with no lean gives on all six, by lows and counted once; at 20 steps the cells differ, and the two cells against
  the trade day's own net way (2023-10-02 up, 2023-10-03 down) stand under it in 15 and 16 of sixteen records. ONE PRINT IS THE START OF UP TO 34 LOWS
  for `higher` and `back`, so every record is laid by lows and counted once. STILL TO BE EXPLAINED: N-23.
- THE ARCHITECT'S PAGE, FIGURES AND TABLES are kept as given in `architect-options-20261226/`. His print-to-print tables are equal to ours; his
  settled moment is the NEXT event's end, ours the start print's OWN event's end. His R1 to R9 (a whole trade day in a paper run) and M1 (what
  "unseen" covers) are not taken up.
- THE NATURAL GAS LOOK-AHEAD TIME IS NOT IN GIT AND IS NOT APPLIED ANYWHERE (N-24): the old handoffs and ChatGPT's branches were searched; its redo of
  2026-08-16 is found, its result is not. BY MY WORD IT IS COUNTED FRESH on natural gas, same steps as the crypto work, at the tick, from nothing. Not
  built: its design is put to me first.
- STILL OWED FROM BEFORE: the first looks of BS-04 and BS-05 and the steps of the way in made again by a checked program (N-21 (g)); the hold reading
  of the older natural gas work (the 20-second line after a flip, persistent or a fast collapse) made on our trade days (N-23 (g)); N-21 (a), the
  known-at entry of `calc-research_columns.humps_begun_between_ticks`, before any run.

THE WORK, IN ORDER:
0. THE DESIGN, PUT TO ME BEFORE ANYTHING IS BUILT (RAISE THE THINKING: the main session said this is where). (a) STEP 6, PART 2: the start piece and
   the exit piece for paper trades, on BS-06's table: which starts and bails are registered as options (the start at the low stays); how the way out
   when right (X-04's exit state, BS-04's ride exit) is joined to each bail as one way out, each trade its own line, in steps at the settled quote;
   whether a piece's record counts lows or distinct starts, and what a paper run sends when several lows share one print; which figure a result is
   read by. Each claim registered with its mechanism before any paper result is seen; each an option the deciders pick from. (b) THE NATURAL GAS
   LOOK-AHEAD TIME, COUNTED FRESH (N-24): which readings are set against price (the book's lean at the best quote and deeper, the 20-second and the
   60-second lines, each its own), what price's next move is read by, each event its own, each trade day and way its own, and whether it comes before
   (a) or beside it. NO EARLIER FIGURE IS CARRIED INTO IT.
1. BEFORE THE NEXT RUN, A BUILDER'S (short runs): N-21 (a), the known-at entry; the stored program's own starts and their other side laid
   (`row_deciders.PROGRAM_NOT_LAID`); the four journal rows "not scored: the feed lacks t.exhaustion"; reviewer 1027's open points.
2. THE NEXT RUNS, EACH ON A GO FILE OF ITS OWN WITH MY WORDS (a whole trade day does not fit as built: the architect's R1 to R9 are the options; what
   has to change is put to me before anything is built).
3. TICKET 28 TO ITS BOX (the new entries PT-01, PT-02, BS-01 to BS-06, N-21 to N-24 read into the graph; the thrown-out claims; the auditor's rows).
4. TICKET 44'S LEFTOVERS, THE PACKET MEND'S LEFTOVERS, tickets 50, 42, 45, 48 as the ledger has them.
LATER, NAMED IN N-21, N-22 AND N-23 AND NOT STARTED: the book at the low and the MBO messages of the break (the size pulled against the size added);
the facts layers, the deeper book and the outside figures laid on the candidates; the flow over 300 seconds beside the 60-second line; what a decider
can know at the tick of which way the trade day is going.

PUT TO ME AND NOT YET ANSWERED: (1) which figure a paper result is read by: the order's two fills, the laid lines at the quote, the print or the
settled quote (BS-06 shows the print and the settled quote give two different records of one start); (2) may the trade-count calculation for trade day
2023-10-17 be made as the runner stands, with the ticks of 2023-10-18 loaded into memory and kept out; (3) whether run 244's repeated revisions stay
in the graph; (4) the program's ending by its own 30-second wait offered as an exit piece; (5) the 8,448 columns known at a tick but stored under
`afterwards/`: when they are taken up; (6) the architect's M1 and R1 to R9.

Stop after reading so we can discuss. I want to make sure we stay focused and efficient. The first job is design: if my thinking is not already
turned up when you stop, tell me to turn it up before you put the design to me.
