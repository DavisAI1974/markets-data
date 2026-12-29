import sys
R = "/home/user/Markets/"
def sub(path, old, new, count=1):
    p = R + path; t = open(p).read()
    assert t.count(old) == count, (path, old, t.count(old))
    open(p, "w").write(t.replace(old, new))

M = "root_real_time/members.py"
sub(M, '''"""THE TEN MEMBERS, read at an origin and handed as words: the statements of `root.swing_fitting.the_starts` and
`_look_ahead_at`, `root.fitting_counts.calls_table` and `root.swing_trades`, forward. A member a table does not hold is
said by the stored program's word for that. Each is given as its words (handed) and its values (kept inside)."""
from .names import EMPTY, MEAN, NOT_HERE, SIGN_WORDS, STANDS, WITH
''', '''"""THE TEN MEMBERS AND EVERY FORM OF THE COUNT AS A MEMBER, read at an origin and handed as words: the statements of
`root.swing_fitting.the_starts`, `the_calls` and `_look_ahead_at`, `root.fitting_counts.calls_table` and
`root.swing_trades`, forward. A member a table does not hold is said by the stored program's word for that. Each is given
as its words (handed); the values of the ten are kept inside too."""
from .names import EMPTY, FORMS, MEAN, NOT_HERE, SIGN_WORDS, STANDS, TURN_LINES, WITH
''')
sub(M, '''AGAINST = "origin_{}_flips_with_less_against_{}"
''', '''# the families of the count, each over every form (`root.swing_fitting.FORMS`)
AGAINST = "origin_{}_flips_with_less_against_{}"                    # a start: the count of one line, at the origin
CALL_OWN = "flips_buying_less_selling_{}"                           # a call: its line's count, at the call
CALL_TURNED = "count_with_less_against_{}"                          # a call: the same, the call's way counted up
CALL_AT_ORIGIN = "count_at_the_origin_with_less_against_{}"         # a call: its line's count at the origin, its way up
COUNTS_OF_STARTS = tuple(AGAINST.format(line, form) for line in TURN_LINES for form in FORMS)
COUNTS_OF_CALLS = tuple(family.format(form) for family in (CALL_OWN, CALL_TURNED, CALL_AT_ORIGIN) for form in FORMS)
''')
sub(M, '''CALL_COUNT = f"count_at_the_origin_with_less_against_{CALL_FORM}"
''', '''CALL_COUNT = CALL_AT_ORIGIN.format(CALL_FORM)
''')
sub(M, '''TEN = STARTS_ONLY + CALLS_ONLY + BOTH
''', '''TEN = STARTS_ONLY + CALLS_ONLY + BOTH
OF_THE_FORMS = tuple(m for m in COUNTS_OF_STARTS + COUNTS_OF_CALLS if m not in TEN)     # the members of the forms beside the ten
''')
sub(M, '''def of_a_start(start: dict, calls, e20, d60, readings: tuple) -> tuple:
    """(words, values) of the ten on a start's line at its origin."""''', '''def _of_the_forms(words: dict, values: dict, family: str, counts, turn: int) -> None:
    """One family over every form: the count of that form in `counts` times `turn` (`counts` None: the count is not
    there), its word by its sign (a fraction's sign is its numerator's). The values of the members among the ten are kept."""
    for form in FORMS:
        name = family.format(form)
        words[name] = _sign(None if counts is None else turn * counts[form].numerator)
        if name in TEN:
            values[name] = None if counts is None else turn * counts[form]


def of_a_start(start: dict, calls, e20, d60, readings: tuple) -> tuple:
    """(words, values) of the ten and of every form's members on a start's line at its origin."""''')
