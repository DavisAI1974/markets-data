"""Fifty-first session's close: his word on where the agent is asked is entered (the decisions file, the plan, entry N-30, the ledger) and the fifty-second session's drop-in page is written.
His standing frames are taken word for word from the fifty-first session's page (its lines 7 to 69, 83 to 90 and 133 to 137). Run once."""
import pathlib, textwrap
U = pathlib.Path(__file__).resolve().parents[2]
old = (U / "DROP_IN_FIFTY_FIRST_SESSION_20261227.md").read_text().split("\n")
frames, how, holds = old[6:69], old[82:90], old[132:137]
assert frames[0].startswith("WE BUILD, WE DO NOT PICK A WINNER") and frames[-1].startswith("it is in before we go live.")
assert how[0].startswith("HOW THE RESEARCH IS READ") and holds[0].startswith("HOLDS: no paper run without my go") and holds[-1].startswith("more trade days are brought in.")
W = lambda s, ind="": textwrap.fill(" ".join(s.split()), width=150, subsequent_indent=ind, break_long_words=False, break_on_hyphens=False)
P = []
P += ["#run mattpocock-skills to stay focused and finish quickly", ""]
P += [W("""Fifty-second session. THERE IS NO START PAGE. Markets, markets-data and paper-trading-platform are on branch `claude/vigilant-fermat-km9xtf` (Markets `87dca37`; markets-data its tip;
paper-trading-platform `7cf28a1`). `research-union-current/` below is markets-data `tasks/family-research-20261022/research-union-current/`."""), ""]
P += frames + [""]
P += [W("""WHERE THE AGENT IS ASKED, AND THE TWO BUILD DAYS SIDE BY SIDE (my words of 2026-12-29, the fifty-first session): "Yes run the two build days side by side"; "Make mend run. Go with your
recommendations"; "Do your recommendation for 1 and I'll finish the other questions in next session". WHAT THAT MEANS FOR THE WORK: a builder's check pass is two chains at once, one a build day, each
under a lock of its own trade day, nothing else heavy beside them; the one heavy lock stands for everything else. THE AGENT IS ASKED WHEREVER A LINE BEGINS (one question at each tick at which one
line or more is handed: 14,565 questions on trade day 2023-10-03, 13,345 on 2023-10-17), never only at the ticks with a call (that left out every start of table 0 and 72 of the 86 base stacks). The
timed sample of three models is made first, on trade day 2023-10-03, from those same ticks, and I choose the model after it; the whole-day run is on 2023-10-03 first, then 2023-10-17 to see whether
it carries. THE 86 STACKS ARE FITTED TO THE THREE TRADE DAYS, the asked one among them: every run that offers them says so, and no stack's `why` text is ever handed to an agent."""), ""]
P += [W("""READ FIRST, IN THIS ORDER, AND NOTHING ELSE WHOLE (my rule of 2026-12-25, NOTHING IS DONE TWICE): (1) THE LEDGER, `research-union-current/WHAT_IS_DONE_AND_IS_NOT_DONE_AGAIN.md`, from its line
"THE FIFTY-FIRST SESSION'S MACHINE IS SET UP" to its end. (2) This page. (3) Markets `CLAUDE.md`, the standing rules of the research (not changed in the fifty-first session). (4) Of
`research-union-current/ALL_RESEARCH_IN_ONE_PLACE.md` (THE ONLY FILE USED FOR RESEARCH RESULTS): the lines joined on 2026-12-29 under entry N-28, the entry "N-29, ... THE INTRADAY PIECE" and the
entry "N-30, ... THE RUN IN WHICH EVERY PIECE IS OFFERED AND AN AGENT CHOOSES" with its joined lines, whole; other entries by the cell you need. (5)
`research-union-current/root-redesign-20261116/ROOT_GAMEPLAN_DECISIONS.md`, "## Fifty-first session", whole: my words and what I decided. (6) THE PLAN OF THE QUESTION, whole (122 lines; where its
section 7 and the sections above it differ, section 7 stands): `research-union-current/the-agents-choose-s51/PLAN_THE_QUESTION_AT_A_LINE_AND_THE_TIMED_SAMPLE_20261229.md`. (7) ONLY IF THE QUESTION IS
BUILT: reviewer run 1120's report (`paper-trading-20261123/reviews-20261124/REVIEW_RUN_1120_THE_MENDS_THE_THREE_STORED_PROGRAMS_AND_THE_PLAN_OF_THE_QUESTION.md`), `tools/decider/stack_trader.py`
(524 lines), scout run 1117's report on what each decider is set to
(`paper-trading-20261123/scout-20261124/SCOUT_RUN_1117_WHAT_EACH_DECIDER_IS_SET_TO_TODAY_AND_HOW_IT_IS_ASKED.md`) and `paper-trading-20261123/KEYS_WHERE_THEY_ARE.md`. The architect's pages are NOT
read again."""), ""]
P += how + [""]
P += [W("""NO SCRATCH COPIES OF THE GRAPH (my word of 2026-12-26: "No scratch copies, just register it to the graphs"): what is to be registered is registered in the real graph, once. AND NOTHING LIVES ONLY
ON A MACHINE: a script that made an entry's figures, an agent's own scripts and outputs, and anything a later session will need go into git or the daily files IN THE SESSION THAT MAKES THEM. The
fifty-first session's are in `research-union-current/scratch-kept-s51-20261229/main-session/` (`keep_run.py` and `line_run.py`, which keep a run and write its line; the scripts that wrote each brief,
each entry and this page; `checks-and-runs/`: every output a hand-back or the ledger cites, builder run 1119's whole; `work-1-figures/`: the counts for the question and the page of what was put to
me, with its two corrections; `setup/`: how trade day 2023-10-02 was put in place). THE RECORD OF THE ONE RUN ON TRADE DAY 2023-10-02 IS IN GIT (markets-data
`paper-trading/the-widened-real-time-root-on-trade-day-20231002-20261229/`). IT USED NO SCRATCH COPY OF THE GRAPH."""), ""]
P += [W("""NOTHING TESTED, READ OR RUN IN THE FORTY-SECOND TO THE FIFTY-FIRST SESSION IS DONE AGAIN UNLESS IT CHANGES (`git diff <the ledger's commit>..HEAD -- <the file>`). NOT MADE AGAIN: everything the
fifty-first session's page lists; THE JOIN and THE LAST PART OF THE WIDENING (builder runs 1111 and 1113) and THE MENDS (builder run 1119) with every check of theirs on both build days; THE ONE RUN
OF THE WIDENED REAL-TIME ROOT ON TRADE DAY 2023-10-02 (its go allowed one run and it is used); the look-up of what each decider is set to (scout run 1117); the count of the ticks at which a line
begins. NOT READ AGAIN: the whole diff of the widening, Markets `4c37c5e` to `a186b1e` (reviewer run 1115); the mends' diff `a186b1e` to `87dca37`, the three stored programs
`root/swing_candidates.py`, `root/crypto_ng_tick.py` and `root/tape.py`, and the plan of the question as it stood before its section 7 (reviewer run 1120). WHAT IS NEW WORK, NOT A REPEAT: the
question and the timed sample built and read; the sample itself; a run in which an agent chooses: EACH PAPER RUN NEEDS A GO OF ITS OWN FROM ME."""), ""]
P += [W("""SET UP: put this session's branches on top of the branch named above. THE ONLY GIT COMMANDS THAT TOUCH A REMOTE: `git fetch -q origin <the one named branch>` and `git push origin HEAD:<this
session's branch>`; a file placed on the daily files is one new commit on a `root-rows-<trade day>` branch pushed by its name without force. NEVER a fetch or a pull without the branch's name; NEVER
`--filter=blob:none` on markets-data. NEVER FETCH OR OPEN ANYTHING OF TRADE DAY 2023-10-18: it is the test, kept unseen. TRADE DAY 2023-10-16 IS NOT TOUCHED BY US. A NEW MACHINE HOLDS NOTHING of
`/home/user/out`, the walls or the review copies; `/home/user/planes.git`, if the machine comes with it, is not listed and not opened. The daily files of the two build days are unpacked again from
their `root-rows-<trade day>` branches ONLY IF A JOB READS THEM (tips: `root-rows-20231003` `b0c7be8`, `root-rows-20231017` `9a7fc2e`; the script:
`scratch-kept-s50-20261227/main-session/setup/fetch_build_days.sh`, 1 to 3 minutes; the wall of a trade day is a folder of links to its `rows-<N>-part*.parquet` and
`book-pictures-<N>-part*.parquet` only); trade day 2023-10-02 (`root-rows-20231002` `16990a8`) is not needed again and is opened by no agent; `/home/user/out/bin/peak` is made from the kept copy;
give `pip install httpx matplotlib anthropic pyarrow numpy pytest` at the start. `export GIT_OPTIONAL_LOCKS=0` is the first line of every command. A NEW MARKETS WORKING COPY IS MADE WITHOUT
`artifacts/`. AWS is not available: no AWS tool is called (the session offers one, and RunPod, Render, Supabase and GitHub tools beside it; none is used). THE KEY: whether `ANTHROPIC_API_KEY` is in
the session is looked at by its name only (`python3 -c "import os; print('ANTHROPIC_API_KEY' in os.environ)"`); its value is never printed, written or asked for in the chat; the session's
own `ANTHROPIC_BASE_URL` is not ours to use."""), ""]
P += [W("""THE MACHINE AND THE CHECKS: 16 GB of memory, 4 cores. THE LOCK RULE: a command read under 2,000 MB takes no lock and runs beside others while 6,000 MB is free, at most four at once, each its own
temporary folder; over 2,000 MB or never measured, the heavy lock (`flock /home/user/tmp-pytest/heavy.lock`); over 4,000 MB, both (then `flock /home/user/tmp-pytest/research.lock`); A BUILDER'S
CHECK PASS is two chains at once, one a build day, each under its own lock (`heavy-20231003.lock`, `heavy-20231017.lock`), nothing else heavy beside them. MEASURED ON MARKETS `87dca37` (builder run
1119; 2023-10-03 | 2023-10-17, the two chains side by side): `tools.decider.real_time_feed` in `facts-only` 162.8 | 149.2 s, 2,043 | 1,971 MB; `tools.decider.real_time_compare` 17.8 | 16.7 s,
2,206 | 2,080 MB; `tests/root_real_time/test_widening_1.py` 93.5 | 77.5 s, 2,996 | 2,880 MB; `test_widening_2.py` 1,641 | 1,622 MB; `test_widening_3a.py` 2,175 | 2,103 MB; `test_widening_3b.py`
2,020 | 1,947 MB; `test_slices_1_2.py` 2,504 | 2,256 MB; `test_slices_3_4.py` 2,278 | 2,163 MB; `test_slice_5.py` 2,195 | 2,164 MB (each 65 to 107 s); `tests/agent_program/test_real_time_feed.py`
649.8 | 591.6 s, 5,461 | 5,049 MB; `test_real_time_cut_tape.py` 542.2 | 525.5 s, 2,978 | 2,806 MB; a builder's whole pass on both build days about 35 minutes. The main session's count scripts over
the place columns of the stack layers: 0.5 s, 76 to 168 MB (no lock). The earlier sessions' figures: their pages. EVERY BRIEF SAYS what the common head
`paper-trading-20261123/run-plans/briefs-s51-20261229/head.md` holds (the lines of every auditor run up to 1121 are in it; its last block of what the machine holds names Markets `a186b1e` and is
brought to `87dca37` and to the new machine before the first brief). A LONG JOB IS SEVERAL SHORT RUNS. A RUN WHOSE TRANSCRIPT IS KEPT IS NOT RESUMED. A PLAN'S TOKEN LIMIT IS ON THE TRANSCRIPT'S SUM.
NEVER MORE THAN FOUR AGENTS AT ONCE. A plan and a brief are committed before an agent starts. AN AGENT'S NOTICE THAT IT IS "completed" OR WAITING ON ITS OWN WORK IS NOT ACTED ON: only its hand-back
is. A STATEMENT OF FACT PUT TO ME IS HELD AGAINST THE FILE IT RESTS ON BEFORE IT IS SENT (two of the fifty-first session's were wrong). NO AGENT RUN IS WAITING FOR ITS AUDIT (`python3 -m
tools.kgraph.auditor_called --data /home/user/markets-data`: runs=1031, not_audited=0, no_report=0, EXIT=0 at the close of the fifty-first session; auditor run 1121's own run is read by the next
auditor). THE NEXT FREE RUN NUMBER IS 1122. AN AUDIT IS A NEW AUDITOR RUN. A REVIEWER'S COMMAND THAT THE SESSION'S PERMISSION CHECK REFUSES IS NOT RUN FOR IT BY THE MAIN SESSION."""), ""]
P += holds + [""]
P += [W("""WHERE IT STANDS AT THE CLOSE OF THE FIFTY-FIRST SESSION (PROVISIONAL AND GROSS; each trade day and each way its own; NO FEE, FILL OR COST IS IN ANY RESEARCH FIGURE; no mid price):""")]
for b in [
"""THE WIDENING IS FINISHED (work 0 of the fifty-first page, all five parts). Markets `87dca37`, PUSHED, the branch's tip: the real-time ROOT (`root_real_time/`) makes at the tick everything the three
stack layers hold: every kind of line, all ten ways out, all 51 forms of the count, all 317 members. HELD TO THE STORED LAYERS WITH 0 DIFFERENCES AND NOTHING NOT MADE on both build days (2023-10-03:
30,659 lines, 7,158 calls, 273,065 closes; 2023-10-17: 28,593, 6,413, 253,846) and, by the main session's one run, on trade day 2023-10-02, which no builder opened (28,954, 7,005, 258,286; made at
`a186b1e`, before the mends, which change no value: every file byte-equal on the build days). A whole trade day of the calculations in about two and a half minutes at 2.0 GB. NO VALUE WAS FOUND THAT
CANNOT BE KNOWN AT ITS TICK.""",
"""READ TWICE BY THE REVIEWER, EACH READ AUDITED: the whole widening (run 1115), then the mends with the three stored programs the first read had not opened (run 1120). NOTHING MUST BE MENDED IN THE
PACKAGE, THE FEED OR THE COMPARE. OPEN ON THEM, none changing a value (reviewer run 1120, B-8 to B-14): no header count for the 300-second flow line's reads; a full disk still leaves a half-written
file; only the earliest counted case of any line is attached to a difference; a column missing from a stored file is a traceback, not named; the stacks file is read twice; no stop for a tick received
before the open; and B-12, put to me below. They are carried in the next builder run that touches those two programs.""",
"""NEVER EXERCISED AFTER THE WIDENING: the stack trader's mode of the run program (its last run was on Markets `4c37c5e`; by reading, the 86 stacks are handed the same keys, values and order); the
compare's ten counts of the trades; a go that is no check's through the run program's `main()`; a failed write. STILL NEVER MET on any of the three trade days: trades leaving the span at a later
row's own nanosecond; a clear of the book inside a trade day; the compare meeting a difference in a whole-day run.""",
"""A GO THAT IS NO CHECK'S IS NOW HELD TO GIT: it must be committed in markets-data `paper-trading/go/` and equal the commit's bytes before its run, its runs are counted over every record of that
folder, and a go for the trader names the sha256 of its stacks file.""",
"""WORK 1, THE RUN IN WHICH AN AGENT CHOOSES (entry N-30): PLANNED, NOT BUILT, NOT RUN. The three things were put to me and I answered: how it is asked (wherever a line begins, one question a tick,
the answer for each line `take` or `skip` with a way out in the walk's own form, what it rests on and why); the model after a timed sample; trade day 2023-10-03 then 2023-10-17. THE PLAN is written,
read by reviewer run 1120 and corrected from it (its section 7): each base stack is handed by its number and its own words, never its `why`; the question keeps its own full state from the calls;
each line of table 1 is handed its own call's row; nothing of `stack-closes`, no result and nothing later is handed.""",
"""WHAT STANDS TODAY FOR A DECIDER (scout run 1117): no decider is set to any model; the only code that calls a model is the platform's `paper_platform/agent_launcher.py`; the door is the mailbox
(`paper_platform/answers.py`, `tools/decider/serve.py`). NO KEY IS IN THE SESSION, and the session's own tool refuses to save one for the model's host; the host itself is reachable.""",
"""WHAT A TRADE DAY OF QUESTIONS COSTS, GUESSED FROM CHARACTER COUNTS AND LIST PRICES, NOTHING SENT TO A MODEL: at 14,565 questions about 13 dollars on `claude-haiku-5-5`, 250 on `claude-sonnet-5-6`,
500 on `claude-opus-5-6`, 950 on `claude-fable-5-2`; about half as a batch. How long an answer takes is not published: the timed sample measures it.""",
"""NO AGENT CHOOSES YET. UNCHANGED: THE FITTING'S CLAIMS AND EVERYTHING OF THE FORTY-NINTH TO THE FIFTY-FIRST SESSIONS ARE IN GIT AND NOT YET IN THE GRAPH (ticket 28)."""]:
    P.append(W("- " + b, "  "))
