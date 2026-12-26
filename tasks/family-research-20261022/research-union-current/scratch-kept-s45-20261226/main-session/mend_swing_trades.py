"""The mend of the join table program and its check file after reviewer run 1052 (one must in words, M1; four notes on words;
three statements it found unchecked). No cell of the table changes: only words of the receipt and three checks more."""
from pathlib import Path

ROOT = Path("/home/user/Markets")


def swap(text: str, old: str, new: str) -> str:
    assert text.count(old) == 1, (old[:70], text.count(old))
    return text.replace(old, new)


p = ROOT / "root/swing_trades.py"
t = p.read_text()
t = swap(t, "This program builds that page ONE way and adds nothing to\nit. HOW IT IS READ",
         "This program builds that page ONE way and adds nothing to\nit BUT ONE GROUP of what came after the ride exit's close, which the page does not name: 'the close itself stood below the\n"
         "bail level' (so that no line is left without a group). HOW IT IS READ")
t = swap(t, "The low's print for 'at the low' and 'above'; the higher low's print for 'higher'; for \"",
         "The low's print for 'at the low' and 'above'; for 'higher' the higher low's print, THE FIRST print at the dip's lowest price; for \"")
t = swap(t, '    ("_result", "the own-side quote\'s change in one of five groups: " + "; ".join(repr(w) for w in RESULTS), AT_ITS_EVENT_END),',
         '    ("_result", "the own-side quote\'s change in one of five groups: " + "; ".join(repr(w) for w in RESULTS) + ". IT IS NOT A TRADE\'S RESULT "\n'
         '                "(see `_own_quote_steps_from_the_origin`). A line that closed AT the origin (the quote bail\'s \'no life at the quote\', the "\n'
         '                "guard\'s quote form \'closed at the origin\') carries \'unchanged\' here by what it is; the receipt\'s counts by this change "\n'
         '                "leave those lines out and count them apart, so a count of the raw column holds more \'unchanged\' than the receipt", AT_ITS_EVENT_END),')
t = swap(t, "those are on the trades' own lines \"\n                               \"and are not in this record. 'A new high of the ride came'",
         "those are on the trades' own lines \"\n                               \"and are not in this record. THE TWO HOLDS (H1, H2) HAVE A RECORD ONLY HERE, ON THE RIDES: the join table \"\n"
         "                               \"holds no column of a hold, so a hold at a print at the same price as the print before is counted NOWHERE \"\n"
         "                               \"(the options page's sentence that puts H2 at a repeated price on the trades' own lines is not so, and is \"\n"
         "                               \"not to be copied). 'A new high of the ride came'")
p.write_text(t)

p = ROOT / "tests/root/test_swing_trades.py"
t = p.read_text()
t = swap(t, '    """The second method for four things on EVERY line: the placed tables of two other checked programs. Every low a line\n'
            '    stands for gives the same print bail and quote bail; a line at the low holds step 5\'s bail 3 and, beside its tick,\n'
            '    step 5\'s bail 2 by the clock (step 5 reads from the entry, this table from the origin: on a line that is a start no\n'
            '    print between the two stands below the level)."""\n'
            '    c, lows, step5 = made["c"], made["lows"], made["step5"]\n'
            '    held = collections.Counter()\n',
         '    """The second method for four things on EVERY line: the placed tables of two other checked programs. Every low a line\n'
         '    stands for gives the same print bail and quote bail. EVERY KIND holds step 5\'s bail 3 and, beside its tick, step 5\'s\n'
         '    bail 2 by the clock, taken from THE LOW THE BAIL LEVEL IS THE PRICE OF: the earliest low for the three kinds under the\n'
         '    low, and for \'higher\' under the higher low and for \'back\' the low printed where the start was first seen (step 5 reads\n'
         '    from that low\'s entry, this table from the origin: on a line that is a start no print between the two stands below the\n'
         '    level). THE HANDOVER is made again on every line from the written closes of bail 2, bail 3 and the exit state and the\n'
         '    first tick the dipole was with the trade: a bail closes it only STRICTLY BEFORE that tick."""\n'
         '    c, lows, step5 = made["c"], made["lows"], made["step5"]\n'
         '    low_at = {(lows["direction"][i], lows["print_position_on_tape"][i]): i for i in range(len(lows["low_line"]))}\n'
         '    assert len(low_at) == len(lows["low_line"])\n'
         '    held = collections.Counter()\n')
t = swap(t, '        if prefix == "at_the_low":\n'
            '            i = c["earliest_low_line"][n]\n'
            '            assert same(c["b3_print_position_on_tape"][n], step5["bail3_print_position_on_tape"][i] if step5["bail3_fired"][i] else None), n\n'
            '            assert same(c["b2_by_the_clock_received_ns"][n], step5["bail2_received_ns"][i] if step5["bail2_fired"][i] else None), n\n'
            '            held["at the low"] += 1\n',
         '        if prefix in ("higher_under_the_higher_low", "back"):       # the low whose price is the bail level: printed where the start was first seen\n'
         '            i = low_at[(c["direction"][n], c["first_seen_position_on_tape"][n])]\n'
         '            assert int(round(lows["low_price"][i] * PS.STEPS_PER_DOLLAR)) == int(round(c["bail_level_price"][n] * PS.STEPS_PER_DOLLAR)), n\n'
         '        else:\n'
         '            i = c["earliest_low_line"][n]\n'
         '        assert same(c["b3_print_position_on_tape"][n], step5["bail3_print_position_on_tape"][i] if step5["bail3_fired"][i] else None), n\n'
         '        assert same(c["b2_by_the_clock_received_ns"][n], step5["bail2_received_ns"][i] if step5["bail2_fired"][i] else None), n\n'
         '        held[c["kind"][n]] += 1\n'
         '        if prefix == "at_the_low":\n'
         '            held["at the low"] += 1\n')
