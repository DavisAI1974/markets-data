"""Writes DROP_IN_FORTY_SEVENTH_SESSION_20261226.md from the forty-sixth session's page (his standing paragraphs kept word for word)
and what the forty-sixth session did. The auditor's lines are passed as a file (argv[1]) and laid in where @AUDIT@ stands."""
import sys
from pathlib import Path
R = Path("/home/user/markets-data/tasks/family-research-20261022/research-union-current")
old = (R / "DROP_IN_FORTY_SIXTH_SESSION_20261226.md").read_text().split("\n\n")
def par(start):
    hit = [p for p in old if p.startswith(start)]
    assert len(hit) == 1, (start, len(hit))
    return hit[0]
audit = Path(sys.argv[1]).read_text().strip()

P = []
P.append("#run mattpocock-skills to stay focused and finish quickly")
P.append("""Forty-seventh session. THERE IS NO START PAGE. Markets, markets-data and paper-trading-platform are on branch `claude/clever-turing-ul12io` (Markets
`8e172b0` or later; markets-data its tip; paper-trading-platform `7cf28a1`). `research-union-current/` below is markets-data
`tasks/family-research-20261022/research-union-current/`.""")
P.append(par("WE BUILD, WE DO NOT PICK A WINNER"))
P.append("""STACK THEM, AND KEEP EVERY PIECE APART TOO (my words of 2026-12-26, the forty-sixth session; they hold for the fitting and everything after it): "I
want us to start spending time to see how we can stack tjings together and use all of pieces of his research or your 6 steps to make extremely
strong strategies. And keep them apart also for when the stack doesn't apply. Have it both ways. Also dipole is great at knowing the flip. Let's see
if we can pair that with the look ahead and other pieces that make sense to you to see what we can come up with. Like I said before, this isn't a
contest or a this or that thing, it's a this and that thing. His dipole flip alone strategy had some holes, maybe you can fill those or add the
dipole flip to your things. Just don't eliminate or rank or discount because something is only part of the picture". On Desktop's addendum 5:
"Desktop did some work for you. His stack did worse than cthe count so you may need to tweak his stuff a little". AND WHERE THE READING BEGINS: "why
don't you also start with Desktops initial research sftacks and make adjustments from there instead of reinventing the wheel so to speak". WHAT THAT
MEANS FOR THE WORK: THE READING OF THE FITTING BEGINS FROM THE ARCHITECT'S OWN STACKS AS HE BUILT THEM (his addenda 2, 4 and 5: his count of big
flips, the higher low, bail 2, his four layers, each as he defined it), laid ON OUR OWN TABLES BY OUR OWN CHECKED PROGRAM, and is ADJUSTED FROM
THERE PIECE BY PIECE (what each of our pieces adds to his stack, what fills its holes, what each bail takes from the count); our stacks S1 to S10
and THE FLIP ALONE stand beside as what they are. My choice 2 stands: none of the architect's figures is entered and none of his programs is run
(they are read as text); his stacks are OPTIONS, never answers, nothing ranked, his figures his own.""")
P.append("""READ FIRST, IN THIS ORDER, AND NOTHING ELSE WHOLE (my rule of 2026-12-25, NOTHING IS DONE TWICE): (1) THE LEDGER,
`research-union-current/WHAT_IS_DONE_AND_IS_NOT_DONE_AGAIN.md`, from the line "THE FORTY-SIXTH SESSION'S MACHINE IS SET UP FOR READING" to its end.
(2) This page. (3) Markets `CLAUDE.md`, the standing rules of the research. (4) THE FITTING'S EXACT PAGE, WHOLE, WITH ITS FOUR DATED NOTES:
`research-union-current/the-fitting-s46/THE_OPTIONS_OF_THE_FITTING_SAID_EXACTLY_20261226.md` (the two tables, the counts, the stacks S1 to S10 and
THE FLIP ALONE each with its claim; the FOURTH NOTE holds the six mends that come first), and beside it `the-fitting-s46/THE_FITTING_DESIGN_20261226.md`.
(5) REVIEWER RUN 1058's HAND-BACK, WHOLE: `research-union-current/paper-trading-20261123/reviews-20261124/REVIEW_RUN_1058_THE_FITTINGS_COUNTS_PROGRAM_AND_THE_MENDS_ON_RUN_1057S_MUSTS.md`.
(6) THE ARCHITECT'S OWN STACKS, where the reading begins: `research-union-current/architect-options-20261226/READ-FIRST.md`, then
`ARCHITECT_OPTIONS_ADDENDUM_5.md` whole and, from the text pages of addenda 2 and 4 (`FOR_CLAUDE_CODE_text_pages/`), how he defines each layer of
his stack (his count of big flips, the higher low, bail 2): as text, his programs not run, the workbook `WHICH_WAY_THE_DAY_IS_GOING.xlsx` kept closed.
(7) `research-union-current/THE_RESEARCH_PROCESS_COMBINING_20261130.md`, WHOLE: how findings are combined, step by step. (8) Of
`research-union-current/ALL_RESEARCH_IN_ONE_PLACE.md` (THE ONLY FILE USED FOR RESEARCH RESULTS): N-27 with its two "WHERE IT STANDS" lines, then
BS-07, BS-06, D-08, N-25, N-26, and BS-01 to BS-05 by the cell you need. (9) `research-union-current/root-redesign-20261116/ROOT_GAMEPLAN_DECISIONS.md`,
"## Forty-sixth session", whole: my words and what I decided. (10) `the-fitting-s46/FIRST_LOOK_AT_20231002_NOT_A_FINDING_20261226.md`: read it so
you know what I was shown; it is NOT a finding, it is not drawn from, and it is not made again as a first look.""")
P.append(par("THE AGENT BUILD DOCUMENTS ARE READ BEFORE ANYTHING IS BUILT") + """ THE FORTY-SIXTH SESSION READ THEM ALL at Markets `8cdb7ef` (the
ledger's set-up line names each): a document is read again only where it changed since (`git diff 8cdb7ef..HEAD -- <the file>`); where none
changed, say what the build is for from this paragraph and that line, and go on.""")
P.append(par("HOW THE RESEARCH IS READ"))
P.append(par("NO SCRATCH COPIES OF THE GRAPH").replace(
    "`research-union-current/scratch-kept-s45-20261226/`, whose READ-FIRST also says what earlier machines held and did not keep).",
    "`research-union-current/scratch-kept-s45-20261226/`, whose READ-FIRST also says what earlier machines held and did not keep; the forty-sixth session's are in `research-union-current/scratch-kept-s46-20261226/main-session/`: the scripts of the reading, the scripts and whole outputs of the first look, the outputs of every check and run, the placing script, the scripts that wrote the record). THE FORTY-SIXTH SESSION USED NO SCRATCHPAD AND NO SCRATCH COPY OF THE GRAPH. ONE THING WAS LEFT ON THAT MACHINE ON PURPOSE: the counts files of the three trade days, because six things are mended in their program before they are made again and placed (below)."))
