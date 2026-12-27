# Builder run 1068 (2026-12-27 UTC, forty-ninth session): its SECOND hand-back, word for word (after the main session gave it three check stretches: the stack trader, the trader over the feed alone, the compare; the check green, the three files committed)

BUILDER RUN 1068, SECOND HAND-BACK. The check ended green (11 of 11) and the three files are committed. Over the three given stretches the trader took 111 trades, and the compare gives all 86 stacks `equal` on each stretch. No paper run, no push.

## 1. The commit
- `cf9b7e4488a93f9ea7c9d061e89647abaa832a00` (2026-12-27T03:06:08Z), on `claude/focused-ramanujan-qtxgbq`, on top of `efd71d1`. The commit object carries an SSH signature; this machine cannot verify it (no allowed-signers file).
- Stat: 3 files changed, 970 insertions.
  - `/home/user/Markets/tools/decider/stack_trader.py` (524 lines, sha256 `59adbf49deac0315be65722293f76c47141aab7d3488f19c1d6e8f114f500062`)
  - `/home/user/Markets/tools/decider/stack_compare.py` (156 lines, sha256 `4633dcdc10398a9182ef6f1b37d202344ab6847fdf6f2f8c4325b3a16ceaa623`)
  - `/home/user/Markets/tests/agent_program/test_stack_trader.py` (290 lines, sha256 `088f3d26378a8efd8eeb4c66814bebaed73eb2d96d24cac2669a5092c591ce47`)
- `root/`, `feed_rows.py`, `feed_counts.py`, `known_at.py`, `paper_from_rows.py`, `row_deciders.py` and the platform checkout were not changed by me.
- **NOT MINE, for you:** right after the commit, `git status` in Markets showed `tests/agent_program/test_decider.py` and `tests/agent_program/test_feed_rows_forward.py` as modified. I did not touch or commit them.

## 2. The check
`/home/user/out/r1068/check-3.out`, run in the background under the heavy lock on the text that was committed: `11 passed in 144.98s`, `PEAK seconds=145.7 mb=1849 rc=0`, `EXIT=0 03:06:01Z`.

**The stretches** are the three given ones, held as named constants with `find_check_stretch.py` named as their source. Each has 50 rows and its own check's go. The run's header matches the walk's counts you gave.

| stretch | trades | stacks taking | closed inside | open at end | ticks (warm) | trader loop s | whole process s | peak MB |
|---|---|---|---|---|---|---|---|---|
| A | 24 | 20 | 4, one of the ten | 20 | 10,211 (10,161) | 3.3 | 10.3 | 1,218 |
| B | 30 | 27 | 4, one of the ten (1 line passed over by `prove`) | 26 | 33,666 (33,616) | 6.8 | 14.4 | 1,660 |
| C | 57 | 57 | 9 (8 one of the ten, 1 the next flip against) | 48 | 409,146 (409,096) | 52.8 | 65.0 | 1,849 |

"Trader loop" is the header's `seconds`. "Whole process" also includes building the walk.

**Compare:** A, B and C each printed `{"stacks": 86, "equal": 86, "differs": 0, "not_walked": 0, "all_equal": true}`. Nothing needed mending in the trader or in the restriction.

**How far that equality goes:** a trade cut by the stretch is compared only on line, side, origin and closing row. So `own`, gap, `across`, `closed_by` and seconds are held equal on the 17 closed trades only. The 94 open ones are not held on those fields, and no open-trade mark is compared anywhere.

Mended since the first hand-back: `--out` is now refused inside a git work tree, and the check asserts it.

