"""The mend of tests/root/test_look_ahead.py after reviewer run 1051: the mended labels held; the slid counts after a move;
every distance, every slide and every reading counted again from the written tables alone; the best K levels at every
exchange event's end by an own walk seated from a stored picture."""
p = "/home/user/Markets/tests/root/test_look_ahead.py"
t = open(p, encoding="utf-8").read()


def sub(old, new):
    global t
    assert t.count(old) == 1, (t.count(old), old[:90])
    t = t.replace(old, new)


# the distances check: the slid count after a move for the first and the last slide; where each count stands beside its slid counts
sub('''                    for slide in (1, LA.SLIDES):
                        turned = opens + (begins[pick] - opens + (span_day * slide) // (LA.SLIDES + 1)) % span_day
                        slid = three(before(name, turned - d) * sd)
                        assert p["slid_with_the_move_each"][slide - 1] == slid[LA.STOOD[1]] and p["slid_against_the_move_each"][slide - 1] == slid[LA.STOOD[-1]]
                    lean = [a - b for a, b in zip(p["slid_with_the_move_each"], p["slid_against_the_move_each"])]
                    assert len(lean) == LA.SLIDES and p["slid_with_less_against_lowest"] == min(lean) and p["slid_with_less_against_highest"] == max(lean)
                    assert p["with_less_against_before_the_move"] == p["before_the_move"][LA.STOOD[1]] - p["before_the_move"][LA.STOOD[-1]]
                    assert p["with_less_against_stands_outside_every_slid_count"] == (not min(lean) <= p["with_less_against_before_the_move"] <= max(lean))
''', '''                    for slide in (1, LA.SLIDES):
                        turn = (span_day * slide) // (LA.SLIDES + 1)
                        slid = three(before(name, opens + (begins[pick] - opens + turn) % span_day - d) * sd)
                        assert p["slid_with_the_move_each"][slide - 1] == slid[LA.STOOD[1]] and p["slid_against_the_move_each"][slide - 1] == slid[LA.STOOD[-1]]
                        slid = three(after(name, opens + (ended[pick] - opens + turn) % span_day + d) * sd)
                        assert p["slid_after_with_the_move_each"][slide - 1] == slid[LA.STOOD[1]], (kind, word, name, p["seconds"], slide)
                        assert p["slid_after_against_the_move_each"][slide - 1] == slid[LA.STOOD[-1]], (kind, word, name, p["seconds"], slide)
                    for part, each, real in (("", "", "before"), ("after_", "after_", "after")):
                        lean = [a - b for a, b in zip(p[f"slid_{each}with_the_move_each"], p[f"slid_{each}against_the_move_each"])]
                        mine = p[f"{real}_the_move"][LA.STOOD[1]] - p[f"{real}_the_move"][LA.STOOD[-1]]
                        assert len(lean) == LA.SLIDES and p[f"slid_{part}with_less_against_lowest"] == min(lean) and p[f"slid_{part}with_less_against_highest"] == max(lean)
                        assert p[f"with_less_against_{real}_the_move"] == mine
                        assert p[f"{real}_the_move_beside_its_slid_counts"] == beside(mine, lean)
''')
sub('''def three(stood) -> dict:''', '''def beside(lean, slid_lean) -> str:
    """Above every slid count, below every one, or inside them: said by its side, by this file's own comparison."""
    if all(lean > x for x in slid_lean):
        return "above every slid count"
    return "below every slid count" if all(lean < x for x in slid_lean) else "inside the slid counts"


def three(stood) -> dict:''')
sub('''                assert rec["with_less_against_stands_outside_every_slid_count"] == (not min(lean) <= rec["with_less_against"] <= max(lean))
''', '''                assert rec["beside_its_slid_counts"] == beside(rec["with_less_against"], lean)
''')
# the labels the reviewer found untrue, held as mended, and what they say held on the table itself
sub('''    assert known["went_on_steps"] == known["undone"] == known["undone_after_ns"] == LA.AFTERWARDS
''', '''    assert known["went_on_steps"] == known["undone"] == known["undone_after_ns"] == LA.AFTERWARDS
    assert known["event_ended_received_ns"] == LA.AT_THE_MOVES_EVENT_END != LA.AT_THE_MOVE and "print" in LA.BEFORE_THE_MOVE
    moves, came = made["moves"], made["came"]
    of_print = moves["kind"] == "print"                    # a print's event ends at or after the print's own tick, and mostly after it
    assert bool(np.all(moves["event_ended_received_ns"] >= moves["received_ns"])) and bool(np.all(moves["event_began_received_ns"][of_print] == moves["received_ns"][of_print]))
    assert int((moves["event_ended_received_ns"][of_print] > moves["received_ns"][of_print]).sum()) > of_print.sum() // 2
    assert bool(np.all(moves["event_ended_received_ns"][~of_print] == moves["received_ns"][~of_print]))
    said = {name: what for name, what, _, _ in LA.READINGS_COLUMNS}
    by_a_trade = np.array([name.startswith(("line_", "flow_")) and not empty(at) for name, at in zip(came["reading"], came["position_on_tape"])], bool)
    for kind in LA.KINDS:                                  # a line's read made by a trade counts its own print: never 0 there
        some = np.array([not empty(v) for v in came[f"{kind}_next_after_prints"]], bool)
        assert "never 0" in said[f"{kind}_next_after_prints"] and "NOT LAID SIDE BY SIDE" in said[f"{kind}_next_after_events"]
        assert "UP TO" in said[f"{kind}_next_reading_still_stood"] and "FIRST" in said[f"{kind}_moved_together"]
        assert int((by_a_trade & some).sum()) > 1000 and min(came[f"{kind}_next_after_prints"][by_a_trade & some].tolist()) >= 1
''')
sub('''        if known in (LA.AT_THE_MOVE, LA.BEFORE_THE_MOVE):
            assert all(same(a, b) for a, b in zip(cut_moves[name].tolist(), moves[name][:n].tolist())), name''',
    '''        if known in (LA.AT_THE_MOVE, LA.BEFORE_THE_MOVE, LA.AT_THE_MOVES_EVENT_END):       # the cut is an event's end: the move's event has ended by it
            assert all(same(a, b) for a, b in zip(cut_moves[name].tolist(), moves[name][:n].tolist())), name''')
