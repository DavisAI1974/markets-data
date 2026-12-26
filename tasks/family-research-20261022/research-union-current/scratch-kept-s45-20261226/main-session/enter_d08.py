"""Enters D-08 (the natural gas look-ahead count) into the one research file, with section H, the line under N-24 that names
it, the next piece N-25, the decisions file's bullets and the ledger's line. Each anchor is required to be found exactly once."""
import textwrap
from pathlib import Path

BASE = Path("/home/user/markets-data/tasks/family-research-20261022/research-union-current")
ONE = BASE / "ALL_RESEARCH_IN_ONE_PLACE.md"
DEC = BASE / "root-redesign-20261116/ROOT_GAMEPLAN_DECISIONS.md"
LEDGER = BASE / "WHAT_IS_DONE_AND_IS_NOT_DONE_AGAIN.md"
MADE = Path("/home/user/out/s45/entry")


def wrap(text, first="  ", rest="  "):
    return "\n".join(textwrap.wrap(text, width=170, initial_indent=first, subsequent_indent=rest, break_long_words=False, break_on_hyphens=False))


def once(text, anchor):
    assert text.count(anchor) == 1, (anchor[:60], text.count(anchor))
    return text.index(anchor)


counts = (MADE / "entry_D08_counts.txt").read_text().rstrip("\n")
tail = [
    wrap("THINGS TO READ BESIDE EVERY COUNT ABOVE (what could explain it; the first five are the reading of reviewer run 1051, whose own counts are in its hand-back kept word "
         "for word, `paper-trading-20261123/reviews-20261124/REVIEW_RUN_1051_THE_NATURAL_GAS_LOOK_AHEAD_PROGRAM_BEFORE_ITS_TABLES_ARE_PLACED.md`). (a) THE SIZE AT THE BEST "
         "QUOTE BEFORE A BID DOWN OR AN ASK UP IS MOSTLY THAT QUOTE EMPTYING: the side about to give way is the small one, and the reading is young (in (2): bid down 7,939 "
         "with, 413 against on 2023-10-02; the reviewer's count: half of them under 12 thousandths of a second old). It says a quote is about to go; by itself it does not say "
         "price goes on. (b) A READING OF THE BOOK COMES OVER MOSTLY BY THE QUOTE MOVING: in (5) the size at the best quote came up TOGETHER with a bid move AGAINST it 4,969 | "
         "5,220 | 5,778 times (the bid stepped down onto a fuller level), and the bid's next move was then up about two to one: much of that is THE BOUNCE (the reviewer's "
         "count: a bid move goes opposite to the bid move before it in 13,330 of 17,379 | 14,779 of 18,755 | 14,810 of 19,751). (c) THE PRINT CROSSES THE GAP: before a print's "
         "move the three turns stand AGAINST it on all three trade days out to about a second (in (3), below), a print at the ask after prints at the bid; the print's next "
         "move after a reading came over stands inside its slid counts nearly everywhere. (d) AFTER A MOVE THE LINES FOLLOW IT: in (4) the side and the turn of the lines "
         "stand with the move for seconds after it on all three trade days, which is the move's own trade in the line; and at a line's own span after the move (20, 60, 300 "
         "seconds; section H) the count swings the other way, the same trade leaving the span: both are arithmetic, not a reading of what comes. (e) THE WHOLE BOOK stands on "
         "one side through most of a trade day (2023-10-03 nearly all of it): that is the trade day's tilt, not a look-ahead. (f) MANY MOVES OF THE QUOTE DO NOT LAST (the "
         "reviewer's count: 4,555 of the 8,658 bid moves up of 2023-10-02 were undone within a tenth of a second); nearly every move is one price step ((1)). (g) No quote "
         "was crossed, locked or empty at any exchange event's end of the three trade days, and no side ever had fewer than 114 | 127 | 140 price levels.", "  (6) ", "  "),
    wrap("WHAT STOOD, IN PLAIN WORDS, FOR THE JOBS IT SERVES. WHERE IT SHOWS: at THE QUOTE (the bid's and the ask's next change), in the size at the best quote and the best "
         "2 to 3 levels and in the last turn of the three flow lines. WHERE IT DOES NOT: the print's next move; which side of zero a line is on (small, and not on every trade "
         "day); the best 10 levels. HOW FAR: at a thousandth of a second before a move of the quote these readings stand clear of every slid count on all three trade days; "
         "the turns are back inside by 2 to 20 thousandths of a second; the size at the best quote stays clear longer before a bid down (to 0.5 s | 0.01 s | 20 s) and an ask "
         "up (to 0.1 s | 2 s | 0.01 s). After a reading comes over, half of the quote's next moves WITH it come within 0.03 to 0.45 second for the size at the best quote and "
         "within about 0.7 to 1.5 seconds for a turn of a line; nine in ten within about 8 to 18 seconds; the next move AGAINST it comes later in most of the pairs. THE LEAN "
         "FADES WITH DISTANCE AND DOES NOT PEAK AT A LAG: no single look-ahead time is written. START: it reads the next fraction of a second at the quote; it is a layer for "
         "WHEN INSIDE A START the entry is taken (his: \"We want to get in as low or high as possible\"), laid on a start the other pieces already call. DIRECTION: it joins "
         "D-01 (the larger size at the best quote, about two to one) and puts a time on it. HOLD and EXIT: not read here.", "  (7) ", "  "),
    wrap("WHERE IT LIES AND WHAT IT STANDS ON. The daily files, `afterwards/look-ahead/` (READ-FIRST.txt; `research-look-ahead-moves-<trade day>.parquet`; "
         "`research-look-ahead-readings-<trade day>.parquet`; `LOOK-AHEAD-<trade day>.json` with every column's known-at and every count), one signed commit a branch: "
         "`root-rows-20231002` `4f2d556`, `root-rows-20231003` `3b55567`, `root-rows-20231017` `822a018`. The whole counts: section H of this file. Program: Markets "
         "`root/look_ahead.py` with `tests/root/test_look_ahead.py` (`1a397e1`, `e2f7ed4`; mended `9a114ad`: 12 checks passed on each of the three trade days, among them every "
         "count made again from the two written tables alone, and the best K levels found afresh at every exchange event's end from a stored picture on). REVIEWER RUN 1051 "
         "read the program at `e2f7ed4`: no count and no cell differed in anything it counted again; six musts on the WORDS of columns and on the slid count after a move, "
         "mended in `9a114ad` (the two tables of `9a114ad` are byte for byte those of `e2f7ed4`; the receipt is the mended one). THE MEND WAS READ BY NO LATER REVIEWER. It "
         "is a count made afterwards on stored files: nothing of it is handed to a decider as it is; the readings themselves (the sizes, the lines' turns) are known at "
         "their own tick. NOT A PIECE YET: nothing is registered from it. NEXT: N-25 (the layer laid on the starts).", "  (8) ", "  "),
]
d08 = counts + "\n" + "\n".join(tail) + "\n"

