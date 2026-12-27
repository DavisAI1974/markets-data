"""THE CHECK of the stack trader, the trader over the feed alone and the compare (the plan of the first paper run with the stacks,
B4 and B5 with its dated notes). Real stored rows of trade day 2023-10-02 only, under a CHECK'S go file of at most 50 rows of a
stretch in the first hour of the trade day, chosen by reading only the origins, kinds and closing ticks of `stack-lines` and
`stack-closes`. No figure of a trade is printed. A fault is made only in a scratch copy, after the unbroken copy has run.

  STACK_ROWS  a daily files folder that holds the three stack layers beside the rows (the trader's)
  STACK_REAL  the real daily files, with `afterwards/` (the compare's)
"""
import ast
import datetime as dt
import gzip
import json
import os
import subprocess
import sys
from pathlib import Path

import numpy as np
import pyarrow as pa
import pyarrow.parquet as pq
import pytest

from root import fitting_walk as FW
from root import tape
from tools.decider import feed_rows as fr
from tools.decider import stack_compare as sc
from tools.decider import stack_trader as st

REPO = Path(__file__).resolve().parents[2]
DAY = dt.date(2023, 10, 2)
DAY_TEXT, D8 = DAY.isoformat(), "20231002"
OPENS_NS = 1696197600000000000                   # 18:00 Eastern of 2023-10-01, the trade day's open
FIRST_HOUR_NS = OPENS_NS + 3_600_000_000_000
ROWS = Path(os.environ.get("STACK_ROWS", "/home/user/out/r1067/rows/2023-10-02"))
REAL = Path(os.environ.get("STACK_REAL", "/home/user/out/rows/2023-10-02"))
PLATFORM = Path(os.environ.get("PLATFORM_DIR", "/home/user/paper-trading-platform"))
MARKETS_DATA = Path(os.environ.get("MARKETS_DATA", "/home/user/markets-data"))
STACKS = MARKETS_DATA / ("tasks/family-research-20261022/research-union-current/scratch-kept-s49-20261227/main-session/"
                         "first-paper-run/first-paper-run-stacks.json")
BASE_KINDS = (FW.F60, FW.UNDER_THE_LOW)          # kinds the five bases start on
BASE_WAYS = ("b2", "b3")                         # the five bases' ways out among the ten
ALIGNED = (("stack-lines", "origin_received_ns", "origin_position_on_tape"), ("stack-calls", "tick_received_ns", "tick_position_on_tape"),
           ("stack-closes", "close_received_ns", "close_position_on_tape"))


def layer_path(folder, layer):
    return folder / f"{layer}-{D8}.parquet"


@pytest.fixture(scope="module", autouse=True)
def present():
    for path in (layer_path(ROWS, "stack-lines"), REAL / "afterwards" / "swing-fitting", PLATFORM / "paper_platform" / "answers.py", STACKS):
        if not path.exists():
            pytest.skip(f"{path} is not on this machine")


@pytest.fixture(scope="module")
def gate():
    """(position, received, ends its event) of every gate row of the first hour and the rows before 19:00 Eastern."""
    out = []
    for p, (received, ends) in tape.rows_for_calculations(ROWS, DAY, ["received_time_ns", "ends_exchange_event"]):
        if received >= FIRST_HOUR_NS:
            break
        out.append((p, received, ends))
    return np.array([x[0] for x in out]), np.array([x[1] for x in out]), np.array([x[2] for x in out], bool)


