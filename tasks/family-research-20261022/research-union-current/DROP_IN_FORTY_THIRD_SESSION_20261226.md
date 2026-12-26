#run mattpocock-skills to stay focused and finish quickly

Forty-third session. THERE IS NO START PAGE. Markets, markets-data and paper-trading-platform are on branch `claude/funny-shannon-tkgnde`
(Markets `c8800f4` or later; markets-data its tip; paper-trading-platform `7cf28a1`). `research-union-current/` below is markets-data
`tasks/family-research-20261022/research-union-current/`.

READ FIRST, IN THIS ORDER, AND NOTHING ELSE WHOLE (my rule of 2026-12-25, NOTHING IS DONE TWICE): (1) THE LEDGER,
`research-union-current/WHAT_IS_DONE_AND_IS_NOT_DONE_AGAIN.md`, from the line "THE FORTY-SECOND SESSION'S MACHINE IS SET UP" to its end (every
check of the forty-second session with its commit, where every output is kept, what the audits say the next briefs carry). (2) This page.
(3) Markets `CLAUDE.md`, the standing rules of the research. (4) `research-union-current/GAMEPLAN_THE_BIGGER_SWINGS_20261226.md`, WHOLE: my
words, my answers, the steps, WHERE WE BAIL. (5) Of `research-union-current/ALL_RESEARCH_IN_ONE_PLACE.md` (THE ONLY FILE USED FOR RESEARCH
RESULTS) only the entries of the job at hand: for job 0, BS-01, BS-02b, BS-03, BS-04, N-21, and H-03, H-07, X-04, D-01, PT-01. (6)
`research-union-current/root-redesign-20261116/ROOT_GAMEPLAN_DECISIONS.md`, the lines of the forty-second session (its last fifteen lines):
HOW THIS RESEARCH IS READ, in my words. (7) THE AGENT BUILD DOCUMENTS, named in the next paragraph: BEFORE ANYTHING IS BUILT.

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

NOTHING TESTED IN THE FORTY-SECOND SESSION IS TESTED AGAIN UNLESS IT CHANGES (`git diff <the ledger's commit>..HEAD -- <the file>`). THE SHORT
RUN IS NOT MADE AGAIN.

