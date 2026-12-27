"""Joins to entry N-28 of the one research file the line that names the page of the record and the list (job 0, a and b), and adds the
ledger's and the decisions file's lines. Run once from research-union-current."""
R, L, D = "ALL_RESEARCH_IN_ONE_PLACE.md", "WHAT_IS_DONE_AND_IS_NOT_DONE_AGAIN.md", "root-redesign-20261116/ROOT_GAMEPLAN_DECISIONS.md"
PAGE = "the-real-time-calculations-s50/THE_RECORD_AND_THE_LIST_BEFORE_THE_TALK_ON_N28_20261227.md"
lines = open(R).read().split("\n")
at = [i for i, l in enumerate(lines) if l.startswith("  JOINED 2026-12-27 UTC, AFTER THE FIRST PAPER RUN (the entry \"N-27, THE FIRST PAPER RUN WITH THE STACKS, MADE\" above): WHAT THE RUN LEAVES FOR THIS ITEM.")]
assert len(at) == 1 and lines[at[0] - 1].startswith("- N-28, TO DO LATER")
joined = ("  JOINED 2026-12-27 UTC, FIFTIETH SESSION, BEFORE THE TALK (nothing built, run or decided; NOT YET ANSWERED): THE RECORD AND THE LIST ARE LOOKED UP AND WRITTEN ONCE: `" + PAGE + "` "
"(from scout runs 1074 and 1075, kept word for word; the quotes held against their source). THE RECORD: \"Root\" names four things (the old ROOT of the Frankie box, discarded on his word of "
"2026-11-16; ROOT rebuilt, Markets `root/`, whose approved specification says it is \"built to run the same way on a live feed as on the historical tape: one tick at a time, forward only\"; "
"the SECOND VERSION OF ROOT for live and other data, decided 2026-11-23 and built in draft in the platform as `paper_platform/inputs.py`; a session called Root in two Frankie workflows of "
"September 2026). HIS WORDS: 2026-11-16 \"So root will do this part in the build and then play a similar but slightly different role in rt\"; 2026-11-23 \"We talked about making root also do "
"the live calcs along with the historical calcs\" and \"We can make a second version of root that allows different data\"; 2026-11-24 \"is root running its part in real.time?\" (answered: "
"yes for what the rules read: the book, the runs of the quote, the trade legs and the two lines at every tape message); 2026-11-30 \"The calculations will be something that we have to do in "
"real time when we get to that point\". No kept Codex, Desktop or ChatGPT page speaks of it. THE LIST, three groups: (A) ALREADY MADE ONE TICK AT A TIME: the row and the book, the two lines, "
"the runs of the quote and the trade legs, the other calculations of `root/calcs/` (not called by the platform today), the trading of a stack; (B) MADE ONLY AFTERWARDS TODAY, each from the "
"whole trade day's stored tables: price's swings, the humps against price, the candidates, the ride, the bails, the lows, the join table with the ten ways out, the look-ahead readings, the "
"fitting's two tables (the calls and the starts), the 317 members, the three layers (the ledger's figures added up: about two and a half to three and a half minutes a trade day; not measured "
"as one run); (C) MADE BETWEEN TRADE DAYS BY THEIR NATURE: the fitting's counts, the walk of the stacks, the trade day's net way. That every row of the three layers is knowable at its tick "
"stands on the reviewers' reads (runs 1065, 1070, 1072) and on no program. WHAT IS PUT TO HIM is in the decisions file, \"## Fiftieth session\"; when he has answered, this line says so.")
lines.insert(at[0] + 1, joined)
open(R, "w").write("\n".join(lines))
open(L, "a").write("- **FIFTIETH SESSION, JOB 0 (a) AND (b): THE RECORD OF THE TALK ON ROOT IS FOUND AND THE LIST OF THE CALCULATIONS UNDER THE THREE STACK LAYERS IS WRITTEN, ONCE; NOT LOOKED UP AGAIN "
"(2026-12-27 UTC).** On his word (\"Thinking is down, yes go ahead with the two scouts\"; \"Do auditor run too\"; \"Do them in parallel\"): SCOUT RUN 1074 (the record: 49 model replies, 109 tool "
"calls of 150, 7,967,118 tokens by the transcript of 8,000,000, 580 s) and SCOUT RUN 1075 (the pointers for the list: 55 replies, 80 tool calls of 200, 13,036,938 tokens of 12,000,000: OVER; "
"389 s; its hand-back says itself partial: nine programs read by search and head words, not whole), side by side, plans and briefs at markets-data `781cd988` before either started; both kept "
"word for word with transcripts and lines (markets-data `f797d61d`). THE PAGE: `" + PAGE + "` (part 1 the record with his words by date and line; part 2 the list in three groups with each "
"program, how it takes its input and the ledger's measured time; nothing run to get a time). Every quote of the page was held against its source file by a script (34 of 34 found). THE ENTRY "
"N-28 of the one research file carries a joined line that names the page. READ BY THE MAIN SESSION TO HOLD THE SCOUTS' WORDS, not again: the decisions file's lines 440-462, 5745-5756, "
"7027-7040, 10716-10724; the platform wishlist's lines 93-97; the build checklist's lines 186-196; the timing words of the ledger's lines 105 to 130; `root/stack_layers.py` lines 1-22 and "
"95-154. MADE ON THIS MACHINE: `/home/user/out/bin/peak` (the kept `scratch-kept-s45-20261226/main-session/peak.txt`). AUDITOR RUN 1076 (the two scouts and the main session around them) was "
"started after both handed back; its report and its line follow in their own commit. NOT DONE: nothing built, no program, check or paper run, nothing placed, nothing in the graph, no outside "
"service called; THE TALK ITSELF: what is put to him is in the decisions file and waits for his words. THE NEXT FREE RUN NUMBER IS 1077.\n")
open(D, "a").write("- THE RECORD AND THE LIST ARE BEFORE HIM; WHAT IS PUT TO HIM FOR THE TALK ON N-28 (2026-12-27 UTC; nothing built; his thinking asked UP for his answer). The page: `research-union-current/" + PAGE + "`. "
"PUT TO HIM, each his: (1) WHICH ROOT HE MEANS: the record's reading is that \"Root taking over the job\" is ROOT making the calculations live (his words of 2026-11-16 and 2026-11-23), which "
"since 2026-11-23 is the second version of ROOT in the platform; not the old ROOT of the Frankie box (discarded) and not an agent calculating (ruled out 2026-11-16: a language model cannot "
"keep an exact book at the speed of the ticks). (2) WHO MAKES EACH CALCULATION, THE RECOMMENDATION: ROOT makes everything that puts a value on a tick: the swing chain and the three layers are "
"written again as calculations made forward only, one tick at a time (group B of the list), and the second ROOT calls them beside the book, the quote runs, the legs and the two lines; the "
"work that is between trade days by its nature (the counts, the walk, the building of stacks) stays as it is; THE PLACED THREE LAYERS OF THE THREE RESEARCH TRADE DAYS ARE THE ANSWER KEY: a "
"maker at the tick is right when its rows equal them row for row and the stack trader fed from it gives the first paper run's 7,343 trades again. (3) HOW MUCH FIRST: the whole of the three "
"layers, in the order of what the 86 stacks read (six kinds of start, the calls of the two lines, 8 members, five ways out), or only that; the recommendation: the plan aims at the whole and "
"builds in that order. (4) WHICH TRADE DAY IS THE FIRST ONE NOT YET CALCULATED: it bears on his D9, D10 and the test of 2023-10-18, all his. THE COST, said as an estimate and not measured: a "
"plan read by the reviewer before any builder (it touches the tape and what is known at a tick), then about three to five builder runs each checked against the placed layers, a reviewer's "
"read of the diff and an audit; the size is not known until the plan has read the ten programs whole (about 6,200 lines). NOT TAKEN UP UNTIL HE HAS SPOKEN.\n")