@pytest.fixture(scope="module")
def stretch(gate):
    """The first stretch of at most 50 rows of the first hour that holds a line of a base's kind whose b2 or b3 close ends
    inside it, and a line of a base's kind with no such close inside it. Read: origins, kinds, closing ticks; no result."""
    position, received, ends = gate
    lines = pq.read_table(layer_path(ROWS, "stack-lines"), columns=["table", "key", "kind", "origin_position_on_tape"]).to_pydict()
    closes = pq.read_table(layer_path(ROWS, "stack-closes"), columns=["table", "key", "way", "close_position_on_tape"]).to_pydict()
    index = {int(p): i for i, p in enumerate(position)}
    event_end = np.flatnonzero(ends)
    closed_at = {}                               # {(table, key): the gate index of the first event end at which b2 or b3 closed it}
    for table, key, way, place in zip(closes["table"], closes["key"], closes["way"], closes["close_position_on_tape"]):
        if way in BASE_WAYS and place in index:
            j = int(np.searchsorted(event_end, index[place], "left"))
            if j < len(event_end):
                got = int(event_end[j])
                closed_at[(table, key)] = min(got, closed_at.get((table, key), got))
    base = sorted((index[p], t, k) for t, k, kind, p in zip(lines["table"], lines["key"], lines["kind"], lines["origin_position_on_tape"])
                  if kind in BASE_KINDS and p in index)
    for o, table, key in base:
        first, last = max(o - 2, 0), max(o - 2, 0) + 50
        if last >= len(position) or closed_at.get((table, key), last) >= last:
            continue
        if not any(first <= i < last and closed_at.get((t, k), last) >= last for i, t, k in base):
            continue
        from_ns, to_ns = int(received[first]), int(received[last])
        rows = int(np.searchsorted(received, to_ns, "left") - np.searchsorted(received, from_ns, "left"))
        if 0 < rows <= fr.CHECK_ROWS:
            return dict(from_ns=from_ns, to_ns=to_ns, rows=rows)
    raise AssertionError("no such stretch in the first hour")


def go_file(folder, stretch, rows_at_most=fr.CHECK_ROWS, name="go.json", program=st.PROGRAM):
    doc = dict(go_id="go-check-builder-run-1068", given_by="a check of builder run 1068", his_words="a check's go: not Greg's words",
               given_at="2026-12-27 (UTC)",
               allows=dict(program=program, trade_day=DAY_TEXT, stretch=dict(from_ns=stretch["from_ns"], to_ns=stretch["to_ns"]), answers=False))
    if rows_at_most is not None:
        doc["rows_at_most"] = rows_at_most
    path = folder / name
    path.write_text(json.dumps(doc))
    return path


def argv(rows, stretch, go, out):
    a = ["--rows", str(rows), "--platform", str(PLATFORM), "--trade-day", DAY_TEXT, "--from-ns", str(stretch["from_ns"]),
         "--to-ns", str(stretch["to_ns"]), "--expect-rows", str(stretch["rows"]), "--stacks", str(STACKS), "--out", str(out)]
    return a + (["--go", str(go)] if go else [])


def records(out):
    with gzip.open(out / st.TRADES_FILE, "rt", encoding="utf8") as f:
        return [json.loads(x) for x in f]


@pytest.fixture(scope="module")
def ran(tmp_path_factory, stretch):
    folder = tmp_path_factory.mktemp("unbroken")
    out = folder / "run"
    assert st.main(argv(ROWS, stretch, go_file(folder, stretch), out)) == 0
    return out, records(out), json.loads((out / st.HEADER_FILE).read_text())


@pytest.fixture(scope="module")
def ticks(stretch):
    walk = fr.Walk(ROWS, DAY, stretch["from_ns"], stretch["to_ns"], warm_ns=None, only_layers=st.LAYERS)
    try:
        yield list(walk)
    finally:
        walk.close()


# ----------------------------------------------------------------------------------------------- what the trader is and is not
def test_the_trader_imports_no_day_and_refuses_what_lies_under_afterwards():
    source = (REPO / "tools/decider/stack_trader.py").read_text()
    tree = ast.parse(source)
    taken = [a.name for n in ast.walk(tree) if isinstance(n, ast.ImportFrom) and n.module == "root.fitting_walk" for a in n.names]
    assert taken and "Day" not in taken
    assert not [n for n in ast.walk(tree) if isinstance(n, ast.Name) and n.id == "Day"]
    assert not [n for n in ast.walk(tree) if isinstance(n, ast.Import) for a in n.names if "fitting" in a.name]
    for name in ("stack_trader", "paper_from_rows", "row_deciders", "feed_rows"):
        assert "stack_compare" not in (REPO / f"tools/decider/{name}.py").read_text(), name
    with pytest.raises(st.StackStop, match="afterwards"):
        st.load_stacks(REAL / "afterwards" / "swing-fitting" / "x.json")
    with pytest.raises(st.StackStop, match="afterwards"):
        st.refuse_afterwards(REAL / "afterwards")


