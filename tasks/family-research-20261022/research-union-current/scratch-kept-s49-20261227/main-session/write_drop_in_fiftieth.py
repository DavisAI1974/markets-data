"""The main session's own: writes the drop-in page of the fiftieth session. His standing words are carried WORD FOR WORD from the
forty-ninth session's page (its paragraphs by their first words); the rest is this session's. argv: the paragraph on the audit."""
import sys
from pathlib import Path
HERE = Path("/home/user/markets-data/tasks/family-research-20261022/research-union-current")
old = (HERE / "DROP_IN_FORTY_NINTH_SESSION_20261227.md").read_text(encoding="utf8").split("\n\n")
def carried(first_words):
    got = [p for p in old if p.startswith(first_words)]
    assert len(got) == 1, (first_words, len(got))
    return got[0]
audit = sys.argv[1]
P = []
P.append("#run mattpocock-skills to stay focused and finish quickly")
P.append("""Fiftieth session. THERE IS NO START PAGE. Markets, markets-data and paper-trading-platform are on branch `claude/focused-ramanujan-qtxgbq` (Markets
`697d49e`; markets-data its tip; paper-trading-platform `7cf28a1`). `research-union-current/` below is markets-data
`tasks/family-research-20261022/research-union-current/`.""")
for first in ("WE BUILD, WE DO NOT PICK A WINNER", "STACK THEM, AND KEEP EVERY PIECE APART TOO", "THE GOAL OF THE STACKING, AND WHERE IT BEGINS",
              "THE TEMPLATE OF THE STACKING, AND THE TWO READINGS"):
    P.append(carried(first))
