"""Writes, from the three join table receipts and nothing else, the counts of entry BS-07 and section I of the one research file.
Every figure is taken from a receipt by this script: none is typed. Each trade day its own, in the order
2023-10-02 | 2023-10-03 | 2023-10-17; each way and each kind of start its own. Nothing is averaged, pooled or ranked."""
import json
import sys
import textwrap

DAYS = ("20231002", "20231003", "20231017")
BASE, OUT = sys.argv[1], sys.argv[2]
R = {d: json.load(open(f"{BASE}/{d}/SWING-TRADES-{d}.json")) for d in DAYS}
C = {d: R[d]["counts"] for d in DAYS}
H = {d: R[d]["the_record_of_the_holds_and_the_ride_exit"] for d in DAYS}
WAYS = ("up", "down")
KINDS = list(C[DAYS[0]]["up"])
OUTS = list(C[DAYS[0]]["up"][KINDS[0]]["ways_out"])
SAID = dict(R[DAYS[0]]["the_ways_out"]) if isinstance(R[DAYS[0]]["the_ways_out"], dict) else {}
n = lambda v: f"{v:,}"
three = lambda f: " | ".join(f(d) for d in DAYS)
g = lambda v: "none" if v is None else ("%d" % v if float(v).is_integer() and abs(v) >= 1 or v == 0 else "%.3g" % v)
tenths = lambda values: "/".join(g(v) for v in values)


def wrap(text, first="  ", rest="  "):
    return "\n".join(textwrap.wrap(text, width=170, initial_indent=first, subsequent_indent=rest, break_long_words=False, break_on_hyphens=False))


ENDED = list(C[DAYS[0]]["up"][KINDS[0]]["ways_out"]["b1"]["by_how_it_ended"])
CHANGE = list(C[DAYS[0]]["up"][KINDS[0]]["ways_out"]["b1"]["the_closed_by_the_own_side_quotes_change"])
E = []
cells = []
for way in WAYS:
    for kind in KINDS:
        cell = lambda d: C[d][way][kind]
        cells.append(f"{way.upper()}, {kind}: distinct starts {three(lambda d: n(cell(d)['distinct_starts']))}, the lows they stand for "
                     f"{three(lambda d: n(cell(d)['the_lows_they_stand_for']))}, no start (the level broke inside the start's own event) "
                     f"{three(lambda d: n(cell(d)['no_start_its_level_broke_inside_the_starts_own_event']))}, the dipole with the trade at the origin "
                     f"{three(lambda d: n(cell(d)['the_dipole_was_with_the_trade_at_the_origin']))}, the dipole never came over by the trade day's end "
                     f"{three(lambda d: n(cell(d)['the_dipole_never_came_over_by_the_trade_days_end']))}")
E.append(wrap("THE STARTS (one line a distinct start; lines of the table " + three(lambda d: n(R[d]["files"][f"research-swing-trades-{d}.parquet"]["lines"]))
              + ", 220 columns; lows read " + three(lambda d: n(R[d]["lows_read"])) + "). " + ". ".join(cells) + ".", "  (1) ", "  "))
cells = []
for way in WAYS:
    for kind in KINDS:
        parts = []
        for out in OUTS:
            w = lambda d: C[d][way][kind]["ways_out"][out]
            ch = "the_closed_by_the_own_side_quotes_change"
            parts.append(f"{out} {three(lambda d: n(w(d)[ch]['above']) + '/' + n(w(d)[ch]['unchanged']) + '/' + n(w(d)[ch]['below']))}"
                         f" (open at the end {three(lambda d: n(w(d)['by_how_it_ended']['open at the end of the trade day']))})")
        cells.append(f"{way.upper()}, {kind}: " + "; ".join(parts))
E.append(wrap("EVERY WAY OUT ON EVERY KIND OF START: OF THE STARTS IT CLOSED AFTER THE ORIGIN, HOW THE OWN-SIDE QUOTE STOOD AT THE CLOSE AGAINST THE ORIGIN, above / unchanged / "
              "below (the starts closed at the origin itself, with no life at the quote, and with no own-side quote are counted apart: section I; 'above' is the own-side "
              "quote higher, NOT a trade that made a step: no fill is assumed, and the gap at the origin is not taken off). " + ". ".join(cells) + ".", "  (2) ", "  "))
cells = []
for way in WAYS:
    for kind in KINDS:
        j = lambda d: C[d][way][kind]["j1_and_the_handover"]
        cells.append(f"{way.upper()}, {kind}: both closed {three(lambda d: n(j(d)['both_closed']))}, at the same tick {three(lambda d: n(j(d)['at_the_same_tick']))}, the handover "
                     f"later {three(lambda d: n(j(d)['the_handover_later']))}, J1 closed and the handover open {three(lambda d: n(j(d)['j1_closed_and_the_handover_open']))}")
E.append(wrap("THE TWO JOINED WAYS OUT SIDE BY SIDE (J1: his rule or the exit state, whichever speaks first; J2, the handover: a bail closes only before the dipole has come "
              "over, from then on only the exit state). " + ". ".join(cells) + ".", "  (3) ", "  "))