## 3. Branches exercised and not
**Exercised:**
- taking a trade; one trade at a time (lines passing while a trade is open: 36, 21, 57);
- closing at an event's end by one of the ten, and by the next flip against (C14);
- `prove` passing over 1 line (B);
- a stack taking on the very row its trade closed on (A, B);
- buys (all three stretches) and sells (B only);
- layers read on taken lines: `count`, `member`, `push`, `dipole`, `last flip at or above`;
- `record_ends` words `open`, `closed`, `cut by the end of the stretch`;
- `cut by the end of the trade day`, by driving the `Trader` directly over A's real ticks (not by a run);
- the `kind` words `none yet`, `not on this table`, `empty`, by calling `read` directly on real lines;
- the refusals (no go; a check's go of 51 rows or none; another program's go; inside git; trade days 2023-10-18 and 2023-10-16);
- the three alignment errors, after the unbroken scratch copy gave the same records.

**NOT exercised:**
- a close by the count turning, and a close by the print across (the whole trade day's run and its compare are where these are held);
- any taken trade on a calls-table line: every trade in A, B and C is a join-table line;
- so also the layer `came over`;
- the layer `brought`; `bq`, `x3q` and `at_the_origin__<x>`; the count read above zero (no stack of the 86 uses these, or the print across);
- a close with no own-side quote; a non-empty differences file;
- the compare's all-fields path for a trade-day-end cut;
- a no-reading `kind` inside a run's records.

## 4. The trader's function that works one tick (whole)
```python
    def tick(self, tick) -> list:
        """Works one tick in the plan's order and gives the records it makes (a trade taken; a trade's record ended)."""
        row, place = tick.row, tick.position
        if row["position_on_tape"] != place or row["received_time_ns"] != tick.received_ns:
            raise StackStop(f"alignment error: the row of the tick of place {place} says place {row['position_on_tape']}")
        bid, ask = self.steps(row["best_bid"], "best bid", place), self.steps(row["best_ask"], "best ask", place)
        price = self.steps(row["price"], "price", place) if row["action"] == "T" else None
        if price is not None and self.first_print is None:
            self.first_print = price
        handed = {layer: [] for layer in LAYERS}
        for layer, r in tick.facts:
            if layer not in handed:
                raise StackStop(f"the feed handed a layer the trader does not read: {layer}")
            handed[layer].append(r)
        records = []

        # 1. the calls, in the order handed; a call after a trade's origin may turn its count or be the flip against it
        for call in handed["stack-calls"]:
            self.aligned("stack-calls", "tick_position_on_tape", call, place)
            self._call(call)
            for n, T in enumerate(self.open):
                if T is None or place <= T["origin"]:
                    continue
                sd, s = T["side"], self.stacks[n]
                for part in s["out"]:
                    if part == TURNING and call["line"] == s["count"][0]:
                        with_side = sd * self.sign[call["line"]][s["count"][1]]
                        if (with_side <= 0 if s["count"][2] == OURS else with_side < 0):
                            T["fired"].setdefault(BY_TURNING, (tick.received_ns, row["exchange_event"]))
                    elif isinstance(part, tuple) and part[0] == FLIP_AGAINST and call["line"] == part[1]:
                        if call["is_a_flip"] and int(call["way"]) == -sd and self.at_or_above(call, part[2], part[3]):
                            T["fired"].setdefault(BY_FLIP, (tick.received_ns, row["exchange_event"]))

        # 2. the closes: the one of the ten as stored; the print across the trade day's first print
        ten = set()
        for close in handed["stack-closes"]:
            self.aligned("stack-closes", "close_position_on_tape", close, place)
            ten.add((int(close["table"]), int(close["key"]), close["way"]))
        for n, T in enumerate(self.open):
            if T is None or place <= T["origin"]:
                continue
            for part in self.stacks[n]["out"]:
                if part in TEN and (T["table"], T["key"], part) in ten:
                    T["fired"].setdefault(BY_TEN, (tick.received_ns, row["exchange_event"]))
                elif part == PRINT_ACROSS and price is not None and T["side"] * (price - self.first_print) < 0:
                    T["fired"].setdefault(BY_PRINT, (tick.received_ns, row["exchange_event"]))

        # 3. at an exchange event's last row, a trade a part closed in this event is closed
        if row["ends_exchange_event"]:
            for n, T in enumerate(self.open):
                if T is not None and T["fired"]:
                    records.append(self._close(n, place, bid, ask, row["exchange_event"]))

        # 4. the lines of this tick, the starts' before the calls', then by key
        for line in sorted(handed["stack-lines"], key=lambda r: (r["table"], r["key"])):
            self.aligned("stack-lines", "origin_position_on_tape", line, place)
            sd = int(line["side"])
            own0, other0 = (bid, ask) if sd == 1 else (None if ask is None else -ask, None if bid is None else -bid)
            stored = (line["origin_own_quote_steps"], line["origin_other_quote_steps"])
            if stored != (own0, other0):
                self.differences.append(dict(line=line, position_on_tape=place, the_rows_own_quote_steps=own0, the_rows_other_quote_steps=other0))
            if tick.in_stretch:
                records.extend(self._offer(line, tick, bid, ask, own0, other0))

        if row["ends_exchange_event"] and bid is not None and ask is not None:
            self.mark = (bid, ask, tick.received_ns)
        return records
```

## 5. The compare's restriction of the walk to the stretch (whole)
```python
def restricted(D, s: dict, from_ns: int, to_ns: int, cut: str) -> tuple:
    W, count, others = D.walked(s)
    received = D.Q["received"][D.U["row"][W.off]]
    keep = (received >= from_ns) & (received < to_ns)
    R = FW.Walked(D.U, W.off[keep], D.way(s), s["prove"])
    seen = int(np.searchsorted(D.Q["received"], to_ns, "left"))                 # the gate's rows before the stretch's end
    if seen and cut == st.CUT_STRETCH:
        last = int(D.Q["position"][seen - 1])
        after = np.isin(R.cat, FW.FC.CLOSED_LATER) & (R.close > last)
        R.cat = R.cat.copy()
        R.cat[after], R.close[after], R.bailed[after] = FW.OPEN, FW.NEVER, False
    return R, (count & others)[keep]
```
(The committed function also has its docstring.) Only lines whose origin lies in [from, to) are offered, so the walk begins where the trader does. A close whose event ends after the stretch's last row is made open.

## 6. Row columns the trader reads
`position_on_tape`, `received_time_ns`, `exchange_event`, `ends_exchange_event`, `action`, `price`, `best_bid`, `best_ask`. The known-at table gives all eight the kind `tick`, so the feed hands each at its tick.

## 7. Not as the plan's words, or my reading (as you accepted)
1. The taken line carries `record_ends` = `open`.
2. A no-reading `kind` appears in records only where a stack asks for the no-reading word.
3. `closed_by` is null on a trade cut by the stretch.
4. The header holds three counts beyond the listed ones. The sums are written and not compared.
5. The trader also imports `layer_words`, `part_words`, `STEP_UNIT` and `tools.kgraph.known_at`.
6. For a stack with a member missing from one table, the trader does not refuse it; it does not pass, and the compare says `not walked`.
7. `stack-pieces.json` has entry and exit pieces only.

## 8. The check's diff from its first text
The first text is kept at `/home/user/out/r1068/test_stack_trader.first-text.py`. These are the changed parts of `diff -u` against the committed file, assertions included:
```
-B4 and B5 ...). Real stored rows of trade day 2023-10-02 only, under a CHECK'S go file of at most 50 rows of a
-stretch in the first hour of the trade day, chosen by reading only the origins, kinds and closing ticks ...
+B4 and B5 ...). Real stored rows of trade day 2023-10-02 only, over three stretches of 50 rows each, each under
+its own CHECK'S go file. The stretches are GIVEN, not chosen here (see STRETCHES). ...
+import time
-FIRST_HOUR_NS = OPENS_NS + 3_600_000_000_000
-BASE_WAYS = ("b2", "b3")
+STRETCHES = {"A": ..., "B": ..., "C": ...}   # from_ns, to_ns, rows=50, places, takes, by_ten, by_flip, open, proved, while_open
 gate(): now (position, received) before stretch A's end (was: first hour, with ends_exchange_event)
-def stretch(gate): ... the whole selector fixture ...
 ran: was one st.main() run over the chosen stretch; now one subprocess of the command line per named stretch
 ticks: now stretch A's ticks
-def test_it_is_refused_without_a_go_and_with_a_checks_go_of_more_than_50_rows(tmp_path, stretch, capsys):
+def test_it_is_refused_without_a_go_with_a_checks_go_of_more_than_50_rows_and_inside_git(tmp_path, capsys):
+    inside = REPO / "no-run-is-made-here"
+    ... assert stopped.value.code == 2 and "inside a git work tree" in capsys.readouterr().err and not inside.exists()
-def test_the_run_takes_no_trade_before_the_stretch_and_writes_its_records(ran, ticks, stretch):
+@pytest.mark.parametrize("name", list(STRETCHES))
+def test_the_run_takes_closes_and_leaves_open_and_no_trade_before_the_stretch(ran, name):
-    assert before, ...            (moved to test_the_word_for_an_open_trade_at_the_trade_days_end, same assertion on A's ticks)
-    assert taken and len(taken) == len(ended) == header["records_taken"] == header["records_ended"]
+    assert taken and closed and still_open
+    assert len(taken) == len(ended) == header["records_taken"] == header["records_ended"] == len(closed) + len(still_open)
+    assert all(stretch["places"][0] <= r["origin_position_on_tape"] <= stretch["places"][1] for r in recs)
-    assert sum(1 for t in ticks if t.in_stretch) == stretch["rows"] == header["rows_in_stretch"] <= fr.CHECK_ROWS
+    assert header["rows_in_stretch"] == stretch["rows"] == fr.CHECK_ROWS and header["warm_ticks"] > 0
+    assert sum(s["trades"] > 0 for s in stacks) == stretch["takes"]
+    assert sum(r["closed_by"] == FW.CLOSED_BY[FW.BY_TEN] for r in closed) == stretch["by_ten"]
+    assert sum(r["closed_by"] == FW.CLOSED_BY[FW.BY_FLIP] for r in closed) == stretch["by_flip"]
+    assert len(closed) == stretch["by_ten"] + stretch["by_flip"] and len(still_open) == stretch["open"]
+    assert sum(s["passing_while_a_trade_was_open"] for s in stacks) == stretch["while_open"]
+    if stretch["proved"] is not None: assert sum(s["passed_over_by_prove"] for s in stacks) == stretch["proved"]
-    assert {r["record_ends"] for r in ended} == {"closed", st.CUT_STRETCH}     (held now by the closed/still_open split and the length sum)
-    assert set(header["not_handed"]) and ...
+    assert header["not_handed"] and ...
 (quote differences, record_ends of taken, origins inside the stretch, 86 stacks, pieces, branches: unchanged)
-def test_the_compare_gives_every_stack_equal(ran, tmp_path):
+parametrized over A, B, C
-    lines = [x for x in recs if x["record"] == "ended" and x["stack"] == recs[0]["stack"]]
-    assert sc.differing(lines, lines) == []
+    ended = [...]; lines = [x for x in ended if x["stack"] == ended[0]["stack"]]
+    assert lines and sc.differing(lines, lines) == []
 test_a_row_handed_at_another_tick_stops_the_run: uses STRETCHES["A"]; same assertions
```

## 9. Not run, slips, left, calls
- **Not run:** no paper run, nothing under Greg's go file, no half hour, no whole trade day, no push, no cloud tool. I printed no result figure. The compare's own peak was not measured apart from the check's.
- **Slips (from the first round):**
  - The diff was not shown before writing.
  - My two stretch rules found no trade, then no window.
  - I searched and read lines beyond the brief's list.
- **Left in `/home/user/out/r1068/`:** `check-1.out`, `check-1.kept.out`, `check-2.out`, `check-3.out`, `test_stack_trader.first-text.py`. My pytest folder, temp folder and scripts are deleted.
- **Tool calls:** 43 across both hand-backs, this one included, against 220. No command was retried.
