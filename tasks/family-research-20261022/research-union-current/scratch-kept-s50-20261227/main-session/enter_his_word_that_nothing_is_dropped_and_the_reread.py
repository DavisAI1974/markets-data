"""Fiftieth session, 2026-12-27 UTC: his word that no layer or strategy is dropped, his order to read the agent build documents
again, what the read gave and what changes, entered in the decisions file, under N-28 and in the ledger. Run once from research-union-current."""
from pathlib import Path
RU = Path(".")
WORDS = ("And I have repeated said that no possible layer or strategy gets dropped. Everything should be available and the agents decide which to chose. Please reread the agent "
         "build docs again to get the purpose and advantages of lur new agent build. Do that now before you do anything else")
decisions = RU / "root-redesign-20261116/ROOT_GAMEPLAN_DECISIONS.md"
d = decisions.read_text()
assert "NO POSSIBLE LAYER OR STRATEGY GETS DROPPED" not in d
decisions.write_text(d.rstrip("\n") + "\n\n- NO POSSIBLE LAYER OR STRATEGY GETS DROPPED (Greg, 2026-12-27 UTC, fiftieth session; his whole message, as he typed it): \"" + WORDS + "\". "
    "WHAT IT ANSWERS: the main session's lines to him just before it, that the real-time ROOT makes 10 of the 317 member columns, and that \"Only two of the look-ahead readings made "
    "it into the 86. The others were each tried as a layer in the research, but were not among the rows carried forward.\" DONE AT ONCE, BEFORE ANYTHING ELSE: the agent build "
    "documents read again whole by the main session (the ledger names each). WHAT THEY SAY THE BUILD IS FOR, in their words: \"We are supposed to be testing our new agents setup to "
    "see if they could be the decders. Again, that's the intent behind all of the work we've done on them\" (the agents decide at the tick); \"ALL OF THE DATA DEPTH REACHES THE "
    "DECIDER\" (\"We have to get all of data depth back.in\"); the graph read and built \"pretty much in real time and applying to the strategies\"; \"NOTHING IS REPLACED, AND "
    "NOTHING IS RANKED ... where two claims differ BOTH STAND ... and the agent reading them picks\"; every claim registered before its outcome and challenged by someone other than "
    "its proposer; every order traced to its rule version and the claims it rests on; the keep-if-better loop with every trial kept, the reverted ones too. WHERE THE MAIN SESSION "
    "NARROWED, said plainly: (1) THE 86 STACKS of the first paper run are the rows the third lay's entry names, of 18,225 stacks walked in that lay and 5,864 in the second; the "
    "others are on the daily files and were not offered; (2) THE REAL-TIME ROOT'S LIST was cut to what those 86 read: 10 of the 317 members, five forms of the count, five of the ten "
    "ways out, the flips of the 60-second line among the calls and not the other calls, two readings of the book; (3) IN BOTH RUNS NO AGENT CHOOSES: each stack trades by its own "
    "rule, side by side. Nothing was deleted by any of the three; what was narrowed is WHAT IS OFFERED AND WHAT CAN BE MADE AT THE TICK. HIS TWO WORDS SIDE BY SIDE (neither set "
    "aside): of the same day, \"We have to pare down what is actually needed first and not just dump a lot of unnecessary calcs on him\" and \"a real time version of root that only "
    "does necessary calcs and not the full list that he did before\". TAKEN TOGETHER AS, HIS TO CORRECT: NECESSARY IS EVERYTHING ANY PIECE ON OFFER READS (every start, every layer, "
    "every member, every form of the count, every way out), not what one file of 86 stacks reads; what is left out of the real-time list is only what NO piece reads. WHAT CHANGES: "
    "(a) the build under way is not stopped and not thrown away (the twelve calculations are part of the whole; the package is made to be added to); its audit, the reviewer's read "
    "and the test on trade day 2023-10-02 go on as planned; (b) THE LIST IS WIDENED NEXT, in slices, each held equal to the stored tables on the two build days as the first were: "
    "all 317 members, every form of the count, all ten ways out, every kind of call and line, so that ANY stack the walk can lay can be traded at the tick; (c) the run after that "
    "offers EVERY piece and an agent chooses, which is what the build is for; how the decider picks stays his; (d) ticket 38 (\"418 of 458 columns not given to a decider\") is the "
    "same gap on the decider's side and is taken up with it. NOT TAKEN AS: a go for a run with a decider asked (his holds stand); a word on the settlement window.\n")