cells = []
THREE = [k for k in H[DAYS[0]]["up"] if k.startswith(("H1", "H2", "X2"))]
FOLLOW = ("a new high of the ride came", "the low broke first", "neither by the trade day's end")
for way in WAYS:
    parts = [f"lines {three(lambda d: n(H[d][way]['lines']))}"]
    for key in ("at a new high of the ride", "at a print back at the ride's high so far") + tuple(THREE):
        h = lambda d: H[d][way][key]
        parts.append(f"{key}: lines {three(lambda d: n(h(d)['lines']))}, then " + ", ".join(f"{word} {three(lambda d: n(h(d)[word]))}" for word in FOLLOW))
    cells.append(f"{way.upper()}: " + "; ".join(parts))
E.append(wrap("THE RECORD OF THE HOLDS AND THE RIDE EXIT, ON STEP 4'S RIDES (one line for every print at a new price inside every swing's life; A PRINT INSIDE SEVERAL "
              "SWINGS IS COUNTED IN EACH, so the lines are not separate prints; a record of RIDES, not of trades). " + ". ".join(cells) + ".", "  (4) ", "  "))
open(OUT + "/entry_BS07_counts.txt", "w").write("\n".join(E) + "\n")

S = ["### I. The whole counts of step 6, part 2, of the bigger swings: the join table (entry BS-07; three research trade days)", "",
     "From the receipts `SWING-TRADES-<trade day>.json` of `afterwards/swing-trades/` in the daily files, each figure taken by a script, none typed. Each trade day its own:",
     "2023-10-02 | 2023-10-03 | 2023-10-17. For each way, kind of start and way out: how it ended; of the closed, the own-side quote's change in groups, and the same counted",
     "once for every low; then IN TENTHS (the least, each tenth, the most; 11 figures) the own-side quote's change, the other-side quote's change and the print-to-print",
     "change in price steps, and how long in seconds, ticks, exchange events and prints side by side; for the two joined ways out, which piece spoke. No fill is assumed;",
     "gross; nothing is averaged, pooled or ranked; no figure of how long is a start, a hold or an exit.", ""]
for way in WAYS:
    for kind in KINDS:
        cell = lambda d: C[d][way][kind]
        S.append(f"#### {way}, {kind} (distinct starts {three(lambda d: n(cell(d)['distinct_starts']))})")
        S.append("")
        for out in OUTS:
            w = lambda d: cell(d)["ways_out"][out]
            S.append(f"- {out}: " + "; ".join(f"{word} {three(lambda d: n(w(d)['by_how_it_ended'][word]))}" for word in ENDED))
            S.append("  - the closed, by the own-side quote's change: " + "; ".join(f"{word} {three(lambda d: n(w(d)['the_closed_by_the_own_side_quotes_change'][word]))}" for word in CHANGE))
            S.append("  - the same counted once for every low: " + "; ".join(f"{word} {three(lambda d: n(w(d)['the_same_counted_once_for_every_low'][word]))}" for word in CHANGE))
            for key, name in (("own_quote_steps_in_tenths", "own-side quote, steps"), ("other_quote_steps_in_tenths", "other-side quote, steps"),
                              ("print_steps_in_tenths", "print to print, steps"), ("seconds_in_tenths", "seconds"), ("ticks_in_tenths", "ticks"),
                              ("exchange_events_in_tenths", "exchange events"), ("prints_in_tenths", "prints")):
                S.append(f"  - {name}: {three(lambda d: tenths(w(d)[key]) if w(d).get(key) else 'none closed')}")
            if "which_spoke" in w(DAYS[0]):
                words = sorted({x for d in DAYS for x in w(d)["which_spoke"]})
                S.append("  - which spoke: " + "; ".join(f"{word} {three(lambda d: n(w(d)['which_spoke'].get(word, 0)))}" for word in words))
        S.append("")


def lay(value, depth, lines, name):
    """Every count of the holds' record, as the receipt holds it, three trade days side by side."""
    if isinstance(value(DAYS[0]), dict):
        lines.append("  " * depth + f"- {name}:")
        for key in value(DAYS[0]):
            lay(lambda d, key=key, value=value: value(d)[key], depth + 1, lines, key)
    else:
        v = value(DAYS[0])
        show = (lambda d: tenths(value(d))) if isinstance(v, list) else (lambda d: n(value(d)) if isinstance(value(d), int) else str(value(d)))
        lines.append("  " * depth + f"- {name}: {three(show)}")


S.append("#### The record of the holds and the ride exit, on step 4's rides (a print inside several swings is counted in each)")
S.append("")
for way in WAYS:
    lay(lambda d, way=way: H[d][way], 0, S, way)
S.append("")
open(OUT + "/section_I.txt", "w").write("\n".join(S))
print(len(E), "paragraphs;", sum(len(x.split("\n")) for x in E), "lines of the entry's counts;", len(S), "lines of section I")