# two checks more, before the columns check
sub('''@there
def test_every_column_says_when_it_is_known_and_the_files_hold_exactly_those_columns(made):''',
    '''@there
def test_every_distance_every_slide_and_every_reading_counted_again_from_the_two_written_tables_alone(made):
    """No array of the program: a reading's state at any moment is laid from the WRITTEN readings table (when it came over, to
    which side, how long it stood) and the moves from the WRITTEN moves table. Every count of the receipt at every distance,
    before and after a move, the real one and each of the 20 slid ones, for all 12 readings; and every slid count of what
    price did next. (A reviewer's changed copies showed the first-and-last-slide checks let the middle slides and the turns
    and best-K-level readings at a distance go by: run 1051.)"""
    moves, came, counts, opens, closes = made["moves"], made["came"], made["receipt"]["counts"], made["opens"], made["closes"]
    span_day, slides = closes - opens, range(1, LA.SLIDES + 1)
    turned = lambda when, k: opens + (when - opens + (span_day * k) // (LA.SLIDES + 1)) % span_day
    of_kind = {}
    for kind in LA.KINDS:
        pick = moves["kind"] == kind
        of_kind[kind] = (moves["event_began_received_ns"][pick].astype(np.int64), moves["event_ended_received_ns"][pick].astype(np.int64),
                         np.where(moves["way"][pick] == "up", 1, -1))
    counted = 0
    for name in LA.READINGS:
        mine = came["reading"] == name
        at, side = came["moment_received_ns"][mine].astype(np.int64), np.where(came["came_to"][mine] == "up", 1, -1)
        until = np.array([2 ** 62 if empty(v) else int(a) + int(v) for a, v in zip(at.tolist(), came["stood_ns"][mine].tolist())], np.int64)

        def before(when):                                  # as it stood strictly before the moment
            i = np.searchsorted(at, when, "left") - 1
            j = np.maximum(i, 0)
            return np.where((i >= 0) & (until[j] >= when), side[j], 0)

        def after(when):                                   # as it stood at the moment; nothing from the trade day's halt on
            i = np.searchsorted(at, when, "right") - 1
            j = np.maximum(i, 0)
            return np.where((i >= 0) & (until[j] > when) & (when < closes), side[j], 0)

        for kind in LA.KINDS:
            begins, ended, way = of_kind[kind]
            for sd, word in LA.WAYS.items():
                b, e = begins[way == sd], ended[way == sd]
                for p in counts["moves"][f"{kind} {word}"]["readings"][name]["at_each_distance_read"]:
                    d = int(round(p["seconds"] * NS))
                    assert p["before_the_move"] == three(before(b - d) * sd) and p["after_the_move"] == three(after(e + d) * sd), (kind, word, name, p["seconds"])
                    for k in slides:
                        x, y = before(turned(b, k) - d) * sd, after(turned(e, k) + d) * sd
                        assert p["slid_with_the_move_each"][k - 1] == int((x == 1).sum()) and p["slid_against_the_move_each"][k - 1] == int((x == -1).sum()), (kind, word, name, p["seconds"], k)
                        assert p["slid_after_with_the_move_each"][k - 1] == int((y == 1).sum()) and p["slid_after_against_the_move_each"][k - 1] == int((y == -1).sum()), (kind, word, name, p["seconds"], k)
                    counted += 2 + 2 * LA.SLIDES
            for sd, word in LA.WAYS.items():
                moments, rec = at[side == sd], counts["readings"][f"{name} came {word}"][kind]
                for k in slides:
                    j = np.searchsorted(begins, turned(moments, k), "right")
                    j = j[j < len(begins)]
                    assert rec["slid_next_move_with_the_reading_each"][k - 1] == int((way[j] == sd).sum()), (name, word, kind, k)
                    assert rec["slid_next_move_against_the_reading_each"][k - 1] == int((way[j] == -sd).sum()), (name, word, kind, k)
                    counted += 1
    print("\\ncounts made again from the written tables alone:", counted)


@there
def test_the_best_k_levels_at_every_exchange_events_end_by_an_own_walk_seated_from_a_stored_picture(made):
    """The program's walk keeps sorted prices and is seated at the files' first row. Here the book is a plain dict a side,
    SEATED FROM A STORED PICTURE inside the trade day (every order of the whole book at a trade that opens an exchange
    event: the book as the event before left it) and walked on from the rows the gate passes; at EVERY exchange event's end
    after it the best 1, 2, 3, 5 and 10 levels of each side are found afresh and must be what the program held. (The
    pictures check holds the levels only at the trades that open an event; a reviewer's changed copy that spoiled them
    elsewhere went by: run 1051.) What it shares with the program: the rows' own 'size after' of the touched line."""
    import heapq
    import pyarrow.compute as pc
    import pyarrow.parquet as pq
    ev, depth, opens_event = made["ev"], made["w"]["r"]["depth"], made["opens_event"]
    t = pq.read_table(sorted(ROWS.glob(f"book-pictures-{DAY}-part*.parquet"))[0], columns=["picture_position", "why", "side", "price", "size"])
    at = t.column("picture_position").to_numpy()
    whole = pc.equal(t.column("why"), "trade").to_numpy(zero_copy_only=False) & (at != at[0]) & (at != at[-1])
    start = next(p for p in sorted(set(at[whole].tolist())) if p in opens_event)
    pick = at == start
    book = {"B": collections.defaultdict(int), "A": collections.defaultdict(int)}
    for side, price, size in zip(t.column("side").to_numpy(zero_copy_only=False)[pick].tolist(), t.column("price").to_numpy()[pick].tolist(),
                                 t.column("size").to_numpy()[pick].tolist()):
        book["B" if side == "B" else "A"][price] += size
    del t
    book = {side: dict(lines) for side, lines in book.items()}

    def best(e):
        bids, asks = heapq.nlargest(LA.LEVELS[-1], book["B"]), heapq.nsmallest(LA.LEVELS[-1], book["A"])
        for s, side, prices in ((0, "B", bids), (1, "A", asks)):
            sizes = [book[side][x] for x in prices]
            assert [sum(sizes[:levels]) for levels in LA.LEVELS] == [int(depth[s][k][e]) for k in range(len(LA.LEVELS))], (e, side)

    e = opens_event[start]                                 # the picture is the book as this event left it
    best(e)
    held, last = 1, None
    columns = ["exchange_event", "action", "side", "touched_price", "touched_line_size_after", "left_price", "left_line_size_after"]
    for position, (event, action, side, touched, now, left, left_now) in tape.rows_for_calculations(ROWS, TRADE_DAY, columns):
        if position < start:
            continue
        if last is not None and event != last:             # the event before has ended: the levels at its end
            e += 1
            best(e)
            held += 1
        last = event
        if action == "R":
            book["B"].clear(), book["A"].clear()
        elif side in book and touched is not None:         # a fill of the opening names no side and changes no line
            for price, size in ((touched, now), (left, left_now)):
                if price is None:
                    continue
                if size:
                    book[side][price] = size
                else:
                    book[side].pop(price, None)
    e += 1
    best(e)
    assert e == len(ev["row"]) - 1 and held + 1 > len(ev["row"]) * 9 // 10
    print("\\nexchange events' ends at which the best K levels were found afresh:", held + 1, "of", len(ev["row"]))


@there
def test_every_column_says_when_it_is_known_and_the_files_hold_exactly_those_columns(made):''')
if "import collections" not in t:
    sub("import bisect\n", "import bisect\nimport collections\n")
open(p, "w", encoding="utf-8").write(t)
print("the check file is mended")
