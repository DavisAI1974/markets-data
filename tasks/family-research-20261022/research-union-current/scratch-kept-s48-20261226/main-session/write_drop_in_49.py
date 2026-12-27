"""Writes the drop-in page of the forty-ninth session from the forty-eighth's (his standing paragraphs carried word for word) and enters his answer on the two readings; run once."""
from pathlib import Path
K = Path("/home/user/markets-data/tasks/family-research-20261022/research-union-current")
old = (K / "DROP_IN_FORTY_EIGHTH_SESSION_20261226.md").read_text(encoding="utf-8")
new_page = K / "DROP_IN_FORTY_NINTH_SESSION_20261227.md"
assert not new_page.exists()

def between(a, b):
    i = old.index(a); j = old.index(b, i)
    return old[i:j]

P_BUILD = between("WE BUILD, WE DO NOT PICK A WINNER", "STACK THEM, AND KEEP EVERY PIECE APART TOO")
P_STACK = between("STACK THEM, AND KEEP EVERY PIECE APART TOO", "THE GOAL OF THE STACKING, AND WHERE IT BEGINS")
P_GOAL = between("THE GOAL OF THE STACKING, AND WHERE IT BEGINS", "READ FIRST, IN THIS ORDER")
P_HOW = between("HOW THE RESEARCH IS READ", "NO SCRATCH COPIES OF THE GRAPH")
P_HOLDS = between("HOLDS: no run of any kind", "WHERE IT STANDS AT THE CLOSE")
P_PUT = between("PUT TO ME AND NOT ANSWERED AT THIS PAGE'S WRITING", "Stop after reading so we can discuss.")

