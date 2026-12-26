"""Enters BS-07 (the join table of step 6, part 2) into the one research file, with section I, the correction note on BS-05,
the next piece N-26, the decisions file's bullets and the ledger's line. Each anchor is required to be found exactly once.
argv: the Markets commit of the mended program, then the three placing commits (2023-10-02, 2023-10-03, 2023-10-17)."""
import json
import sys
import textwrap
from pathlib import Path

MARKETS, P02, P03, P17 = sys.argv[1:5]
BASE = Path("/home/user/markets-data/tasks/family-research-20261022/research-union-current")
ONE = BASE / "ALL_RESEARCH_IN_ONE_PLACE.md"
DEC = BASE / "root-redesign-20261116/ROOT_GAMEPLAN_DECISIONS.md"
LEDGER = BASE / "WHAT_IS_DONE_AND_IS_NOT_DONE_AGAIN.md"
MADE = Path("/home/user/out/s45/entry")
DAYS = ("20231002", "20231003", "20231017")
R = {d: json.load(open(f"/home/user/out/rows/{d}/afterwards/swing-trades/SWING-TRADES-{d}.json")) for d in DAYS}
C = {d: R[d]["counts"] for d in DAYS}
KINDS = list(C[DAYS[0]]["up"])


def wrap(text, first="  ", rest="  "):
    return "\n".join(textwrap.wrap(text, width=170, initial_indent=first, subsequent_indent=rest, break_long_words=False, break_on_hyphens=False))


def once(text, anchor):
    assert text.count(anchor) == 1, (anchor[:60], text.count(anchor))
    return text.index(anchor)


def cells_above(out, kind):
    """In how many of the six cells (three trade days, each way) more starts closed with the own-side quote above than below."""
    k = 0
    for d in DAYS:
        for way in ("up", "down"):
            ch = C[d][way][kind]["ways_out"][out]["the_closed_by_the_own_side_quotes_change"]
            k += ch["above"] > ch["below"]
    return k


laid = "; ".join(f"{out}: " + ", ".join(f"{kind} {cells_above(out, kind)} of 6" for kind in KINDS) for out in ("x1", "x2", "x3p", "x3q", "j1", "j2"))
sha = lambda d: R[d]["files"][f"research-swing-trades-{d}.parquet"]["sha256"][:12]
head = wrap(
    "BS-07 (START, EXIT, HOLD; THE BIGGER SWINGS; layers to stack, none a lone signal) STEP 6, PART 2: THE JOIN TABLE. EVERY DISTINCT START ON ITS OWN LINE WITH WHERE EACH "
    "BAIL AND EACH WAY OUT WOULD FIRST HAVE CLOSED IT, READ AT TICKS AND AT THE SETTLED QUOTE (2026-12-26, forty-fifth session; his go: \"Take recommendations and you have my "
    "go\"). WHAT IT IS: the starts and bail levels of BS-06 joined to the bails of BS-05 and the ways out when right of X-04 and BS-04, so the start piece and the exit piece "
    "for paper trades are laid as OPTIONS with their records. IT IS NOT A PIECE: nothing is registered from it, no order is in it, no run was made. What was built was said "
    "BEFORE any joined result existed, on one page: `the-bigger-swings-step-6-part-2-s45/THE_OPTIONS_OF_STEP_6_PART_2_20261226.md` (third writing, markets-data `acd5f299`, "
    "read twice by a reviewer, runs 1048 and 1049). HIS OPEN QUESTION 1 IS ANSWERED BY HIS GO: a result is read at the settled quote, the bid's change and the ask's each its "
    "own, the print beside it; fills are never a research figure. HOW IT IS READ (his words): no right or wrong, only why and how; nothing dropped or ranked; and, of "
    "everything found (2026-12-26): \"These aren't this or that, they are this and that. They are just additional layers that we use\". ONE LINE is one kind of start (at the "
    "low; above; higher, under the low; higher, under the higher low; back), one start print, one side and one bail level's price; the lows it stands for are named on it. "
    "ITS ORIGIN is the last row of the start print's own exchange event; where a later print of that event is below the bail level the line says \"no start\" and no way out "
    "is read on it. TEN WAYS OUT, each read at every tick after the origin as if no other existed: b1 the print bail; bq the quote bail; b2 the level breaks and the sellers "
    "are back (his bail 2); b3 a second lower low (his bail 3); x1 the exit state (X-04); x2 the ride exit (BS-04); x3p and x3q the guard that moves up, by the print and by "
    "the quote; j1 his rule or the exit state, whichever speaks first; j2 the handover (a bail closes only strictly before the dipole has come over to the trade; from then "
    "on only the exit state). WHAT CAME OF A TRADE: the own-side quote's change and the other-side quote's change from the origin to the end of the closing tick's own "
    "exchange event, each its own, in whole price steps, the print-to-print figure beside; how long in seconds, ticks, exchange events and prints side by side. NO FILL IS "
    "ASSUMED. Each trade day its own, in the order 2023-10-02 | 2023-10-03 | 2023-10-17; each way and each kind its own; gross; provisional.", "- ", "  ")
