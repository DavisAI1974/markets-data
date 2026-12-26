"""Writes, from the three placed look-ahead receipts and nothing else, the text of entry D-08 and of section H of the one research
file. Every figure is taken from a receipt by this script: none is typed. Each trade day its own, in the order
2023-10-02 | 2023-10-03 | 2023-10-17. Nothing is averaged, pooled or ranked; no verdict word is written."""
import json
import sys
import textwrap

DAYS = ("20231002", "20231003", "20231017")
BASE = "/home/user/out/rows"
OUT = sys.argv[1]
R = {d: json.load(open(f"{BASE}/{d}/afterwards/look-ahead/LOOK-AHEAD-{d}.json")) for d in DAYS}
C = {d: R[d]["counts"] for d in DAYS}
CELLS = list(C[DAYS[0]]["moves"])
READINGS = list(C[DAYS[0]]["moves"][CELLS[0]]["readings"])
SECS = [p["seconds"] for p in C[DAYS[0]]["moves"][CELLS[0]]["readings"][READINGS[0]]["at_each_distance_read"]]
W, A, N = "with the move", "against the move", "no reading"
n = lambda v: f"{v:,}"
three = lambda f: " | ".join(f(d) for d in DAYS)
sec = lambda s: ("%g" % s) + " s"
g = lambda v: "none" if v is None else "%.3g" % v
SIDE = {"above every slid count": "above", "below every slid count": "below", "inside the slid counts": "inside"}


def wrap(text, first="- ", rest="  "):
    return "\n".join(textwrap.wrap(text, width=170, initial_indent=first, subsequent_indent=rest, break_long_words=False, break_on_hyphens=False))


def run_of(cell, name, word, d):
    """How far from the nearest distance the count stays on one side of all its slid counts without a break."""
    prof = C[d]["moves"][cell]["readings"][name]["at_each_distance_read"]
    first = SIDE[prof[0][word]]
    if first == "inside":
        return "inside"
    k = 0
    while k + 1 < len(prof) and SIDE[prof[k + 1][word]] == first:
        k += 1
    return f"{first} to {sec(SECS[k])}"


SHOWN = ("size_at_the_best_quote", "size_of_the_best_2_levels", "size_of_the_best_3_levels", "size_of_the_best_5_levels", "size_of_the_best_10_levels",
         "size_of_the_whole_book", "line_20s_side", "line_20s_turn", "line_60s_side", "line_60s_turn", "flow_300s_side", "flow_300s_turn")
E = []
files = lambda d, k: R[d]["files"][f"research-look-ahead-{k}-{d}.parquet"]
E.append(wrap(
    "D-08 (START, DIRECTION; a layer to stack, never a lone signal) THE NATURAL GAS LOOK-AHEAD, COUNTED FRESH: THE READINGS LEAN WITH THE QUOTE'S NEXT MOVE FOR MILLISECONDS "
    "TO TENTHS OF A SECOND, AND NO SINGLE LOOK-AHEAD TIME STANDS IN IT (2026-12-26, forty-fifth session; answers N-24; his go: \"Take recommendations and you have my go\"). "
    "HIS WORDS ON HOW IT IS USED (2026-12-26, on being told what it shows): \"But it doesn't have to be a lone signal. Stacking this with other things is huge. And that goes "
    "for everything that we discover. These aren't this or that, they are this and that. Make sense? They are just additional layers that we use\". SO IT IS ENTERED AS A LAYER: "
    "what a reading says for the next fraction of a second is laid ON the other pieces (the starts and bails of BS-06, the two lines, D-01), never read in their place. "
    "NOTHING WAS CARRIED IN: no span, lag or cut-off of an earlier count (the crypto work, an older handoff, a remembered figure) is in the program, in the distances or in "
    "how anything is said here, and none was laid beside the result. HOW IT WAS COUNTED: the crypto STEPS only (a reading that leans, set against price's next move, the "
    "distance in time looked at both ways, beside the same count with the two slid apart), at the tick, to the nanosecond, no grid. THE READINGS, each up, down or none: the "
    "size at the best bid against the best ask; the best 2, 3, 5 and 10 levels; the whole book (all read at the settled quote, the last row of an exchange event); the side "
    "of zero and the last turn of the 20-second line, of the 60-second line and of THE FLOW OVER 300 SECONDS (under its own name; no turn amount set). PRICE'S MOVES, each "
    "its own: the settled best bid, the settled best ask, the print. A reading that changes in the same exchange event as the price is TOGETHER, never before. SLID: the same "
    "count with the moments turned along the trade day, 20 times; a count is said by its side beside its 20 slid counts (above, below, inside): THAT IS NOT A VERDICT AND "
    "NAMES NO CAUSE (one count among 21 like ones lies at an end about 2 times in 21; neighbouring distances are not separate evidence). Each trade day its own, in the "
    "order 2023-10-02 | 2023-10-03 | 2023-10-17; gross; provisional."))