SET UP: put this session's branches on top of the branches named above. THE ONLY GIT COMMANDS THAT TOUCH A REMOTE: `git fetch -q origin <the
one named branch>` and `git push origin HEAD:<this session's branch>`; a file placed on the daily files is one new commit on a
`root-rows-<trade day>` branch pushed by its name without force. NEVER a fetch or a pull without the branch's name; NEVER
`--filter=blob:none` on markets-data. NEVER FETCH OR OPEN ANYTHING OF TRADE DAY 2023-10-18: it is the test, kept unseen. A NEW MACHINE HOLDS
NOTHING of `/home/user/out` or `/home/user/wt`: the daily files are unpacked again from the `root-rows-<trade day>` branches of the three
research trade days (tips `1e0ce88`, `69bb5a3`, `1cd0887`; the ledger's set-up line says how, 3 minutes); give `pip install httpx matplotlib
anthropic` at the start. A NEW MARKETS WORKING COPY IS MADE WITHOUT `artifacts/`. AWS is not available: no AWS tool is called (one is offered
by the session; it is not used).

THE MACHINE AND THE CHECKS: 16 GB of memory, 4 cores. THE LOCK RULE: a command read under 2,000 MB takes no lock and runs beside others
while 6,000 MB is free, at most four at once, each its own temporary folder; over 2,000 MB or never measured, the heavy lock (`flock
/home/user/tmp-pytest/heavy.lock`); over 4,000 MB, both (then `flock /home/user/tmp-pytest/research.lock`). MEASURED OVER 2,000 MB IN THE
FORTY-SECOND SESSION (the heavy lock): `tests/root/test_swing_candidates.py` (2,236 MB), `tests/root/test_swing_rides.py` (2,696 MB). THE
FILES MEASURED OVER 4,000 MB are as the forty-second session's page lists them. EVERY BRIEF SAYS: an agent's own script runs under
`/home/user/out/bin/peak`, a short inline read too; every command carries `GIT_OPTIONAL_LOCKS=0`; no `sleep`; a long command is started in
the background and the reply ended; a background command's output file is not read before its completion notice; an agent's own new script
is "never measured" and takes the heavy lock the first time; a check's exit code is read from the check's own command, never through a pipe;
an edit and a check are never chained in one command; a commit only after its check ended green in an EARLIER call; a check is never made to
pass by asserting less; `export GIT_OPTIONAL_LOCKS=0` is the FIRST LINE of every command, a plain read too; a check that takes the heavy lock and
a script beside it are both started in the background; a review that cites a file it saw only in part says which lines it saw. A LONG JOB IS SEVERAL SHORT RUNS. A PLAN'S TOKEN LIMIT IS ON THE TRANSCRIPT'S SUM. NEVER MORE THAN FOUR AGENTS AT
ONCE. A plan and a brief are committed before an agent starts. The next free run number is in the ledger's closing line (1040 at this page's
writing). THE NEXT AUDIT IS A NEW AUDITOR RUN.

HOLDS: no run of any kind without my go; each paper run under a go file of its own that holds my words; before each run say how many trades
it will make a line for. No Frankie, Granite, pod, swarm or token test. AWS is off limits. Nothing goes to the trunk without my word. STILL
MINE: the skip criteria and the loop's measure; where a CL rule's words and code differ; how the decider picks; when the test on 2023-10-18
is made; ticket 42's real paced run, its token and the Pushover keys; whether more trade days are brought in. You say when it is time for a
new chat.

WHERE IT STANDS AT THE CLOSE OF THE FORTY-SECOND SESSION (PROVISIONAL AND GROSS; each trade day and each way its own; price is the trade
prints; the dipole is the stored 60-second line and the exhaustion the stored 20-second line):
- THE BIGGER SWINGS, STEPS 1 TO 4, ARE BUILT, CHECKED ON THE REAL TAPE, READ BY REVIEWERS, PLACED ON THE DAILY FILES AND ENTERED. Step 1
  (BS-01): price's own swings, no fixed size (`root/price_swings.py`; `afterwards/price-swings/`). Step 2 (BS-02b): where the two lines stood
  at every turn and what came every time a line came over (`root/swing_turns.py`; `afterwards/swing-turns/`). Step 3 (BS-03): every candidate
  for a turn with everything that stood at its tick, 703 columns, beside how far price then went (`root/swing_candidates.py`;
  `afterwards/swing-candidates/`). Step 4 (BS-04): every print at a new price through each swing's whole life, on the way up and on the way
  back (`root/swing_rides.py`; `afterwards/swing-rides/`; what stood at each print is step 3's line of the same print, joined).
- WHAT STOOD, FROM THE FIRST LOOKS (scratch counts, marked so in the entries; made again by a checked program before a piece is registered):
  whether price comes away from a candidate at all leans with the size at the best quote under it and with a fast way in, on all three trade
  days; HOW FAR it then goes, nothing laid yet speaks to. A new high made while both lines are still against the ride is seldom the peak
  (0 to 24 in 1,000); on the way back a new high is still to come more often where the 20-second line is still with the ride (57 to 68 in 100
  against 32 to 43) and where price is back half or less of the way up (67 to 76 against 28 to 39). STILL TO BE EXPLAINED: entry N-21.
- OWED BY A BUILDER BEFORE ANY RUN (N-21 (a)): the known-at table places `calc-research_columns.humps_begun_between_ticks` at the tick; its
  writer fills it only when the next row arrives. Its own afterwards entry, and a look at whether it reaches a decider's packet.
- THE EXITS FROM THE KEPT JOURNAL (job 1): `tools/decider/exits_from_holds.py` is built and read (builder 1034, reviewer 1035: nothing that
  must be mended); PT-02 IS NOT ENTERED: reviewer 1035's points 5a to 5j come first (the ledger's line), its outputs are made again in 94 s.

THE WORK, IN ORDER:
0. THE BIGGER SWINGS, STEP 5: THE WAY OUT WHEN WRONG (my word of 2026-12-26: "Go ahead with step 5"; the session was ended before it was
   begun, on my word that that was fine). The gameplan's "Where we bail" is the rule: BAIL 1 the low breaks; BAIL 2 the low breaks AND the
   sellers are back (price below the low while the 20-second line is on the sellers' side and the dipole has not come over): THIS ONE
   CLOSES; BAIL 3 a second lower low (broke the low, bounced, broke the new low too): THE BACKSTOP; all three written down on every trade; a
   dip that stays above the low is never a bail; no fixed number of ticks or seconds. THE COUNT THAT SETTLES IT: for every swing of step 1,
   how far price dipped after the entry before it went on, and what the lines did in that dip; beside it the same for the lows that failed.
   THE DESIGN THE FORTY-SECOND SESSION REACHED AND DID NOT BUILD (the main session's, mine to correct): ONE LINE FOR EVERY CANDIDATE OF STEP
   3'S TABLE, line for line (both kinds: "a new price", the low itself; "a line came over", a little after the low), the entry at the
   candidate, THE LOW WE BOUGHT its `low_price` (known at the entry). For each of the three bails: whether it fired before the trade day
   ended, where (the print, or the read of trades leaving for bail 2), the price steps from the entry there, the best bid and ask on the row
   that stood, the best and the worst print before it; for bails 2 and 3 what waiting past bail 1 cost or gave (the steps past bail 1; the
   best print between bail 1 and this bail, or to the trade day's end where it never fired); each line as it stood at bail 1; where the
   trade stood at the trade day's end. The state for bail 2 is read at every place on the tape (prints and reads of trades leaving, in the
   order `root.swing_turns.by_tape_place` gives). Everything of a bail is known at the bail's own tick; the table lies in `afterwards/`
   (`afterwards/swing-bails/`). A check on the real tape by a second method (a plain walk), shown red once; a reviewer's read before it is
   placed; then entry BS-05. READ MY WAY: which bail keeps which trades and which lets them go is said as what stood and what came.
   THEN STEP 6 ONLY ON MY WORD: a start piece and an exit piece for paper trades, their claims registered before any result is seen.
1. THE EXITS, FROM THE KEPT JOURNAL: the second short builder run for PT-02 (reviewer 1035's points 5a to 5j), its outputs placed in
   markets-data, PT-02 entered with its cautions.
2. BEFORE THE NEXT RUN, A BUILDER'S (short runs): N-21 (a), the known-at entry; the stored program's own starts and their other side laid
   (`row_deciders.PROGRAM_NOT_LAID`); the four journal rows "not scored: the feed lacks t.exhaustion"; reviewer 1027's open points.
3. THE NEXT RUNS, EACH ON A GO FILE OF ITS OWN WITH MY WORDS, as the forty-second session's page has them (a whole trade day does not fit as
   built: what has to change is put to me with the figures before anything is built).
4. TICKET 28 TO ITS BOX (the new entries PT-01, BS-01 to BS-04 and N-21 read into the graph; the thrown-out claims; the auditor's rows).
5. TICKET 44'S LEFTOVERS, THE PACKET MEND'S LEFTOVERS, tickets 50, 42, 45, 48 as the ledger has them.
LATER, NAMED IN N-21 AND NOT STARTED: the facts layers, the deeper book and the outside figures laid on the candidates; the flow over 300
seconds beside the 60-second line ("You can try for #2").

PUT TO ME AND NOT YET ANSWERED (from the forty-second session's page; none was taken up): (1) which figure a paper result is read by: the
order's two fills or the laid lines at the quote; (2) may the trade-count calculation for trade day 2023-10-17 be made as the runner stands,
with the ticks of 2023-10-18 loaded into memory and kept out; (3) whether run 244's repeated revisions stay in the graph; (4) the program's
ending by its own 30-second wait offered as an exit piece; (5) the 8,448 columns known at a tick but stored under `afterwards/`: when they
are taken up.

Stop after reading so we can discuss. I want to make sure we stay focused and efficient