page = f'''#run mattpocock-skills to stay focused and finish quickly

Forty-ninth session. THERE IS NO START PAGE. Markets, markets-data and paper-trading-platform are on branch `claude/laughing-pasteur-vwsz4d` (Markets
`4e9eb27`; markets-data its tip; paper-trading-platform `7cf28a1`). `research-union-current/` below is markets-data
`tasks/family-research-20261022/research-union-current/`.

{P_BUILD}{P_STACK}{P_GOAL}THE TEMPLATE OF THE STACKING, AND THE TWO READINGS (my words of 2026-12-26 and 2026-12-27, the forty-eighth session; they hold for every lay and every
reading after it): "remember to use desktop research as the jumping off point. See where his stacks are lacking and you fill in with your pieces"; and
of the page that lays the flip and the six steps as two sides of the same moments and fills the holes in both directions: "That's one. And it might
be the ultimate fix but if nothing else a template of what we want to do". THE TEMPLATE: (1) a hole in a stack of his is named from the walk's own
trades, each trade day its own; (2) the piece of ours that is the missing column there is laid in; (3) the stack is walked beside the stack as it
was, the smaller stacks inside it and each start alone; (4) both ways: his pieces into ours as well; (5) a change is kept where a trade day makes
more and tried on the other two to see whether it carries, never to disqualify; (6) what is found after sums were seen is said to be FITTED, with how
many were looked at. AND ON THE TWO READINGS OF A TRADE, when they were put to me with what each shows: "Keep both readings side by side". WHAT THAT
MEANS FOR THE WORK: every sum of a stack is said in reading (i) (`own`) AND in reading (ii) (`across`), each over the closed trades and with the open
trade's mark; neither is named a trade's result and neither is dropped for the other; a claim and a change kept say in which reading they are SO.

READ FIRST, IN THIS ORDER, AND NOTHING ELSE WHOLE (my rule of 2026-12-25, NOTHING IS DONE TWICE): (1) THE LEDGER,
`research-union-current/WHAT_IS_DONE_AND_IS_NOT_DONE_AGAIN.md`, from its first line that names the forty-eighth session ("THE FORTY-EIGHTH SESSION'S
MACHINE IS SET UP") to its end. (2) This page. (3) Markets `CLAUDE.md`, the standing rules of the research. (4) Of
`research-union-current/ALL_RESEARCH_IN_ONE_PLACE.md` (THE ONLY FILE USED FOR RESEARCH RESULTS): the entry that begins "N-27, THE READING OF THE
WALK", whole, and the two lines under it; its whole tables (section J of THE FULL COUNT TABLES) by the table you need, never whole; other entries by
the cell you need. (5) `research-union-current/root-redesign-20261116/ROOT_GAMEPLAN_DECISIONS.md`, "## Forty-eighth session", whole: my words and
what I decided. (6) FOR JOBS 3, 4 AND LATER, the forty-seventh session's page (`DROP_IN_FORTY_SEVENTH_SESSION_20261226.md`): its jobs 3 and 4, its
LATER, and the two paragraphs this page does not repeat: THE AGENT BUILD DOCUMENTS (read again only where a document changed since Markets
`8cdb7ef`) and MY SEVEN ANSWERS OF 2026-12-26 (of them only (7) is built). (7) ONLY IF A LAY OR A READING OF THE WALK IS TAKEN UP: the fitting's
exact page, its NINTH NOTE whole (`research-union-current/the-fitting-s46/THE_OPTIONS_OF_THE_FITTING_SAID_EXACTLY_20261226.md`, search
`## NINTH NOTE`; the seventh and eighth by the piece you need), `READ-FIRST.txt` in `afterwards/swing-fitting/` on a daily-files branch, and
`research-union-current/THE_RESEARCH_PROCESS_COMBINING_20261130.md` whole. The architect's pages are NOT read again.

{P_HOW}NO SCRATCH COPIES OF THE GRAPH (my word of 2026-12-26: "No scratch copies, just register it to the graphs"): what is to be registered is registered in
the real graph, once. AND NOTHING LIVES ONLY ON A MACHINE: a script that made an entry's figures, an agent's own scripts and outputs, and anything a
later session will need go into git or the daily files IN THE SESSION THAT MAKES THEM. The forty-eighth session's are in
`research-union-current/scratch-kept-s48-20261226/main-session/` (`reading/`: every script that read the walk and every output with its own `EXIT=`
line; `second-lay/`: the file of stacks, the script that wrote it, what the program said it would walk, the walks' outputs, the placing script and
its records; `keep_run.py`, the script that keeps a run; `enter_n27.py`, which wrote the entry and its tables). IT USED NO SCRATCHPAD AND NO SCRATCH
COPY OF THE GRAPH. BOTH LAYS OF THE WALK ARE ON THE DAILY FILES (below), so nothing of them lives only on that machine.

NOTHING TESTED OR READ IN THE FORTY-SECOND TO THE FORTY-EIGHTH SESSION IS DONE AGAIN UNLESS IT CHANGES (`git diff <the ledger's commit>..HEAD -- <the
file>`). NOT MADE AGAIN: the tables of steps 1 to 6, the look-ahead tables, the join tables, the fitting's two tables, the counts of the fitting, THE
WALK'S FIRST LAYS AND ITS SECOND LAY (5,864 stacks walked on each trade day in the second). NOT READ AGAIN: THE READING OF THE WALK (N-27: the bases,
what each misses, his lattice, one change at a time, the claims W-1 to W-5, the two readings). THE CHECK OF THE WALK IS NOT RUN AGAIN while
`root/fitting_walk.py` and its check stand as they are; THE WALK PROGRAM IS NOT READ BY A REVIEWER AGAIN unless it changes (run 1063). WHAT IS NEW
WORK, NOT A REPEAT: a LATER LAY of the walk (new stacks said in a file and walked by `python3 -m root.fitting_walk <trade day> --rows ... --out ...
--name <its name> --stacks <the file>`): no check and no reviewer's read is owed for it, only that the stacks are SAID IN WORDS ON THE PAGE (a dated
note, by the template above) BEFORE they are walked, with what the program says it would walk (`--count-only`) and how many lines of trades it will
make said to me first.

SET UP: put this session's branches on top of the branch named above. THE ONLY GIT COMMANDS THAT TOUCH A REMOTE: `git fetch -q origin <the one named
branch>` and `git push origin HEAD:<this session's branch>`; a file placed on the daily files is one new commit on a `root-rows-<trade day>` branch
pushed by its name without force. NEVER a fetch or a pull without the branch's name; NEVER `--filter=blob:none` on markets-data. NEVER FETCH OR OPEN
ANYTHING OF TRADE DAY 2023-10-18: it is the test, kept unseen. A NEW MACHINE HOLDS NOTHING of `/home/user/out` or `/home/user/wt`: the daily files are
unpacked again from the `root-rows-<trade day>` branches of the three research trade days ONLY IF A JOB READS THEM (their tips after the second lay
was placed: `root-rows-20231002` `82003da`, `root-rows-20231003` `07fb233`, `root-rows-20231017` `61a5598`; the ledger's set-up lines say how, 1 to 3
minutes; the scripts are kept in `scratch-kept-s45-20261226/main-session/`); give `pip install httpx matplotlib anthropic` at the start. A NEW
MARKETS WORKING COPY IS MADE WITHOUT `artifacts/`. AWS is not available: no AWS tool is called (the session offers one, and RunPod, Render, Supabase
and GitHub tools beside it; none is used). TRADE DAY 2023-10-16 IS NOT TOUCHED BY US (only the four trade days enter a calculation; the architect's
table of its starts is not opened; his D10 is mine to decide).

THE MACHINE AND THE CHECKS: 16 GB of memory, 4 cores. THE LOCK RULE: a command read under 2,000 MB takes no lock and runs beside others while 6,000 MB
is free, at most four at once, each its own temporary folder; over 2,000 MB or never measured, the heavy lock (`flock
/home/user/tmp-pytest/heavy.lock`); over 4,000 MB, both (then `flock /home/user/tmp-pytest/research.lock`). Commands whose measured peaks fit
together in the free memory may be run side by side; say so when you do. MEASURED IN THE FORTY-EIGHTH SESSION: `python3 -m root.fitting_walk` on a
lay of 5,864 stacks and about two million lines of trades: 26 to 28 s, 4,021 to 4,287 MB (BOTH LOCKS; the first lays were 2,310 to 2,464 MB);
`--count-only`: 5 s, 1,166 to 1,240 MB, no lock; a script that only reads the walk's files: under 25 s, under 330 MB, no lock. The earlier sessions'
figures: the forty-eighth and forty-seventh sessions' pages. EVERY BRIEF SAYS what the common head
`paper-trading-20261123/run-plans/briefs-s47-20261226/head.md` holds AND THE LINES OF THE AUDITS (auditor run 1061's and the seven of auditor run
1064 are in the ledger, the line "FORTY-EIGHTH SESSION: AUDITOR RUN 1064"). A LONG JOB IS SEVERAL SHORT RUNS. A RUN WHOSE TRANSCRIPT IS KEPT IS NOT
RESUMED. A PLAN'S TOKEN LIMIT IS ON THE TRANSCRIPT'S SUM. NEVER MORE THAN FOUR AGENTS AT ONCE. A plan and a brief are committed before an agent
starts. NO AGENT RUN IS WAITING FOR ITS AUDIT (`python3 -m tools.kgraph.auditor_called`: not_audited=0 at the close of the forty-eighth session); THE
NEXT FREE RUN NUMBER IS 1065. AN AUDIT IS A NEW AUDITOR RUN. A REVIEWER'S COMMAND THAT THE SESSION'S PERMISSION CHECK REFUSES IS NOT RUN FOR IT BY
THE MAIN SESSION.

{P_HOLDS}WHERE IT STANDS AT THE CLOSE OF THE FORTY-EIGHTH SESSION (PROVISIONAL AND GROSS; each trade day and each way its own; NO FEE, FILL OR COST IS IN ANY
RESEARCH FIGURE; no mid price):
- AUDITOR RUN 1064 IS MADE AND KEPT: reviewer runs 1062 and 1063 each inside all of its limits; its seven lines for the next briefs are in the ledger.
- JOB 0, THE READING OF THE WALK, IS DONE AND ENTERED ONCE: `ALL_RESEARCH_IN_ONE_PLACE.md`, the entry "N-27, THE READING OF THE WALK" with its whole
  tables (section J). IN A FEW WORDS (the entry holds the figures; price steps, 2023-10-02 | 2023-10-03 | 2023-10-17): Desktop's five stacks stood
  below zero on 2023-10-02 and above on the other two (the flip stack, reading (i) with the open mark: -66 | +141 | +97). FOUR HOLES NAMED FROM THEIR
  OWN TRADES: the count's side carries the whole sum and on 2023-10-02 stood to buying through the fall; every closed trade below zero on his bailed
  stacks was closed by the bail, and a bail with the next start taken again is level with holding in reading (i) and one more gap in reading (ii); on
  the two trade days his count was right most of the sum is one trade open at the end; his flip stack is out of a trade 47% | 25% | 11% of the trade
  day. OUR PIECES LAID IN: "a big push" measured by how far price fell into OUR low, at the dial's 0.8; our ways out that wait for the lines in place
  of his bail; our starts. THE CLAIMS: W-1 NOT SO on 2023-10-02 and SO on the other two; W-2 SO on the closed trades and level with the mark; W-3 SO
  on four of the five kinds of start in reading (i) and far below zero in reading (ii); W-4 (the count on our low turns where his does not) SO on
  2023-10-02 in 28 of 28 cells, giving back 3 to 19 steps on the other two on the held shapes; W-5 SO in 24 of 27 cells.
- THE SECOND LAY IS SAID (the fitting's page, ninth note), WALKED, PLACED ON THE DAILY FILES AND READ: 5,864 stacks a trade day. 74 of its 5,712
  stacks stand above zero on all three trade days in BOTH readings, with the mark and closed: all of them his shapes held to the count's turning or
  under his bail, 3 to 48 trades a trade day, none under our six ways out. EVERY ONE WAS FOUND AFTER ITS SUM WAS SEEN: fitted, said so in the entry.
- THE TWO READINGS: no stack that took more than 100 trades on a trade day stands above zero on all three trade days in reading (ii), in either lay,
  while most of them do in reading (i). MY ANSWER: "Keep both readings side by side" (above).
- OPEN FROM THE READING, EACH UNDER ITS JOB IN N-27, NONE STARTED: why the count on our low turns on 2023-10-02 where his form does not, and why his
  form makes more on the other two (looked for in the full book and the MBO messages); the 166 stacks of the first lays above zero on all three in
  reading (ii) with the mark only, not yet read one by one; a member of ours as one more layer on a changed count and a changed way out (a third
  change: a third lay); his next big flip against the trade and our ways out under the count on our low, read trade by trade; reviewer run 1063's two
  notes for the next lay and the next run of the check.
- NO PROGRAM OF THE RESEARCH WAS BUILT OR CHANGED IN THE FORTY-EIGHTH SESSION, no check was added, no agent was started after auditor run 1064.
- MY WORD ON THE BUILDERS MAKING STACKS STANDS: "Do it between days at first and we can do that when we're done with the 6 steps and stacking and
  everything". BETWEEN TRADE DAYS FIRST; nothing is built for it yet.
- UNCHANGED: THE FITTING'S CLAIMS (now W-1 to W-5 with them) ARE IN GIT AND NOT YET IN THE GRAPH (ticket 28). STILL OWED FROM BEFORE: the
  forty-seventh session's page, the last lines of its "WHERE IT STANDS".

THE WORK, IN ORDER (ordinary thinking unless a job says otherwise; tell me before a job that needs it up):
1. THE CHECKED COUNTS THE FITTING STILL NEEDS: of N-26 what the reading uses that the counts do not already carry; THE COLUMNS THE FITTING NAMES among
   the 8,448 get their known-at entries (answer 4), with U2 and U3; and the pieces the reading laid in (the count in its forms on both lines; the fall
   into our low; the standings) each with its known-at word.
2. TICKET 28 TO ITS BOX: the new entries (PT-01, PT-02, BS-01 to BS-07, D-08, N-21 to N-27 with THE READING OF THE WALK) and THE FITTING'S CLAIMS
   read into the REAL graph (no scratch copy), the thrown-out claims, the auditor's rows; and an independent challenge of each claim by a reviewer.
3. BEFORE THE NEXT RUN, A BUILDER'S (short runs): as the forty-seventh session's page lists them under its job 3.
4. THE NEXT RUNS, EACH ON A GO FILE OF ITS OWN WITH MY WORDS: as the forty-seventh session's page says under its job 4 (measure first).
5. TICKET 44'S LEFTOVERS, THE PACKET MEND'S LEFTOVERS, tickets 50, 42, 45, 48 as the ledger has them.
LATER, ON MY WORD (put to me when jobs 1 and 2 are done, or sooner if I ask): THE THIRD LAY of the walk and the reading's open lines above, by the
template, said in words before it is walked; THE BUILDERS MAKE STACKS BETWEEN TRADE DAYS (a short command over the walk and a menu page of every
piece with its known-at word), after the six steps and the stacking are done; and what the forty-seventh session's page names under LATER.

{P_PUT}Stop after reading so we can discuss. I want to make sure we stay focused and efficient. Tell me before a job that needs my thinking up, and tell
me when it can come down.
'''
new_page.write_text(page, encoding="utf-8")