P.append("""THE FOCUS OF THIS SESSION: WHAT HAS TO BE CALCULATED IN REAL TIME, AND WHO CALCULATES IT (my words of 2026-12-27, the forty-ninth session, before
the first paper run was made): "Keep this on a to do later list, we're going to have to figure out what calcs need to be done in real time that we
are going to need to know. We talked a month ago about having Root from our frankie stuff take over that job but we'll need to get that figured out
before we do a paper trade day that we haven't done the calcs for yet. We'll talk about it after this feed runs". THE FEED HAS RUN (the first paper
run, below). WHAT THAT MEANS FOR THE WORK: THE TALK COMES FIRST, and nothing is built for it before I have spoken; UNTIL IT IS SETTLED NO PAPER RUN IS
MADE ON A TRADE DAY WHOSE CALCULATIONS ARE NOT ALREADY DONE (trade days 2023-10-02, 2023-10-03 and 2023-10-17 hold them). And it still holds from the
forty-eighth session: "we need to do real paper trade withthem so we can get started soon on the real ones": what is built is only what a real paper
trade day cannot be made without.""")
P.append("""READ FIRST, IN THIS ORDER, AND NOTHING ELSE WHOLE (my rule of 2026-12-25, NOTHING IS DONE TWICE): (1) THE LEDGER,
`research-union-current/WHAT_IS_DONE_AND_IS_NOT_DONE_AGAIN.md`, from its first line that names the forty-ninth session ("THE FORTY-NINTH SESSION'S
MACHINE IS SET UP") to its end. (2) This page. (3) Markets `CLAUDE.md`, the standing rules of the research. (4) Of
`research-union-current/ALL_RESEARCH_IN_ONE_PLACE.md` (THE ONLY FILE USED FOR RESEARCH RESULTS): the entry "N-28, TO DO LATER: WHICH CALCULATIONS
HAVE TO BE MADE IN REAL TIME, AND WHO MAKES THEM" with its joined line, and the entry "N-27, THE FIRST PAPER RUN WITH THE STACKS, MADE", both whole;
other entries by the cell you need. (5) `research-union-current/root-redesign-20261116/ROOT_GAMEPLAN_DECISIONS.md`, "## Forty-ninth session", whole:
my words and what I decided. (6) The page beside the run: markets-data `paper-trading/first-paper-run-the-stacks-by-the-feed-alone-20261227/README.md`.
(7) ONLY IF THE TRADER, THE FEED OR THE THREE LAYERS ARE BUILT ON: the plan
(`research-union-current/the-first-paper-run-s49/THE_PLAN_OF_THE_FIRST_PAPER_RUN_WITH_THE_STACKS_20261227.md`, its dated notes: sections 7, 8, 9)
and reviewer run 1072's hand-back (`research-union-current/paper-trading-20261123/reviews-20261124/REVIEW_RUN_1072_...`), with reviewer run 1070's
point 6 (what a builder must know of the layers). The forty-ninth session's page is read only for what this page names from it (its job 2 and its
LATER). The architect's pages are NOT read again.""")
P.append(carried("HOW THE RESEARCH IS READ"))
P.append("""NO SCRATCH COPIES OF THE GRAPH (my word of 2026-12-26: "No scratch copies, just register it to the graphs"): what is to be registered is registered in
the real graph, once. AND NOTHING LIVES ONLY ON A MACHINE: a script that made an entry's figures, an agent's own scripts and outputs, and anything a
later session will need go into git or the daily files IN THE SESSION THAT MAKES THEM. The forty-ninth session's are in
`research-union-current/scratch-kept-s49-20261227/main-session/` (`reading/` and `third-lay/`: the third lay of the walk and its reading;
`first-paper-run/`: the file of 86 stacks and the script that wrote it, the script that placed the three layers and its outputs, the script that
chose the check's stretches, the script that ran the checks after the placing, THE SCRIPT THAT MADE THE RUN, the script of the per-stack table;
`checks-and-runs/`: every check output a hand-back or the ledger cites, each with its own `EXIT=` line; `keep_run.py` and `line_run.py`, which keep
a run and write its line; `write_drop_in_fiftieth.py`, which wrote this page). THE RUN'S RECORD IS IN GIT (markets-data
`paper-trading/first-paper-run-the-stacks-by-the-feed-alone-20261227/`) and THE THREE STACK LAYERS ARE ON THE DAILY FILES (below): nothing of them
lives only on that machine. IT USED NO SCRATCH COPY OF THE GRAPH.""")
P.append("""NOTHING TESTED, READ OR RUN IN THE FORTY-SECOND TO THE FORTY-NINTH SESSION IS DONE AGAIN UNLESS IT CHANGES (`git diff <the ledger's commit>..HEAD --
<the file>`). NOT MADE AGAIN: the tables of steps 1 to 6, the look-ahead tables, the join tables, the fitting's two tables, the counts of the
fitting, THE WALK'S THREE LAYS (the third: 18,225 stacks walked on each trade day), THE THREE STACK LAYERS (`root/stack_layers.py`, Markets
`77f5e03`; made once for the three research trade days and placed), THE FIRST PAPER RUN (its go allowed one run and it is used). NOT READ AGAIN: the
reading of the walk and of its third lay (N-27); the plan of the first paper run (reviewer run 1065); the three layers and the known-at entries
(reviewer run 1070); the feed's mend, the stack trader, the compare and the changes at the placing (reviewer run 1072). NOT RUN AGAIN while Markets
`697d49e`, the three branch tips below and the platform `7cf28a1` stand: the thirteen check files run after the placing (the ledger's line "THE
FIRST PAPER RUN IS MADE" lists them), `tests/agent_program/test_stack_trader.py` (11 passed), `tests/root/test_stack_layers.py` (10 passed a trade
day). THE WALK PROGRAM `root/fitting_walk.py` (Markets `4e9eb27`) WAS NOT CHANGED. WHAT IS NEW WORK, NOT A REPEAT: a paper run on another stored
research trade day, a run that asks a decider, a run made again after a mend: EACH NEEDS A GO OF ITS OWN FROM ME.""")
P.append("""SET UP: put this session's branches on top of the branch named above. THE ONLY GIT COMMANDS THAT TOUCH A REMOTE: `git fetch -q origin <the one named
branch>` and `git push origin HEAD:<this session's branch>`; a file placed on the daily files is one new commit on a `root-rows-<trade day>` branch
pushed by its name without force. NEVER a fetch or a pull without the branch's name; NEVER `--filter=blob:none` on markets-data. NEVER FETCH OR OPEN
ANYTHING OF TRADE DAY 2023-10-18: it is the test, kept unseen. A NEW MACHINE HOLDS NOTHING of `/home/user/out` or `/home/user/wt`: the daily files are
unpacked again from the `root-rows-<trade day>` branches of the three research trade days ONLY IF A JOB READS THEM (their tips after the three stack
layers were placed: `root-rows-20231002` `16990a8`, `root-rows-20231003` `b0c7be8`, `root-rows-20231017` `9a7fc2e`; the ledger's set-up lines say
how, 1 to 3 minutes; the scripts are kept in `scratch-kept-s45-20261226/main-session/`); give `pip install httpx matplotlib anthropic` at the start.
A NEW MARKETS WORKING COPY IS MADE WITHOUT `artifacts/`. AWS is not available: no AWS tool is called (the session offers one, and RunPod, Render,
Supabase and GitHub tools beside it; none is used). TRADE DAY 2023-10-16 IS NOT TOUCHED BY US (only the four trade days enter a calculation; the
architect's table of its starts is not opened; his D10 is mine to decide).""")
P.append("""THE MACHINE AND THE CHECKS: 16 GB of memory, 4 cores. THE LOCK RULE: a command read under 2,000 MB takes no lock and runs beside others while 6,000 MB
is free, at most four at once, each its own temporary folder; over 2,000 MB or never measured, the heavy lock (`flock
/home/user/tmp-pytest/heavy.lock`); over 4,000 MB, both (then `flock /home/user/tmp-pytest/research.lock`). MEASURED IN THE FORTY-NINTH SESSION:
`python3 -m tools.decider.stack_trader` over a whole trade day (the three stack layers only): 104 s, 1,873 MB; `tools.decider.feed_counts` over the
same: 87 s, 1,864 MB; `tools.decider.stack_compare`: 4 s, 1,228 MB; `python3 -m root.stack_layers` for a trade day: 8 to 9 s, 1,417 to 1,490 MB (all
four: NO LOCK by the rule); `tests/agent_program/test_stack_trader.py`: 145 s, 1,849 MB; `tests/root/test_stack_layers.py`: 13 s, 1,734 MB at most;
`tests/agent_program/test_known_at.py`: 59 to 169 s, 275 MB; `tests/agent_program/test_feed_rows_forward.py`: 339 s, 3,241 MB (the heavy lock);
`tests/agent_program/test_packet_by_place.py`: 243 s, 5,456 MB, and `tests/agent_program/test_decider.py -k stored_planes_hold_only`: 131 s, 4,354 MB
(BOTH LOCKS). The earlier sessions' figures: their pages. EVERY BRIEF SAYS what the common head
`paper-trading-20261123/run-plans/briefs-s49-20261227/head.md` holds (the lines of auditor runs 1061, 1064 and 1071 are in it) AND THE LINES OF
AUDITOR RUN 1073 (the ledger's closing line of the forty-ninth session). A LONG JOB IS SEVERAL SHORT RUNS. A RUN WHOSE TRANSCRIPT IS KEPT IS NOT
RESUMED. A PLAN'S TOKEN LIMIT IS ON THE TRANSCRIPT'S SUM. NEVER MORE THAN FOUR AGENTS AT ONCE. A plan and a brief are committed before an agent
starts. """ + audit + """ AN AUDIT IS A NEW AUDITOR RUN. A REVIEWER'S COMMAND THAT THE SESSION'S PERMISSION CHECK REFUSES IS NOT RUN FOR IT BY THE
MAIN SESSION.""")
P.append("""HOLDS: no run of any kind without my go; each paper run under a go file of its own that holds my words; before each run say how many trades it will
make a line for. No Frankie, Granite, pod, swarm or token test. AWS is off limits. Nothing goes to the trunk without my word. STILL MINE: the skip
criteria and the loop's measure; where a CL rule's words and code differ; how the decider picks; when the test on 2023-10-18 is made; ticket 42's real
paced run, its token and the Pushover keys; whether more trade days are brought in. You say when it is time for a new chat.""")
P.append("""WHERE IT STANDS AT THE CLOSE OF THE FORTY-NINTH SESSION (PROVISIONAL AND GROSS; each trade day and each way its own; NO FEE, FILL OR COST IS IN ANY
RESEARCH FIGURE; no mid price):
- JOB 0, THE TWO THINGS, SHORT, IS DONE AND ENTERED ONCE: `ALL_RESEARCH_IN_ONE_PLACE.md`, the entry "N-27, THE THIRD LAY OF THE WALK" with its whole
  tables (section K). One lay (18,225 stacks a trade day) and one reading; what it left open is entered as open and was not chased.
- THE FIRST PAPER RUN IS MADE, ONCE, UNDER MY GO ("Yes go"; the go file `paper-trading/go/go-20261227-first-paper-run-the-stacks-by-the-feed-alone.json`
  of markets-data): THE 86 STACKS TRADED AT THE TICK BY THE FEED ALONE over the whole of trade day 2023-10-02 (my answer: "Yes, make the feed-alone
  run the first paper run"). 819,783 ticks; 7,343 trades taken and ended, the count said before it; 7,293 closed, 50 open at the trade day's end and
  marked; 104 s. The feed handed every row of the three stack layers. ALL 86 STACKS ARE EQUAL TO THE WALK, LINE BY LINE. The entry: "N-27, THE FIRST
  PAPER RUN WITH THE STACKS, MADE"; the record: markets-data `paper-trading/first-paper-run-the-stacks-by-the-feed-alone-20261227/` (`PER_STACK.md`:
  one row a stack in the file's order, both readings side by side).
- WHAT THE RUN SHOWS: the stacks trade at the tick from the feed as the walk says, with nothing handed before its time. Since it equals the walk it
  gives NO NEW FIGURE for 2023-10-02: the sums a stack are the third lay's. THE STACKS ARE FITTED to this trade day (reached after its sums were
  seen): the run says nothing of a trade day a stack was not fitted to.
- WHAT IT DOES NOT SHOW: that what a stack reads can be MADE at the tick. THE THREE STACK LAYERS (`stack-lines`, `stack-calls`, `stack-closes`: a
  line and its 317 members at its origin; the calls; the tick each of the ten ways out closes a line) WERE MADE AFTERWARDS from the whole trade
  day's tables and placed beside the rows at the time each row is known (read for knowing ahead by reviewer runs 1065, 1070 and 1072). NO PROGRAM
  MAKES THEM AT THE TICK FROM THE TAPE. That is N-28, this session's focus. Also not shown: ten built branches no stack of the 86 uses (the entry
  names them); anything of a decider, an order or a fill.
- WHAT WAS BUILT (Markets, on the session's branch, each read by a reviewer): `root/stack_layers.py` (`77f5e03`); the feed reading forward in pieces
  and `tools/decider/feed_counts.py` (`1093767`); the known-at table with the three layers and the 25 research layers under `afterwards/`
  (`a992914`, `efd71d1`); `tools/decider/stack_trader.py` and `tools/decider/stack_compare.py` (`cf9b7e4`); two check files brought up to the
  placing (`697d49e`). The three layers are on the daily files of the three research trade days (the tips under SET UP).
- HELD ON MY WORD, NOT BUILT: the paper runner around the stacks (the options `--stacks` and `--order-rules none`, the measure on the kept half
  hour, the paper runner over a whole trade day). SAID TO ME AND MINE TO CORRECT: that no decider was asked anything in the first run.
- OWED BEFORE ANY LATER GO (reviewer run 1072's notes; none was a must for the first run): NOTHING IN THE PROGRAM HOLDS A GO TO ITS NUMBER OF RUNS
  (`runs_allowed` is read by no code; the first run was held to one by the main session's script); the run's header does not say the stacks are
  fitted; the smaller notes are in the entry.
- UNCHANGED: THE FITTING'S CLAIMS AND EVERYTHING OF THIS SESSION ARE IN GIT AND NOT YET IN THE GRAPH (ticket 28). MY WORD ON THE BUILDERS MAKING
  STACKS STANDS: between trade days first; nothing is built for it yet.""")