sub(M, '''    for line, form in START_COUNTS:
        name, last = AGAINST.format(line, form), calls.last(line)
        values[name] = None if last is None or last["counts"] is None else sd * last["counts"][form]
        words[name] = _sign(values[name])
    words.update(_both(sd, e20, readings))
    words.update({name: NOT_HERE for name in CALLS_ONLY})
''', '''    for line in TURN_LINES:
        last = calls.last(line)
        _of_the_forms(words, values, AGAINST.format(line, "{}"), None if last is None else last["counts"], sd)
    words.update(_both(sd, e20, readings))
    words.update(dict.fromkeys(COUNTS_OF_CALLS, NOT_HERE))
''')
sub(M, '''    """(words, values) of the ten on a call's line at its origin; its `no_way_out_read` is set."""
    sd, last = call["sd"], calls.last(call["line"])
    read = call["no_way_out_read"] == ""
    values = {CALL_COUNT: sd * last["counts"][CALL_FORM] if read and last["counts"] is not None else None}
    words = {CALL_COUNT: _sign(values[CALL_COUNT])}
    words.update(_both(sd, e20, readings))
    words.update({name: NOT_HERE for name in STARTS_ONLY})
''', '''    """(words, values) of the ten and of every form's members on a call's line at its origin; its `no_way_out_read` is set."""
    sd, last = call["sd"], calls.last(call["line"])
    read = call["no_way_out_read"] == ""
    words, values = {}, {}
    _of_the_forms(words, values, CALL_OWN, call["counts"], 1)
    _of_the_forms(words, values, CALL_TURNED, call["counts"], sd)
    _of_the_forms(words, values, CALL_AT_ORIGIN, last["counts"] if read else None, sd)
    words.update(_both(sd, e20, readings))
    words.update(dict.fromkeys(STARTS_ONLY + COUNTS_OF_STARTS, NOT_HERE))
''')

D = "root_real_time/door.py"
sub(D, "from .members import TEN, of_a_call, of_a_start, side as on_side\n", "from .members import OF_THE_FORMS, TEN, of_a_call, of_a_start, side as on_side\n")
sub(D, '''STARTS_TABLE, CALLS_TABLE = 0, 1                       # `table` of a line in the stack lines
''', '''STARTS_TABLE, CALLS_TABLE = 0, 1                       # `table` of a line in the stack lines
MEMBERS = TEN + WIDE + OF_THE_FORMS                    # the members of a line of the stack lines, each its own column `m__`
''')
sub(D, 'row.update({f"m__{name}": words[name] for name in TEN + WIDE})', 'row.update({f"m__{name}": words[name] for name in MEMBERS})')

F = "tools/decider/real_time_feed.py"
t = open(R + F).read()
a = t.index('                *(f"m__{m}" for m in ("dipole_with_at_the_origin"')
b = t.index('CALL_COLUMNS = (')
t = t[:a] + '                *(f"m__{m}" for m in MEMBERS))\n' + t[b:]
open(R + F, "w").write(t)
sub(F, "from root_real_time.book import Book\n", "from root_real_time.book import Book\nfrom root_real_time.door import MEMBERS\n")
sub(F, "from root_real_time.wide import WIDE\n", "")

T1 = "tests/root_real_time/test_slices_1_2.py"
sub(T1, "from root_real_time.wide import WIDE\n", "from root_real_time.members import OF_THE_FORMS\nfrom root_real_time.wide import WIDE\n")
sub(T1, '''        assert len(members) == 10 + len(WIDE) and {f"m__{m}" for m in WIDE} <= members and set(line) == set(columns) | later | members
''', '''        wider = WIDE + OF_THE_FORMS
        assert len(members) == 10 + len(wider) and {f"m__{m}" for m in wider} <= members and set(line) == set(columns) | later | members
''')
T3 = "tests/root_real_time/test_slices_3_4.py"
sub(T3, "from root_real_time.wide import WIDE\n", "from root_real_time.members import OF_THE_FORMS\nfrom root_real_time.wide import WIDE\n")
sub(T3, '''        assert set(line) == set(LINE_COLUMNS) | {f"m__{m}" for m in WIDE}      # the wider members: test_widening_3a.py
''', '''        assert set(line) == set(LINE_COLUMNS) | {f"m__{m}" for m in WIDE + OF_THE_FORMS}     # the wider members: test_widening_3a.py, 3b.py
''')