counts = (MADE / "entry_BS07_counts.txt").read_text().rstrip("\n")
tail = [
    wrap("THINGS TO READ BESIDE EVERY COUNT ABOVE (the reading of reviewer run 1052, its point 7; ITS OWN COUNTS, made from the tables by its scripts and read by no check; "
         "the hand-back is kept word for word, `paper-trading-20261123/reviews-20261124/REVIEW_RUN_1052_THE_JOIN_TABLE_PROGRAM_OF_STEP_6_PART_2_BEFORE_ITS_TABLES_ARE_PLACED.md`). "
         "(a) THE LINES ARE NOT SEPARATE HAPPENINGS: many starts share one close (at the low, up, 2023-10-02: 4,803 starts closed by the exit state at 1,188 distinct ticks, up "
         "to 134 on one tick). (b) NO LIFE AT THE QUOTE: of the live starts at the low, 25 to 38 in 100 a cell had the own-side quote already below the bail level at the "
         "origin (1,251 to 1,784 a cell; for 'higher, under the low' none); J1 and the exit state still count them, and \"above\" there can be the level filling again (at the "
         "low, up, 2023-10-02, under J1: with no life above 281, unchanged 703, below 399; with life 704, 886 and 1,834). (c) \"ABOVE\" IS NOT PAST THE GAP: under the exit "
         "state, at the low, up, 2023-10-02, 1,468 closed above and 674 of them by more than the gap at the origin (the gap mostly 1 or 2 steps). (d) THE EXIT STATE WHERE IT "
         "ALREADY STOOD: it stood at the origin of 520 to 677 starts at the low a cell and closed at the very next tick on 511 to 678: that says what stood at the start more "
         "than what a hold did. (e) THE BAILS END BELOW BY WHAT THEY ARE: the quote bail never closed above or unchanged in any cell. (f) \"CLOSED\" IS NEARLY EVERYONE under "
         "the exit state, because the trade day goes on: the figure to read is where and when it closed. (g) THE TRADE DAY'S TILT shows in what stays open (the print bail "
         "left 17 starts at the low open on the ups and 151 on the downs on 2023-10-02). (h) J1 AGAINST THE HANDOVER differ on few lines ((3)). (i) THE RIDE EXIT: at the low, "
         "up, 2023-10-02, 1,072 of its 4,713 closes stood below the bail level already. (j) THE HOLDS' LINES ARE NOT SEPARATE PRINTS: H2, down, 2023-10-02: 336,111 lines come "
         "from 4,517 distinct prints, one print in up to 181 swings; a low that never broke early in the trade day is counted again at every later print. (k) WHAT THE HOLDS' "
         "LINES SHOW BESIDE THE CLAIMS WRITTEN BEFORE THEM: H1: of the new highs with both lines against the ride 27 to 38 in 100 were the peak, with both lines with it 8 to "
         "19 in 100, in all six cells; X2: fewer were followed by a new high than by the low breaking in five of six cells (2023-10-03 up the other way, 25,962 against "
         "24,485); H2: more were followed by a new high in all six, by lines. What could explain part of it: the trade day's own way, and the long swings counted many times.",
         "  (5) ", "  "),
    wrap("WHAT STOOD, IN PLAIN WORDS (from (2); a count of cells, never a verdict; a cell is one trade day and one way; \"above\" as said in (2)). IN HOW MANY OF THE SIX CELLS "
         "MORE STARTS CLOSED WITH THE OWN-SIDE QUOTE ABOVE THE ORIGIN THAN BELOW IT, by way out and kind of start: " + laid + ". The four bails (b1, bq, b2, b3) close below "
         "or unchanged by what they are. What could explain the kinds differing: a start at the low stands ON its bail level, a 'higher' start stands above it; the two "
         "'higher' bail levels share most of their starts. THE KINDS AND THE WAYS OUT ARE LAYERS: which start with which way out on which trade is for the deciders to pick "
         "and for paper trades to test; nothing here is set over another.", "  (6) ", "  "),
    wrap("CORRECTIONS AND WORDS MADE EXACT WHILE IT WAS BUILT (each kept, with what corrected it). (a) BS-05's sentence on the low of a first print at a new price: see the note "
         "now in BS-05 (the low is the entry itself). (b) \"A NEW HIGH OF THE RIDE CAME\" is read from two columns of step 4's table (the print is neither the swing's peak nor "
         "after it); by the options page's shorthand (`after_the_peak` false alone) the peak itself would count as a new high coming (on 2023-10-02, up, 11,885 of 14,944 new "
         "highs would become all 14,944). (c) THE TWO HOLDS (H1, H2) HAVE A RECORD ONLY ON THE RIDES ((4)): the join table holds no column of a hold, and a hold at a print "
         "at the same price as the print before is counted NOWHERE; the options page's sentence that puts H2 at a repeated price \"on the trades' own lines\" is not so "
         "(reviewer run 1052's one must; the receipt says it; THE CLAIM FILE'S SENTENCE ON H2 IS TO BE MENDED BEFORE THE CLAIMS ARE REGISTERED). (d) The ride exit's aftermath "
         "has ONE GROUP MORE than the page names: \"the close itself stood below the bail level\". (e) FIRST SEEN for 'higher' is the FIRST print at the dip's lowest price. "
         "(f) `<way out>_result` is the own-side quote's change in groups, NOT a trade's result; a line that closed at the origin carries 'unchanged' there by what it is, and "
         "the receipt's counts leave those lines out and count them apart.", "  (7) ", "  "),
    wrap(f"WHERE IT LIES AND WHAT IT STANDS ON. The daily files, `afterwards/swing-trades/` (READ-FIRST.txt; `research-swing-trades-<trade day>.parquet`, one line a distinct "
         f"start, 220 columns; `SWING-TRADES-<trade day>.json` with every column's known-at and every count), one signed commit a branch: `root-rows-20231002` `{P02}`, "
         f"`root-rows-20231003` `{P03}`, `root-rows-20231017` `{P17}` (sha256 of the table `{sha(DAYS[0])}` | `{sha(DAYS[1])}` | `{sha(DAYS[2])}`). The whole counts: section I of "
         f"this file. Program: Markets `root/swing_trades.py` with `tests/root/test_swing_trades.py` (`50c3069`; mended `{MARKETS}`): 7 checks passed on each of the three "
         "trade days (every distinct start by a plain pass over the lows table; the two bails the lows table's own, bail 3 and the clock's bail 2 step 5's FOR EVERY KIND, the "
         "handover made again on every line; every way out by one plain walk tick by tick for one line in ten; every column's known-at, the two earliest labels pinned name by "
         "name, and the receipt's counts; the record of the holds by a plain pass; the tape cut at an event's end). REVIEWER RUN 1052 read it at `50c3069`: nothing found that "
         f"makes a table or a count untrue; one must in words and four notes on words, mended in `{MARKETS}` with three checks for the three changes it found uncaught; the "
         f"table of `{MARKETS}` is byte for byte that of `50c3069` on 2023-10-02 (the trial); THE MEND WAS READ BY NO LATER REVIEWER. NOT WALKED BY A SECOND METHOD: the exit "
         "state, the ride exit, the guard, both quotes and how long on the nine lines in ten the plain walk does not take. The table lies in `afterwards/`: nothing of it is "
         "handed to a decider as it is; the two lines in it are the stored columns a decider is handed. NEXT: N-25 (the look-ahead laid on these starts) and N-26.",
         "  (8) ", "  "),
]
bs07 = head + "\n" + counts + "\n" + "\n".join(tail) + "\n"