P.append("""NOTHING TESTED IN THE FORTY-SECOND TO THE FORTY-SIXTH SESSION IS TESTED AGAIN UNLESS IT CHANGES (`git diff <the ledger's commit>..HEAD -- <the
file>`). THE SHORT RUN IS NOT MADE AGAIN. THE EXITS TABLES, THE TABLES OF STEPS 1 TO 6, THE LOOK-AHEAD TABLES, THE JOIN TABLES AND THE FITTING'S TWO
TABLES ARE NOT MADE AGAIN (they are on the daily files: `afterwards/price-swings/`, `swing-turns/`, `swing-candidates/`, `swing-rides/`,
`swing-bails/`, `swing-lows/`, `look-ahead/`, `swing-trades/`, `swing-fitting/`). THE LOOK-AHEAD IS NOT COUNTED AGAIN. THE FOURTEEN CLAIMS ARE NOT
REGISTERED AGAIN. THE MENDS ON REVIEWER RUN 1057's FOUR MUSTS ARE NOT READ AGAIN (run 1058: sound). THE FIRST LOOK AT 2023-10-02 IS NOT MADE AGAIN.
THE ARCHITECT'S PAGES, ZIPS AND ADDENDA ARE NOT READ WHOLE AGAIN (what each holds and how it was read: that folder's READ-FIRST): only the pages
named in (6) above, for his stacks' definitions. WHAT IS MADE AGAIN, BECAUSE ITS PROGRAM CHANGES: the counts of the fitting, after the six mends.""")
P.append("""SET UP: put this session's branches on top of the branches named above. THE ONLY GIT COMMANDS THAT TOUCH A REMOTE: `git fetch -q origin <the
one named branch>` and `git push origin HEAD:<this session's branch>`; a file placed on the daily files is one new commit on a
`root-rows-<trade day>` branch pushed by its name without force. NEVER a fetch or a pull without the branch's name; NEVER `--filter=blob:none`
on markets-data. NEVER FETCH OR OPEN ANYTHING OF TRADE DAY 2023-10-18: it is the test, kept unseen. A NEW MACHINE HOLDS NOTHING of
`/home/user/out` or `/home/user/wt`: the daily files are unpacked again from the `root-rows-<trade day>` branches of the three research trade
days (tips NOW `d5d3e3e` for 2023-10-02, `f95d433` for 2023-10-03, `4b44e2c` for 2023-10-17; the ledger's set-up lines say how, 1 to 3 minutes;
the scripts are kept in `scratch-kept-s45-20261226/main-session/`); give `pip install httpx matplotlib anthropic` at the start. A NEW MARKETS
WORKING COPY IS MADE WITHOUT `artifacts/`. AWS is not available: no AWS tool is called (the session offers one, and RunPod, Render, Supabase and
GitHub tools beside it; none is used). TRADE DAY 2023-10-16 IS NOT TOUCHED BY US (only the four trade days enter a calculation; the architect's
table of its starts is not opened; his D10 is mine to decide).""")
P.append("""THE MACHINE AND THE CHECKS: 16 GB of memory, 4 cores. THE LOCK RULE: a command read under 2,000 MB takes no lock and runs beside others while
6,000 MB is free, at most four at once, each its own temporary folder; over 2,000 MB or never measured, the heavy lock (`flock
/home/user/tmp-pytest/heavy.lock`); over 4,000 MB, both (then `flock /home/user/tmp-pytest/research.lock`). MEASURED IN THE FORTY-SIXTH SESSION,
ALL FOUR UNDER THE HEAVY LOCK (`RESEARCH_DAY=<trade day without dashes>` for the checks): `python3 -m root.swing_fitting` (52 to 79 s, 2,019 to
2,169 MB); `tests/root/test_swing_fitting.py` (12 tests; 360 to 687 s, 2,760 to 3,078 MB); `python3 -m root.fitting_counts` (595 to 747 s, 2,963 to
3,099 MB); `tests/root/test_fitting_counts.py` (5 tests; 82 to 106 s, 3,507 to 3,560 MB). The forty-fifth session's: `tests/root/test_look_ahead.py`
(120 to 133 s, 2,334 to 2,408 MB: the heavy lock); `python3 -m root.look_ahead` (38 to 40 s, about 1,000 MB, no lock);
`tests/root/test_swing_trades.py` (89 to 147 s, 1,391 to 1,711 MB, no lock); `python3 -m root.swing_trades` (15 s, about 1,100 MB, no lock); a
registration or a check of the graph (3 to 6 s, about 800 MB, no lock). EVERY BRIEF SAYS what the common head
`paper-trading-20261123/run-plans/briefs-s46-20261226/head.md` holds AND THE LINES OF AUDITOR RUNS 1053, 1055 AND 1059 (the ledger's closing lines
of the forty-fifth and the forty-sixth session hold them). A LONG JOB IS SEVERAL SHORT RUNS. A RUN WHOSE TRANSCRIPT IS KEPT IS NOT RESUMED. A PLAN'S
TOKEN LIMIT IS ON THE TRANSCRIPT'S SUM. NEVER MORE THAN FOUR AGENTS AT ONCE. A plan and a brief are committed before an agent starts. THE NEXT FREE
RUN NUMBER IS 1060. THE NEXT AUDIT IS A NEW AUDITOR RUN. A LINE WRITTEN FOR THE MAIN SESSION'S OWN WORK NEEDS AN AUDITOR'S ROW TOO. A CHECK THAT
SAYS A RULE THE SAME WAY THE PROGRAM DOES CANNOT SEE A FAULT IN THE RULE (reviewer run 1058: the later tick): a recount says the page's words its
own way.""")
P.append(par("HOLDS: no run of any kind without my go"))
P.append("""WHERE IT STANDS AT THE CLOSE OF THE FORTY-SIXTH SESSION (PROVISIONAL AND GROSS; each trade day and each way its own; NO FEE, FILL OR COST IS IN ANY
RESEARCH FIGURE; no mid price):
- MY DECISIONS OF THE FORTY-SIXTH SESSION (the decisions file holds my words): the workbook `WHICH_WAY_THE_DAY_IS_GOING.xlsx` STAYS CLOSED; the
  architect's D9 IS NOT TAKEN NOW (no trade day fetched or built; decided with my answer 5 once the fitting is read; trade day 2023-10-16 is no
  longer a trade day nobody has opened); his F9 STAYS OUT OF THE FITTING. MY GO ON THE FITTING ("Yes to all three, you have my go and I'll raise
  your thinking"): (1) NO SIZE OF "BIG" IS CHOSEN (the count of flips is carried at every tenth of standing and weighted by standing: 51 forms,
  each of the four figures of the push that ended and their mean beside them); (2) THE ARCHITECT'S READINGS ARE MADE AGAIN BY OUR OWN CHECKED
  PROGRAM; (3) THE FIRST SECOND AFTER 18:00 IS ITS OWN PIECE. THE GO IS FOR research tables on stored files: the page of claims, the two tables,
  the reviewer reads, the counts. It is NOT a go for a paper run, a run of the rules or an order.
- THE FITTING'S EXACT PAGE is written with every column, every count and every stack's claim, committed BEFORE any table of the fitting existed,
  read by reviewer run 1056 before the build (sixteen musts taken into its second writing). It has four dated notes; nothing on it was changed
  after a table was read except by a dated note that says so.
- THE TWO TABLES ARE BUILT, CHECKED, READ AND PLACED. `root/swing_fitting.py` (Markets `558ff91`): every call of the two stored lines on its own
  line (7,005 | 7,158 | 6,413 lines, 786 columns) and the pieces laid as layers beside every start of the join table (21,949 | 23,501 | 22,180
  lines, 1,029 columns), by `trade_line`, so the join table is not made again and my answer 7 is met. 12 recounts by a second method passed on
  each of the three trade days. Reviewer run 1057 read it after the build (four musts, mended); reviewer run 1058 read the mends (sound). ON THE
  DAILY FILES: `afterwards/swing-fitting/` on `root-rows-20231002` `d5d3e3e`, `root-rows-20231003` `f95d433`, `root-rows-20231017` `4b44e2c`
  (READ-FIRST, the receipt, the two tables). A column empty on every line of a trade day is stored with no type (READ-FIRST says so).
- THE COUNTS ARE BUILT AND PASSED THEIR OWN CHECK, AND ARE NOT PLACED: SIX THINGS ARE MENDED FIRST. `root/fitting_counts.py` (Markets `8e172b0`,
  committed as PROPOSED) lays every member alone, in sets of two and in the stacks' claim sets, under every way out (our ten; the count turning;
  the first of a way out and the count turning; bail 2, the way back in, then the count turning), each count with 20 slid counts, its distinct
  closing ticks, origins and runs. REVIEWER RUN 1058's SIX MUSTS (the page's FOURTH NOTE says each with its mend; no claim changes): M1 two of the
  five standings and three other numbers were laid by their sign, not their third; M2 from a later tick, a line that closed inside that tick's
  own exchange event was counted "unchanged" instead of apart; M3 S10's claim is the same start under two ways out, line by line, and no lay did
  that; M4 S1's and S7's claim groups were split by what came later; M5 half of S3's claim (the quote bail at the first event's end) was counted
  nowhere; M6 the slid counts say nothing beside a way out that itself depends on the member laid (six cases; a second slide among the lines that
  can be read is the mend for three of them). ITS NOTES are on the page too. The counts files were left on that machine and are made again.
- A FIRST LOOK AT TRADE DAY 2023-10-02 WAS GIVEN ME IN THE CHAT, ON MY ASK, BEFORE RUN 1058 HAD READ THE PROGRAM. It is kept
  (`the-fitting-s46/FIRST_LOOK_AT_20231002_NOT_A_FINDING_20261226.md`, with which of the six musts touch its figures) and IS NOT A FINDING: one
  trade day, an unreviewed program. THE MAIN SESSION HAS SEEN RESULTS OF 2023-10-02 for those lays (S10, S1, the size at the best quote, the size
  beside one form of the count): the page's third note says so, and a claim read on that trade day says it beside its count. What I was told
  then, in plain words, to be read again on all three trade days after the mends and never carried as a result: a bail in front of the count
  closed most starts about a step below; a way back in after bail 2 gave most of it back; held to the count turning alone, about 2,000 lines
  shared about 15 closing ticks (one happening seen many times); which figure measures the push changes the picture; the call first (S1) stood
  about even; the size at the best quote leaned as D-08 says where the start was at the low or above, and the two together stood furthest apart
  under the exit state.
- NO FINDING OF THE FITTING IS ENTERED YET. Entry N-27 of the one research file has two "WHERE IT STANDS" lines and no result.
- THE FITTING'S CLAIMS (the stacks S1 to S10 and THE FLIP ALONE) ARE IN GIT AND NOT YET IN THE GRAPH: they are registered in the real graph, once,
  with the other new entries (ticket 28), each naming the page and its commit and saying that the architect and the main session had looked at
  the three research trade days before it was written.
- THE AGENT RUNS OF THE FORTY-SIXTH SESSION: reviewer 1056 (the page before the build), reviewer 1057 (the two-table program), reviewer 1058 (the
  counts program and the mends), each hand-back word for word in `paper-trading-20261123/reviews-20261124/`, each transcript kept; performance
  auditor run 1059 audited the three. @AUDIT@
- UNCHANGED FROM THE FORTY-FIFTH SESSION'S CLOSE: the six steps of the bigger swings (BS-01 to BS-07) and the look-ahead (D-08) are built,
  checked, read, placed and entered; the fourteen claims of step 6, part 2, are registered and none has an independent challenge yet; THE GRAPH
  IS BEHIND THE RESEARCH FILE (PT-01, PT-02, BS-01 to BS-07, D-08, N-21 to N-27 are in the file and not in the graph: ticket 28); the two mends
  `9a114ad` (look-ahead) and `8cdb7ef` (join table) WERE READ by reviewer run 1057 with the two-table program (the ledger's line of run 1057 says
  what it found). STILL OWED FROM BEFORE: the first looks of BS-04 and BS-05 and the steps of the way in made again by a checked program (N-21
  (g)); the hold reading of the older natural gas work on our trade days (N-23 (g)); N-21 (a), the known-at entry of
  `calc-research_columns.humps_begun_between_ticks`, before any run. WHAT "UNSEEN" COVERS: entry M-10 (my answer 5).""")
