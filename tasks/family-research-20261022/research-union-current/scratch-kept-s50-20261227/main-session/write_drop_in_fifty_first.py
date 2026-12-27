"""Writes the drop-in page of the fifty-first session from the fiftieth session's page (his standing words are carried word for word) and the state file
beside this script (`drop-in-state.json`: what stands at the time of writing). Run from research-union-current; run again at the close with the state
brought up to date: the page is written whole each time.  usage: python3 scratch-kept-s50-20261227/main-session/write_drop_in_fifty_first.py"""
import json
from pathlib import Path

HERE = Path(__file__).parent
old = Path("DROP_IN_FIFTIETH_SESSION_20261227.md").read_text().split("\n")
S = json.loads((HERE / "drop-in-state.json").read_text())


def lines(a, b):
    """The old page's lines a to b (numbered from 1), as they stand."""
    return "\n".join(old[a - 1:b])


assert old[6].startswith("WE BUILD, WE DO NOT PICK A WINNER") and old[49].endswith("claim and a change kept say in which reading they are SO.")
assert old[73].startswith("HOW THE RESEARCH IS READ") and old[80].endswith("no general rule stated from the group.")

page = f"""#run mattpocock-skills to stay focused and finish quickly

Fifty-first session. THERE IS NO START PAGE. Markets, markets-data and paper-trading-platform are on branch `claude/vigilant-albattani-wcb965` (Markets
`{S["markets_tip"]}`; markets-data its tip; paper-trading-platform `7cf28a1`). `research-union-current/` below is markets-data
`tasks/family-research-20261022/research-union-current/`.

{lines(7, 50)}

EVERY PIECE IS ON OFFER, THE AGENTS CHOOSE, AND THE LINE IS USE (my words of 2026-12-27, the fiftieth session; they are in Markets `CLAUDE.md` as a
standing rule and hold for everything from now): "no possible layer or strategy gets dropped. Everything should be available and the agents decide
which to chose"; "keep the pieces we're using in the stacks also as individual pieces too so a builder can create new different stacks if needed or
just to use as individual pieces if needed"; "we don't need all of our depth if nothing uses it ... Now we only want to calc or consume what we need
now that we know what that is"; of the claim machinery: "Only use if it's needed or it adds something without taking too much time", and "keep the
reviewer and auditor as they are"; and of what does not work: "whatever doesn't work right or doesn't work or do what we want it to doesn't make it
wrong or killed, it just means we have to adjust things ... We won't stop the run for things like that unless it completely malfunctions". WHAT THAT
MEANS FOR THE WORK: the 86 stacks of the first paper run were a narrowing made by the main session, not my choice; a run offers EVERY piece and an
agent chooses; a stack is a combination of pieces, never a sealed unit; what is made at the tick is everything a piece reads and nothing no piece
reads; a difference or a result that is not what was wanted is written down and adjusted, and a run goes to its end. AND ON THE TIME (the same day):
"Why are we testing steps"; "And why are we doing 2 identical runs on those days?"; "Things are going slow": BEFORE A RUN IS MADE YOU SAY IN ONE LINE
WHAT IT CAN SHOW THAT IS NOT ALREADY SHOWN, and a run that can show nothing new is not made; builders work SIDE BY SIDE where their work does not
wait on each other ("Can't we do 3 builders at once?"), each in its own working copy of the code; record commits are batched, reports to me short.

THE INTRADAY PIECE (my words of 2026-12-27; entry N-29): "Once we get paper trades in and before we go live, I feel that we should build our
intraday piece that let's the agents fill gaps that we encounter and not just wait until the end of the trade day ... What we're doing now with the
stacks and layers is a starting pointt and not the end. We have to be evolving and adjusting a things change." It does not stop the work under way;
it is in before we go live.

READ FIRST, IN THIS ORDER, AND NOTHING ELSE WHOLE (my rule of 2026-12-25, NOTHING IS DONE TWICE): (1) THE LEDGER,
`research-union-current/WHAT_IS_DONE_AND_IS_NOT_DONE_AGAIN.md`, from its line "THE FIFTIETH SESSION'S MACHINE IS SET UP" to its end. (2) This page.
(3) Markets `CLAUDE.md`, the standing rules of the research (the rule "EVERY PIECE IS ON OFFER, THE AGENTS CHOOSE, AND THE LINE IS USE" is new).
(4) Of `research-union-current/ALL_RESEARCH_IN_ONE_PLACE.md` (THE ONLY FILE USED FOR RESEARCH RESULTS): the entry "N-28, TO DO LATER: WHICH
CALCULATIONS HAVE TO BE MADE IN REAL TIME, AND WHO MAKES THEM" with every joined line under it, and the entry "N-29, ... THE INTRADAY PIECE", both
whole; other entries by the cell you need. (5) `research-union-current/root-redesign-20261116/ROOT_GAMEPLAN_DECISIONS.md`, "## Fiftieth session",
whole: my words and what I decided. (6) THE PLAN OF THE WIDENING, whole:
`research-union-current/the-real-time-calculations-s50/PLAN_THE_WIDENING_OF_THE_REAL_TIME_ROOT_20261227.md`. (7) ONLY IF THE REAL-TIME ROOT IS
BUILT ON: the list (`the-real-time-calculations-s50/THE_NEW_LIST_FROM_SCRATCH_WHAT_THE_REAL_TIME_ROOT_MAKES_20261227.md`), reviewer run 1103's
hand-back (`paper-trading-20261123/reviews-20261124/REVIEW_RUN_1103_THE_WHOLE_DIFF_OF_THE_REAL_TIME_ROOT_BEFORE_ITS_TEST.md`) and the hand-backs of
the widening's builders (`paper-trading-20261123/builder-20261124/BUILDER_RUN_1105_*`, `1107_*`, `1109_*`). The architect's pages are NOT read again.

{lines(74, 81)}

NO SCRATCH COPIES OF THE GRAPH (my word of 2026-12-26: "No scratch copies, just register it to the graphs"): what is to be registered is registered in
the real graph, once. AND NOTHING LIVES ONLY ON A MACHINE: a script that made an entry's figures, an agent's own scripts and outputs, and anything a
later session will need go into git or the daily files IN THE SESSION THAT MAKES THEM. The fiftieth session's are in
`research-union-current/scratch-kept-s50-20261227/main-session/` (`keep_run.py` and `line_run.py`, which keep a run and write its line; the scripts
that wrote each brief and each entry; `checks-and-runs/`: every check output a hand-back or the ledger cites; `widening/`: the inventory of what the
stored layers hold that is not made, and the split of the members; `setup/`: how the build days were fetched and unpacked; this page's script and
its state file). THE RECORDS OF THE TEST AND OF THE TWO RUNS ARE IN GIT (markets-data `paper-trading/test-of-the-real-time-root-on-trade-day-20231002-20261227/`
and `paper-trading/the-stack-trader-on-the-real-time-root-trade-day-20231003-20261227/`, `...-20231017-20261227/`). IT USED NO SCRATCH COPY OF THE GRAPH.

NOTHING TESTED, READ OR RUN IN THE FORTY-SECOND TO THE FIFTIETH SESSION IS DONE AGAIN UNLESS IT CHANGES (`git diff <the ledger's commit>..HEAD --
<the file>`). NOT MADE AGAIN: everything the fiftieth session's page lists; THE TEST OF THE REAL-TIME ROOT ON TRADE DAY 2023-10-02 (three runs under
two go files, each go used); THE STACK TRADER'S RUNS ON TRADE DAYS 2023-10-03 AND 2023-10-17 through the new run program (one each, each go used);
the inventory of what the three stored layers hold that the real-time ROOT does not make. NOT READ AGAIN: the plan of the real-time ROOT (reviewer
run 1095); the whole diff of the real-time ROOT as it stood at Markets `4c37c5e` (reviewer run 1103). WHAT IS NEW WORK, NOT A REPEAT: the widened
version held to the stored tables; a run in which every piece is offered and an agent chooses; a paper run on a trade day whose calculations are not
already done: EACH PAPER RUN NEEDS A GO OF ITS OWN FROM ME.

SET UP: put this session's branches on top of the branch named above. THE ONLY GIT COMMANDS THAT TOUCH A REMOTE: `git fetch -q origin <the one named
branch>` and `git push origin HEAD:<this session's branch>`; a file placed on the daily files is one new commit on a `root-rows-<trade day>` branch
pushed by its name without force. NEVER a fetch or a pull without the branch's name; NEVER `--filter=blob:none` on markets-data. NEVER FETCH OR OPEN
ANYTHING OF TRADE DAY 2023-10-18: it is the test, kept unseen. TRADE DAY 2023-10-16 IS NOT TOUCHED BY US. A NEW MACHINE HOLDS NOTHING of
`/home/user/out`, `/home/user/planes.git` or the builders' side working copies: the daily files are unpacked again from the `root-rows-<trade day>`
branches ONLY IF A JOB READS THEM (tips: `root-rows-20231002` `16990a8`, `root-rows-20231003` `b0c7be8`, `root-rows-20231017` `9a7fc2e`; the script:
`scratch-kept-s50-20261227/main-session/setup/fetch_build_days.sh`, 1 to 3 minutes; the wall of a trade day is a folder of links to its
`rows-<N>-part*.parquet` and `book-pictures-<N>-part*.parquet` only); `/home/user/out/bin/peak` is made from the kept copy; give
`pip install httpx matplotlib anthropic pyarrow numpy pytest` at the start. A NEW MARKETS WORKING COPY IS MADE WITHOUT `artifacts/`. AWS is not
available: no AWS tool is called (the session offers one, and RunPod, Render, Supabase and GitHub tools beside it; none is used).

THE MACHINE AND THE CHECKS: 16 GB of memory, 4 cores. THE LOCK RULE: a command read under 2,000 MB takes no lock and runs beside others while 6,000 MB
is free, at most four at once, each its own temporary folder; over 2,000 MB or never measured, the heavy lock (`flock
/home/user/tmp-pytest/heavy.lock`); over 4,000 MB, both (then `flock /home/user/tmp-pytest/research.lock`). MEASURED IN THE FIFTIETH SESSION (one
trade day each): `tools.decider.real_time_feed` in `the-book-alone` 9 to 13 s, 340 to 1,322 MB; `facts-only` 123 to 135 s, 1,552 to 1,596 MB;
`with-the-trader` 144 to 165 s, 1,558 to 1,618 MB; `tools.decider.real_time_compare` 5 to 6 s, 875 MB at most; `tools.decider.stack_compare` 5 to 6 s,
1,305 MB at most (all: NO LOCK by the rule); `tests/root_real_time/test_slices_1_2.py`, `test_slices_3_4.py`, `test_slice_5.py` 52 to 82 s, 1,779 MB
at most; `tests/agent_program/test_real_time_feed.py` 269 to 291 s, 2,575 MB and `test_real_time_cut_tape.py` 435 to 444 s, 2,425 MB (the heavy
lock).{S["measured_more"]} The earlier sessions' figures: their pages. EVERY BRIEF SAYS what the common head `paper-trading-20261123/run-plans/briefs-s50-20261227/head.md`
holds (the lines of every auditor run up to 1104 are in it){S["head_note"]}. A LONG JOB IS SEVERAL SHORT RUNS. A RUN WHOSE TRANSCRIPT IS KEPT IS NOT
RESUMED. A PLAN'S TOKEN LIMIT IS ON THE TRANSCRIPT'S SUM. NEVER MORE THAN FOUR AGENTS AT ONCE. A plan and a brief are committed before an agent
starts. {S["audit_state"]} THE NEXT FREE RUN NUMBER IS {S["next_run"]}. AN AUDIT IS A NEW AUDITOR RUN. A REVIEWER'S COMMAND THAT THE SESSION'S
PERMISSION CHECK REFUSES IS NOT RUN FOR IT BY THE MAIN SESSION.

HOLDS: no paper run without my go; each paper run under a go file of its own that holds my words; before each run say how many trades it will make a
line for and what it can show that is not already shown. No Frankie, Granite, pod, swarm or token test. AWS is off limits. Nothing goes to the trunk
without my word. No pull request unless I ask. STILL MINE: the skip criteria and the loop's measure; where a CL rule's words and code differ; how the
decider picks and which model it runs on; when the test on 2023-10-18 is made; ticket 42's real paced run, its token and the Pushover keys; whether
more trade days are brought in. You say when it is time for a new chat.

WHERE IT STANDS AT THE CLOSE OF THE FIFTIETH SESSION (PROVISIONAL AND GROSS; each trade day and each way its own; NO FEE, FILL OR COST IS IN ANY
RESEARCH FIGURE; no mid price):
- N-28 IS SETTLED AND BUILT FOR WHAT THE 86 STACKS READ. WHO MAKES THE CALCULATIONS AT THE TICK: A REAL-TIME VERSION OF ROOT, BESIDE ROOT, NEVER IN
  ITS PLACE (the package `root_real_time/`; it opens no file, reads rows one at a time, and makes the two lines by `crypto_ng.tick.reads` and
  `crypto_ng.tick.line` as they are: "We can import from the crypto ng files as long as we aren't importing crypto data"). The run program
  `tools/decider/real_time_feed.py` reads a folder that holds only a trade day's row files and book picture files (the wall), holds a go to its
  number of runs by its own record beside the go file, and has three modes: the book alone, the calculations alone, with the stack trader.
- THE TEST I ASKED FOR IS MADE AND SHOWED NO DIFFERENCE (trade day 2023-10-02, the old calculations blind to it): the book over all 819,783 rows; every
  calculation made at the tick equal to the stored one (7,005 calls, 23,918 lines, 114,120 closes, both lines at every tick, the humps, the starts);
  the stack trader on them: 7,343 trades, equal to the first paper run record by record. A whole trade day in about two minutes at 1.6 GB.
- THE SAME RUN ON 2023-10-03 AND 2023-10-17 IS MADE (Job 1 of the fiftieth page): 7,206 and 6,403 trades, each equal to the walk line by line. No new
  result figure on any of the three trade days: the stacks are fitted to them.
- THE HOLD OF N-28 IS LIFTED ("Yes lift the hold, go ahead with the widening"): a paper run may be made on a trade day whose calculations are not
  already done, FOR WHAT THE REAL-TIME ROOT'S LIST MAKES; it still needs my go, its go file, and a trade day whose rows are held.
- THE WIDENING (the real-time ROOT made to make everything the three stack layers hold: every kind of line, all ten ways out, all 51 forms of the
  count, all 317 members): {S["widening"]}
- STILL NEVER MET on any of the three trade days: trades leaving the span at a later row's own nanosecond; a clear of the book inside a trade day;
  the compare meeting a difference in a whole-day run.
- THE REVIEWER'S TWELVE THINGS THAT SHOULD BE MENDED (run 1103, B1 to B12): {S["mends"]}
- NO AGENT CHOOSES YET. The claim machinery (a second agent's challenge, the refute wave: tickets 01, 04, 06, 10, 11) is not built and not run unless
  a need shows; a trade's trace to its pieces is kept. Ticket 38's measure is now "every column a piece reads reaches the decider".
- UNCHANGED: THE FITTING'S CLAIMS AND EVERYTHING OF THE FORTY-NINTH AND FIFTIETH SESSIONS ARE IN GIT AND NOT YET IN THE GRAPH (ticket 28).

THE WORK, IN ORDER:
0. FINISH THE WIDENING: {S["work_0"]}
1. THE RUN IN WHICH EVERY PIECE IS OFFERED AND AN AGENT CHOOSES. It is the first thing a run can show that the walk cannot. BEFORE IT, PUT TO ME, with
   the figures and your recommendation: what the agent is offered at a start and how it is asked (how the decider picks is mine); which model it runs
   on (I asked: "we have that built using opus right? Or is there a better option?": read what each decider is set to today, and what suits a choice
   made at the tick: how long an answer takes against how fast the tape moves, what a trade day of questions costs); which trade day (one of the three,
   or one not yet calculated, whose rows must be held or brought in on my word). It needs my go.
2. THE INTRADAY PIECE (N-29), before we go live: design first, put to me (how a change made during a trade day is judged, who may change a stack while
   the market is open, what stops a change that makes the day worse); a stack made at a tick is used only on ticks after it and is said to be fitted.
3. WHAT IS LEFT OF THE EARLIER JOBS (the forty-ninth session's page, its job 2, unchanged): the rest of the checked counts and the known-at entries;
   ticket 28; ticket 44's leftovers, the packet mend's leftovers, tickets 50, 42, 45, 48 as the ledger has them.
LATER: the open lines of the readings of the walk (N-27); THE BUILDERS MAKE STACKS BETWEEN TRADE DAYS; and what the forty-seventh session's page names
under LATER.

PUT TO ME AND NOT ANSWERED AT THIS PAGE'S WRITING (each is mine; none is taken up until I answer; none holds the work above back):
- THE SETTLEMENT WINDOW. My standing rule excludes it from every backtest; nothing in the stack trader, the walk or the run program does. Does the
  rule apply to these natural gas paper runs; does "exclude" mean no new trade inside it, or also closing an open one; which window. THE
  RECOMMENDATION: answer it before the run in which an agent chooses; the trader is mended then.
- WHICH MODEL THE DECIDER RUNS ON (work 1 above).
- WHETHER A DECIDER IS ASKED IN A LATER PAPER RUN, AND WHAT IT IS ASKED (work 1 above).
- THE CROSSING ASSUMPTION OF READING (ii), `across`: it waits for my choice; both readings stay side by side until then.
- THE ARCHITECT'S D10 (bring trade day 2023-10-16 into the swing tables), HIS D9 (fetch and build trade days 2023-10-04 to 2023-10-13) and my
  answer 5: ready for my word whenever I take them up; the lifted hold bears on them (a new trade day's calculations can now be made at the tick, for
  what the list makes).
- HIS F17 (the size of a trade by its layers) and F18 (orders rested in line): both wait for the paper runs; neither enters a research figure.
{S["put_to_me_more"]}A new question is put to me in plain words, with what it is, why it is mine, and your recommendation.

Stop after reading so we can discuss. I want to make sure we stay focused and efficient: finish the widening, then the run where the agents choose.
Tell me before a job that needs my thinking up, and tell me when it can come down.
"""
out = Path("DROP_IN_FIFTY_FIRST_SESSION_20261227.md")
out.write_text(page)
print(out, len(page.split("\n")), "lines; state as of:", S["as_of"])