t = swap(t, '        three = [place[x] for x in ("b2", "b3", "x1") if not empty(place[x])]\n'
            '        assert same(place["j1"], min(three) if three else None)\n',
         '        three = [place[x] for x in ("b2", "b3", "x1") if not empty(place[x])]\n'
         '        assert same(place["j1"], min(three) if three else None)\n'
         '        came = c["dipole_first_with_position_on_tape"][n]            # the handover, made again from the written columns\n'
         '        before = {x: place[x] for x in ("b2", "b3") if not empty(place[x]) and (empty(came) or place[x] < came)}\n'
         '        if before:\n'
         '            tick = min(before.values())\n'
         '            spoke = " and ".join(SW.SPOKE[x] for x in ("b2", "b3") if before.get(x) == tick)\n'
         '        else:\n'
         '            tick, spoke = place["x1"], "" if empty(place["x1"]) else SW.SPOKE["x1"]\n'
         '        assert same(place["j2"], tick) and c["j2_spoke"][n] == spoke, (n, place, came, c["j2_spoke"][n])\n'
         '        held["the handover closed by a bail before the dipole came over"] += bool(before)\n'
         '        held["a bail on the very tick the dipole came over"] += any(not empty(place[x]) and not empty(came) and place[x] == came for x in ("b2", "b3"))\n')
t = swap(t, '    assert held["at the low"] > 1000\n',
         '    assert held["at the low"] > 1000 and all(held[kind] > 500 for kind in SW.KINDS.values())\n'
         '    assert held["the handover closed by a bail before the dipole came over"] > 1000\n')
t = swap(t, '    assert SW.KNOWN["x2_then"] == SW.AFTERWARDS and all(SW.KNOWN[f"{x}_own_quote_steps_from_the_origin"] == SW.AT_ITS_EVENT_END for x in SW.OUT_NAMES)\n',
         '    assert SW.KNOWN["x2_then"] == SW.AFTERWARDS and all(SW.KNOWN[f"{x}_own_quote_steps_from_the_origin"] == SW.AT_ITS_EVENT_END for x in SW.OUT_NAMES)\n'
         '    # THE EARLIEST LABEL IS PINNED, NAME BY NAME: a column said known at the start print\'s own tick is one of these and no other\n'
         '    # (each is made from the start print, the prints before it, or the earliest low\'s own print and the way into it)\n'
         '    assert {x for x in SW.NAMES if SW.KNOWN[x] == SW.AT_THE_START} == {\n'
         '        "trade_day", "kind", "direction", "start_print_position_on_tape", "start_print_number", "start_received_ns", "start_price", "bail_level_price",\n'
         '        "start_steps_from_the_bail_level", "low_lines", "lows_it_stands_for", "earliest_low_line", "other_kinds_at_this_print_side_and_bail_level",\n'
         '        "first_seen_position_on_tape", "first_seen_received_ns", "seconds_from_first_seen_to_known", "prints_in_the_20_seconds_up_to_the_start",\n'
         '        "prints_in_the_60_seconds_up_to_the_start", "start_earlier_lows_unbroken", "start_earlier_lows_unbroken_distinct_prices",\n'
         '        "start_earlier_lows_unbroken_the_trades_own", "start_steps_above_the_trade_days_low_so_far", "start_place_in_the_trade_days_range_so_far",\n'
         '        "low_level_size_before_the_print", "low_seconds_of_the_way_in", "low_steps_of_the_way_in"}\n'
         '    # and the next: known at the origin, the last row of the start print\'s own exchange event\n'
         '    assert {x for x in SW.NAMES if SW.KNOWN[x] == SW.AT_THE_ORIGIN_KNOWN} == {\n'
         '        "origin_position_on_tape", "origin_received_ns", "no_start", "origin_best_bid", "origin_best_ask", "origin_own_quote_steps_from_the_bail_level",\n'
         '        "origin_other_quote_steps_from_the_bail_level", "origin_own_quote_size", "origin_other_quote_size", "origin_line20", "origin_line60",\n'
         '        "seconds_left_in_the_trade_day", "low_level_at_the_event_end", "low_level_size_at_the_event_end", "dipole_with_at_the_origin"}\n'
         '    assert all(SW.KNOWN[x] != SW.AT_THE_START for x in SW.NAMES if x.startswith("origin_"))\n'
         '    said = receipt["how_the_counts_are_named"]["the record of the holds"]\n'
         '    assert "THE TWO HOLDS (H1, H2) HAVE A RECORD ONLY HERE" in said and "counted NOWHERE" in said\n')
p.write_text(t)
print("mended")