E.append(wrap("THE MOVES (one line each): " + "; ".join(f"{cell} {three(lambda d: n(C[d]['moves'][cell]['moves']))}" for cell in CELLS)
              + ". Rows of the trade day " + three(lambda d: n(R[d]["rows_of_the_trade_day"])) + "; exchange events " + three(lambda d: n(R[d]["exchange_events"]))
              + "; prints " + three(lambda d: n(R[d]["prints"])) + ". The moves table " + three(lambda d: n(files(d, "moves")["lines"])) + " lines, 108 columns; the readings "
              "table " + three(lambda d: n(files(d, "readings")["lines"])) + " lines, 39 columns. Nearly every move is ONE price step and nearly every move is undone before the "
              "trade day ends (undone: " + "; ".join(f"{cell} {three(lambda d: n(C[d]['moves'][cell]['undone_by_the_end']))}" for cell in CELLS) + ").", "  (1) ", "  "))
lines = []
for cell in CELLS:
    parts = []
    for name in SHOWN:
        jb = lambda d: C[d]["moves"][cell]["readings"][name]["just_before_the_move"]
        parts.append(f"{name} {three(lambda d: n(jb(d)[W]) + ' with, ' + n(jb(d)[A]) + ' against')}")
    lines.append(f"{cell.upper()}: " + "; ".join(parts))
E.append(wrap("JUST BEFORE THE MOVE, where each reading stood (with the move, against it; those with no reading are in section H). " + ". ".join(lines) + ".", "  (2) ", "  "))
lines = []
for cell in CELLS:
    parts = []
    for name in SHOWN:
        parts.append(f"{name} {three(lambda d: run_of(cell, name, 'before_the_move_beside_its_slid_counts', d))}")
    lines.append(f"{cell.upper()}: " + "; ".join(parts))
E.append(wrap("HOW FAR BEFORE THE MOVE THE COUNT STANDS CLEAR OF ALL 20 OF ITS SLID COUNTS, counted outward from the nearest distance read (0.0001 second) without a break "
              "(\"above\": more with the move than any slid count; \"below\": more against; \"inside\": already inside at the nearest distance; every distance, both sides and "
              "the slid counts' ends are in section H). " + ". ".join(lines) + ".", "  (3) ", "  "))
lines = []
for cell in CELLS:
    parts = []
    for name in SHOWN:
        parts.append(f"{name} {three(lambda d: run_of(cell, name, 'after_the_move_beside_its_slid_counts', d))}")
    lines.append(f"{cell.upper()}: " + "; ".join(parts))
