"""Puts his focus for the forty-ninth session (two things, short, then paper trades) into its drop-in page and enters his words; run once."""
from pathlib import Path
K = Path("/home/user/markets-data/tasks/family-research-20261022/research-union-current")
P = K / "DROP_IN_FORTY_NINTH_SESSION_20261227.md"
s = P.read_text(encoding="utf-8")

def swap(a, b):
    global s
    assert s.count(a) == 1, a[:60]
    s = s.replace(a, b, 1)

def swap_block(start, end, new):
    global s
    assert s.count(start) == 1 and s.count(end) == 1
    i = s.index(start); j = s.index(end)
    assert i < j
    s = s[:i] + new + s[j:]

FOCUS = '''THE FOCUS OF THIS SESSION: TWO THINGS, SHORT, THEN PAPER TRADES (my words of 2026-12-27, at the close of the forty-eighth session, after each trade
day's sums were laid before me one by one; they come before the order of work of every earlier page): "So tell next session to focus one 2 things.
Getting the positive numbers better and getting the negative numbers to at least break even. We are just missing pieces. But we aren't going to take
hours and hours with this. Make whatever improvement we can and then we need to do real paper trade withthem so we can get started soon on the real
ones". WHAT THAT MEANS FOR THE WORK: (1) where a stack stands above zero on a trade day, the piece that makes that trade day more is looked for; (2)
where a stack stands below zero on a trade day, the missing piece that brings it to level or above is looked for; both by the template above, each
trade day its own, both readings side by side; (3) IT IS SHORT: one more lay of the walk and one reading of it, then it stops, whatever is still
open; (4) THEN THE PAPER TRADES with the stacks and pieces as they stand, so real trading can start soon. Nothing here sets one stack over another:
every stack and every piece stays an option the deciders are offered.

'''
swap("READ FIRST, IN THIS ORDER, AND NOTHING ELSE WHOLE (my rule of 2026-12-25", FOCUS + "READ FIRST, IN THIS ORDER, AND NOTHING ELSE WHOLE (my rule of 2026-12-25")
swap("what I decided. (6) FOR JOBS 3, 4 AND LATER, the forty-seventh session's page", "what I decided. (6) FOR JOB 1 AND LATER, the forty-seventh session's page")
swap("(of them only (7) is built). (7) ONLY IF A LAY OR A READING OF THE WALK IS TAKEN UP: the fitting's", "(of them only (7) is built). (7) FOR JOB 0: the fitting's")

swap("- NO PROGRAM OF THE RESEARCH WAS BUILT OR CHANGED IN THE FORTY-EIGHTH SESSION", '''- A CHART OF DESKTOP'S THAT I SHOWED AT THE CLOSE (dollars a trade day on one micro, crossing the gap against resting in line; it holds trade day
  2023-10-16): nothing of it is entered and nothing was run for it. It was noticed that his count alone stands above zero on 2023-10-02 on his chart
  where our writing of his count stood below zero on our walk. My word: "No need to do anything else, i was just curious". IT IS NOT A JOB; if the
  reading of 2023-10-02 in job 0 meets it (the times his count turned), say so in one line.
- NO PROGRAM OF THE RESEARCH WAS BUILT OR CHANGED IN THE FORTY-EIGHTH SESSION''')