P.append("""THE WORK, IN ORDER:
0. THE TALK ON N-28: WHICH CALCULATIONS HAVE TO BE MADE IN REAL TIME, AND WHO MAKES THEM. BEFORE THE TALK, two short pieces of looking up and
   nothing built: (a) THE SCOUT finds the record of what we said about a month ago on Root, from the Frankie work, taking over the job of making
   the calculations (the handoffs, the decisions file, the Frankie and BOSS documents): exact pointers, every hit, no interpretation; (b) THE LIST,
   in plain words, of every calculation that stands under the three stack layers (the swings and their lows, the fitting's starts and calls, the
   join table's columns, the dipole and the exhaustion lines and their humps, the 317 members, the ten ways out), each with: the program that makes
   it today, whether that program reads only what is known at the tick or reads the whole trade day, and how long it takes. THEN PUT TO ME: what
   has to be known at the tick for the stacks to trade; what is already made tick by tick; what is made only afterwards today; who could make each
   (our own programs at the tick, or Root from the Frankie side), with what each would cost to build, and your recommendation. Tell me before it if
   it needs my thinking up. NOTHING IS BUILT UNTIL I HAVE SPOKEN.
1. WHAT A LATER PAPER RUN NEEDS, EACH ON A GO OF ITS OWN: the small mend that makes the trader hold a go to its number of runs (a builder's short
   run, its check, the reviewer's read of the diff); then, if I give the go, THE SAME RUN ON 2023-10-03 AND ON 2023-10-17 (the three layers are
   placed there; the walk took 7,206 and 6,403 trades of the 86 stacks; about two minutes each): whether a fitted stack trades at the tick on those
   too is the same kind of showing as the first run and no new figure. WHAT WOULD BE NEW is a run that does what the first did not: asks a decider,
   or lays orders: both wait for my word, and for N-28 where the trade day's calculations are not done.
2. WHAT IS LEFT OF THE EARLIER JOBS, ONCE THE PAPER TRADES ARE GOING (the forty-ninth session's page, its job 2, unchanged): the rest of the checked
   counts and the known-at entries; the rest of ticket 28 (every new entry and claim in the REAL graph, this session's among them); ticket 44's
   leftovers, the packet mend's leftovers, tickets 50, 42, 45, 48 as the ledger has them.
LATER: the open lines of the readings of the walk (N-27); THE BUILDERS MAKE STACKS BETWEEN TRADE DAYS; the feed's other layers counted over a whole
trade day before a run reads them; and what the forty-seventh session's page names under LATER.""")
P.append("""PUT TO ME AND NOT ANSWERED AT THIS PAGE'S WRITING (each is mine; none is taken up until I answer; none holds the work above back):
- WHETHER A DECIDER IS ASKED IN A LATER PAPER RUN, AND WHAT IT IS ASKED. In the first run each stack traded by its own rules and no decider was asked
  anything. WHY IT IS MINE: how the decider picks is mine. THE RECOMMENDATION: settle N-28 first; a decider that picks among stacks at a start is
  the next thing a run can show that the walk cannot.
- THE CROSSING ASSUMPTION OF READING (ii), `across`: it waits for my choice; both readings stay side by side until then.
- THE ARCHITECT'S D10 (bring trade day 2023-10-16 into the swing tables), HIS D9 (fetch and build trade days 2023-10-04 to 2023-10-13) and my
  answer 5: ready for my word whenever I take them up; THE RECOMMENDATION stands: decide them together, and N-28 bears on them (a new trade day's
  calculations have to be made by someone).
- HIS F17 (the size of a trade by its layers) and F18 (orders rested in line): both wait for the paper runs; neither enters a research figure.
A new question is put to me in plain words, with what it is, why it is mine, and your recommendation.""")
P.append("""Stop after reading so we can discuss. I want to make sure we stay focused and efficient: the talk on the real-time calculations first, then what the
next paper run needs. Tell me before a job that needs my thinking up, and tell me when it can come down.""")
(HERE / "DROP_IN_FIFTIETH_SESSION_20261227.md").write_text("\n\n".join(P) + "\n", encoding="utf8")
print("paragraphs:", len(P), "| characters:", sum(len(p) for p in P))