research = RU / "ALL_RESEARCH_IN_ONE_PLACE.md"
lines = research.read_text().split("\n")
assert not any("THE REAL-TIME LIST IS TO BE WIDENED TO EVERYTHING ANY PIECE READS" in l for l in lines)
at = [i for i, l in enumerate(lines) if l.startswith("  JOINED 2026-12-27 UTC, FIFTIETH SESSION: HE HAS GIVEN THE GO FOR THE TEST'S THIRD STEP")]
assert len(at) == 1 and lines[at[0] + 1].startswith("- N-29, "), at
lines.insert(at[0] + 1,
    "  JOINED 2026-12-27 UTC, FIFTIETH SESSION: THE REAL-TIME LIST IS TO BE WIDENED TO EVERYTHING ANY PIECE READS (Greg: \"no possible layer or strategy gets dropped. Everything "
    "should be available and the agents decide which to chose\"; the decisions file, \"NO POSSIBLE LAYER OR STRATEGY GETS DROPPED\", holds his whole message, what the agent build "
    "documents say on a second read, and where the main session narrowed). THE LIST OF TWELVE STANDS AS THE FIRST PART, NOT AS THE WHOLE: it is what the 86 stacks of the first "
    "paper run read (10 of 317 members, five forms of the count, five of ten ways out, the flips of the 60-second line among the calls, two readings of the book). OWED AFTER THE "
    "TEST: the rest, in slices, each held equal to the stored tables, so that any stack the walk can lay can be traded at the tick, and a run in which every piece is offered and an "
    "agent chooses. Nothing is built or run by this line.")
research.write_text("\n".join(lines))

ledger = RU / "WHAT_IS_DONE_AND_IS_NOT_DONE_AGAIN.md"
t = ledger.read_text()
assert "THE AGENT BUILD DOCUMENTS READ AGAIN ON HIS ORDER" not in t
ledger.write_text(t.rstrip("\n") + "\n- **FIFTIETH SESSION: THE AGENT BUILD DOCUMENTS READ AGAIN ON HIS ORDER (2026-12-27 UTC; \"Please reread the agent build docs again ... Do that now "
    "before you do anything else\").** READ WHOLE BY THE MAIN SESSION, each by one Read of the whole file (lines read against `wc -l`): "
    "`frankie_handoff_20261123_2/CLAUDE_ARCH_PLAN_GRAPH_ENGINEERING_ADOPTION_20261123.md` (233 of 233), `paper-trading-20261123/AGENT_BUILD_CHECKLIST_20261124.md` (201 of 201), "
    "Markets `tools/README_AGENT_PROGRAM.md` (203 of 203), `paper-trading-20261123/MISSING_PIECES_20261124.md` (121 of 121), `paper-trading-20261123/OWN_PLATFORM_WISHLIST_20261123.md` "
    "(77 of 77), `paper-trading-20261123/tickets-44-20261124/README.md` (79 of 79). NOT READ AGAIN: the 48 ticket files, the paper itself (not in the repositories as text), the "
    "zip's Codex amendments and its handoff note. ALSO READ BY THE MAIN SESSION IN THIS STRETCH, for his question on Desktop's research: its own entry N-27 of the research file "
    "(lines 2304 to 2312 and 2317 to 2322), the first paper run's README (59 lines) and `run-1/stack-pieces.json`, the file of 86 stacks, and the kept output "
    "`scratch-kept-s49-20261227/main-session/reading/out-l-entry-rows.txt` (lines 1 to 53 of 124); searches of the three standing documents for the word `desktop`; one look at "
    "the running builder's task output (its last 1,500 bytes), at `git -C /home/user/Markets log` and `status`, and at the names under `/home/user/out/r1101/outputs`, made on the "
    "harness's notice that the task was completed (it was not: the builder was waiting on its own runs). No program of ours was run, no check, nothing fetched. WHAT THE READ GAVE "
    "AND WHAT CHANGES: the decisions file, \"NO POSSIBLE LAYER OR STRATEGY GETS DROPPED\".\n")
print("entered")