P += ["", "THE WORK, IN ORDER:"]
for n, b in enumerate([
"""MY ANSWERS, FIRST (they are under PUT TO ME below; put them to me again in plain words, short, with your recommendation): where the key goes; whether the agent is also handed how earlier lines
closed; the settlement window. The build of step 1 does not wait on them (earlier lines' closes are not handed until I say); the sample waits on the key.""",
"""BUILD THE QUESTION AND THE TIMED SAMPLE: one builder run, its plan and brief committed first, from the plan of the question (sections 2, 3, 5, 6 and 7): `tools/decider/agent_question.py` (what an
agent is handed at a tick at which a line begins, and the reading of its answer) and `tools/decider/agent_sample.py` (the sample; `--dry` sends nothing), each with its checks on both build days: no
`why` text in any question; nothing later than the tick (the prefix check on the real-time ROOT over cut rows); every reading of every base stack on every line, passing or not, equal to the walk's.
Then one reviewer's read of its diff and one audit. THEN THE TIMED SAMPLE, where the key is: every 72nd tick at which a line begins on trade day 2023-10-03 (203 questions) to `claude-haiku-5-5`,
`claude-sonnet-5-6` and `claude-opus-5-6`, one request at a time; about 10 dollars, stopped at 25; before it is sent say in one line what it sends and what it can show. Then put to me, with the
measured seconds and tokens of each model beside how fast the tape moves and what a whole trade day costs, your recommendation: which model the decider runs on is mine.""",
"""THE TRADER THAT LAYS THE AGENT'S ANSWERS (the plan's section 4 and A-3 of its section 7; put to me first: each take its own trade, with the one-at-a-time reading beside it from the same answers)
and THE WHOLE-DAY RUN on trade day 2023-10-03 under a go file of its own that holds my words, committed before its run. It needs my go; before it say how many trades it will make a line for and what
it can show that is not already shown. Then 2023-10-17.""",
"""THE INTRADAY PIECE (N-29), before we go live: design first, put to me (how a change made during a trade day is judged, who may change a stack while the market is open, what stops a change that
makes the day worse); a stack made at a tick is used only on ticks after it and is said to be fitted.""",
"""WHAT IS LEFT OF THE EARLIER JOBS (the forty-ninth session's page, its job 2, unchanged): the rest of the checked counts and the known-at entries; ticket 28; ticket 44's leftovers, the packet mend's
leftovers, tickets 50, 42, 45, 48 as the ledger has them."""]):
    P.append(W(f"{n}. " + b, "   "))