one = ONE.read_text()
assert "- BS-07" not in one
# the correction note inside BS-05, beside the sentence it corrects (nothing is deleted)
old = "(for a first print at a new price the low is the print before, so the entry stands one step from it or is the turn itself; for a line coming over it is the"
at = once(one, old)
assert one[at + len(old)] == "\n"
closing = "  lowest print of the hump's stretch)."
end = one.index(closing, at) + len(closing)
note = (" [CORRECTED 2026-12-26, forty-fifth session, found while the join table was written (BS-07): for a first print at a new price THE LOW IS THE ENTRY ITSELF "
        "(`steps_from_the_low` 0; Markets `root/swing_bails.py:127`), not the print before. The words here were wrong; the counts of this entry were made by the program "
        "and are not changed.]")
block_start = one.rfind("\n- BS-05", 0, at) + 1
block_end = one.index("\n- ", at)
block = one[block_start:block_end]
rel = end - block_start
block = block[:rel] + note + block[rel:]
one = one[:block_start] + block + one[block_end:]

# BS-07 goes after BS-06's block: before the next entry that follows it
at = once(one, "\n- BS-06 (START, EXIT; THE BIGGER SWINGS)")
nxt = one.index("\n- ", at + 5)
one = one[:nxt] + "\n" + bs07.rstrip("\n") + one[nxt:]

