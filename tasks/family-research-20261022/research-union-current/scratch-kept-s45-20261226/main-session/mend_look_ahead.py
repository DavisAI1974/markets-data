"""The mend of root/look_ahead.py after reviewer run 1051 (M1 to M6 and its notes). Words made true of what the cells
hold; the slid count made for 'after' as well; the receipt says how the slid counts are read. No cell of the two tables
changes."""
p = "/home/user/Markets/root/look_ahead.py"
t = open(p, encoding="utf-8").read()


def sub(old, new):
    global t
    assert t.count(old) == 1, (t.count(old), old[:90])
    t = t.replace(old, new)


# M4: the head
sub('''  A READING THAT CHANGES IN THE SAME EXCHANGE EVENT AS THE PRICE IS WRITTEN "together", NEVER "before" (for a line: a
  read at the very nanosecond the move's event begins, or inside it, is together).
''', '''  A READING THAT CHANGES IN THE SAME EXCHANGE EVENT AS THE PRICE IS WRITTEN "together", NEVER "before" (for a line: a
  read at the very nanosecond the move's event begins, or inside it, is together). FOR A PRINT'S MOVE the moment is THE
  PRINT'S OWN NANOSECOND, not its event's beginning: a line's "before" there is its last read strictly earlier than that
  nanosecond, and MAY HOLD AN EARLIER PRINT OF THE SAME EXCHANGE EVENT; a book reading's "before" is always the one at
  the end of the exchange event before the move's.
''')
sub('''  before; how long it had stood there (the whole distribution, in tenths); and the same count AT EVERY DISTANCE READ
  before and after the move, beside the count with the moves SLID along the trade day (the moves' times turned by an
  even part of the trade day, 20 times). The distances are GROUPED ONLY TO BE READ: every moment is in the two tables.
''', '''  before; how long it had stood there (the whole distribution, in tenths); and the same count AT EVERY DISTANCE READ
  before and after the move, EACH beside the count with the moves SLID along the trade day (the moves' times turned by
  an even part of the trade day, 20 times). The distances are GROUPED ONLY TO BE READ: every moment is in the two tables.
''')
# the ladder's words
sub('''#                    an even ladder (1, 2, 5 of every size from a ten-thousandth of a second to half an hour, with 30 seconds): GROUPED ONLY TO BE
#                    READ, set from no earlier figure; every moment is in the tables and any other distance is one look-up
''', '''#                    a ladder (1, 2 and 5 of every size from a ten-thousandth of a second to 10 seconds, then 20, 30, 60, 120, 300, 600 and
#                    1800 seconds): GROUPED ONLY TO BE READ, set from no earlier figure; every moment is in the tables and any other distance
#                    is one look-up. Three of its steps are the lines' own spans (20, 60 and 300 seconds): see the receipt
''')
# M4 and M3: the labels
sub('''BEFORE_THE_MOVE = ("at the move's own tick: the reading as it stood before the move's own exchange event began; nothing of the tape from that "
                   "event on is in it")
''', '''BEFORE_THE_MOVE = ("at the move's own tick: a book reading as it stood at the end of the exchange event before the move's; a line as it stood "
                   "strictly before the nanosecond the move's event began (bid, ask) or the print's own nanosecond (print: an earlier print of "
                   "the same exchange event may be in it); nothing of the tape from that moment on is in it")
AT_THE_MOVES_EVENT_END = "at the end of the move's own exchange event (for a print that is later than the print's own tick)"
ABOVE, BELOW, INSIDE = "above every slid count", "below every slid count", "inside the slid counts"
''')
sub('''         ("event_ended_received_ns", "when the move's own exchange event ended", AT_THE_MOVE, WHOLE),''',
    '''         ("event_ended_received_ns", "when the move's own exchange event ended", AT_THE_MOVES_EVENT_END, WHOLE),''')
# M2 (the same span in the moves table)
sub('''              (f"{name}_since_events", "the same in exchange events (a book reading: the events' ends it had stood so at; a line: the events ended in that time)",
               BEFORE_THE_MOVE, WHOLE),
              (f"{name}_since_prints", "the same in prints received in that time", BEFORE_THE_MOVE, WHOLE),''',
    '''              (f"{name}_since_events", "the same in exchange events (a book reading: the events' ends it had stood so at; a line: the exchange events "
                                       "that ended from the read that began it up to that moment, that read's own event among them)",
               BEFORE_THE_MOVE, WHOLE),
              (f"{name}_since_prints", "the same in prints received from the moment it began to stand so up to that moment (for a line the print "
                                       "that made that read is among them)", BEFORE_THE_MOVE, WHOLE),''')
sub('''         ("stood_events", "the same in exchange events", AFTERWARDS, WHOLE), ("stood_prints", "the same in prints", AFTERWARDS, WHOLE)]''',
    '''         ("stood_events", "the same in exchange events (a book reading: the events' ends it stood at; a line: the exchange events that ended "
                          "from its own read up to the read that ended it, its own read's event among them)", AFTERWARDS, WHOLE),
         ("stood_prints", "the same in prints received from its own moment on (for a line the print that made the read is among them)",
          AFTERWARDS, WHOLE)]''')