WORK = '''THE WORK, IN ORDER:
0. THE TWO THINGS, SHORT (tell me to turn my thinking up before the lay is said in words, and tell me when it can come down). ONE MORE LAY OF THE
   WALK BY THE TEMPLATE, AND ONE READING OF IT:
   (a) THE POSITIVE NUMBERS BETTER: from the stacks that already stand above zero on a trade day (Desktop's bases on 2023-10-03 and 2023-10-17; the
   74 stacks of the second lay above zero on all three trade days in both readings), name from their own trades what they still leave (the time out
   of a trade; the sum that rests on one trade open at the end; what a bail gives back) and lay in the piece of ours or his that covers it.
   (b) THE NEGATIVE NUMBERS TO AT LEAST BREAK EVEN: where a stack stands below zero on a trade day (his stacks on 2023-10-02 in both readings;
   reading (ii) under our ways out and on every stack of many trades; the three cells where W-5 was NOT SO), name the missing piece from those
   trades and lay it in. Where no piece brings a cell to level, what stood there is written down as a condition not to trade in or to leave fast.
   HOW: the stacks are said in words in a dated note (the tenth) BEFORE they are walked; what the program says it would walk (`--count-only`) and
   how many lines of trades it will make are said to me; it is walked (about 30 s a trade day, both locks) and placed on the daily files; it is
   read each trade day its own, both readings, over the closed trades and with the open mark; what is found is entered in
   `ALL_RESEARCH_IN_ONE_PLACE.md` in the same commit as its line in the decisions file and the ledger; every stack reached after sums were seen is
   said to be fitted, with how many were looked at. THE TIME: ONE LAY AND ONE READING. No program is built, no check is added, no agent is needed.
   What it leaves open is entered as open and NOT chased; the work moves on to job 1.
1. THE PAPER TRADES WITH THEM. PUT TO ME AT THE START OF THE SESSION, in plain words, THE SHORTEST PATH from the stacks to a paper run: only the
   steps a run cannot be made without, what each is for and how long each takes. WHAT IS KNOWN TO STAND BETWEEN: the stacks and their pieces as
   entries the deciders are offered, each with its known-at word (nothing known only afterwards is handed to a decider): the part of the earlier
   pages' jobs 1 and 2 that a run needs, and no more; the builder's short runs the forty-seventh session's page lists under its job 3; MEASURE
   FIRST of its job 4 (a whole trade day does not fit as built); then the go file with my words, and how many trades the run will make a line for.
   No run without my go.
2. WHAT IS LEFT OF THE EARLIER JOBS, ONCE THE PAPER TRADES ARE GOING: the rest of the checked counts and the known-at entries (N-26; the columns
   the fitting names among the 8,448, answer 4, with U2 and U3); the rest of ticket 28 (every new entry, PT-01, PT-02, BS-01 to BS-07, D-08, N-21
   to N-27, and the fitting's claims in the REAL graph, the thrown-out claims, the auditor's rows, a reviewer's independent challenge of each
   claim); ticket 44's leftovers, the packet mend's leftovers, tickets 50, 42, 45, 48 as the ledger has them.
LATER: the reading's open lines that job 0 does not meet; THE BUILDERS MAKE STACKS BETWEEN TRADE DAYS (a short command over the walk and a menu
page of every piece with its known-at word), after the six steps and the stacking are done; and what the forty-seventh session's page names under
LATER.

'''
swap_block("THE WORK, IN ORDER (ordinary thinking unless a job says otherwise", "PUT TO ME AND NOT ANSWERED AT THIS PAGE'S WRITING", WORK)

swap("- HIS D9 (fetch and build trade days 2023-10-04 to 2023-10-13) stays as I left it: not taken now.\n", '''- HIS D9 (fetch and build trade days 2023-10-04 to 2023-10-13) stays as I left it: not taken now.
- WHAT "REAL PAPER TRADE" IS TO BE FIRST: a run of the paper runner with the deciders over a stored research trade day, or ticket 42's real paced
  run. WHY IT IS MINE: every run is on my go, and ticket 42's run, its token and the Pushover keys are mine. THE RECOMMENDATION: the paper runner
  over a stored research trade day first, since it waits on nothing of mine but the go; ticket 42's paced run after it.
''')
swap("Stop after reading so we can discuss. I want to make sure we stay focused and efficient. Tell me before a job that needs my thinking up, and tell\nme when it can come down.",
     "Stop after reading so we can discuss. I want to make sure we stay focused and efficient: two things, short, then the paper trades. Tell me before\na job that needs my thinking up, and tell me when it can come down.")
P.write_text(s, encoding="utf-8")

