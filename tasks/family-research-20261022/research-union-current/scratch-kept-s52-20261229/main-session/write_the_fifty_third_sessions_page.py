"""Fifty-second session's close: the fifty-third session's drop-in page is written. His standing frames are taken word for word from the fifty-second session's page
(its lines 7 to 78, 94 to 101 and 155 to 159). usage: write_the_fifty_third_sessions_page.py <file of the audit's own lines for the page>. Run once."""
import pathlib, sys, textwrap
U = pathlib.Path(__file__).resolve().parents[2]
old = (U / "DROP_IN_FIFTY_SECOND_SESSION_20261229.md").read_text().split("\n")
frames, how, holds = old[6:78], old[93:101], old[154:159]
assert frames[0].startswith("WE BUILD, WE DO NOT PICK A WINNER") and frames[-1].startswith("asked one among them: every run that offers them says so"), (frames[0][:40], frames[-1][:40])
assert how[0].startswith("HOW THE RESEARCH IS READ") and how[-1].startswith("back (the last known value"), (how[0][:40], how[-1][:40])
assert holds[0].startswith("HOLDS: no paper run without my go") and holds[-1].startswith("more trade days are brought in."), (holds[0][:40], holds[-1][:40])
AUDIT = pathlib.Path(sys.argv[1]).read_text().strip()
W = lambda s, ind="": textwrap.fill(" ".join(s.split()), width=150, subsequent_indent=ind, break_long_words=False, break_on_hyphens=False)
P = []
P += ["#run mattpocock-skills to stay focused and finish quickly", ""]
P += [W("""Fifty-third session. THERE IS NO START PAGE. Markets, markets-data and paper-trading-platform are on branch `claude/brave-tesla-jr16n4` (Markets `e47bb3a`; markets-data its tip;
paper-trading-platform `7cf28a1`). `research-union-current/` below is markets-data `tasks/family-research-20261022/research-union-current/`."""), ""]
P += frames + [""]
P += [W("""MY THREE ANSWERS, AND THE CHARGE (my words of 2026-12-29, the fifty-second session): "Go with your recommendations on all three, start the builder."; and: "I'm just thinking, we have to use the
cheapest option as possible. If our api charge is over $100 day then that is the profit for the day". WHAT THAT MEANS FOR THE WORK: THE KEY for the model is the environment variable
`ANTHROPIC_API_KEY` of the "Markets" cloud environment, typed in by me (a new session picks it up; it is never pasted into a chat). EARLIER LINES' CLOSES ARE HANDED to the agent, each once, in the
first question after it fires, as one more piece on offer. THE SETTLEMENT WINDOW (2:28 to 2:30 pm Eastern) is a MARK on a trade for the later trader, not a drop: nothing is left out of a run for it
until I say more. THE CHARGE of the model is held as low as the work allows: what is the same in every question stands once and is read from cache; the question is written the short way (`tables`);
the sample goes to the cheapest model first; the charge of a trade day is said BESIDE the gross figures, never inside one (my standing rule: research figures are gross). My word on the charge names
no model and cuts no piece: which model the decider runs on is still mine, after the sample."""), ""]
P += [W("""READ FIRST, IN THIS ORDER, AND NOTHING ELSE WHOLE (my rule of 2026-12-25, NOTHING IS DONE TWICE): (1) THE LEDGER, `research-union-current/WHAT_IS_DONE_AND_IS_NOT_DONE_AGAIN.md`, from its line
"THE FIFTY-SECOND SESSION'S MACHINE IS SET UP" to its end. (2) This page. (3) Markets `CLAUDE.md`, the standing rules of the research (not changed in the fifty-second session). (4) Of
`research-union-current/ALL_RESEARCH_IN_ONE_PLACE.md` (THE ONLY FILE USED FOR RESEARCH RESULTS): the entry "N-30, ... THE RUN IN WHICH EVERY PIECE IS OFFERED AND AN AGENT CHOOSES" with its joined
lines, whole, and the entry "N-29, ... THE INTRADAY PIECE"; other entries by the cell you need. (5) `research-union-current/root-redesign-20261116/ROOT_GAMEPLAN_DECISIONS.md`, "## Fifty-second
session", whole: my words and what I decided. (6) THE PLAN OF THE QUESTION, whole (154 lines; its sections 7 and 8 stand over the sections above them):
`research-union-current/the-agents-choose-s51/PLAN_THE_QUESTION_AT_A_LINE_AND_THE_TIMED_SAMPLE_20261229.md`. (7) BEFORE THE SAMPLE IS SENT: the docstring of `tools/decider/agent_sample.py` (its
first 16 lines: the command and what it refuses) and `paper-trading-20261123/KEYS_WHERE_THEY_ARE.md`. (8) ONLY WHEN THE TRADER IS PLANNED: reviewer run 1128's report, its section (B)
(`paper-trading-20261123/reviews-20261124/REVIEW_RUN_1128_THE_LAST_MENDS_BEFORE_THE_TIMED_SAMPLE.md`: the six should-mends carried), reviewer run 1123's report, its lines 118 to 123 and its row Q-4 (what no check
holds), and `tools/decider/stack_trader.py` (524 lines). The architect's pages are NOT read again."""), ""]
P += how + [""]
P += [W("""NO SCRATCH COPIES OF THE GRAPH (my word of 2026-12-26: "No scratch copies, just register it to the graphs"): what is to be registered is registered in the real graph, once. AND NOTHING LIVES ONLY
ON A MACHINE: a script that made an entry's figures, an agent's own scripts and outputs, and anything a later session will need go into git or the daily files IN THE SESSION THAT MAKES THEM. The
fifty-second session's are in `research-union-current/scratch-kept-s52-20261229/main-session/` (`keep_run.py` and `line_run.py`, which keep a run and write its line; `make_review_copies_<run>.sh`,
which make a reviewer's byte copies; `search_for_the_why_texts.py`, which counts and never prints; the scripts that kept each run, took the audit, entered my answers and wrote this page; `setup/`: how the machine and the walls were made; `checks-and-runs/builder-1122/`,
`builder-1125/` and `builder-1127/`: every output a hand-back or the ledger cites, and of each dry run of the sample its header, both fixed parts as written, the size of every question and the
sample's questions in both ways; `checks-and-runs/the-guess-of-a-trade-days-charge.txt`). The session made no paper run and used no scratch copy of the graph."""), ""]
P += [W("""NOTHING TESTED, READ OR RUN IN THE FORTY-SECOND TO THE FIFTY-SECOND SESSION IS DONE AGAIN UNLESS IT CHANGES (`git diff <the ledger's commit>..HEAD -- <the file>`). NOT MADE AGAIN: everything the
fifty-second session's page lists; THE QUESTION AND THE SENDER OF ITS SAMPLE (builder run 1122) and THEIR MENDS (builder runs 1125 and 1127) with every check of theirs on both build days and the dry
runs of the sample on both build days. NOT READ AGAIN: the diff `87dca37` to `b385bf5` with the stack trader, the walk's state and the feed (reviewer run 1123); the diff `b385bf5` to `10e3690`
(reviewer run 1126); the diff `10e3690` to `e47bb3a` (reviewer run 1128). WHAT IS NEW WORK, NOT A REPEAT: the timed sample itself; the trader that lays the answers; a run in which an agent chooses:
EACH PAPER RUN NEEDS A GO OF ITS OWN FROM ME."""), ""]
P += [W("""SET UP: put this session's branches on top of the branch named above. THE ONLY GIT COMMANDS THAT TOUCH A REMOTE: `git fetch -q origin <the one named branch>` and `git push origin HEAD:<this
session's branch>`; a file placed on the daily files is one new commit on a `root-rows-<trade day>` branch pushed by its name without force. NEVER a fetch or a pull without the branch's name; NEVER
`--filter=blob:none` on markets-data. NEVER FETCH OR OPEN ANYTHING OF TRADE DAY 2023-10-18: it is the test, kept unseen. TRADE DAY 2023-10-16 IS NOT TOUCHED BY US. A NEW MACHINE HOLDS NOTHING of
`/home/user/out`, the walls or the review copies; `/home/user/planes.git`, if the machine comes with it, is not listed and not opened (do not `ls` `/home/user` bare). The daily files of a build day
are unpacked again from its `root-rows-<trade day>` branch ONLY IF A JOB READS THEM: THE SAMPLE READS TRADE DAY 2023-10-03 ALONE (tips: `root-rows-20231003` `b0c7be8`, `root-rows-20231017`
`9a7fc2e`; the scripts: `scratch-kept-s50-20261227/main-session/setup/fetch_build_days.sh` and `scratch-kept-s52-20261229/main-session/setup/make_walls.sh`, 1 to 3 minutes; the wall of a trade day
is a folder of links to its `rows-<N>-part*.parquet` and `book-pictures-<N>-part*.parquet` only); trade day 2023-10-02 is not needed and is opened by no agent; `/home/user/out/bin/peak` is made from
the kept copy; give `pip install httpx matplotlib anthropic pyarrow numpy pytest` at the start. `export GIT_OPTIONAL_LOCKS=0` is the first line of every command. A NEW MARKETS WORKING COPY IS MADE
WITHOUT `artifacts/`. AWS is not available: no AWS tool is called (the session offers one, and RunPod, Render, Supabase and GitHub tools beside it; none is used). THE KEY: whether
`ANTHROPIC_API_KEY` is in the session is looked at by its name only (`python3 -c "import os; print('ANTHROPIC_API_KEY' in os.environ)"`); its value is never printed, written or asked for in the
chat. The session's own `ANTHROPIC_BASE_URL` is not ours to use, and the sender refuses to run while it is set: THE SAMPLE'S COMMAND BEGINS `env -u ANTHROPIC_BASE_URL` (and `-u ANTHROPIC_AUTH_TOKEN
-u ANTHROPIC_CUSTOM_HEADERS` if either name is set in the session; each looked at by name only)."""), ""]
P += [W("""THE MACHINE AND THE CHECKS: 16 GB of memory, 4 cores. THE LOCK RULE: a command read under 2,000 MB takes no lock and runs beside others while 6,000 MB is free, at most four at once, each its own
temporary folder; over 2,000 MB or never measured, the heavy lock (`flock /home/user/tmp-pytest/heavy.lock`); over 4,000 MB, both (then `flock /home/user/tmp-pytest/research.lock`); A BUILDER'S
CHECK PASS is two chains at once, one a build day, each under its own lock (`heavy-20231003.lock`, `heavy-20231017.lock`), nothing else heavy beside them. MEASURED ON MARKETS `e47bb3a` (builder run
1127; 2023-10-03 | 2023-10-17, the two chains side by side): `tests/agent_program/test_agent_question.py` 272.0 | 242.4 s, 2,990 | 2,854 MB; `test_agent_question_cut_tape.py` 618.7 | 605.1 s,
3,088 | 3,061 MB; `test_agent_sample.py` 562.5 | 515.3 s, 1,852 | 1,823 MB; THE SAMPLE'S OWN WALK OF A WHOLE TRADE DAY (its dry run, both ways written) 180.7 | 162.8 s, 1,788 | 1,768 MB; a
builder's whole pass with the failing check first, about 50 minutes. The figures of the real-time ROOT and the feed: the fifty-second session's page. EVERY BRIEF SAYS what the common head
`paper-trading-20261123/run-plans/briefs-s52-20261229/head.md` holds (the lines of every auditor run up to 1124 are in it; its block on what the machine holds names Markets `87dca37` and is brought
to `e47bb3a` and to the new machine before the first brief). A LONG JOB IS SEVERAL SHORT RUNS. A RUN WHOSE TRANSCRIPT IS KEPT IS NOT RESUMED. A PLAN'S TOKEN LIMIT IS ON THE TRANSCRIPT'S SUM. NEVER
MORE THAN FOUR AGENTS AT ONCE. A plan and a brief are committed before an agent starts. AN AGENT'S NOTICE THAT IT IS "completed" OR WAITING ON ITS OWN WORK IS NOT ACTED ON: only its hand-back is. A
STATEMENT OF FACT PUT TO ME IS HELD AGAINST THE FILE IT RESTS ON BEFORE IT IS SENT; A SENTENCE A BRIEF TELLS A BUILDER TO WRITE INTO WHAT AN AGENT IS HANDED IS HELD AGAINST THE STORED PROGRAM FIRST
(one of the fifty-second session's was not so: the sentence on `apart`, found by the next read). """ + AUDIT + """ THE NEXT FREE RUN NUMBER IS 1129. AN AUDIT IS A NEW AUDITOR RUN. A REVIEWER'S
COMMAND THAT THE SESSION'S PERMISSION CHECK REFUSES IS NOT RUN FOR IT BY THE MAIN SESSION."""), ""]
P += holds + [""]
P += [W("""WHERE IT STANDS AT THE CLOSE OF THE FIFTY-SECOND SESSION (PROVISIONAL AND GROSS; each trade day and each way its own; NO FEE, FILL OR COST IS IN ANY RESEARCH FIGURE; no mid price):""")]
for b in [
 """THE QUESTION AND THE SENDER OF ITS TIMED SAMPLE ARE BUILT (step 1 of the fifty-second page, all but the sending). Markets `e47bb3a`, PUSHED, the branch's tip: `tools/decider/agent_question.py`
 (what an agent is handed at a tick at which a line begins, and the reading of its answer) and `tools/decider/agent_sample.py` (the sample; `--dry` sends nothing), with three check files. ONE
 QUESTION AT EACH TICK AT WHICH A LINE BEGINS: 14,565 on trade day 2023-10-03 (30,659 lines), 13,345 on 2023-10-17 (28,593 lines). IT HOLDS: the lines' own rows whole; the calls of the tick, the
 line's own call, the last call and the last flip of each line and way; the question's own full state made from the calls; every base stack by its number and its own words with its reading on each
 line; the closes of earlier lines, each once; the tick. NO `why` TEXT of the file of stacks, no result and nothing later than the tick.""",
 """HELD ON BOTH BUILD DAYS (2023-10-03 | 2023-10-17): the question's state against the walk, 0 differences; EVERY READING OF EVERY BASE STACK ON EVERY LINE, passing or not, equal to the walk's
 (671,637 | 637,484 readings, 0 differences); the closes each once (273,052 in the questions and 13 after the last question | 253,846 and 0; a question holds 0 to 650, the middle one 5 | 0 to 349, the
 middle one 6); nothing later than the tick (the prefix check on the real-time ROOT over rows cut at five places, every question at or before a cut the same bytes); the two ways of writing read
 back the same content on every question.""",
 """THE SIZE OF WHAT IS SENT, MEASURED (characters; nothing sent, so no tokens are known): THE FIXED PART, the same in every question and read from cache, 65,319 in the short way (`tables`), 60,805 in
 the long way (`named`); it says what every way out, form, standing and member IS, in the stored programs' own words (imported or quoted, each typed sentence held to its stored line by a check; two
 hold states have no stored words and the text says so). ALL THE QUESTIONS OF A TRADE DAY: `tables` 188,328,404 | 177,958,700 (a question: least 6,259, middle 11,274, most 75,701 | 5,705, 11,715,
 59,240); `named` 1,463,964,508 | 1,360,320,466. In `tables` on 2023-10-03 the lines' rows are 81.5 million, the calls 37.0, the state 23.6, the stacks' readings 22.7, the closes 22.1.""",
 """READ THREE TIMES BY THE REVIEWER, BUILT THREE TIMES: run 1123 on the first build (four must-mends in the fixed part and the answer's reader, eleven should-mends: built by run 1125); run 1126 on
 those mends (one must-mend, a sentence on `apart` that the main session's own brief had carried, and eight should-mends: built by run 1127); run 1128 on the last mends: NOTHING MUST BE MENDED
 BEFORE THE TIMED SAMPLE IS SENT. No read found knowing ahead, a way out for the key's value, or anything sent that the plan says is not sent.""",
 """CARRIED INTO THE BUILD OF THE TRADER (reviewer run 1128, its section (B); none changes what the sample measures): B-1 one stored sentence of the fixed part ("no way out is read on it", written of
 the starts' table) is not so for a call's line whose level broke in its own event (one line of the 2023-10-17 sample's 392, none of 2023-10-03's 420): a one-clause mend, FIRST; B-2 a stack's whole
 way-out phrase is listed as a name and refused; B-3 a member written without `m__` can be the same word as a column of a call's row (53 names); B-4 words that point at something not handed; B-5
 the list of typed sentences with no stored source is not complete; and what reviewer run 1123 listed as held by no check, which no later run says it built (the last flip to the way against the line, the empty-cell marks,
 the rows of own call, last call and last flip, `of_the_line` of a close, a reading's `kind` word).""",
 """NEVER EXERCISED: A REAL REQUEST (the SDK's real failures, the stream, the request's id, whether the cache is read, the seconds); in the sender's `main()` only a stand-in client has answered, in
 the short way, with no failure, no stop at dollars and no cache figures. NOTHING HAS BEEN SENT TO A MODEL. NO KEY WAS IN THE FIFTY-SECOND SESSION (looked at by name at its start and its close).""",
 """WHAT A TRADE DAY OF QUESTIONS COSTS, STILL A GUESS (computed by a kept script from the kept headers:
 `scratch-kept-s52-20261229/main-session/checks-and-runs/the-guess-of-a-trade-days-charge.txt`; characters turned to tokens at 3.5 to 2.35 characters a token, the plan's guess of 600 tokens an
 answer, list prices, the fixed part read from cache; the thinking of the two larger models is charged as answer and is not in the guess): 14,565 questions the short way about 12 to 16 dollars on
 `claude-haiku-5-5`, 222 to 288 on `claude-sonnet-5-6`, 444 to 576 on `claude-opus-5-6` (the long way about four times that). THE SAMPLE (203 questions): about 17 to 23 cents on the cheapest
 model, about 3 to 4 dollars on the middle one, 6 to 8 on the largest. The sample replaces every one of these with measured tokens and seconds. EVERY FIGURE TOLD TO ME BEFORE THIS ONE IS REPLACED
 BY IT (one was told wrongly at 18:06 UTC: the reviewer's 19 / 365 / 730 dollars were above the range given me before, not in its upper half).""",
 """THE WIDENED REAL-TIME ROOT, THE FEED AND THE STACK TRADER ARE AS THE FIFTY-SECOND PAGE SAYS (unchanged; `stack_trader.py` is byte for byte the pinned file). Open on them, none changing a value:
 reviewer run 1120's B-8 to B-14. NO AGENT CHOOSES YET. UNCHANGED: THE FITTING'S CLAIMS AND EVERYTHING OF THE FORTY-NINTH TO THE FIFTY-SECOND SESSIONS ARE IN GIT AND NOT YET IN THE GRAPH (ticket 28).""",
]:
    P += [W("- " + b, "  ")]