one = ONE.read_text()
anchor = "\n\n## 3. HOLD (how long to stay)"
at = once(one, anchor)
assert "- D-08" not in one
one = one[:at] + "\n" + d08.rstrip("\n") + one[at:]

anchor = "\n## 9. OLDER BODIES OF RESEARCH (listed so nothing is overlooked; pointers only)"
at = once(one, anchor)
assert one[:at].rstrip("\n").endswith("its own), what 'price's next move' is read by (the settled quote, the print), and whether it is made before part 2 of step 6 or beside it.")
n24 = wrap("ANSWERED (2026-12-26, forty-fifth session): he took the recommendations (\"Take recommendations and you have my go\": the readings named above each its own with "
           "the flow over 300 seconds beside the 60-second line, price's next move read by the settled bid, the settled ask and the print each its own, made before part 2 of "
           "step 6), and THE COUNT IS MADE AND ENTERED AS D-08 (section 2; the whole counts in section H; the tables in the daily files, `afterwards/look-ahead/`). No earlier "
           "figure was carried into it or laid beside it. What it leaves open is N-25.")
n25 = wrap("N-25 (START, DIRECTION; THE BIGGER SWINGS; a stack) THE LOOK-AHEAD LAID AS A LAYER ON THE STARTS (2026-12-26, forty-fifth session; not built). HIS WORDS: \"it "
           "doesn't have to be a lone signal. Stacking this with other things is huge. And that goes for everything that we discover. These aren't this or that, they are this "
           "and that ... They are just additional layers that we use\". WHAT IS TO BE LAID, each on what is already found and none in another's place: (a) on every start of "
           "the join table of step 6, part 2 (BS-06's starts and bails, the ways out; its tables when they are placed): where each reading of D-08 stood at the start's own "
           "tick and since when (the size at the best quote and the best 2 and 3 levels, the last turn and the side of the three lines), beside what the start then gave at the "
           "settled quote; (b) the same on the lows that gave no start and on the starts that bailed at once, to see what the layer says of them; (c) beside D-01 and the "
           "humps of the 20-second line (S, D and H entries), where two layers agree and where they differ, both kept. It is a join of stored tables, read at the tick; no "
           "fixed count of ticks, trades or seconds is made a start, a hold or an exit by it; nothing is ranked. THE MEND OF D-08'S PROGRAM IS READ BY A REVIEWER before a "
           "table built on it is placed.", "- ", "  ")