def test_it_is_refused_without_a_go_and_with_a_checks_go_of_more_than_50_rows(tmp_path, stretch, capsys):
    cases = [(None, "without a go file every row is refused"),
             (go_file(tmp_path, stretch, 51, "g51.json"), "rows_at_most of 50 or fewer"),
             (go_file(tmp_path, stretch, None, "gnone.json"), "rows_at_most of 50 or fewer"),
             (go_file(tmp_path, stretch, 50, "gother.json", program="tools.decider.feed_rows"), "the go is for")]
    for go, said in cases:
        with pytest.raises(SystemExit) as stopped:
            st.main(argv(ROWS, stretch, go, tmp_path / "out"))
        assert stopped.value.code == 2 and said in capsys.readouterr().err
    assert not (tmp_path / "out").exists()
    for day in ("2023-10-18", "2023-10-16"):
        a = argv(tmp_path / "no-such-folder", stretch, None, tmp_path / "out")
        a[a.index("--trade-day") + 1] = day
        with pytest.raises(SystemExit, match="refused: trade day"):
            st.main(a)


# ----------------------------------------------------------------------------------------------- the run over the stretch
def test_the_run_takes_no_trade_before_the_stretch_and_writes_its_records(ran, ticks, stretch):
    out, recs, header = ran
    taken = [r for r in recs if r["record"] == "taken"]
    ended = [r for r in recs if r["record"] == "ended"]
    before = [line for t in ticks if not t.in_stretch for layer, line in t.facts if layer == "stack-lines" and line["kind"] in BASE_KINDS]
    assert before, "no line of a base's kind before the stretch: the check says nothing"
    assert taken and len(taken) == len(ended) == header["records_taken"] == header["records_ended"]
    assert all(stretch["from_ns"] <= r["origin_received_ns"] < stretch["to_ns"] for r in recs)
    assert sum(1 for t in ticks if t.in_stretch) == stretch["rows"] == header["rows_in_stretch"] <= fr.CHECK_ROWS
    assert len(header["stacks"]) == 86 and sum(s["trades"] for s in header["stacks"]) == len(taken)
    assert header["lines_whose_stored_quote_differs_from_the_rows"] == 0 and (out / st.DIFFERENCES_FILE).read_text() == ""
    assert {r["record_ends"] for r in taken} == {"open"}
    assert {r["record_ends"] for r in ended} == {"closed", st.CUT_STRETCH}
    assert set(header["not_handed"]) and not set(st.LAYERS) & set(header["not_handed"])
    pieces = json.loads((out / st.PIECES_FILE).read_text())
    assert pieces and all(p["reads"] and all(c["known_at"]["shown_by"] for c in p["reads"]) for p in pieces)
    stacks = [s for _, s in st.load_stacks(STACKS)]
    assert header["branches"] == st.branches(stacks)
    for name in ("way out: bq", "way out: x3q", "at_the_origin__bq", "way out: the print across (C15)", "layer: brought", "count read as: above zero"):
        assert name in header["branches"][st.NOT_SHOWN], name
    print(f"\nstretch {stretch}: {len(taken)} trades taken by {len({r['stack'] for r in taken})} stacks; ended: "
          f"{sum(r['record_ends'] == 'closed' for r in ended)} closed, {sum(r['record_ends'] != 'closed' for r in ended)} {st.CUT_STRETCH}")
    print("closed by:", sorted({r["closed_by"] for r in ended if r["closed_by"]}))
    print("layers read on a taken line:", sorted({x["layer"] for r in taken for x in r["layers"]}))
    print("no-reading kinds on a taken line:", sorted({x["kind"] for r in taken for x in r["layers"] if "kind" in x}))
    print("lines passed while a trade was open:", any(s["passing_while_a_trade_was_open"] for s in header["stacks"]),
          "| passed over by prove:", any(s["passed_over_by_prove"] for s in header["stacks"]),
          "| closed at the origin or no life:", any(s["passing_closed_at_the_origin_or_no_life"] for s in header["stacks"]))
    print(f"run: {header['ticks']} ticks, {header['seconds']} s, peak {header['peak_mb']} MB")


def test_the_word_for_an_open_trade_at_the_trade_days_end(ran, ticks):
    """The same real ticks, ended as a run whose stretch reaches the trade day's end is ended (the word; the mark)."""
    trader = st.Trader(st.load_stacks(STACKS))
    for tick in ticks:
        trader.tick(tick)
    last = trader.finish(st.CUT_DAY)
    assert last and {r["record_ends"] for r in last} == {st.CUT_DAY}
    assert {r["closed_by"] for r in last} == {FW.CLOSED_BY[FW.BY_OPEN]}
    assert len(last) == sum(r["record_ends"] == st.CUT_STRETCH for r in ran[1])
    assert st.day_end_ns(DAY) == OPENS_NS + 23 * 3_600_000_000_000