P += [""]
P += [W("THE WORK, IN ORDER:")]
for b in [
 """0. THE KEY. Look by name whether `ANTHROPIC_API_KEY` is in the session. If it is, say only that it is there. If it is not, say so in one line: nothing of step 1 can be sent, and the session
 takes up step 2's design and step 3's design, which need no key.""",
 """1. THE TIMED SAMPLE, where the key is. Unpack trade day 2023-10-03 and make its wall; no agent is needed. BEFORE IT IS SENT say in one line what it sends and what it can show that is not already
 shown. THE COMMAND is in the docstring of `tools/decider/agent_sample.py` and its arguments as `tests/agent_program/test_agent_sample.py` builds them (the trade day's bounds 1696284000000000000 to
 1696366800000000000; `--expect-rows` the wall's row count; `--every 72`; `--layout tables`; `--out` a folder outside git); it begins `env -u ANTHROPIC_BASE_URL`; it runs under `peak`, one request at
 a time. FIRST TO `claude-haiku-5-5` ALONE (`--models claude-haiku-5-5 --stop-at-dollars 2`): 203 questions, about 20 cents by the guess. If its first request fails the run stops there: say
 what the record holds (the error's class and status; never a key). Then put to me, short: the measured seconds an answer (least, middle, most) beside how fast the tape moves; the measured tokens
 and the charge of a whole trade day; how many answers could be read; whether the cache was read. THE OTHER TWO MODELS ARE SENT ONLY ON MY WORD (about 10 dollars more by the guess, stopped at 25).
 Which model the decider runs on is mine. The sample's records and header are kept in git the same session (they hold questions and answers, no key).""",
 """2. THE TRADER THAT LAYS THE AGENT'S ANSWERS (the plan's section 4 and A-3 of its section 7) and THE WHOLE-DAY RUN. Put to me first, short: each take its own trade, with the one-at-a-time reading
 beside it from the same answers; the settlement window as a mark on a trade; the charge of the run said beside its gross figures. One builder run builds it and carries the six should-mends of
 review 1128; one reviewer's read; one audit. THEN THE WHOLE-DAY RUN on trade day 2023-10-03 under a go file of its own that holds my words, committed and pushed before its run. It needs my go;
 before it say how many trades it will make a line for, what it will cost by the sample's measure, and what it can show that is not already shown. Then 2023-10-17.""",
 """3. THE INTRADAY PIECE (N-29), before we go live: design first, put to me (how a change made during a trade day is judged, who may change a stack while the market is open, what stops a change
 that makes the day worse); a stack made at a tick is used only on ticks after it and is said to be fitted.""",
 """4. WHAT IS LEFT OF THE EARLIER JOBS (the forty-ninth session's page, its job 2, unchanged): the rest of the checked counts and the known-at entries; ticket 28; ticket 44's leftovers, the packet
 mend's leftovers, tickets 50, 42, 45, 48 as the ledger has them.""",
]:
    P += [W(b, "   ")]
