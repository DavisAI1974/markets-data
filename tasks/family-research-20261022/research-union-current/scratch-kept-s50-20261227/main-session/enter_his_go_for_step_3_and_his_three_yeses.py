"""Fiftieth session, 2026-12-27 UTC: his go for the test's third step and his yes to three of the four points put to him,
entered in the decisions file (his words, what is taken), under entry N-28 and at the plan's foot. Run once from research-union-current."""
from pathlib import Path
RU = Path(".")
WORDS = ("Yes go for step 3, and yes to the first three questions. As long as we get the calcs that we need for our current steps, that's all that matters. I wasn't thinking about "
         "the different way we calced it originally. We can import from the crypto ng files as long as we aren't importing crypto data.")
QUESTION = ("Do you give the go for the test's third step: one run of the stack trader over trade day 2023-10-02, using what the real-time version made, which will make a line for "
            "7,343 trades if step 2 shows no difference?")

decisions = RU / "root-redesign-20261116/ROOT_GAMEPLAN_DECISIONS.md"
d = decisions.read_text()
assert "HIS GO FOR THE TEST'S THIRD STEP" not in d
decisions.write_text(d.rstrip("\n") + "\n\n- HIS GO FOR THE TEST'S THIRD STEP, AND HIS YES TO THREE OF THE FOUR POINTS (Greg, 2026-12-27 UTC, fiftieth session, while builder run 1101 was "
    "running): \"" + WORDS + "\". THE QUESTION HIS FIRST WORDS ANSWER, as it was put to him: \"" + QUESTION + "\". THE THREE QUESTIONS, as they were numbered to him: (1) the second "
    "writing: is the rewritten version acceptable, as long as it is graded against the stored calculations; (2) where the new code sits (its own folder beside `root/`, not under "
    "`root/calcs/`) and the two line functions of the crypto and ng package called from it; (3) the cut tape as the leakage gate of this program, in place of `odcore/leakage.py`. "
    "TAKEN AS, HIS TO CORRECT: (a) HIS GO FOR STEP 3: one run of the stack trader over the whole of trade day 2023-10-02 on what the real-time ROOT made, with the first paper run's "
    "file of 86 stacks, under a go file of its own that holds these words and the question; made only after the build is audited, the reviewer has read the whole diff and steps 0 "
    "and 1 have been run; before it he is told again the number of lines it will make; (b) THE SECOND WRITING STANDS: everything above the two lines is written again, forward, and "
    "held equal to the stored tables; his reason, kept in his words: \"As long as we get the calcs that we need for our current steps, that's all that matters. I wasn't thinking "
    "about the different way we calced it originally\"; (c) THE PACKAGE'S HOME STANDS (`root_real_time/` beside `root/`) and it calls `crypto_ng.tick.reads` and `crypto_ng.tick.line`; "
    "(d) THE CUT TAPE IS THE LEAKAGE GATE OF THIS PROGRAM; (e) A NEW WORD ON THE CRYPTO AND NG PACKAGE, kept word for word: \"We can import from the crypto ng files as long as we "
    "aren't importing crypto data\". READ NARROWLY UNTIL HE SAYS MORE: code may import the FORMULAS and functions of `crypto_ng/` (as this package does); NOTHING MEASURED ON A CRYPTO "
    "MARKET (prices, trades, results, the saved crypto arcs, the settings tuned on crypto results) enters an analysis, a strategy or a sheet, which is his rule of 2026-11-23 and does "
    "not change; the standing rule's text in Markets `CLAUDE.md` (\"nothing in it may be imported by a calculation, a strategy or the Kalshi work\") is amended with his words on the "
    "session's branch once the builder has left the Markets work tree. NOT TAKEN AS: an answer on the settlement window (the fourth question; it stays put to him: does the rule apply "
    "to these paper runs, what exclude means, which window); a go for any paper run but the test's third step; a word on trade day 2023-10-18 or 2023-10-16; a word that the "
    "program's own trades, its price and result figures or its fee marks may be used (his amendments of 2026-12-25 stand as they are).\n")

research = RU / "ALL_RESEARCH_IN_ONE_PLACE.md"
text = research.read_text()
assert "HE HAS GIVEN THE GO FOR THE TEST'S THIRD STEP" not in text
lines = text.split("\n")
at = [i for i, l in enumerate(lines) if l.startswith("  JOINED 2026-12-27 UTC, FIFTIETH SESSION: CORRECTED FROM AUDITOR RUN 1100, WHAT HIS WORDS ON THE TEST ARE TAKEN AS")]
assert len(at) == 1 and lines[at[0] + 1] == "" and lines[at[0] + 2].startswith("## 9. OLDER BODIES OF RESEARCH"), at
lines.insert(at[0] + 1,
    "  JOINED 2026-12-27 UTC, FIFTIETH SESSION: HE HAS GIVEN THE GO FOR THE TEST'S THIRD STEP AND SAID YES TO THREE OF THE FOUR POINTS (his words and what is taken from them: the "
    "decisions file, \"HIS GO FOR THE TEST'S THIRD STEP, AND HIS YES TO THREE OF THE FOUR POINTS\"). ANSWERED: the second writing stands, held equal to the stored tables (\"As long as "
    "we get the calcs that we need for our current steps, that's all that matters\"); the package beside `root/` and the two line functions of the crypto and ng package called from "
    "it stand (\"We can import from the crypto ng files as long as we aren't importing crypto data\"); the cut tape is this program's leakage gate; the stack trader's step of the test "
    "has his go. STILL PUT TO HIM: the settlement window. Nothing is run by this line.")
research.write_text("\n".join(lines))

plan = RU / "the-real-time-calculations-s50/PLAN_THE_REAL_TIME_ROOT_AND_ITS_BLIND_TEST_20261227.md"
p = plan.read_text()
assert "ANSWERED 2026-12-27 UTC: STEP 2 HAS HIS GO" not in p
plan.write_text(p.rstrip("\n") + "\n\nANSWERED 2026-12-27 UTC: STEP 2 HAS HIS GO, AND POINTS 1, 3 AND 4 OF SECTION H ARE ANSWERED YES. Greg: \"" + WORDS + "\" (the decisions file, \"HIS GO "
    "FOR THE TEST'S THIRD STEP, AND HIS YES TO THREE OF THE FOUR POINTS\"; he was asked of \"step 3\" and \"the first three questions\" as his message numbered them: the test's steps "
    "counted one to three, which are steps 0 to 2 of section F, and the second writing, the package's home with the two crypto functions, and the cut tape). Point 5 of section H, the "
    "settlement window, stays put to him.\n")
print("entered")