P.append(W("""LATER: the open lines of the readings of the walk (N-27); THE BUILDERS MAKE STACKS BETWEEN TRADE DAYS; and what the forty-seventh session's page names under LATER."""))
P += ["", W("""PUT TO ME AND NOT ANSWERED AT THIS PAGE'S WRITING (each is mine; none is taken up until I answer):""")]
for b in [
"""WHERE THE KEY FOR THE MODEL GOES. The timed sample and every run in which an agent chooses need a model API key; none is held, and the session cannot save one by its own tool. THE THREE PLACES: an
environment variable named `ANTHROPIC_API_KEY` typed by me into the settings of the "Markets" cloud environment (a new session picks it up; the key is then in every session of that environment); a
GitHub Actions secret, the sample run by a workflow I dispatch; my own computer. THE RECOMMENDATION: the environment variable. If I have put it in before this session, say only that it is there.""",
"""WHETHER THE AGENT IS ALSO HANDED HOW EARLIER LINES CLOSED. At a tick, the closes of lines that began earlier are known (when each way out fired on them); the plan leaves them out, which is a
narrowing and not the guard against knowing ahead. They show how earlier lines ended, never a result of the agent's own trades. THE RECOMMENDATION: hand them, as one more piece on offer, and say in
the question what they are.""",
"""THE SETTLEMENT WINDOW. My standing rule excludes it from every backtest; nothing in the stack trader, the walk or the run program does. Does the rule apply to these natural gas paper runs; does
"exclude" mean no new trade inside it, or also closing an open one; which window. THE RECOMMENDATION: answer it before the run in which an agent chooses; the trader is mended then.""",
"""WHICH MODEL THE DECIDER RUNS ON: after the timed sample (work 1 above).""",
"""WHAT A GO THAT IS NO CHECK'S IS HELD TO (reviewer run 1120, B-12). The run program takes a go from any git work tree whose commit holds its bytes: a copy of markets-data made elsewhere, or a commit
not yet pushed, is enough, and a copy without the runs record counts its runs from zero. THE RECOMMENDATION: before the first run in which an agent chooses, hold the go to the pushed tip of this
session's branch of markets-data.""",
"""THE CROSSING ASSUMPTION OF READING (ii), `across`: it waits for my choice; both readings stay side by side until then.""",
"""THE ARCHITECT'S D10 (bring trade day 2023-10-16 into the swing tables), HIS D9 (fetch and build trade days 2023-10-04 to 2023-10-13) and my answer 5: ready for my word whenever I take them up. A
new trade day's calculations can now be made at the tick for everything the stack layers hold; and it would be the first trade day the 86 stacks are not fitted to, short of 2023-10-18.""",
"""HIS F17 (the size of a trade by its layers) and F18 (orders rested in line): both wait for the paper runs; neither enters a research figure.""",
"""THE LOCK WHEN SEVERAL BUILDERS WORK SIDE BY SIDE. Answered for one builder's two build days (above). Not answered for several builders at once: the recommendation stands (a lock a builder for
checks measured under 3,000 MB, the shared locks for anything over 4,000 MB)."""]:
    P.append(W("- " + b, "  "))