P += [W("""LATER: the open lines of the readings of the walk (N-27); THE BUILDERS MAKE STACKS BETWEEN TRADE DAYS; and what the forty-seventh session's page names under LATER."""), ""]
P += [W("""PUT TO ME AND NOT ANSWERED AT THIS PAGE'S WRITING (each is mine; none is taken up until I answer):""")]
for b in [
 """WHICH MODELS THE SAMPLE GOES TO. My fifty-second page ordered it to three models; after my word on the charge the main session recommends the cheapest alone first and the other two only if I
 say, once I have seen its seconds and its answers. If I say nothing, the cheapest alone is sent and the other two wait.""",
 """WHICH MODEL THE DECIDER RUNS ON: after the timed sample.""",
 """WHETHER THE MODEL'S CHARGE IS TAKEN OFF A TRADE DAY'S FIGURE. My word: "If our api charge is over $100 day then that is the profit for the day". My standing rule keeps every research figure
 gross. THE RECOMMENDATION: the charge of a run is written beside its gross sums, in its own line, and never inside one.""",
 """THE SETTLEMENT WINDOW, THE REST OF IT. Settled: it is a mark on a trade, 2:28 to 2:30 pm Eastern. Not settled: whether a trade is ever kept out of a run or closed for it. THE RECOMMENDATION:
 leave it a mark until the first whole-day run shows how many trades touch it.""",
 """WHAT A GO THAT IS NO CHECK'S IS HELD TO (reviewer run 1120, B-12). THE RECOMMENDATION: before the first run in which an agent chooses, hold the go to the pushed tip of the session's branch of
 markets-data.""",
 """THE CROSSING ASSUMPTION OF READING (ii), `across`: it waits for my choice; both readings stay side by side until then.""",
 """THE ARCHITECT'S D10 (bring trade day 2023-10-16 into the swing tables), HIS D9 (fetch and build trade days 2023-10-04 to 2023-10-13) and my answer 5: ready for my word whenever I take them up. It
 would be the first trade day the 86 stacks are not fitted to, short of 2023-10-18.""",
 """HIS F17 (the size of a trade by its layers) and F18 (orders rested in line): both wait for the paper runs; neither enters a research figure.""",
 """ONE STACK'S `why` TEXT IN A KEPT TRANSCRIPT. A check's output printed the whole text of one stack (52 characters); the copy in the kept outputs was cut the same hour; the same text stands in
 reviewer run 1126's kept transcript (`paper-trading-20261123/transcripts/run-1126.jsonl.gz`), in git. No decider is handed a transcript. THE RECOMMENDATION: leave the transcript as it is (a run's
 record is kept byte for byte); say if you want it cut.""",
 """WHETHER THE SIX SHOULD-MENDS OF REVIEW 1128 WAIT FOR THE TRADER'S BUILD. The main session carried them there instead of making a fourth mend run (they touch one line in 392 of a sample and no
 figure the sample measures). If you want them built before the sample is sent, say so.""",
 """THE LOCK WHEN SEVERAL BUILDERS WORK SIDE BY SIDE: the recommendation stands (a lock a builder for checks measured under 3,000 MB, the shared locks for anything over 4,000 MB).""",
]:
    P += [W("- " + b, "  ")]
P += [W("A new question is put to me in plain words, with what it is, why it is mine, and your recommendation."), ""]
P += [W("""Stop after reading so we can discuss. I want to make sure we stay focused and efficient: the key and the timed sample on the cheapest model first, then the trader and the run where the agents
choose. Tell me before a job that needs my thinking up, and tell me when it can come down."""), ""]
out = U / "DROP_IN_FIFTY_THIRD_SESSION_20261229.md"
assert not out.exists()
out.write_text("\n".join(P))
print(out.name, len(P), "lines", len("\n".join(P)), "characters; longest line", max(len(l) for l in P))