anchor = "\n## 9. OLDER BODIES OF RESEARCH (listed so nothing is overlooked; pointers only)"
at = once(one, anchor)
n26 = wrap("N-26 (START, EXIT, HOLD; THE BIGGER SWINGS) WHAT THE JOIN TABLE LEAVES TO BE COUNTED AND EXPLAINED (2026-12-26, forty-fifth session; nothing built). OWED FROM THE "
           "TABLE, each by a CHECKED count (reviewer run 1052 made first counts of them by its own scripts: BS-07 (5)): (a) the distinct closing ticks beside every count of "
           "closes, and the starts that share one close laid as one happening beside the lines; (b) the starts with no life at the quote laid apart from those with life, "
           "under every way out; (c) \"above\" by MORE THAN THE GAP AT THE ORIGIN beside \"above\", so a close past the gap is seen; (d) the exit state where it already stood at "
           "the origin laid apart; (e) the size at the origin, the groups by what the exit state gave, \"after the guard moved\", and J2's close against J1's, which the claims "
           "name and the receipt does not hold; (f) the holds' record by DISTINCT PRINTS beside the lines, and a record of the holds ON THE TRADES (none exists: BS-07 (7)(c)). "
           "TO BE EXPLAINED, by the layers already found and the look-ahead (N-25): why 'at the low' and 'higher' differ under the same way out; what tells the starts the "
           "exit state closed above from those it closed below; what the lows that gave no start had. BEFORE THE CLAIMS ARE REGISTERED IN THE GRAPH (his word): the fourteen "
           "claims of `the-bigger-swings-step-6-part-2-s45/` are read against BS-07, the H2 sentence mended, and what the tables show beside each claim written with it, the "
           "claim and the count both kept.", "- ", "  ")
one = one[:at].rstrip("\n") + "\n" + n26 + "\n" + one[at:]

anchor = "\n## OWED (what is still to be copied into this file so that no other file is read for a result)"
at = once(one, anchor)
one = one[:at].rstrip("\n") + "\n\n" + (MADE / "section_I.txt").read_text().rstrip("\n") + "\n" + one[at:]
ONE.write_text(one)