P.append("A new question is put to me in plain words, with what it is, why it is mine, and your recommendation.")
P += ["", W("""Stop after reading so we can discuss. I want to make sure we stay focused and efficient: my answers first, then the question for the agent and its timed sample, then the run where the agents
choose. Tell me before a job that needs my thinking up, and tell me when it can come down.""")]
page = U / "DROP_IN_FIFTY_SECOND_SESSION_20261229.md"; page.write_text("\n".join(P) + "\n")
WORD = "Do your recommendation for 1 and I'll finish the other questions in next session. Print drop in box"
dec = U / "root-redesign-20261116/ROOT_GAMEPLAN_DECISIONS.md"
dec.write_text(dec.read_text().rstrip("\n") + "\n- **\"DO YOUR RECOMMENDATION FOR 1\": THE AGENT IS ASKED WHEREVER A LINE BEGINS (2026-12-29 UTC, about 12:20).** His whole message: \"" + WORD + "\". "
 "WHAT IT ANSWERS: the four things the main session had just put to him, numbered: 1 where the agent is asked (\"wherever a line begins, about 14,500 questions a trade day (my recommendation), or only at ticks with a call, about 5,800, which leaves out 72 of the 86 base stacks' starts\"); 2 where the key goes; 3 whether the agent is also handed how earlier lines closed; 4 the settlement window. "
 "TAKEN AS: (1) IS SETTLED: one question at each tick at which one line or more is handed (14,565 on trade day 2023-10-03, 13,345 on 2023-10-17); the timed sample is drawn from those same ticks (every 72nd, all 203); the mark above this entry, which said (b) was open again, is answered by it. "
 "NOT ANSWERED, HIS IN THE NEXT SESSION: the key's place; whether earlier lines' closes are handed (not handed until he says); the settlement window; and, as before, the model (after the sample) and a go for any paper run. \"Print drop in box\": the fifty-second session's page is written (`research-union-current/DROP_IN_FIFTY_SECOND_SESSION_20261229.md`) and printed to him.\n")
