"""Fiftieth session, 2026-12-27 UTC: his word on the intraday piece (the agents fill gaps during the trade day, before live)
entered in the decisions file and as entry N-29 of the research file. Run once from research-union-current."""
from pathlib import Path
RU = Path(".")
WORDS = ("Once we get paper trades in and before we go live, I feel that we should build our intraday piece that let's the agents fill gaps that we encounter and not just wait until "
         "the end of the trade day. We won't stop anything we're doing now but it should be in there before we go live. Not adjusting on the fly or to that day's market conditions "
         "could be costly and could carry across many days as the problem grows. What we're doing now with the stacks and layers is a starting pointt and not the end. We have to be "
         "evolving and adjusting a things change. Only doing it after the day ends loses a day potentially or costing us a lot of money during the day")
decisions = RU / "root-redesign-20261116/ROOT_GAMEPLAN_DECISIONS.md"
d = decisions.read_text()
assert "HIS WORD ON THE INTRADAY PIECE" not in d
decisions.write_text(d.rstrip("\n") + "\n\n- HIS WORD ON THE INTRADAY PIECE (Greg, 2026-12-27 UTC, fiftieth session, while builder run 1101 was running; his whole message, as he typed it): \""
    + WORDS + "\". TAKEN AS, HIS TO CORRECT: (a) A PIECE TO BUILD, entered as N-29 of the research file: during a trade day the agents fill the gaps that are met (a trade the stacks "
    "got wrong, a trade no stack called, a stretch the stacks skip, a change in that trade day's conditions) and what they make is used on the rest of that same trade day, not "
    "only from the next one; (b) ITS PLACE IN THE ORDER: after paper trades are in, BEFORE going live; nothing now under way is stopped or moved for it; (c) the stacks and layers "
    "as they stand are a starting point, not the end. WHAT IT ADDS TO THE STANDING RULE OF THE LOOP (Markets `CLAUDE.md`, \"THE LOOP (keep-if-better) is how a strategy is "
    "improved once the platform is in use\"; it works on a negative trade, an undecided trade and a skipped trade): the loop is to run INSIDE the trade day too, not only at its end. "
    "WHAT IT ANSWERS IN PART: his own question of 2026-12-26 whether the builders should construct stacks in real time (not decided then): yes in aim, before live; how is not "
    "designed. NOT TAKEN AS: a go to build it now; a go for any run; a word on how an agent's change is judged before it trades (the loop's measure is his), on who may change a "
    "stack during a trade day, or on what stops a change that makes the day worse. NOTHING IS BUILT OR RUN BY THIS LINE.\n")

research = RU / "ALL_RESEARCH_IN_ONE_PLACE.md"
lines = research.read_text().split("\n")
assert not any(l.startswith("- N-29") for l in lines)
at = [i for i, l in enumerate(lines) if l.startswith("## 9. OLDER BODIES OF RESEARCH")]
assert len(at) == 1 and lines[at[0] - 1] == "" and lines[at[0] - 2].startswith("  JOINED 2026-12-27 UTC, FIFTIETH SESSION: HE HAS GIVEN THE GO FOR THE TEST'S THIRD STEP")
lines.insert(at[0] - 1,
    "- N-29, PLANNED, NOT DESIGNED, NOT BUILT: THE INTRADAY PIECE: THE AGENTS FILL THE GAPS MET DURING A TRADE DAY, NOT ONLY AFTER IT (HIS WORDS, 2026-12-27 UTC, fiftieth session; "
    "it serves all four jobs: START, DIRECTION, HOLD, EXIT). \"" + WORDS + "\" WHAT IS ENTERED: a piece to build AFTER paper trades are in and BEFORE going live; nothing under way is "
    "stopped for it (the decisions file, \"HIS WORD ON THE INTRADAY PIECE\", holds what is and is not taken from his words). WHAT IT STANDS ON, from what is already entered: "
    "(1) N-28, the real-time ROOT: an agent can only fill a gap during a trade day if the calculations its pieces read are made at the tick; the twelve calculations of the new "
    "list are what the 86 stacks read, and a piece an agent reaches for that is not among them has to be made at the tick first; (2) THE LOOP (keep-if-better on a negative trade, "
    "an undecided trade, a skipped trade): today written for after a trade day; (3) N-28's group (C), what is made between trade days by its nature (the fitting's counts, the walk "
    "of the stacks, the trade day's net way): which of these can be made on the part of the trade day already seen is not worked out; (4) the entries on what tells one trade day "
    "from another. OPEN, HIS: how a change made during the trade day is judged before it trades (the loop's measure); who may change a stack while the market is open; what holds "
    "back a change that makes the trade day worse. A GUARD THAT GOES WITH IT, said now so it is not lost: a stack or layer made at a tick is used only on ticks after it; when it is "
    "made from that trade day's own trades it is FITTED to them and is said so. Nothing is built, counted or run by this entry.")
research.write_text("\n".join(lines))
print("entered")