one = one[:at].rstrip("\n") + "\n" + n24 + "\n" + n25 + "\n" + one[at:]

anchor = "\n## OWED (what is still to be copied into this file so that no other file is read for a result)"
at = once(one, anchor)
one = one[:at].rstrip("\n") + "\n\n" + (MADE / "section_H.txt").read_text().rstrip("\n") + "\n" + one[at:]
ONE.write_text(one)

dec = DEC.read_text()
assert dec.endswith("\n") and "D-08" not in dec
dec += ("- THE NATURAL GAS LOOK-AHEAD IS COUNTED, PLACED AND ENTERED (2026-12-26). Under his go (\"Take recommendations and you have my go\") the program `root/look_ahead.py` was "
        "built, checked on the real tape of the three research trade days, read by reviewer run 1051 (no count and no cell differed; six musts on words and on the slid count "
        "after a move, mended in Markets `9a114ad`, the tables unchanged byte for byte), its tables placed in the daily files (`afterwards/look-ahead/`: `root-rows-20231002` "
        "`4f2d556`, `root-rows-20231003` `3b55567`, `root-rows-20231017` `822a018`) and what it shows entered ONCE, as entry D-08 of the one research file with section H; N-24 "
        "names it. No earlier figure was carried into it or laid beside it. Nothing of trade day 2023-10-18 was fetched or opened; no run of any kind was made; nothing is "
        "registered from it.\n"
        "- HIS QUESTION AND HIS WORDS ON IT (2026-12-26). He asked: \"So how far ahead are we able to look and where does it show up?\" He was told what D-08 holds (at the quote, "
        "in the size at the best quote and the nearest levels and in the turn of the three flow lines; thousandths of a second to tenths of a second; no single time). HIS "
        "ANSWER, A STANDING WORD FOR EVERYTHING FOUND: \"But it doesn't have to be a lone signal. Stacking this with other things is huge. And that goes for everything that we "
        "discover. These aren't this or that, they are this and that. Make sense? They are just additional layers that we use\". TAKEN AS: every finding is entered and offered "
        "as a LAYER to be stacked with the others, never as a signal that stands alone and never in another's place (it joins his rules FINDINGS ARE COMBINED and THERE IS NO "
        "RANKING). D-08 is entered so, and its first stack is planned as N-25 (the look-ahead laid on the starts of step 6, part 2).\n"
        "- HIS QUESTION (2026-12-26): \"Should I turn down your thinking?\" ANSWERED: yes, one step, while the work is building to the written page with the checks on the real "
        "tape as the guard; back up when results are read and entered or a design question comes up.\n")