pl = U / "the-agents-choose-s51/PLAN_THE_QUESTION_AT_A_LINE_AND_THE_TIMED_SAMPLE_20261229.md"
pl.write_text(pl.read_text().rstrip("\n") + "\nSETTLED BY HIS WORD, 2026-12-29 UTC (\"Do your recommendation for 1\"; the decisions file, the entry of that name): THE AGENT IS ASKED WHEREVER A LINE BEGINS. The line \"NOT SETTLED BY HIS WORD\" above is answered by it; the build of sections 2, 3, 5 and 6 as this section corrects them may be planned. Still his: the key's place; earlier lines' closes (B-5); the settlement window; the model.\n")
a = U / "ALL_RESEARCH_IN_ONE_PLACE.md"; L = a.read_text().split("\n"); i = [n for n, l in enumerate(L) if l.startswith("- N-30, PLANNED")]; assert len(i) == 1
j = i[0] + 1
while j < len(L) and L[j].startswith("  "): j += 1
L.insert(j, "  JOINED 2026-12-29 UTC, HIS WORD: THE AGENT IS ASKED WHEREVER A LINE BEGINS (\"Do your recommendation for 1\"; the decisions file): one question at each tick at which one line or more is handed, 14,565 on trade day 2023-10-03 and 13,345 on 2023-10-17; the timed sample is drawn from those ticks. Still his: the key's place; whether earlier lines' closes are handed; the settlement window; the model.")
a.write_text("\n".join(L))
led = U / "WHAT_IS_DONE_AND_IS_NOT_DONE_AGAIN.md"
led.write_text(led.read_text() + "- **FIFTY-FIRST SESSION, ITS CLOSING LINE (2026-12-29 UTC): HE HAS ANSWERED WHERE THE AGENT IS ASKED; THE FIFTY-SECOND SESSION'S PAGE IS WRITTEN.** His whole message: \"" + WORD + "\" (the decisions file, the entry \"DO YOUR RECOMMENDATION FOR 1\"): the agent is asked wherever a line begins; the plan, entry N-30 and the decisions file say so in this commit. "
 "THE PAGE: `research-union-current/DROP_IN_FIFTY_SECOND_SESSION_20261229.md` (by `scratch-kept-s51-20261229/main-session/write_the_fifty_second_sessions_page.py`; his standing frames word for word from the fifty-first session's page). "
 "THE MAIN SESSION'S OWN SEARCHES FOR IT, named here: the ledger's lines of this session by their first words; the headings of the decisions file; the entries N-28 to N-30 by their first words; the table of builder run 1119's hand-back (lines 78 to 100); `git diff --stat aef7d72 87dca37 -- CLAUDE.md` (empty: not changed in this session); one fetch of the platform's session branch by its name (`7cf28a1`, equal to the working copy). "
 "WHERE EVERYTHING STANDS: Markets `87dca37` pushed; the platform `7cf28a1`; no agent is running and nothing heavy is running; every agent run has its audit (`not_audited=0` after run 1121; no agent run was made after it); nothing of work 1 is built. THE NEXT FREE RUN NUMBER IS 1122.\n")
print(len(P), "lines", len(page.read_text()), "characters")