A = K / "ALL_RESEARCH_IN_ONE_PLACE.md"
s = A.read_text(encoding="utf-8")
a = "\n## 9. OLDER BODIES OF RESEARCH"
assert s.count(a) == 1 and "N-27, THE TWO READINGS: HIS ANSWER" not in s
s = s.replace(a, '- N-27, THE TWO READINGS: HIS ANSWER (2026-12-27 UTC, forty-eighth session; it answers the line "HIS TO SAY: WHICH OF THE TWO READINGS A TRADE DAY IS READ BY" of the entry above, part (f)): "Keep both readings side by side". WHAT IT MEANS FOR EVERY ENTRY FROM NOW (the main session\'s reading of his words, his to correct): every sum of a stack is said in reading (i) and in reading (ii), each over the closed trades and with the open trade\'s mark; neither is named a trade\'s result and neither is dropped for the other; a claim and a change kept say in which reading they are SO. Nothing of the entry above is counted again for it: it already holds both.\n' + a, 1)
A.write_text(s, encoding="utf-8")

D = K / "root-redesign-20261116/ROOT_GAMEPLAN_DECISIONS.md"
d = D.read_text(encoding="utf-8")
d += '''- **HIS ANSWER ON THE TWO READINGS, AND THE NEXT PAGE (2026-12-27 UTC, after the reading was reported to him with the main session's call that this is the clean break for a new chat):** "Keep both readings side by side, print the drop in". DECIDED: (1) BOTH READINGS OF A TRADE STAND SIDE BY SIDE from now: every sum of a stack is said in reading (i) and in reading (ii), each over the closed trades and with the open trade's mark; neither is named a trade's result, neither is dropped for the other, and a claim and a change kept say in which reading they are SO (entered under N-27, the line "THE TWO READINGS: HIS ANSWER"). This takes the place of "until he says, every claim rests on (i) with (ii) beside". (2) THE DROP-IN PAGE OF THE FORTY-NINTH SESSION is written and printed to him whole: `research-union-current/DROP_IN_FORTY_NINTH_SESSION_20261227.md`. Its order of work is jobs 1 to 5 of his forty-eighth page as they stood (job 0 is done); the reading's open lines and a third lay are placed under LATER, on his word, which is the main session's placing and his to move. The Markets and platform session branches were put on the remote at their unchanged tips (`4e9eb27`, `7cf28a1`) so the page names one branch for all three.
'''
D.write_text(d, encoding="utf-8")

