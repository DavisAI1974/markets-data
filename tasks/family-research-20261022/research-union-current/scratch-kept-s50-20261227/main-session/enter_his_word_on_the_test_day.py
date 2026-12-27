"""Fiftieth session, 2026-12-27 UTC: his word on carrying on here and on the test's trade day, entered in the decisions file
(his words, what is taken), under entry N-28 (the question it answers) and at the foot of the plan. Run once from research-union-current."""
from pathlib import Path
RU = Path(".")
WORDS = "Yes carry on with the second builder run here and use whichever of our test days you want as long as we have the calcs we need already done to grade against what we do iin real time"

decisions = RU / "root-redesign-20261116/ROOT_GAMEPLAN_DECISIONS.md"
d = decisions.read_text()
assert "HIS WORD ON THE TEST'S TRADE DAY" not in d
decisions.write_text(d.rstrip("\n") + "\n\n- HIS WORD ON THE TEST'S TRADE DAY (Greg, 2026-12-27 UTC, fiftieth session, while builder run 1099 was running): \"" + WORDS + "\". TAKEN AS, HIS TO "
    "CORRECT: (a) the build goes on in this session, no new chat first; (b) THE TEST'S TRADE DAY IS THE MAIN SESSION'S TO CHOOSE among the trade days whose calculations are already "
    "made, and IT IS TRADE DAY 2023-10-02: it is the one of the three the build has not opened (so the old calculations are blind to the build as well as to the run), its "
    "calculations are all made and placed (the three stack layers on `root-rows-20231002` at `16990a8`, and the first paper run's 7,343 ended lines to grade the trader's step "
    "against), and it is the only one of the three whose stored rows begin at the exchange's Sunday start-up; trade days 2023-10-03 and 2023-10-17 are graded too, row by row, by the "
    "build's own checks, not blind; (c) WITH HIS WORDS OF THE SAME DAY (\"let's test root on 1 of the 4 days that we already have calc so we can test against it. Just make the old "
    "calcs blind to him.\") THIS IS HIS GO FOR THE TEST OF THE REAL-TIME ROOT on that trade day, in the plan's three steps under one go file that holds both sentences (the book "
    "alone; the calculations blind and their compare; the stack trader on what the real-time ROOT made, said before it is run to make a line for 7,343 trades if the second step shows "
    "no difference in anything the trader reads), made only after the six slices are built, each builder run audited, and the reviewer has read the whole diff. NOT TAKEN AS: a word on "
    "trade day 2023-10-18 (it stays unseen and is not among the days chosen from) or 2023-10-16; a go for any paper run but the test's third step; a go for a run on a trade day whose "
    "calculations are not made; an answer to the other four points put to him (the second writing; the package beside `root/` and the two line functions called from it; the cut tape "
    "in place of `odcore/leakage.py`; the settlement window), which stay put to him. The question it answers is marked under entry N-28 of `ALL_RESEARCH_IN_ONE_PLACE.md`.\n")

research = RU / "ALL_RESEARCH_IN_ONE_PLACE.md"
text = research.read_text()
assert "HE HAS ANSWERED WHICH TRADE DAY IS THE TEST" not in text
lines = text.split("\n")
at = [i for i, l in enumerate(lines) if l.startswith("  JOINED 2026-12-27 UTC, FIFTIETH SESSION: THE FIRST BUILDER RUN OF THE REAL-TIME ROOT IS DONE AND AUDITED")]
assert len(at) == 1 and lines[at[0] + 1] == "" and lines[at[0] + 2].startswith("## 9. OLDER BODIES OF RESEARCH"), at
lines.insert(at[0] + 1,
    "  JOINED 2026-12-27 UTC, FIFTIETH SESSION: HE HAS ANSWERED WHICH TRADE DAY IS THE TEST (one of the five points put to him; the other four stay put). His words and what is taken "
    "from them: the decisions file, \"HIS WORD ON THE TEST'S TRADE DAY\". THE TEST OF THE REAL-TIME ROOT IS MADE ON TRADE DAY 2023-10-02 (the main session's choice, on his word that "
    "any of the trade days whose calculations are already made will do), old calculations blind, in three steps under one go file that holds his words, after the six slices are built "
    "and the reviewer has read the whole diff. Nothing is run by this line.")
research.write_text("\n".join(lines))

plan = RU / "the-real-time-calculations-s50/PLAN_THE_REAL_TIME_ROOT_AND_ITS_BLIND_TEST_20261227.md"
p = plan.read_text()
assert "ANSWERED 2026-12-27 UTC: THE TEST'S TRADE DAY" not in p
plan.write_text(p.rstrip("\n") + "\n\nANSWERED 2026-12-27 UTC: THE TEST'S TRADE DAY. Greg: \"" + WORDS + "\". The test is on trade day 2023-10-02 (the main session's choice; why: the "
    "decisions file, \"HIS WORD ON THE TEST'S TRADE DAY\"); with his words of the same day on the test this is taken as his go for it, in the three steps of section F, after the build and "
    "the reviewer's read of the whole diff. The other four points of section H stay put to him.\n")
print("entered")