# the note on several print moves in one event; M1, M2, M5
sub('''        c += [(f"{kind}_moved_together", f"a move of the {kind} in the same exchange event (the book) or with its event standing over the read's "
                                         "moment (a line): with the reading, against the reading, or empty",
               "at the end of that exchange event", TEXT),''',
    '''        c += [(f"{kind}_moved_together", f"a move of the {kind} in the same exchange event (the book) or with its event standing over the read's "
                                         "moment (a line): with the reading, against the reading, or empty. Where several moves of the print "
                                         "stand in one exchange event, the FIRST of them is said for a book reading and, for a line, the last "
                                         "one begun at or before the read",
               "at the end of that exchange event", TEXT),''')
sub('''              (f"{kind}_next_after_events", "the exchange events between the two (0: the move is in the very next event)", AFTERWARDS, WHOLE),
              (f"{kind}_next_after_prints", "the prints received between the two", AFTERWARDS, WHOLE),''',
    '''              (f"{kind}_next_after_events", "A BOOK READING: the exchange events between the two (0: the move is in the very next event). A LINE: "
                                            "the exchange events that ended from the read's own moment up to the moment the move's event began, "
                                            "the read's own event among them (a move in the very next event mostly reads 1 there). THE TWO KINDS "
                                            "OF READING ARE NOT LAID SIDE BY SIDE IN THIS COLUMN", AFTERWARDS, WHOLE),
              (f"{kind}_next_after_prints", "the prints received from the reading's own moment up to the moment the move's event began: a line's "
                                            "read made by a trade counts its own print (it is never 0 there)", AFTERWARDS, WHOLE),''')
sub('''              (f"{kind}_next_reading_still_stood", "true where the reading still stood on this side when that move came", AFTERWARDS, YES_NO),''',
    '''              (f"{kind}_next_reading_still_stood", "true where the reading stood on this side UP TO that move's own exchange event (a line: up to "
                                                   "the nanosecond that event began); it may have changed inside that event", AFTERWARDS, YES_NO),''')
# M6: the slid count for 'after' as well; where a count stands beside its slid counts, said by its side
sub('''def counts_of(made: dict, came: dict, moves: dict, readings: dict, opens: int, closes: int) -> dict:''',
    '''def _beside(lean: int, slid_lean: list) -> str:
    """Where a count stands beside its slid counts: above every one, below every one, or inside them. Not a verdict."""
    return ABOVE if lean > max(slid_lean) else BELOW if lean < min(slid_lean) else INSIDE


def _leans(stood: list) -> tuple:
    """Of each slid count: how many stood with, how many against, and the one less the other."""
    with_it, against = [int((s == 1).sum()) for s in stood], [int((s == -1).sum()) for s in stood]
    return with_it, against, [a - b for a, b in zip(with_it, against)]


def counts_of(made: dict, came: dict, moves: dict, readings: dict, opens: int, closes: int) -> dict:''')
sub('''                    before = _three(_state_before(g, begins - d) * sd)
                    slid = [_state_before(g, _slid(begins, k, opens, span) - d) * sd for k in range(1, SLIDES + 1)]
                    slid_with, slid_against = [int((s == 1).sum()) for s in slid], [int((s == -1).sum()) for s in slid]
                    lean, slid_lean = before[STOOD[1]] - before[STOOD[-1]], [a - b for a, b in zip(slid_with, slid_against)]
                    profile.append(dict(seconds=seconds, before_the_move=before, after_the_move=_three(_state_at(g, settled + d, closes) * sd),
                                        with_less_against_before_the_move=lean, slid_with_less_against_lowest=min(slid_lean),
                                        slid_with_less_against_highest=max(slid_lean),
                                        with_less_against_stands_outside_every_slid_count=bool(not min(slid_lean) <= lean <= max(slid_lean)),
                                        slid_with_the_move_each=slid_with, slid_against_the_move_each=slid_against))''',
    '''                    before, after = _three(_state_before(g, begins - d) * sd), _three(_state_at(g, settled + d, closes) * sd)
                    slid_with, slid_against, slid_lean = _leans([_state_before(g, _slid(begins, k, opens, span) - d) * sd for k in range(1, SLIDES + 1)])
                    later_with, later_against, later_lean = _leans([_state_at(g, _slid(settled, k, opens, span) + d, closes) * sd
                                                                    for k in range(1, SLIDES + 1)])
                    lean, later = before[STOOD[1]] - before[STOOD[-1]], after[STOOD[1]] - after[STOOD[-1]]
                    profile.append(dict(seconds=seconds, before_the_move=before, after_the_move=after,
                                        with_less_against_before_the_move=lean, slid_with_less_against_lowest=min(slid_lean),
                                        slid_with_less_against_highest=max(slid_lean), before_the_move_beside_its_slid_counts=_beside(lean, slid_lean),
                                        slid_with_the_move_each=slid_with, slid_against_the_move_each=slid_against,
                                        with_less_against_after_the_move=later, slid_after_with_less_against_lowest=min(later_lean),
                                        slid_after_with_less_against_highest=max(later_lean), after_the_move_beside_its_slid_counts=_beside(later, later_lean),
                                        slid_after_with_the_move_each=later_with, slid_after_against_the_move_each=later_against))''')