A = K / "ALL_RESEARCH_IN_ONE_PLACE.md"
t = A.read_text(encoding="utf-8")
a = "\n## 9. OLDER BODIES OF RESEARCH"
assert t.count(a) == 1 and "N-27, WHAT IS NEXT ON HIS WORD" not in t
t = t.replace(a, '- N-27, WHAT IS NEXT ON HIS WORD (PLANNED, NOT STARTED; 2026-12-27 UTC, forty-eighth session; under the four jobs: every piece laid in is a START, HOLD or EXIT piece of a stack): "focus one 2 things. Getting the positive numbers better and getting the negative numbers to at least break even. We are just missing pieces. But we aren\'t going to take hours and hours with this. Make whatever improvement we can and then we need to do real paper trade withthem". PLANNED: ONE MORE LAY OF THE WALK (the third) by the template and one reading of it: (a) on the cells of the entry above that stand above zero, the piece that makes the trade day more; (b) on the cells that stand below zero (his stacks on 2023-10-02 in both readings; reading (ii) under our ways out and on stacks of many trades; the three cells where W-5 was NOT SO), the missing piece that brings the cell to level or above, and where none does, what stood there as a condition not to trade in or to leave fast. Said in words in a dated note before it is walked; both readings side by side; what is reached after sums were seen said to be fitted. It takes up of the OPEN lines above only what it meets; the rest stay open. When it is answered this line says which entry answers it.\n' + a, 1)
A.write_text(t, encoding="utf-8")

D = K / "root-redesign-20261116/ROOT_GAMEPLAN_DECISIONS.md"
d = D.read_text(encoding="utf-8")
d += '''- **HIS QUESTIONS AT THE CLOSE, AND THE FOCUS OF THE NEXT SESSION (2026-12-27 UTC):** (1) "What was rhe pnl for the days individually": answered from the entry N-27, each trade day its own, both readings; nothing was counted for it. (2) He showed a chart of Desktop's (dollars a trade day on one micro, crossing the gap against resting in line; it holds trade day 2023-10-16) and asked "Are these numbers for all days combined or each individual one?": answered from the chart itself (each row of dots one trade day, the figures at each heading the four added). Nothing of the chart is entered and nothing was run for it. It was said to him that his count alone stands above zero on 2023-10-02 on his chart where our writing of his count stood below zero on our walk, and that only the times his count turned would say why. HIS WORD: "No need to do anything else, i was just curious". DECIDED: it is not a job; the next page says so in one line. (3) THE FOCUS: "So tell next session to focus one 2 things. Getting the positive numbers better and getting the negative numbers to at least break even. We are just missing pieces. But we aren't going to take hours and hours with this. Make whatever improvement we can and then we need to do real paper trade withthem so we can get started soon on the real ones". DECIDED AND WRITTEN INTO THE NEXT PAGE: its job 0 is ONE more lay of the walk by the template and ONE reading of it ((a) the cells above zero made more; (b) the cells below zero brought to level or above), then it stops; its job 1 is the paper trades, beginning with the shortest path to a paper run put to him at the session's start; what is left of the earlier pages' jobs 1, 2 and 5 comes after the paper trades are going, except the part a run cannot be made without. "One lay and one reading" as the measure of "not hours and hours", and the order of what follows, are the main session's placing of his words, his to move. PUT TO HIM IN THE PAGE: what "real paper trade" is to be first (the paper runner over a stored research trade day, or ticket 42's real paced run; the recommendation: the first). The planned lay is entered under N-27, the line "WHAT IS NEXT ON HIS WORD".
'''
D.write_text(d, encoding="utf-8")

L = K / "WHAT_IS_DONE_AND_IS_NOT_DONE_AGAIN.md"
l = L.read_text(encoding="utf-8")
l += '''- **FORTY-EIGHTH SESSION, AFTER ITS CLOSING LINE (2026-12-27 UTC): HIS FOCUS FOR THE FORTY-NINTH SESSION IS WRITTEN INTO ITS PAGE AND THE PAGE IS PRINTED TO HIM AGAIN.** Two things, short (one more lay of the walk and one reading: the cells above zero made more, the cells below zero to level or above), then the paper trades; his words are in the decisions file and the planned lay under N-27. Two questions of his were answered from what is already entered (each trade day's sums; how Desktop's chart is read): nothing was counted, walked or run for them, and nothing of the chart is entered. `python3 -m tools.kgraph.auditor_called` run once more at the true close: `COUNTS runs=974 not_audited=0 record_only=106 with_own_row=727 outside_roster=28 auditor_runs=141 no_report=0 plan_no_line=12`, EXIT=0. The tips of the line above stand, markets-data at this line's commit.
'''
L.write_text(l, encoding="utf-8")
print("page lines", s.count("\n"), "widest", max(len(x) for x in s.split("\n")))
