#run mattpocock-skills to stay focused and finish quickly

Forty-fourth session. THERE IS NO START PAGE. Markets, markets-data and paper-trading-platform are on branch `claude/gracious-mayer-henggx`
(Markets `e35bca1` or later; markets-data its tip; paper-trading-platform `7cf28a1`). `research-union-current/` below is markets-data
`tasks/family-research-20261022/research-union-current/`.

READ FIRST, IN THIS ORDER, AND NOTHING ELSE WHOLE (my rule of 2026-12-25, NOTHING IS DONE TWICE): (1) THE LEDGER,
`research-union-current/WHAT_IS_DONE_AND_IS_NOT_DONE_AGAIN.md`, from the line "THE FORTY-THIRD SESSION'S MACHINE IS SET UP" to its end (every
check of the forty-third session with its commit, where every output is kept, what the audit says the next briefs carry). (2) This page.
(3) Markets `CLAUDE.md`, the standing rules of the research. (4) `research-union-current/GAMEPLAN_THE_BIGGER_SWINGS_20261226.md`, WHOLE: my
words, my answers, the steps, WHERE WE BAIL. (5) Of `research-union-current/ALL_RESEARCH_IN_ONE_PLACE.md` (THE ONLY FILE USED FOR RESEARCH
RESULTS) only the entries of the job at hand: for job 0, BS-03, BS-04, BS-05, N-21, N-22, and H-03, H-07, X-04, D-01, PT-01, PT-02. (6)
`research-union-current/root-redesign-20261116/ROOT_GAMEPLAN_DECISIONS.md`, the lines of the forty-second and forty-third sessions: HOW THIS
RESEARCH IS READ, in my words. (7) `research-union-current/PAGE_FOR_THE_ARCHITECT_20261226.md` and, if I paste it, what the architect
answered: OPTIONS, never answers. (8) THE AGENT BUILD DOCUMENTS, named in the next paragraph: BEFORE ANYTHING IS BUILT.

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

NOTHING TESTED IN THE FORTY-SECOND OR THE FORTY-THIRD SESSION IS TESTED AGAIN UNLESS IT CHANGES (`git diff <the ledger's commit>..HEAD -- <the
file>`). THE SHORT RUN IS NOT MADE AGAIN. THE EXITS TABLES ARE NOT MADE AGAIN (they are beside the kept run, `readings-s43/`).

