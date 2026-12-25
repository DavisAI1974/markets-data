"""builder run 1010: the program part of the proposal, as it would stand in tools/kgraph/known_at.py (NOT PLACED); put on the
module in memory only and tried over the three research trade days."""
import json, sys
sys.path.insert(0, "/home/user/wt/b1010")
from tools.kgraph import known_at as ka, signal_packet as sp
TR, TA, TU = "crypto-ng-tick-program-trades", "crypto-ng-tick-tape-trades", "crypto-ng-tick-turns"
ONSET = ("trade", "side", "turn", "turn_received_ns", "onset_position_on_tape", "onset_received_ns", "onset_read_20s",
         "program_dive_depth", "program_lean_flip", "seconds_from_the_open_to_the_onset")
END = ("ended", "end_position_on_tape", "end_received_ns", "length_seconds", "program_swing_bps", "program_lean_close")
FILL = ("program_open_px", "program_close_px", "program_close_maker", "program_gross_bps", "program_net_bps")


def e(layer, names, kind, shown, time=None, pos=None):
    return dict(layer=layer, columns={"names": names}, kind=kind, time=time, pos=pos, strict=False, via_rows=False, note="", shown_by=shown)


old_tape = [x for x in ka.ENTRIES if x["layer"] == TA and x["kind"] == "tick"][0]
NEW = (
    e(TR, ONSET, "tick", "crypto_ng/tick.py:133-155, :196-209, :234-238; root/crypto_ng_tick.py:447-455", "onset_received_ns", "onset_position_on_tape"),
    e(TR, END, "afterwards", "crypto_ng/tick.py:180-185, :214-229, :239-244: made at the trade's end, later than the onset the row is placed by"),
    e(TR, FILL, "out", "the fill rule and the fees: crypto_ng/tick.py:105-111, :179-184, :200, :215, :223-227; root/crypto_ng_tick.py:402"),
    dict(old_tape, columns={"names": tuple(old_tape["columns"]["names"]) + ("starts_program_trade", "ends_program_trade")},
         shown_by="root/crypto_ng_tick.py:463-464, :476-490; crypto_ng/tick.py:202-229: each known at that row"),
    e(TA, ("program_trade_under_way",), "afterwards", "root/crypto_ng_tick.py:465-473 with crypto_ng/tick.py:217-227: at some rows set by a turn mark that comes later"),
    e(TU, ("program_trade",), "afterwards", "root/crypto_ng_tick.py:434, :439: the trade the turn started, known at its onset, later than the mark the row is placed by"),
)
drop = lambda x: x["layer"] == TR or x["layer"] == TA or (x["layer"] == TU and x["kind"] == "out")
ka.ENTRIES = tuple(x for x in ka.ENTRIES if not drop(x)) + NEW
json.dump({"what": "PROPOSED, NOT PLACED, NOT YET READ BY THE REVIEWER (builder run 1010): the program's columns; each entry REPLACES the `out` entry of its columns",
           "entries": [dict(x, columns={"names": list(x["columns"]["names"])}) for x in NEW]},
          open("/home/user/out/b1010/known-at-program-part-proposed.json", "w"), indent=1)
src = sp.PlaneSource("/home/user/planes.git")
for day in ("2023-10-02", "2023-10-03", "2023-10-17"):
    commit, groups, _ = sp.plane_catalog(src, day)
    for layer in (TR, TA, TU):
        lay = sp.plane_layer(src, commit, layer, groups[layer])
        ka.placing_entry(layer)
        print(day, layer, "rows", lay.n, "in packet", len(lay.columns), "afterwards", len(lay.columns_afterwards), "no-time rows", lay.no_time_rows, "excluded", lay.excluded_rows)
        sp._PLANES.clear()