DEC.write_text(dec)

led = LEDGER.read_text()
assert led.endswith("\n") and "D-08" not in led
led += ("- **THE NATURAL GAS LOOK-AHEAD IS COUNTED ONCE, PLACED AND ENTERED (2026-12-26, forty-fifth session; entry D-08, section H and N-25 of the one research file; his go "
        "\"Take recommendations and you have my go\").** Markets `root/look_ahead.py` with `tests/root/test_look_ahead.py` (`1a397e1`, `e2f7ed4`; mended `9a114ad`). CHECK at "
        "`9a114ad`: 12 passed on each of 2023-10-02 (132.57 s, 2,334 MB), 2023-10-03 (130.46 s, 2,408 MB), 2023-10-17 (119.75 s, 2,364 MB): UNDER THE HEAVY LOCK "
        "(`RESEARCH_DAY=<trade day without dashes> flock /home/user/tmp-pytest/heavy.lock /home/user/out/bin/peak python3 -m pytest -q -s -p no:cacheprovider "
        "tests/root/test_look_ahead.py`). RUN: `python3 -m root.look_ahead <trade day> --rows <daily files> --out <folder>`, 38 to 41 s, 953 to 1,041 MB (NO LOCK needed by "
        "its size; it was run under it). REVIEWER RUN 1051 (to `e2f7ed4`; kept word for word, `reviews-20261124/REVIEW_RUN_1051_*.md`): no count and no cell differed (37,872 "
        "counts a trade day made again from the written tables; the K levels by its own walk on 2023-10-02); six musts on words and on the slid count after a move, mended "
        "in `9a114ad`; of twenty changes it tried on a scratch copy six were not caught, and the two new checks of `9a114ad` are for them (every distance, slide and reading "
        "counted again from the written tables; the best K levels found afresh at every exchange event's end). THE MEND IS READ BY NO LATER REVIEWER (owed before a table "
        "built on it is placed: N-25). THE TABLES of `9a114ad` equal those of `e2f7ed4` byte for byte (sha256 of the moves table `b4ad63cf9956` | `7a4f5733ead8` | "
        "`8c6026fc1600`, of the readings table `bd91a264af80` | `0fb5a62bf214` | `cdd214b34f51`). PLACED, one signed commit a branch pushed by name (a working tree of "
        "`/home/user/planes.git` holding only the new folder: `git worktree add --no-checkout`, `git sparse-checkout set --no-cone '/afterwards/look-ahead/'`, `git add "
        "--sparse`, `git commit`; the script `/home/user/out/s45/place_look_ahead.sh` on this machine): `root-rows-20231002` `4f2d556`, `root-rows-20231003` `3b55567`, "
        "`root-rows-20231017` `822a018` (`afterwards/look-ahead/`: the two tables, `LOOK-AHEAD-<trade day>.json`, READ-FIRST.txt). THE ENTRY'S FIGURES were taken from the "
        "placed receipts by a script (`/home/user/out/s45/la_entry.py` on this machine; none typed). NOT DONE AGAIN unless `git diff 9a114ad..HEAD -- root/look_ahead.py "
        "tests/root/test_look_ahead.py root/leg_renders.py root/price_swings.py root/tape.py crypto_ng/tick.py` shows a change or the daily files change. NOT A PIECE: nothing "
        "is registered from it. No earlier look-ahead figure was carried into it or laid beside it, and the old handoffs are not searched again for one.\n")
LEDGER.write_text(led)
print("entered")
