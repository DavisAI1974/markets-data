"""Writes reviewer run 1058's finds into the record: the page's fourth note, the first look's page (which musts touch it), the one
research file's line under N-27, the ledger. Run once."""
from pathlib import Path
R = Path("/home/user/markets-data/tasks/family-research-20261022/research-union-current")
p = R / "the-fitting-s46/THE_OPTIONS_OF_THE_FITTING_SAID_EXACTLY_20261226.md"
t = p.read_text()
note = '''
## FOURTH NOTE OF 2026-12-26 (forty-sixth session): REVIEWER RUN 1058's READ OF THE COUNTS PROGRAM. SIX MUSTS, NOT YET MENDED; THE COUNTS ARE NOT PLACED

Its hand-back, word for word: `paper-trading-20261123/reviews-20261124/REVIEW_RUN_1058_THE_FITTINGS_COUNTS_PROGRAM_AND_THE_MENDS_ON_RUN_1057S_MUSTS.md`
(it read Markets `8e172b0`; it was given no figure of the first look). THE MENDS ON RUN 1057's FOUR MUSTS ARE SOUND, so THE TWO TABLES ARE PLACED on
the daily files of the three research trade days (`afterwards/swing-fitting/`; `root-rows-20231002` `d5d3e3e`, `root-rows-20231003` `f95d433`,
`root-rows-20231017` `4b44e2c`), with their receipt and READ-FIRST; the wholly empty columns stored with no type are named there (the reviewer would
give the table declared types; that is done, or not, when the counts are made again, and is said here then).

THE COUNTS ARE NOT PLACED AND ARE NOT READ FURTHER UNTIL THESE ARE MENDED (each needs the counts made again on all three trade days; no claim of
section 5 changes):
- **M1.** A STANDING IS LAID BY ITS THIRD, as section 5 says; the program laid two of the five standings (contracts its way, print steps its way) by
  their sign, because their names hold a piece of a both-sides name. Three more numbers that cannot stand below zero were laid by sign:
  `back_of_print_steps_from_bail_2`, `first_going_back_highest_print_steps_from_the_bail_level`, `start_steps_from_the_bail_level`. The tenths, and
  so the claim sets, were right; the sets of two and the profiles with those standings said nearly nothing. The check must name which members may
  be laid by sign.
- **M2.** FROM A LATER TICK, a line that closed after the tick but INSIDE THAT TICK'S OWN EXCHANGE EVENT had closed before the reading began: it is
  counted APART ("apart: closed by the end of that tick's own exchange event"), by the count of exchange events, not as "unchanged".
- **M3.** S10's CLAIM IS LINE BY LINE ("the same start held to the count turning alone on more lines than it stands higher") AND NO LAY WAS: for every
  form of the count on the starts, each of the ten "the first of <way out> and the count turning, less the count turning, line by line", and "bail
  2, the way back in, then the count turning, less the first of b2 and the count turning, line by line"; open where either is open; each with a
  recount by a second method.
- **M4.** TWO CLAIM GROUPS WERE SPLIT BY WHAT CAME LATER. S1's "the starts where the call came before the level broke" stood in two words ("the call
  first", where the level broke later, and "the call came, the level never broke"); S7's "back starts with no bail 2 before them" in two ("it had
  not closed", "it never closed"). New named readings, known at the tick, laid in the claim sets with the present ones beside:
  `<line>_next_call_with_before_the_level_broke` ("the call came before the level broke", "at one tick", "the level broke before it"; empty where no
  call came) and `back_of_is_at_the_origin` (S7's last two words joined).
- **M5.** HALF OF S3's CLAIM WAS COUNTED NOWHERE: a named reading `the_quote_bail_at_the_origin_or_the_first_event` ("no life at the quote", "closed at
  the first event's end after the origin", "later or never"; known one event later), laid with the size at the best quote as a claim set.
- **M6 (words).** BESIDE A WAY OUT THAT ITSELF DEPENDS ON THE MEMBER LAID, THE SIDE BESIDE THE SLID COUNTS SAYS NOTHING AND IS NOT READ. The cases:
  (1) every form of the count, by its sign or its tenth, under the count turning, the first of a way out and it, and bail 2 with the way back in,
  alone or with another member; (2) every next-call and first-going-back member read from its own tick; (3) "what came after the first going back";
  (4) life at the quote under bq, the exit state at the next tick under x1, which came first under b1, `back_in_is` under b2; (5) more weakly, a
  next call read from the origin; (6) a little, every member that is empty on a line that is no start. FAIR THERE: for (2), (3) and a tenth of the
  count under the turning, a second slide among the lines that can be read under that way out (its own columns: the reviewer's proposal, taken);
  for the count's sign under its own turning, the same line under two ways out (M3) and the count's groups under the ten ways out; for (4), the
  member under the other ways out.

ITS NOTES, taken when the program is mended: `slides_made` counts two slides of one shift in a cell under 21 lines (say so or count the different
shifts); S10 is named in the receipt's stacks as read from A; on the calls the sizes of the best quote with the best 2 and 3 levels and the two
turns are laid as sets too; the first second's lines stand in no other group in A (his choice 3); THE TRADE DAY'S OWN NET WAY is written into the
receipt; the next call's standing under "less x1" is laid for S8; a line whose guard never closed is in no line-by-line comparison (said beside
S8); `known` in the receipt is when the VALUE is known, its third and tenth only at the trade day's end; the check holds that every lay of A, B and
C is there with every line (the reviewer's own comparison, as a test), holds the three tables' sha256 in its fixture, and says rules its own way
where it now says the program's (the later tick).

WHAT A ROW IS READ BESIDE (the reviewer's words, kept for the reading): "above" is the own-side quote against itself, not a trade's result (above by
more than the gap is the one that crosses the quote both ways); one happening is seen many times (read the distinct ticks, origins and runs first);
twenty slides are a coarse look (by turning alone a count falls above all twenty about one time in 21, and there are over 800,000 rows); open lines
are in no spread, so a way out that waits looks shorter than it is.
'''
assert "FOURTH NOTE OF 2026-12-26" not in t
p.write_text(t.rstrip("\n") + "\n" + note)