P.append("""THE WORK, IN ORDER:
0. THE FITTING (N-27), IN THREE PIECES.
   (a) THE SIX MENDS OF REVIEWER RUN 1058 in `root/fitting_counts.py` and `tests/root/test_fitting_counts.py`, with its notes that are cheap to
   take (the check holds that every lay is there with every line; the three tables' sha256 in the check's fixture; the trade day's own net way
   in the receipt; S10 named in the receipt's stacks; the calls' sets for S3; the next call's standing under "less x1"; `slides_made` said
   truly). The page's fourth note is the plan: nothing in it needs a new design. Whether the two tables are given declared types for a wholly
   empty column is decided there (if they are, the two tables are made again and placed again as a new commit; if not, READ-FIRST already
   names it). Then the checks green on ALL THREE trade days before the commit; ONE reviewer read of the mends (plan and brief committed first);
   the counts made again on the three trade days and PLACED in `afterwards/swing-fitting/` with their lines added to READ-FIRST. Code work:
   ordinary thinking is enough for it.
   (b) THE ARCHITECT'S OWN STACKS LAID ON OUR TABLES (TELL ME TO TURN MY THINKING UP BEFORE THIS: this is where). Before a count of them is read: write, as a dated note on the page, EACH OF HIS STACKS AS HE
   BUILT IT, in our columns (which form of the count is nearest his "big flips" and why no one form is chosen: all 51 stand; his higher low as
   our kind of start; his bail 2 as our b2; his four layers of addendum 5; the first second apart), each with its claim and what would show it
   does not hold on a cell, and what in his definition our tables do not hold. A reviewer reads that note before it is counted. Then each is
   laid by the counts program's own function (one lay, one way of counting), under every way out, each trade day and way its own.
   (c) THE READING, ON ALL THREE TRADE DAYS (my thinking stays up). Begin from his stacks as laid in (b) and
   ADJUST PIECE BY PIECE: what each of our pieces adds, what fills a hole, what each bail takes from the count, where the look-ahead is the last
   layer on a start already called, where the flip alone stands when no stack applies. S1 to S10 and THE FLIP ALONE are read beside. HOW IT IS
   READ: no right or wrong, only why and how; start with the ones that went our way and set them aside; stack, add and caveat on the rest; what
   cannot be explained becomes the conditions not to trade in or to leave fast. A count is read beside its distinct closing ticks, origins and
   runs first, then its slid counts WHERE THEY CAN BE READ (the page's M6), then the same line under two ways out. A value of one trade day is
   counted on the other two to see whether it carries, never to disqualify it. WHAT IS FOUND is entered in `ALL_RESEARCH_IN_ONE_PLACE.md` under
   the job it serves, in the same commit as its line in the decisions file and the ledger. A report to me says what stood and what came, each
   trade day its own; it sets no piece over another and names no best one.
1. THE CHECKED COUNTS THE FITTING STILL NEEDS: of N-26 what the reading uses that the counts do not already carry; THE COLUMNS THE FITTING NAMES
   among the 8,448 get their known-at entries (answer 4), with U2 and U3.
2. TICKET 28 TO ITS BOX: the new entries (PT-01, PT-02, BS-01 to BS-07, D-08, N-21 to N-27) and THE FITTING'S CLAIMS read into the REAL graph
   (no scratch copy), the thrown-out claims, the auditor's rows; and an independent challenge of each of the fourteen claims by a reviewer.
3. BEFORE THE NEXT RUN, A BUILDER'S (short runs): N-21 (a), the known-at entry; the stored program's own starts and their other side laid
   (`row_deciders.PROGRAM_NOT_LAID`) and ITS ENDING BY ITS OWN WAIT OFFERED AS AN EXIT PIECE (answer 3); the four journal rows "not scored: the
   feed lacks t.exhaustion"; reviewer 1027's open points; THE TRADE COUNT OF 2023-10-17 FROM THE STORED ROWS ALONE (answer 1); the check that a
   load of the run record adds no repeat line for run 244 (answer 2); U1, U5 and U6 of addendum 1 (answer 6).
4. THE NEXT RUNS, EACH ON A GO FILE OF ITS OWN WITH MY WORDS. A whole trade day does not fit as built. BY MY ANSWER 5: MEASURE FIRST (one hold call
   taken apart, early and late in the kept half hour; how many trades stand open through a whole trade day with the starts and the picking piece
   only), then R4 and R3, then R1 and R2, each shown old against new on the kept half hour to lose nothing before it is used; R9 is not taken. Each
   measure and each change is a short run of its own; no paper run without my go.
5. TICKET 44'S LEFTOVERS, THE PACKET MEND'S LEFTOVERS, tickets 50, 42, 45, 48 as the ledger has them.
LATER, NAMED IN N-21 TO N-23 AND NOT STARTED: the book at the low and the MBO messages of the break (the size pulled against the size added);
the facts layers, the deeper book and the outside figures laid on the candidates; the flow over 300 seconds beside the 60-second line; what a
decider can know at the tick of which way the trade day is going.""")
P.append(par("MY SEVEN ANSWERS OF 2026-12-26").replace(
    "NOTHING OF THEM IS BUILT YET.",
    "OF THEM ONLY (7) IS BUILT: the two holds stand as columns on the trades in the fitting's table of starts, beside the join table by `trade_line` (the join tables were NOT made again: no need), and the mends `8cdb7ef` and `9a114ad` were read by reviewer run 1057. The rest is not built yet."))