def test_a_layer_with_no_reading_says_which_kind(ticks):
    """Real lines of the stretch and before it, read by a trader that has been handed no call."""
    lines = [line for t in ticks for layer, line in t.facts if layer == "stack-lines"]
    trader = st.Trader([("check", FW.spec([FW.F60]))])
    layers = [("push", "line60", FW.SF.MEAN, 9), ("brought", "line60", FW.A_TRADE),
              ("last flip at or above", "line60", FW.SF.MEAN, 9, FW.WITH)]
    s = FW.spec([FW.F60], FW.HIS_COUNT, layers)
    passes, readings = trader.read(s, lines[0])
    assert not passes and [r["kind"] for r in readings] == [FW.NONE_YET] * 4 and not any(r["passes"] for r in readings)
    for word in (FW.NOT_HERE, st.EMPTY):
        column, line = next((c, line) for line in lines for c, v in line.items() if c.startswith("m__") and v == word)
        member = FW.spec([line["kind"]], None, [("member", column[3:], FW.FC.SIGN_WORDS[0])])
        passes, readings = trader.read(member, line)
        assert not passes and readings[0]["kind"] == word


def test_the_compare_gives_every_stack_equal(ran, tmp_path):
    out, recs, _ = ran
    said = tmp_path / "compare.json"
    r = subprocess.run([sys.executable, "-m", "tools.decider.stack_compare", "--rows", str(REAL), "--trade-day", DAY_TEXT,
                        "--run", str(out), "--out", str(said)], cwd=REPO, env=dict(os.environ, PYTHONPATH=str(REPO)), capture_output=True, text=True)
    print("\n" + r.stdout.strip())
    assert said.exists(), r.stderr[-2000:]
    doc = json.loads(said.read_text())
    assert [(x["stack"], x["verdict"]) for x in doc["stacks"] if x["verdict"] != "equal"] == []
    assert len(doc["stacks"]) == 86 and doc["all_equal"] and r.returncode == 0
    lines = [x for x in recs if x["record"] == "ended" and x["stack"] == recs[0]["stack"]]
    assert sc.differing(lines, lines) == []
    assert len(sc.differing(lines, lines[:-1])) == 1          # a line that is missing is said whole


# ----------------------------------------------------------------------------------------------- the three alignment errors
def scratch_copy(folder, layer=None, table=None):
    """The daily files as links; with `layer`, that layer's file is a new one holding `table`."""
    folder.mkdir()
    for path in ROWS.iterdir():
        if path.name != (f"{layer}-{D8}.parquet" if layer else None):
            (folder / path.name).symlink_to(path.resolve(), target_is_directory=path.is_dir())
    if layer:
        pq.write_table(table, layer_path(folder, layer), row_group_size=2000)
    return folder


def test_a_row_handed_at_another_tick_stops_the_run(ran, gate, stretch, tmp_path):
    position, received, _ = gate
    unbroken = scratch_copy(tmp_path / "unbroken")
    assert st.main(argv(unbroken, stretch, go_file(tmp_path, stretch), tmp_path / "run-unbroken")) == 0
    assert records(tmp_path / "run-unbroken") == ran[1]
    index = {int(p): i for i, p in enumerate(position)}
    for layer, time_column, place_column in ALIGNED:
        table = pq.read_table(layer_path(ROWS, layer))
        times, places = table.column(time_column).to_numpy(), table.column(place_column).to_numpy().copy()
        # the first row whose tick has a tick before it of an earlier received time: its place is set to that tick's
        row, i = next((n, index[int(p)]) for n, p in enumerate(places)
                      if int(p) in index and index[int(p)] > 0 and received[index[int(p)] - 1] < times[n] < stretch["to_ns"])
        places[row] = position[i - 1]
        broken = table.set_column(table.schema.get_field_index(place_column), place_column, pa.array(places, table.schema.field(place_column).type))
        folder = scratch_copy(tmp_path / layer, layer, broken)
        with pytest.raises(st.StackStop, match=f"alignment error: a row of {layer} "):
            st.main(argv(folder, stretch, go_file(tmp_path, stretch), tmp_path / f"run-{layer}"))
        assert not (tmp_path / f"run-{layer}" / st.HEADER_FILE).exists()