E.append(wrap("THE SAME AFTER THE MOVE (the reading as it stood at the end of the move's event plus the distance). " + ". ".join(lines) + ".", "  (4) ", "  "))
lines = []
for key in C[DAYS[0]]["readings"]:
    rec = lambda d: C[d]["readings"][key]
    parts = [f"{key.upper()} (times {three(lambda d: n(rec(d)['times_it_came_over']))}; it stood, in seconds, a tenth / half / nine tenths of the times under "
             f"{three(lambda d: '/'.join(g(rec(d)['stood_seconds_in_tenths'][i]) for i in (1, 5, 9)))})"]
    for kind in ("bid", "ask", "print"):
        k = lambda d: rec(d)[kind]
        parts.append(
            f"the {kind}: moved together with it {three(lambda d: n(k(d)['moved_together_with_the_reading']))}, together against it "
            f"{three(lambda d: n(k(d)['moved_together_against_the_reading']))}; its next move with the reading {three(lambda d: n(k(d)['next_move_with_the_reading']))}, against "
            f"{three(lambda d: n(k(d)['next_move_against_the_reading']))} ({three(lambda d: SIDE[k(d)['beside_its_slid_counts']])} beside the slid counts); the next move WITH it "
            f"came after, in seconds, {three(lambda d: '/'.join(g(k(d)['the_next_moves_with_the_reading']['after_seconds_in_tenths'][i]) for i in (1, 5, 9)))}, the next AGAINST "
            f"it after {three(lambda d: '/'.join(g(k(d)['the_next_moves_against_the_reading']['after_seconds_in_tenths'][i]) for i in (1, 5, 9)))}")
    lines.append("; ".join(parts))
E.append(wrap("AFTER A READING CAME OVER TO A SIDE, WHAT EACH KIND OF PRICE DID NEXT AND WHEN (seconds given as a tenth / half / nine tenths of them under). "
              + ". ".join(lines) + ".", "  (5) ", "  "))
open(OUT + "/entry_D08_counts.txt", "w").write("\n".join(E) + "\n")

H = ["### H. The whole counts of the natural gas look-ahead (entry D-08; three research trade days)", "",
     "From the receipts `LOOK-AHEAD-<trade day>.json` of `afterwards/look-ahead/` in the daily files (Markets `root/look_ahead.py` at `9a114ad`), each figure taken by a",
     "script, none typed. Each trade day its own: 2023-10-02 | 2023-10-03 | 2023-10-17. For every kind of move and way, every reading: where it stood just before the move",
     "(with / against / no reading); since when, of those with and of those against (seconds, a tenth / half / nine tenths of them under); and AT EVERY DISTANCE READ the",
     "count WITH LESS AGAINST before the move and after it, each followed by the lowest and the highest of its 20 slid counts in brackets. The distances are grouped only",
     "to be read; no distance is a start, a hold or an exit. A count outside its brackets is said by its side only: it is not a verdict and names no cause.", ""]
for cell in CELLS:
    H.append(f"#### {cell} (moves {three(lambda d: n(C[d]['moves'][cell]['moves']))})")
    H.append("")
    for name in READINGS:
        rec = lambda d: C[d]["moves"][cell]["readings"][name]
        H.append(f"- {name}: just before {three(lambda d: '/'.join(n(rec(d)['just_before_the_move'][k]) for k in (W, A, N)))}; since, with "
                 f"{three(lambda d: '/'.join(g(rec(d)['stood_since'][W]['seconds_in_tenths'][i]) for i in (1, 5, 9)))}; since, against "
                 f"{three(lambda d: '/'.join(g(rec(d)['stood_since'][A]['seconds_in_tenths'][i]) for i in (1, 5, 9)))}")
        for i, s in enumerate(SECS):
            p = lambda d: rec(d)["at_each_distance_read"][i]
            H.append(f"  - {sec(s)}: before {three(lambda d: '%d [%d..%d]' % (p(d)['with_less_against_before_the_move'], p(d)['slid_with_less_against_lowest'], p(d)['slid_with_less_against_highest']))}"
                     f"; after {three(lambda d: '%d [%d..%d]' % (p(d)['with_less_against_after_the_move'], p(d)['slid_after_with_less_against_lowest'], p(d)['slid_after_with_less_against_highest']))}")
    H.append("")
open(OUT + "/section_H.txt", "w").write("\n".join(H))
print(len(E), "paragraphs;", sum(len(x.split("\n")) for x in E), "lines of the entry's counts;", len(H), "lines of section H")