P.append("""PUT TO ME AND NOT ANSWERED AT THIS PAGE'S WRITING (each is mine; none is taken up until I answer; none holds the fitting back):
- THE ARCHITECT'S D10: bring trade day 2023-10-16 into the swing tables. WHY IT IS MINE: only the four trade days enter a calculation, and any
  other use is put to me first; it also bears on my answer 5 (he built and looked at that trade day, so it is not a trade day nobody has
  opened). THE RECOMMENDATION: not now; decide it with D9 and my answer 5 once the fitting has been read on the three trade days, because a
  fourth research trade day is worth most when there is a fitted strategy to count on it.
- HIS F17 (the size of a trade by its layers) and F18 (orders rested in line, his F9 measured). WHY THEY ARE MINE: how a decider sizes and
  picks, and every fill question, are mine. THE RECOMMENDATION: both wait for the paper runs; neither enters a research figure.
- HIS D9 (fetch and build trade days 2023-10-04 to 2023-10-13) stays as I left it: not taken now.
A new question is put to me in plain words, with what it is, why it is mine, and your recommendation.""")
P.append("""Stop after reading so we can discuss. I want to make sure we stay focused and efficient. The first job is the six mends (code, ordinary
thinking); the reading comes after them: tell me to turn my thinking up BEFORE the architect's stacks are written in our columns and read.""")
text = "\n\n".join(P).replace("@AUDIT@", audit) + "\n"
assert "@" not in text.replace("@AUDIT@", ""), [l for l in text.split("\n") if "@" in l]
(R / "DROP_IN_FORTY_SEVENTH_SESSION_20261226.md").write_text(text)
print(len(text), text.count("\n"))