f = R / "the-fitting-s46/FIRST_LOOK_AT_20231002_NOT_A_FINDING_20261226.md"
t = f.read_text()
add = '''
## ADDED AFTER REVIEWER RUN 1058's READ (the same day): WHICH OF ITS SIX MUSTS TOUCH THIS FIRST LOOK

The reviewer was given none of these figures. M1 (standings laid by sign) touches none of them: sections 1, 3 and 4 use the count's sign and the
size's words, section 2 the standings' tenths, which were right. M2 touches section 2: among the lines read from the call's own event's end, a line
that closed inside that event was counted "unchanged" (0 to 24 lines a way out and trade day from the next call, by the reviewer's count), so the
above and below of section 2 stand and the unchanged are a few too many. M4 touches section 2: "the call first" there is only the starts whose
level broke LATER; the starts whose level never broke (302 lines on 2023-10-02, by the reviewer's count) stood in another word and are not in it.
M3 says section 1 is not yet the claim's own comparison (the same start under two ways out, line by line). M5 says the other half of section 3's
claim was never counted. M6 is the fault of the slid counts named in section 1, in six cases. None of the figures above is made again here; the
reading proper is made after the mends.
'''
assert "ADDED AFTER REVIEWER RUN 1058" not in t
f.write_text(t.rstrip("\n") + "\n" + add)

a = R / "ALL_RESEARCH_IN_ONE_PLACE.md"
lines = a.read_text().split("\n")
at = [i for i, l in enumerate(lines) if l.startswith("- N-27, WHERE IT STANDS")]
assert len(at) == 1
lines.insert(at[0] + 1, "- N-27, WHERE IT STANDS, AFTER REVIEWER RUN 1058 (2026-12-26, the same session; the line above stays as written): THE TWO TABLES ARE PLACED on the daily files of the three research trade days (`afterwards/swing-fitting/`; `root-rows-20231002` `d5d3e3e`, `root-rows-20231003` `f95d433`, `root-rows-20231017` `4b44e2c`): the mends on run 1057's musts were read as sound. THE COUNTS ARE NOT PLACED: run 1058 found six musts in the counts program (the page's FOURTH NOTE says each and its mend; the hand-back word for word in `paper-trading-20261123/reviews-20261124/REVIEW_RUN_1058_...md`), and the counts are made again on all three trade days after them. The first look's page says which of the six touch its figures. STILL NO FINDING OF THE FITTING IS ENTERED. NEXT UNDER THIS ENTRY: the six mends with their checks and a reviewer's read of them; the counts made again and placed; then the reading, beginning from the architect's own stacks adjusted piece by piece.")
a.write_text("\n".join(lines))

l = R / "WHAT_IS_DONE_AND_IS_NOT_DONE_AGAIN.md"
t = l.read_text()
line = ("- FORTY-SIXTH SESSION, REVIEWER RUN 1058; THE TWO TABLES PLACED; THE COUNTS NOT PLACED (2026-12-26). DONE ONCE: reviewer run 1058's read of `root/fitting_counts.py` and its check (Markets `8e172b0`) and of the mends on run 1057's musts (the diff `ba552b6..8e172b0` of `root/swing_fitting.py` and its check): 26 tool calls of 120; hand-back word for word in `paper-trading-20261123/reviews-20261124/REVIEW_RUN_1058_THE_FITTINGS_COUNTS_PROGRAM_AND_THE_MENDS_ON_RUN_1057S_MUSTS.md` (taken from the run's own record by the kept script). THE MENDS F1 TO F4: sound, not read again. SIX MUSTS ON THE COUNTS (M1 to M6), each with its mend on the page's FOURTH NOTE: NOT MENDED IN THIS SESSION. "
        "PLACED (one signed commit a branch, pushed by name without force, by `scratch-kept-s46-20261226/main-session/place_swing_fitting.sh`): `afterwards/swing-fitting/` with READ-FIRST.txt, `FITTING-<trade day>.json`, `research-fitting-calls-<trade day>.parquet`, `research-fitting-starts-<trade day>.parquet` on `root-rows-20231002` `d5d3e3e` (on `9da50bf`), `root-rows-20231003` `f95d433` (on `9ed2cab`), `root-rows-20231017` `4b44e2c` (on `6fe3580`). THE TWO TABLES ARE NOT MADE AGAIN unless `root/swing_fitting.py` changes. "
        "NOT PLACED AND LEFT ON THE MACHINE ONLY, ON PURPOSE: the counts files of the three trade days (`/home/user/out/s46/counts/`, about 210 MB a trade day): they are made again after the six mends (the program about 10 to 13 minutes a trade day under the heavy lock, about 3,000 MB; its check about 90 to 110 s, about 3,500 MB), so a lost machine loses nothing that is kept. "
        "THE THREE REVIEWER RUNS' transcripts are kept (`paper-trading-20261123/transcripts/run-1056` to `run-1058`), their lines are in `agent-runs.jsonl`, and performance auditor run 1059 audits them (its report in `audits-20261124/` when it ends; `python3 -m tools.kgraph.auditor_called --data /home/user/markets-data` says whether a run is left unaudited).")
assert "REVIEWER RUN 1058; THE TWO TABLES PLACED" not in t
l.write_text(t.rstrip("\n") + "\n" + line + "\n")
print("written")