dec = DEC.read_text()
assert dec.endswith("\n") and "BS-07" not in dec
dec += (f"- THE JOIN TABLE OF STEP 6, PART 2, IS BUILT, READ, PLACED AND ENTERED (2026-12-26). Under his go (\"Take recommendations and you have my go\") the program "
        f"`root/swing_trades.py` was built to the options page (third writing, markets-data `acd5f299`), checked on the real tape of the three research trade days, read by "
        f"reviewer run 1052 (nothing found that makes a table or a count untrue; one must in words: the two holds have a record only on the rides, and the page's sentence that "
        f"puts H2 at a repeated price on the trades' own lines is not so), mended in Markets `{MARKETS}` (words of the receipt, three checks more; the table unchanged), its "
        f"tables placed in the daily files (`afterwards/swing-trades/`: `root-rows-20231002` `{P02}`, `root-rows-20231003` `{P03}`, `root-rows-20231017` `{P17}`) and what it "
        "shows entered ONCE, as entry BS-07 of the one research file with section I; what it leaves is N-26; the look-ahead laid on its starts is N-25. A WRONG SENTENCE OF "
        "BS-05 was corrected in place (the low of a first print at a new price is the entry itself). Nothing of trade day 2023-10-18 was fetched or opened; no run of any "
        "kind was made; nothing is registered. STILL HIS: his word to register the fourteen claims in the real graph (the H2 sentence is mended first); the addendum's Part 2 "
        "(U1 to U8); the open questions (2) to (6) of his page.\n")
DEC.write_text(dec)

led = LEDGER.read_text()
assert led.endswith("\n") and "BS-07" not in led
led += (f"- **STEP 6, PART 2, OF THE BIGGER SWINGS (THE JOIN TABLE) IS BUILT, READ BY REVIEWER 1052, MENDED AND PLACED (2026-12-26, forty-fifth session; entries BS-07 and N-26 "
        f"and section I of the one research file; his go \"Take recommendations and you have my go\").** THE OPTIONS PAGE AND THE FOURTEEN CLAIMS were written three times and "
        f"read by reviewer runs 1048 and 1049 before any joined result existed (the page third writing markets-data `acd5f299`, the claims `1d5d019a`; accepted on a SCRATCH "
        f"graph only: NOTHING IS REGISTERED IN THE REAL GRAPH, that waits on his word). Markets `root/swing_trades.py` with `tests/root/test_swing_trades.py` (`50c3069`; "
        f"mended `{MARKETS}`). CHECK at `{MARKETS}`: 7 passed on each of 2023-10-02, 2023-10-03 and 2023-10-17 (89 to 147 s, 1,391 to 1,711 MB: NO LOCK; "
        "`RESEARCH_DAY=<trade day without dashes> /home/user/out/bin/peak python3 -m pytest -q -s -p no:cacheprovider tests/root/test_swing_trades.py`; the plain walk takes "
        "one line in ten, `WALK_ONE_LINE_IN`). RUN: `python3 -m root.swing_trades <trade day> --rows <daily files> --out <folder>`, 15 s, 987 to 1,245 MB (NO LOCK). "
        "REVIEWER RUN 1052 (to `50c3069`; kept word for word, `reviews-20261124/REVIEW_RUN_1052_*.md`): nothing that makes a table or a count untrue; one must in words (M1) "
        f"and four notes, mended in `{MARKETS}`; of seventeen changes it tried three were not caught, and the checks of `{MARKETS}` hold them (the handover made again on every "
        "line; bail 3 and the clock's bail 2 held to step 5 for every kind; the two earliest known-at labels pinned name by name). THE MEND IS READ BY NO LATER REVIEWER. "
        f"PLACED, one signed commit a branch pushed by name (the script `/home/user/out/s45/place_swing_trades.sh` on this machine): `root-rows-20231002` `{P02}`, "
        f"`root-rows-20231003` `{P03}`, `root-rows-20231017` `{P17}` (`afterwards/swing-trades/`: the table, `SWING-TRADES-<trade day>.json`, READ-FIRST.txt). THE ENTRY'S "
        "FIGURES were taken from the placed receipts by a script (`/home/user/out/s45/st_entry.py`; none typed); the cautions of BS-07 (5) are the reviewer's own counts, read "
        f"by no check (N-26 owes them by a checked count). NOT DONE AGAIN unless `git diff {MARKETS}..HEAD -- root/swing_trades.py tests/root/test_swing_trades.py "
        "root/swing_lows.py root/swing_bails.py root/swing_rides.py root/swing_candidates.py root/swing_turns.py root/price_swings.py` shows a change or the daily files "
        "change. NOT A PIECE: nothing is registered from it.\n")
LEDGER.write_text(led)
print("entered; cells above more than below:", laid)