SET UP: put this session's branches on top of the branches named above. THE ONLY GIT COMMANDS THAT TOUCH A REMOTE: `git fetch -q origin <the
one named branch>` and `git push origin HEAD:<this session's branch>`; a file placed on the daily files is one new commit on a
`root-rows-<trade day>` branch pushed by its name without force. NEVER a fetch or a pull without the branch's name; NEVER
`--filter=blob:none` on markets-data. NEVER FETCH OR OPEN ANYTHING OF TRADE DAY 2023-10-18: it is the test, kept unseen. A NEW MACHINE HOLDS
NOTHING of `/home/user/out` or `/home/user/wt`: the daily files are unpacked again from the `root-rows-<trade day>` branches of the three
research trade days (tips `403cea2`, `13545e0`, `ccea3b7`; the ledger's set-up lines say how, 1 to 3 minutes); give `pip install httpx
matplotlib anthropic` at the start. A NEW MARKETS WORKING COPY IS MADE WITHOUT `artifacts/`. AWS is not available: no AWS tool is called (one
is offered by the session; it is not used).

THE MACHINE AND THE CHECKS: 16 GB of memory, 4 cores. THE LOCK RULE: a command read under 2,000 MB takes no lock and runs beside others
while 6,000 MB is free, at most four at once, each its own temporary folder; over 2,000 MB or never measured, the heavy lock (`flock
/home/user/tmp-pytest/heavy.lock`); over 4,000 MB, both (then `flock /home/user/tmp-pytest/research.lock`). MEASURED OVER 2,000 MB (the heavy
lock): `tests/root/test_swing_candidates.py` (2,236 MB), `tests/root/test_swing_rides.py` (2,696 MB). MEASURED UNDER 2,000 MB IN THE
FORTY-THIRD SESSION (no lock): `tests/root/test_swing_bails.py` (35 s, 642 MB), `python3 -m root.swing_bails` (7 s, 399 MB),
`tests/agent_program/test_exits_at_the_quote.py` (11 s, 434 MB), `tests/agent_program/test_exits_from_holds.py` (261 s, 418 MB; it unpacks
12 GB onto the disk). THE FILES MEASURED OVER 4,000 MB are as the forty-second session's page lists them. EVERY BRIEF SAYS: an agent's own
script runs under `/home/user/out/bin/peak`, a short inline read too; no `sleep`; a long command is started in the background and the reply
ended; a background command's output file is not read before its completion notice; an agent's own new script is "never measured" and takes
the heavy lock the first time; a check's exit code is read from the check's own command, never through a pipe; an edit and a check are never
chained in one command; a commit only after its check ended green in an EARLIER call; a check is never made to pass by asserting less;
`export GIT_OPTIONAL_LOCKS=0` is the FIRST LINE of every command, a plain read too; a check that takes the heavy lock and a script beside it
are both started in the background; a review that cites a file it saw only in part says which lines it saw; AND WHAT THE FORTY-THIRD
SESSION'S AUDIT SAYS THE NEXT BRIEFS CARRY (the ledger's closing line). A LONG JOB IS SEVERAL SHORT RUNS. A RUN WHOSE TRANSCRIPT IS KEPT IS
NOT RESUMED: a mend after its read is a NEW run with its own plan. A PLAN'S TOKEN LIMIT IS ON THE TRANSCRIPT'S SUM. NEVER MORE THAN FOUR
AGENTS AT ONCE. A plan and a brief are committed before an agent starts. The next free run number is in the ledger's closing line (1045 at
this page's writing). THE NEXT AUDIT IS A NEW AUDITOR RUN.

HOLDS: no run of any kind without my go; each paper run under a go file of its own that holds my words; before each run say how many trades
it will make a line for. No Frankie, Granite, pod, swarm or token test. AWS is off limits. Nothing goes to the trunk without my word. STILL
MINE: the skip criteria and the loop's measure; where a CL rule's words and code differ; how the decider picks; when the test on 2023-10-18
is made; ticket 42's real paced run, its token and the Pushover keys; whether more trade days are brought in. You say when it is time for a
new chat.

WHERE IT STANDS AT THE CLOSE OF THE FORTY-THIRD SESSION (PROVISIONAL AND GROSS; each trade day and each way its own; price is the trade
prints; the dipole is the stored 60-second line and the exhaustion the stored 20-second line; NO FEE, FILL OR COST IS IN ANY RESEARCH FIGURE:
looked for on my word of 2026-12-26 and none found):
- THE BIGGER SWINGS, STEPS 1 TO 5, ARE BUILT, CHECKED ON THE REAL TAPE, READ BY REVIEWERS, PLACED ON THE DAILY FILES AND ENTERED (BS-01,
  BS-02b, BS-03, BS-04, BS-05). STEP 5 (`root/swing_bails.py`; `afterwards/swing-bails/`): on every candidate of step 3, where each of three
  bails would have closed its trade, what stood there, the quote beside it and what came; the three bails are three OPTIONS, each with its
  record.
- WHAT STOOD IN STEP 5 (BS-05; the receipt's counts are checked, the first look's are scratch and marked so): almost every low is broken
  before the trade day ends (96 to 99 in 100), often long after price had gone the trade's way; at a new price the low is the entry, so the
  break is one step against; the sellers are back at the break's own print on 54 to 70 in 100; bail 3 never closes less than 2 steps
  against; where price then went on 5 steps or more, bail 2 had mostly already fired and bail 3 mostly had not; neither the two lines at the
  break nor the depth and length of the stay below the low sorts the break that goes on from the one that does not. STILL TO BE EXPLAINED:
  entries N-21 and N-22.
- THE EXITS FROM THE KEPT JOURNAL ARE ENTERED AS PT-02 (`tools/decider/exits_from_holds.py`, `tools/decider/exits_at_the_quote.py`; the
  tables beside the kept run, `paper-trading/13dd4a06e157480988cb1aa6a07a76b2/readings-s43/`): for every trade of the half hour and every
  exit piece, the first hold call on which the piece said close and the quote standing there; 845 trades from 217 parent starts on 777
  distinct moments; 33 of the 58 piece names ever said close. It is the record of which piece spoke where, not a finding about an exit.
  THE TWO GIVE-BACK PIECES REST ON THE PAPER VENUE'S OPENING FILL, not on the quote (reviewer 1042; no fee anywhere).
- THE PAGE FOR THE ARCHITECT is written (`research-union-current/PAGE_FOR_THE_ARCHITECT_20261226.md`): step 6's design, and what must change
  so a whole trade day fits in a paper run, with the figures. What he answers comes back as options.
- OWED BY A BUILDER BEFORE ANY RUN (N-21 (a)): the known-at table places `calc-research_columns.humps_begun_between_ticks` at the tick; its
  writer fills it only when the next row arrives. Its own afterwards entry, and a look at whether it reaches a decider's packet.

THE WORK, IN ORDER:
0. THE BIGGER SWINGS, STEP 6, ONLY ON MY WORD: a start piece and an exit piece for paper trades, their claims registered with their mechanism
   before any paper result is seen, each an option the deciders pick from. BEFORE IT IS DESIGNED: read N-22 and what the architect answered;
   put the design to me first (what the start waits for so a bail has room; how the bail and the exit when right are one way out; how a
   piece's record is counted when many candidates share one low). The first look's counts of BS-03, BS-04 and BS-05 are made again by a
   checked program before a piece is registered from them (N-21 (g)). RAISE THE THINKING FOR THIS JOB (the main session said it would say
   when: here).
1. BEFORE THE NEXT RUN, A BUILDER'S (short runs): N-21 (a), the known-at entry; the stored program's own starts and their other side laid
   (`row_deciders.PROGRAM_NOT_LAID`); the four journal rows "not scored: the feed lacks t.exhaustion"; reviewer 1027's open points.
2. THE NEXT RUNS, EACH ON A GO FILE OF ITS OWN WITH MY WORDS (a whole trade day does not fit as built: the figures and the options are in
   the page for the architect, question 2; what has to change is put to me before anything is built).
3. TICKET 28 TO ITS BOX (the new entries PT-01, PT-02, BS-01 to BS-05, N-21 and N-22 read into the graph; the thrown-out claims; the
   auditor's rows).
4. TICKET 44'S LEFTOVERS, THE PACKET MEND'S LEFTOVERS, tickets 50, 42, 45, 48 as the ledger has them.
LATER, NAMED IN N-21 AND N-22 AND NOT STARTED: the book at the low and the MBO messages of the break laid on the breaks; the facts layers,
the deeper book and the outside figures laid on the candidates; the flow over 300 seconds beside the 60-second line ("You can try for #2").

PUT TO ME AND NOT YET ANSWERED: (1) which figure a paper result is read by: the order's two fills or the laid lines at the quote (PT-02 (j)
adds: a give-back counted from the quote at the trade's first tick as its own piece beside the two that rest on the fill); (2) may the
trade-count calculation for trade day 2023-10-17 be made as the runner stands, with the ticks of 2023-10-18 loaded into memory and kept out;
(3) whether run 244's repeated revisions stay in the graph; (4) the program's ending by its own 30-second wait offered as an exit piece;
(5) the 8,448 columns known at a tick but stored under `afterwards/`: when they are taken up.

Stop after reading so we can discuss. I want to make sure we stay focused and efficient