test = '''"""The check of W3b, the members made from the forms of the count, on the REAL stored rows of a build day (no made-up
number). Every stored row is handed to the real-time ROOT one at a time; then every row of the stored `stack-lines`, of
every kind of line, is held to the rows given back in each of the 250 columns, and the set of `m__` columns made equals the
stored layer's. The prefix check: a second real-time ROOT handed only the rows up to a chosen row has given back and made
exactly the same up to that row. It prints counts, seconds and memory, and no result.

    RESEARCH_DAY=20231003 python3 -m pytest tests/root_real_time/test_widening_3b.py -s
"""
import collections
import datetime as dt
import json
import os
import resource
import time
from pathlib import Path

import numpy as np
import pytest

pq = pytest.importorskip("pyarrow.parquet")

from root.calendar import parse_trade_day, trade_day_bounds
from root_real_time import COLUMNS, RealTimeRoot
from root_real_time.door import MEMBERS
from root_real_time.members import OF_THE_FORMS
from stored_rows import all_rows, seated

DAY = os.environ.get("RESEARCH_DAY", "20231003").replace("-", "")
TRADE_DAY = parse_trade_day(DAY)
BUILD_DAYS = (dt.date(2023, 10, 3), dt.date(2023, 10, 17))
if TRADE_DAY not in BUILD_DAYS:                        # before any path of that trade day is built or a file is read
    raise SystemExit(f"refused: trade day {TRADE_DAY.isoformat()} is no build day of the real-time ROOT: nothing is read")
ROWS = Path(os.environ.get("RESEARCH_ROWS", "/home/user/out/rows")) / DAY
SPLIT = (Path(os.environ.get("MARKETS_DATA", "/home/user/markets-data")) / "tasks/family-research-20261022/research-union-current/"
         "scratch-kept-s50-20261227/main-session/widening/members-split.json")
pytestmark = pytest.mark.skipif(not (ROWS / f"stack-lines-{DAY}.parquet").exists(),
                                reason=f"the daily files of {DAY} are not at {ROWS}")
CLOSES = trade_day_bounds(TRADE_DAY)[1]
COLUMNS_MADE = [f"m__{m}" for m in OF_THE_FORMS]


def said(what: str) -> None:
    print(f"\\n[{DAY}] {what}; memory at most so far {resource.getrusage(resource.RUSAGE_SELF).ru_maxrss // 1024} MB")


def fresh():
    real = RealTimeRoot(TRADE_DAY, CLOSES)
    real.seat(seated(ROWS, DAY, TRADE_DAY))
    return real


def walk(real):
    for gated, row in all_rows(ROWS, TRADE_DAY, COLUMNS):
        if gated:
            yield row, real.tick(row)
        else:
            real.outside(row)


@pytest.fixture(scope="module")
def day():
    began = time.monotonic()
    real = fresh()
    lines = []
    for k, (row, out) in enumerate(walk(real)):
        lines += [(k, x) for x in out["stack-lines"]]
    real.end()
    said(f"walked {real.book.rows} stored rows in {time.monotonic() - began:.1f} s; lines given {len(lines)}")
    return dict(real=real, lines=lines)


@pytest.fixture(scope="module")
def stored(day):
    """The stored `stack-lines`, column by column, and each stored call's number to the real-time key (by line, tick and
    way, then by order inside them)."""
    path = ROWS / f"stack-lines-{DAY}.parquet"
    names = pq.read_schema(path).names
    t = pq.read_table(path, columns=["table", "key", "kind"])
    c = pq.read_table(ROWS / f"stack-calls-{DAY}.parquet", columns=["call_line", "line", "way", "tick_position_on_tape"])
    there = collections.defaultdict(collections.deque)
    for s in c.to_pylist():
        there[(s["line"], s["tick_position_on_tape"], s["way"])].append(s["call_line"])
    keys = {}
    for calls in day["real"].calls.by_line.values():
        for call in calls:
            keys[call["key"]] = there[(call["line"], call["tick"], call["sd"])].popleft()
    assert not any(there.values()), "a stored call has no call made"
    return dict(path=path, names=names, rows=t.to_pylist(), keys=keys)


def identity(day_row, keys) -> tuple:
    return (day_row["table"], day_row["key"] if day_row["table"] == 0 else keys[day_row["key"]])


def test_the_250_names_are_the_split_ones():
    split = json.loads(SPLIT.read_text())["w3b_of_the_count"]
    assert len(OF_THE_FORMS) == len(set(OF_THE_FORMS)) == len(split) == 250
    assert set(COLUMNS_MADE) == set(split)
    assert len(MEMBERS) == len(set(MEMBERS))


def test_no_member_column_of_the_stored_layer_is_left_unmade(day, stored):
    theirs = {c for c in stored["names"] if c.startswith("m__")}
    for _, row in day["lines"]:
        made = {c for c in row if c.startswith("m__")}
        assert made == theirs, f"made and not stored {sorted(made - theirs)}, stored and not made {sorted(theirs - made)}"
    said(f"{len(theirs)} m__ columns stored, every one on every one of {len(day['lines'])} rows made")


def test_every_row_of_every_kind_in_the_250(day, stored):
    made = {identity(x, stored["keys"]): x for _, x in day["lines"]}
    rows = [(s["table"], s["key"]) for s in stored["rows"]]
    assert len(day["lines"]) == len(made) and len(rows) == len(set(rows)), "a row twice"
    assert set(made) == set(rows), f"{len(set(rows) - set(made))} rows missing, {len(set(made) - set(rows))} extra"
    compared, differences = 0, collections.Counter()
    held = collections.defaultdict(collections.Counter)        # family -> table -> rows that hold a word of their own
    for column in COLUMNS_MADE:
        theirs = pq.read_table(stored["path"], columns=[column]).column(0).to_pylist()
        family = column[3:].split("_against_")[0] if "_against_" in column else "flips_buying_less_selling"
        for row, word in zip(rows, theirs):
            compared += 1
            ours = made[row][column]
            if ours != word:
                if not differences[column]:
                    print(f"[{DAY}] DIFFERENCE {column}: row {row}: made {ours!r}, stored {word!r}")
                differences[column] += 1
            if word != "not on this table":
                held[family][row[0]] += 1
    for family, tables in sorted(held.items()):
        print(f"[{DAY}] {family}: cells that hold a word, by table (0 starts, 1 calls) {dict(tables)}")
    said(f"the {len(rows)} rows ({dict(collections.Counter(t for t, _ in rows))} by table), {len(COLUMNS_MADE)} columns, "
         f"{compared} values compared, {sum(differences.values())} differences in {len(differences)} columns")
    assert compared == len(rows) * 250 and not differences, f"differences in {sorted(differences)}"


def test_a_second_one_handed_only_the_rows_up_to_a_row_gives_the_same(day, stored):
    positions = np.array([row["position_on_tape"] for gated, row in all_rows(ROWS, TRADE_DAY, ["position_on_tape"]) if gated],
                         np.int64)
    ticks = np.sort(np.array([c["tick"] for calls in day["real"].calls.by_line.values() for c in calls], np.int64))
    origins = np.sort(np.array([x["origin_position_on_tape"] for _, x in day["lines"]], np.int64))
    at = lambda where, share: int(np.searchsorted(positions, where[int(len(where) * share)]))
    chosen = {at(ticks, 0.25) - 1, at(ticks, 0.75) - 1, at(origins, 0.4) + 1, at(origins, 0.9) + 1, at(ticks, 0.55),
              at(origins, 0.65)}
    assert len(chosen) == 6, "six distinct rows were not chosen"
    full = {c["key"]: c for calls in day["real"].calls.by_line.values() for c in calls}
    full_starts = day["real"].starts
    real = fresh()
    lines, done = [], 0
    for k, (row, out) in enumerate(walk(real)):
        lines += [(k, x) for x in out["stack-lines"]]
        if k in chosen:
            assert lines == [(i, x) for i, x in day["lines"] if i <= k], f"lines up to row {k}"
            words = [c for calls in real.calls.by_line.values() for c in calls if "words" in c]
            assert all(c["words"] == full[c["key"]]["words"] for c in words), f"calls' words up to row {k}"
            starts = [s for s in real.starts if "words" in s]
            assert all(s["words"] == full_starts[s["number"]]["words"] for s in starts), f"starts' words up to row {k}"
            said(f"prefix up to row {k}: {len(lines)} lines ({len(OF_THE_FORMS)} new columns in each), {len(words)} calls' "
                 f"words, {len(starts)} starts' words, 0 differences")
            done += 1
            if done == len(chosen):
                break
    assert done == len(chosen)
'''
open(R + "tests/root_real_time/test_widening_3b.py", "x").write(test)
print("edited")