L = K / "WHAT_IS_DONE_AND_IS_NOT_DONE_AGAIN.md"
l = L.read_text(encoding="utf-8")
l += '''- **FORTY-EIGHTH SESSION, ITS CLOSING LINE (2026-12-27 UTC): HIS ANSWER "Keep both readings side by side" IS ENTERED (N-27; the decisions file) AND THE DROP-IN PAGE OF THE FORTY-NINTH SESSION IS WRITTEN (`DROP_IN_FORTY_NINTH_SESSION_20261227.md`).** AT THE CLOSE: Markets `4e9eb27` and the platform `7cf28a1`, unchanged, now also on the remote as `claude/laughing-pasteur-vwsz4d`; markets-data on the same branch at this line's commit; the daily files `root-rows-20231002` `82003da`, `root-rows-20231003` `07fb233`, `root-rows-20231017` `61a5598`. `python3 -m tools.kgraph.auditor_called` at the close: `COUNTS runs=974 not_audited=0 record_only=106 with_own_row=727 outside_roster=28 auditor_runs=141 no_report=0 plan_no_line=12`, EXIT=0 (no agent run after auditor run 1064; the next free run number is 1065; auditor run 1064 is itself an auditor's run and is counted among the 141). NOT DONE IN THIS SESSION, CARRIED TO THE NEXT PAGE: jobs 1 to 5; the reading's open lines; a third lay.
'''
L.write_text(l, encoding="utf-8")
print("page lines", page.count("\n"), "widest", max(len(x) for x in page.split("\n")))