sub('''                rec.update(with_less_against=lean, slid_with_less_against_lowest=min(slid_lean), slid_with_less_against_highest=max(slid_lean),
                           with_less_against_stands_outside_every_slid_count=bool(not min(slid_lean) <= lean <= max(slid_lean)),''',
    '''                rec.update(with_less_against=lean, slid_with_less_against_lowest=min(slid_lean), slid_with_less_against_highest=max(slid_lean),
                           beside_its_slid_counts=_beside(lean, slid_lean),''')
# the book walk keeps the level counts for the receipt's note
sub('''    for name in ("best_bid_size", "best_ask_size", "bid_total_size", "ask_total_size"):
        r[name] = col[name][keep]''', '''    for name in ("best_bid_size", "best_ask_size", "bid_total_size", "ask_total_size", "bid_levels", "ask_levels"):
        r[name] = col[name][keep]''')
# the receipt: M4's sentence, the ladder, how the slid counts are read, the quotes at the events' ends
sub('''                 "'before' a move is the one at the end of the exchange event before the move's; a line 'before' a move is its last read "
                 "strictly earlier than the nanosecond the move's event began",''',
    '''                 "'before' a move is the one at the end of the exchange event before the move's; a line 'before' a move of the bid or the ask is "
                 "its last read strictly earlier than the nanosecond the move's event began; a line 'before' a move of the PRINT is its last read "
                 "strictly earlier than the print's own nanosecond, and may hold an earlier print of the same exchange event",
        the_quotes_at_the_events_ends=dict(
            with_no_bid_or_no_ask=int((np.isnan(r["best_bid"][r["end_rows"]]) | np.isnan(r["best_ask"][r["end_rows"]])).sum()),
            with_the_bid_at_or_above_the_ask=int((r["best_bid"][r["end_rows"]] >= r["best_ask"][r["end_rows"]]).sum()),
            fewest_price_levels_on_a_side=int(min(r["bid_levels"][r["end_rows"]].min(), r["ask_levels"][r["end_rows"]].min())),
            what="counted here, never ruled on: a book reading is written only where both quotes stand; the program has no rule of its own for a "
                 "bid at or above the ask. 'The K best levels, all of them where fewer' is what the walk holds; the fewest levels a side had at "
                 "an event's end says whether 'where fewer' ever came"),''')
sub('''        the_distances_read=dict(seconds=list(READ_AT_SECONDS), what="an even ladder set from no earlier figure, GROUPED ONLY TO BE READ: every moment "
                                "is in the two tables, and any other distance is one look-up. At a distance before a move the reading is taken as "''',
    '''        the_distances_read=dict(seconds=list(READ_AT_SECONDS), what="a ladder set from no earlier figure (1, 2 and 5 of every size up to 10 seconds, then "
                                "20, 30, 60, 120, 300, 600 and 1800 seconds), GROUPED ONLY TO BE READ: every moment "
                                "is in the two tables, and any other distance is one look-up. At a distance before a move the reading is taken as "''')
sub('''             "trade day is quiet, so a slid moment often finds no reading: WITH LESS AGAINST is the figure to set beside its slid counts",''',
    '''             "trade day is quiet, so a slid moment often finds no reading: WITH LESS AGAINST is the figure to set beside its slid counts",
        how_the_slid_counts_are_read=dict(
            beside_its_slid_counts=f"one of {ABOVE!r}, {BELOW!r}, {INSIDE!r}: where the real count (with less against) stands beside its {SLIDES} slid "
                                   "counts, said by its side. IT IS NOT A VERDICT AND NAMES NO CAUSE. With no tie at all, one count among "
                                   f"{SLIDES + 1} like ones lies at an end about 2 times in {SLIDES + 1}, and neighbouring distances are not separate "
                                   "evidence (reasoned by the reviewer of run 1051, not measured)",
            what_a_slide_keeps_and_breaks="a slide keeps the number of moves, their bunching and their order, the reading's whole path and the trade "
                                          "day's own tilt; it breaks the tie to the move AND the tie to busy times (with less against lessens that and "
                                          "does not remove it)",
            the_next_move_after_a_reading="the real next move begins after the reading's own event, often just after a move that came together with "
                                          "it; a slid moment has no such move behind it, so a count outside the slid counts there may be the return "
                                          "after that move",
            after_a_move_at_a_lines_own_span="the count after a move at exactly a line's own span (20 seconds for the 20-second line, 60 for the "
                                             "60-second, 300 for the flow over 300 seconds) is where the move's own trades leave the span: the "
                                             "line's arithmetic, not price turning"),''')
open(p, "w", encoding="utf-8").write(t)
print("mended")
