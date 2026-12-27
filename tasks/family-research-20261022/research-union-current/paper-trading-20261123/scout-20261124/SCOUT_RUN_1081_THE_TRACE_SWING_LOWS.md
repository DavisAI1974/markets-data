# Scout run 1081 (Haiku; 2026-12-27 UTC, fiftieth session): the trace of what the 42 pieces of the 86 stacks need, the lower programs (after scout runs 1077 to 1080): root/swing_lows.py, whole (lines 1 to 814): its hand-back, word for word

# Scout run 1081: hand-back

(A) LINES READ: `/home/user/out/s50/programs/root/swing_lows.py` lines 1-350 (Read, offset 1, limit 350), 351-700 (offset 351, limit 350), 701-814 (offset 701, limit 114). Every assigned line 1-814 was read; no cut. Also read whole: `/home/user/markets-data/tasks/family-research-20261022/research-union-current/paper-trading-20261123/run-plans/briefs-s50-20261227/head.md` and `/home/user/markets-data/tasks/family-research-20261022/research-union-current/the-real-time-calculations-s50/WHAT_THE_42_PIECES_READ_20261227.md` (lines 1-132). Nothing under `/home/user/Markets` was read, no daily file or parquet opened, no program run, no trade day 2023-10-16 or 2023-10-18 opened.

(B) INPUTS OPENED (statements in lines 1-814 that open or take a stored file or table):
- `root/swing_lows.py:278` `table = pa.concat_tables([pq.read_table(p, columns=ROW_COLUMNS) for p in tape.stored_row_files(rows_folder, trade_day)])`: every stored daily-row parquet that `tape.stored_row_files` names for the trade day (name pattern lives in `tape.py`, not read). Columns: ROW_COLUMNS (`root/swing_lows.py:88-89`): position_on_tape, received_time_ns, exchange_event, ends_exchange_event, action, price, size, best_bid, best_ask, best_bid_size, best_bid_orders, best_ask_size, best_ask_orders.
- `root/swing_lows.py:280` `gated = np.fromiter((p for p, _ in tape.rows_for_calculations(rows_folder, trade_day, [])), np.int64)`: the rows gate in `tape.py` (not read).
- `root/swing_lows.py:727` `return LR.table(rows_folder / "afterwards" / "swing-candidates" / f"research-swing-candidates-{day}.parquet", STEP_3_COLUMNS)`: step 3's placed table, `afterwards/swing-candidates/research-swing-candidates-<day>.parquet`. Columns STEP_3_COLUMNS (`root/swing_lows.py:90-91`): candidate, direction, line, hump, began_received_ns, began_by, print_position_on_tape, row_position_on_tape, low_price, low_position_on_tape, steps_from_the_low, seconds_fell, line20_stands, line60_stands.
- `root/swing_lows.py:739` `s = LR.stored(rows_folder, day)`: the stored tape trades (`leg_renders.py`, not read; name pattern not in this file).
- Not inputs, outputs written: `root/swing_lows.py:751-753` writes `research-swing-lows-<day>.parquet` (NAMES) and `research-swing-lows-candidates-<day>.parquet` (FAMILY_NAMES) into `out`, `root/swing_lows.py:799` writes `SWING-LOWS-<day>.json`.
- `root/swing_lows.py:740` `opens, closes = trade_day_bounds(trade_day)`: a calendar bound, no file.

(C) BLOCKS

### stored_rows
MADE AT: `root/swing_lows.py:272-296` (called by `run` at 742).
THE STATEMENTS:
- 276 `    import pyarrow as pa`
- 277 `    import pyarrow.parquet as pq`
- 278 `    table = pa.concat_tables([pq.read_table(p, columns=ROW_COLUMNS) for p in tape.stored_row_files(rows_folder, trade_day)])`
- 279 `    position = table.column("position_on_tape").to_numpy()`
- 280 `    gated = np.fromiter((p for p, _ in tape.rows_for_calculations(rows_folder, trade_day, [])), np.int64)`
- 281 `    keep = np.isin(position, gated)`
- 282 `    checks.need(int(keep.sum()) == len(gated) > 0, "the rows gate passed a row the stored rows do not hold")`
- 283 `    number = lambda name: table.column(name).to_numpy(zero_copy_only=False).astype(float)[keep]`
- 284 `    r = dict(position=position[keep].astype(np.int64), received=table.column("received_time_ns").to_numpy()[keep].astype(np.int64),`
- 285 `             event=table.column("exchange_event").to_numpy()[keep].astype(np.int64),`
- 286 `             ends=np.array(table.column("ends_exchange_event").to_pylist(), bool)[keep],`
- 287 `             trade=np.array([a == "T" for a in table.column("action").to_pylist()], bool)[keep], size=number("size"))`
- 288 `    checks.need(bool(np.all(np.diff(r["position"]) > 0)) and bool(np.all(np.diff(r["received"]) >= 0)), "the stored rows are not in tape order")`
- 289 `    for name in ("price", "best_bid", "best_ask"):`
- 290 `        raw = number(name)`
- 291 `        there = ~np.isnan(raw) & (r["trade"] if name == "price" else True)`
- 292 `        checks.need(bool(np.all(raw[there] % STEP_UNIT == 0)), f"a stored {name} is not a whole price step")`
- 293 `        r[name] = np.where(there, raw / STEP_UNIT, np.nan)`
- 294 `    for name in ("best_bid_size", "best_bid_orders", "best_ask_size", "best_ask_orders"):`
- 295 `        r[name] = number(name)`
- 296 `    return held(r)`
READS: the 13 ROW_COLUMNS (278, `root/swing_lows.py:88-89`); `tape.stored_row_files` (278); `tape.rows_for_calculations` (280); `STEP_UNIT` (87, from `LR.PRICE_UNIT` and `PS.STEPS_PER_DOLLAR`). Keys made: position, received, event, ends, trade, size, price, best_bid, best_ask, best_bid_size, best_bid_orders, best_ask_size, best_ask_orders; then `end_rows` in `held`.
LATER THAN ITS OWN ROW: `root/swing_lows.py:281` `keep = np.isin(position, gated)` and 282 `int(keep.sum())` (whole table); 288 `np.diff(r["position"]) > 0` and `np.diff(r["received"]) >= 0` (each row against the next row, whole table); 292 `np.all(raw[there] % STEP_UNIT == 0)` (whole table); 296 calls `held`, which reads the next row (see `held`). Lines 283-287, 289-291, 293-295 are elementwise per row; none found in them.
KNOWN-AT WORD: none said (docstring `root/swing_lows.py:273-275` gives no known-at).

### held
MADE AT: `root/swing_lows.py:299-304` (called by `stored_rows` at 296).
THE STATEMENTS:
- 301 `    checks.need(np.array_equal(r["ends"], np.r_[r["event"][1:] != r["event"][:-1], True]),`
- 302 `                "an exchange event's last row does not carry the end-of-event flag, or a flagged row is not its event's last")`
- 303 `    r["end_rows"] = np.flatnonzero(r["ends"])`
- 304 `    return r`
READS: r["ends"], r["event"] (301); r["ends"] (303).
LATER THAN ITS OWN ROW: `root/swing_lows.py:301` `r["event"][1:] != r["event"][:-1]` compares each row's event with the NEXT row's event (whole table); 303 `np.flatnonzero(r["ends"])` (whole-table list of event ends).
KNOWN-AT WORD: none said.

### by_way
MADE AT: `root/swing_lows.py:311-335` (called by `lows` at 411).
THE STATEMENTS:
- 314 `    steps = np.round(s["price"] * PS.STEPS_PER_DOLLAR).astype(np.int64)`
- 315 `    n = len(steps)`
- 316 `    row = np.searchsorted(r["position"], s["position"])`
- 317 `    checks.need(bool(np.all(row < len(r["position"]))) and np.array_equal(r["position"][row], s["position"]) and bool(np.all(r["trade"][row]))`
- 318 `                and np.array_equal(r["price"][row], steps.astype(float)) and np.array_equal(r["received"][row], s["time"].astype(np.int64)),`
- 319 `                "a stored tape trade is not a trade row of the stored rows at its place, price and received time")`
- 320 `    checks.need(int(r["trade"].sum()) == n, "the stored rows hold a trade the stored tape trades do not")`
- 321 `    ends = r["end_rows"]`
- 322 `    end_of_print = np.searchsorted(ends, row, "left")                         # the print's event's end, among the events' ends`
- 323 `    different = np.r_[np.flatnonzero(np.diff(steps) != 0) + 1, n]            # every print at another price than the print before, then the end`
- 324 `    next_other = different[np.searchsorted(different, np.arange(n), "right")]   # for every print: the first later print at another price (n: none)`
- 325 `    out = dict(n=n, row=row, end_of_print=end_of_print, ends=ends, next_other=next_other, steps=steps)`
- 326 `    for sd in (1, -1):`
- 327 `        q = sd * steps`
- 328 `        before, after = SC._nearest(q)`
- 329 `        own = (r["best_bid"] if sd == 1 else -r["best_ask"])[ends]`
- 330 `        other = (r["best_ask"] if sd == 1 else -r["best_bid"])[ends]`
- 331 `        out[sd] = dict(q=q, before=before, after=after.astype(np.int64), own=own, other=other, own_for_best=np.where(np.isnan(own), -np.inf, own),`
- 332 `                       own_on_row=sd * (r["best_bid"] if sd == 1 else r["best_ask"]), other_on_row=sd * (r["best_ask"] if sd == 1 else r["best_bid"]),`
- 333 `                       own_size=r["best_bid_size"] if sd == 1 else r["best_ask_size"], own_orders=r["best_bid_orders"] if sd == 1 else r["best_ask_orders"],`
- 334 `                       other_size=r["best_ask_size"] if sd == 1 else r["best_bid_size"])`
- 335 `    return out`
KEYS GIVEN and how each is made: `n` (315, 325); `row` (316, 325); `end_of_print` (322, 325); `ends` (321, 325; = `r["end_rows"]`); `next_other` (324, 325); `steps` (314, 325). For each way `sd` in (1, -1): `q` (327); `before` (328, index 0 of `SC._nearest`); `after` (328 index 1, 331 `after.astype(np.int64)`); `own` (329, bid for buy / negated ask for sell, indexed at `ends`); `other` (330, same at `ends`); `own_for_best` (331, `np.where(np.isnan(own), -np.inf, own)`); `own_on_row` and `other_on_row` (332, indexed on every row); `own_size` and `own_orders` (333, every row); `other_size` (334, every row). `lows` adds `size_at_end` and `orders_at_end` at `root/swing_lows.py:414` (`own_size[ends]`, `own_orders[ends]`).
READS: `s["price"]`, `PS.STEPS_PER_DOLLAR` (314); `s["position"]`, `s["time"]` (316, 318); `r["position"]`, `r["trade"]`, `r["price"]`, `r["received"]` (316-320); `r["end_rows"]` (321); `r["best_bid"]`, `r["best_ask"]`, `r["best_bid_size"]`, `r["best_ask_size"]`, `r["best_bid_orders"]`, `r["best_ask_orders"]` (329-334); `SC._nearest` (328).
LATER THAN ITS OWN ROW: `root/swing_lows.py:316` `np.searchsorted(r["position"], s["position"])` (a search over the whole table; each print lands on its own row, the search is over every row); 320 `r["trade"].sum()` (whole table); 322 `np.searchsorted(ends, row, "left")` (the print's event end, at or after its own row); 323 `np.diff(steps)` (each print against the next print, whole day); 324 `np.searchsorted(different, np.arange(n), "right")` (for every print, the first LATER print at another price, whole day); 328 `SC._nearest(q)` (whole array, body not read); 329-331 `[ends]` and `np.where` over every event end of the trade day. None found in 332-334 (own row, per row).
KNOWN-AT WORD: none said in `by_way` (docstring `root/swing_lows.py:312-313`).

### WHAT MAKES A PRINT A LOW (`lows`, 409-508, with `_line_at`, 397-408)
MADE AT: `root/swing_lows.py:409-506` (`lows`; called by `run` at 744); the rule's own statements at 416.
THE STATEMENTS that decide which prints are lows:
- docstring `root/swing_lows.py:9-10` `A LOW is every "a new price" candidate of step 3's table (`root.swing_candidates`), line for line: a first print at a price below the print before it (a candidate for a turn up).`
- 416 `    made = SC.new_prices(s)`
- 417 `    line_of = {(k, sd): number for number, (k, sd) in enumerate(made)}` (`line_of` is not used by any later line of the file)
- 420 `    for number, (k, sd) in enumerate(made):`
- 423 `        low, at = int(q[k]), int(s["time"][k])`
- 548-549 (`families`, `root/swing_lows.py:547-549`) `if number < len(made): checks.need(f["low_line"] == number and made[number]["print_position_on_tape"] == f["print_position_on_tape"] and made[number]["direction"] == direction, "a low of this table is not its own line of step 3's table")`
- 522-523 (`families`) `checks.need(len(step3["candidate"]) >= len(made) and step3["candidate"][:len(made)] == [SC.KINDS[0]] * len(made) and SC.KINDS[0] not in step3["candidate"][len(made):], "step 3's placed table does not begin with exactly the lows of this table")`
No test inside `lows` keeps or drops a print: the loop at 420 runs once per entry of `made`. The other statements of 409-506 fill columns and are cited in the column blocks below.
READS: `ways`, `s`, `r`, `opens`, `closes` (arguments).
LATER THAN ITS OWN ROW: `root/swing_lows.py:416` builds the whole trade day's list of lows before any row is filled; the body of `SC.new_prices` is in `swing_candidates.py` and was not read, so whether it reads later prints is NOT known from these lines.
KNOWN-AT WORD: `root/swing_lows.py:127` (the low_line column): "The lows are numbered in tape order, so the number itself holds nothing later than the low's tick."

#### `_line_at`
MADE AT: `root/swing_lows.py:397-406` (called by `lows` at 457 and 471).
THE STATEMENTS:
- 397 `def _line_at(w: dict, i: int, low: int) -> tuple:`
- 401 `    quote = w["own"][i]`
- 402 `    if np.isnan(quote) or quote > low:`
- 403 `        return None, None`
- 404 `    if quote < low:`
- 405 `        return 0, 0`
- 406 `    return _whole(w["size_at_end"][i]), _whole(w["orders_at_end"][i])`
READS: `w["own"]`, `w["size_at_end"]`, `w["orders_at_end"]` at index `i`; `_whole` (`root/swing_lows.py:307-308`).
LATER THAN ITS OWN ROW: none found within 397-406; the index `i` is an event end: `e` (`lows` 457, the low's own event end, later than the low's print) and `nxt` (`lows` 471, the last event end before the next print).
KNOWN-AT WORD: `root/swing_lows.py:173-176` (level_size_at_the_event_end) `AT_THE_EVENT_END`; `root/swing_lows.py:185` (level_size_before_the_next_print) `AT_THE_NEXT_PRINT`.

### the_starts
MADE AT: `root/swing_lows.py:338-362` (called by `lows` at 477 as `the_starts(w, k, ways["next_other"])`).
THE STATEMENTS:
- 343 `    q, n = w["q"], len(w["q"])`
- 344 `    low, broke = int(q[k]), int(w["after"][k])`
- 345 `    out = dict(above=None, higher=None, back=None)`
- 346 `    a = int(next_other[k])`
- 347 `    if a < n and q[a] > low:`
- 348 `        out["above"] = dict(print=a, levels=(low,))`
- 349 `        life = q[a:broke]                                   # from the first print above the low to the last print before it broke`
- 350 `        highest = np.maximum.accumulate(life)`
- 351 `        new = np.flatnonzero(np.r_[True, life[1:] > highest[:-1]])            # the prints that made a new highest print`
- 352 `        if len(new) > 1:`
- 353 `            dipped = np.minimum.reduceat(life, new)[:-1]                      # the lowest print from each of them to the next`
- 354 `            fits = np.flatnonzero((dipped < life[new[:-1]]) & (dipped > low))`
- 355 `            if len(fits):`
- 356 `                i = int(fits[0])`
- 357 `                out["higher"] = dict(print=a + int(new[i + 1]), levels=(low, int(dipped[i])), first_rise=int(life[new[i]]))`
- 358 `    if broke < n:`
- 359 `        back = _first(q, broke + 1, lambda v: v >= low)`
- 360 `        if back < n:`
- 361 `            out["back"] = dict(print=back, levels=(int(q[broke:back].min()),), broke=broke)`
- 362 `    return out`
What makes each waiting start GIVEN and its print: `above` is given when the first later print at another price (346) is above the low (347); its print is `a` (348). `higher` is given when a print above a dip whose lowest print stayed above the low is found within `life` (349-357); its print is `a + new[i+1]` (357). `back` is given when a print at or above the low is found after the break (358-361); its print is `back` (361).
READS: `w["q"]`, `w["after"]` (344, the first later print below the low), `next_other` (argument, from `by_way` 324), `_first` (`swing_bails.py`, 359; not read).
LATER THAN ITS OWN ROW: 344 `w["after"][k]` (first later print below the low); 346 `next_other[k]` (first later print at another price); 347 `q[a]`; 349 `q[a:broke]` (every print from `a` to the break); 350 `np.maximum.accumulate(life)` (over those later prints); 351, 353, 354 (over `life`); 357 (the start print `a + new[i+1]` is a later print); 359 `_first(q, broke + 1, ...)` (searches forward from the break, to the trade day's end if not found); 361 `q[broke:back].min()` (from the break to the back print).
KNOWN-AT WORD: none said in the function. The waiting starts' known-at is in `root/swing_lows.py:113-116` (AT_THE_START): "at the start's own tick: nothing of the tape later than the start's print is in it (that the low NEVER gave the start is known only afterwards: for `above` and `higher` when the low has broken or the trade day has ended, for `back` only when the trade day has ended, since a broken low can be come back over at any later time. ONLY `<start>_given` says whether it did)".

### came
MADE AT: `root/swing_lows.py:365-394` (called by `lows` at 501 for each of the five sets).
THE STATEMENTS:
- 368 `    w, n, ends = ways[sd], ways["n"], ways["ends"]`
- 369 `    q, own, best = w["q"], w["own"], w["own_for_best"]`
- 370 `    f = {name: None for name, _, _ in OUTCOME[1:]}`
- 371 `    bail = _first(q, start + 1, lambda v: v < level)                          # THE PRINT BAIL`
- 372 `    top = start + int(np.argmax(q[start:bail]))`
- 373 `    f.update(print_best_steps_from_the_low=int(q[top]) - low, print_best_position_on_tape=int(s["position"][top]),`
- 374 `             print_best_print_number=top, print_best_received_ns=int(s["time"][top]))`
- 375 `    settled = int(ways["end_of_print"][start])                                # the start's settled moment, among the events' ends`
- 376 `    until = len(ends)`
- 377 `    if bail < n:`
- 378 `        until = int(ways["end_of_print"][bail])                               # the print bail's own event's end`
- 379 `        f.update(print_bail_position_on_tape=int(s["position"][bail]), print_bail_print_number=bail, print_bail_received_ns=int(s["time"][bail]),`
- 380 `                 print_bail_steps_from_the_low=int(q[bail]) - low,`
- 381 `                 quote_steps_after_the_print_bail=None if np.isnan(own[until]) else int(own[until]) - low)`
- 382 `    between = best[settled:until]`
- 383 `    if len(between) and between.max() > -np.inf:`
- 384 `        f["quote_best_steps_before_the_print_bail"] = int(between.max()) - low`
- 385 `    under = _first(own, settled, lambda v: v < level)                         # THE QUOTE BAIL (an empty quote is no reading)`
- 386 `    stood = best[settled:under]`
- 387 `    if len(stood) and stood.max() > -np.inf:`
- 388 `        i = settled + int(np.argmax(stood))`
- 389 `        f.update(quote_best_steps_from_the_low=int(stood.max()) - low, quote_best_position_on_tape=int(r["position"][ends[i]]),`
- 390 `                 quote_best_received_ns=int(r["received"][ends[i]]))`
- 391 `    if under < len(ends):`
- 392 `        f.update(quote_bail_position_on_tape=int(r["position"][ends[under]]), quote_bail_received_ns=int(r["received"][ends[under]]),`
- 393 `                 quote_bail_steps_from_the_low=int(own[under]) - low)`
- 394 `    return f`
READS: `ways[sd]` keys q, own, own_for_best, end_of_print; `ways["n"]`, `ways["ends"]`; `s["position"]`, `s["time"]`; `r["position"]`, `r["received"]`; `_first` (`swing_bails.py`, not read).
LATER THAN ITS OWN ROW: 371 `_first` (first later print below the level: the print bail); 372 `np.argmax(q[start:bail])` (from the start to the bail, or the trade day's end); 373-374 (the highest print from the start on); 375 `ways["end_of_print"][start]` (the start's event end); 378 (the print bail's own event end); 379-381 (the bail print and its event end); 382 `best[settled:until]` (every event end from the start's settled moment to the print bail's event end); 383-384 `between.max()`; 385 `_first(own, settled, ...)` (first later event end at or below the level: the quote bail); 386 `best[settled:under]`; 387-390 `stood.max()` and the event end at the highest quote; 391-393 the quote bail's event end.
KNOWN-AT WORD (`root/swing_lows.py:207-238`, OUTCOME): print_best_* AFTERWARDS (210-214); print_bail_position_on_tape, print_bail_print_number, print_bail_received_ns, print_bail_steps_from_the_low: AT_ITS_TICK (215-219); quote_best_steps_before_the_print_bail: AFTERWARDS (220-223); quote_steps_after_the_print_bail: AT_ITS_EVENT_END (224-226); quote_best_* AFTERWARDS (227-232); quote_bail_* AT_ITS_EVENT_END (233-237). AT_ITS_TICK is defined at 118: "at its own tick where it came; that it did NOT come is known only at the trade day's end".

### The LOWS table columns (named)
Name construction: `root/swing_lows.py:239-242` COLUMNS = OWN + `f"{s}_{name}"` for s in STARTS (PER_START) + START_OWN + `f"{prefix}_{name}"` for each SETS prefix (OUTCOME).

#### low_line
MADE AT: `lows` 425 (value `number` from the loop at 420).
STATEMENTS: 420 `    for number, (k, sd) in enumerate(made):`; 425 `        f.update(trade_day=day, low_line=number, direction="up" if sd == 1 else "down", print_position_on_tape=int(s["position"][k]),`.
READS: `made` (416); `s["position"]` (425).
LATER THAN ITS OWN ROW: none found in 420-425 (the index). The list it indexes is built whole at 416 `SC.new_prices(s)` (see WHAT MAKES A PRINT A LOW).
KNOWN-AT WORD: `root/swing_lows.py:125-127` (OWN): "A KEY, NEVER A READING: the line's number in step 3's table ... The lows are numbered in tape order, so the number itself holds nothing later than the low's tick ...", known AT_THE_ENTRY (127).

#### direction
MADE AT: `lows` 425 (`direction="up" if sd == 1 else "down"`); `sd` from 420 and `made` (416).
LATER: none found.
KNOWN-AT: `root/swing_lows.py:128` AT_THE_ENTRY.

#### print_number
MADE AT: `lows` 426 `        print_number=k, began_received_ns=at, low_price=float(s["price"][k]),`; `k` from 420.
LATER: none found.
KNOWN-AT: `root/swing_lows.py:130` AT_THE_ENTRY.

#### low_price
MADE AT: `lows` 426 `low_price=float(s["price"][k])`.
READS: `s["price"]` (426).
LATER: none found.
KNOWN-AT: `root/swing_lows.py:132` AT_THE_ENTRY.

#### touch
MADE AT: `lows` 431-436: 431 `        root = k                                            # the first print at this price since price last printed below it`; 432 `        while w["before"][root] >= 0 and q[w["before"][root]] == low:`; 433 `            root = int(w["before"][root])`; 434 `        first_of_level.setdefault((root, sd), number)`; 435 `        touches[(root, sd)] = touches.get((root, sd), 0) + 1`; 436 `        f.update(exchange_event=event, place_in_the_event=in_event[(event, sd)], level_line=first_of_level[(root, sd)], touch=touches[(root, sd)],`.
READS: `w["before"]` (432-433, the earlier print at or below, from `SC._nearest`, not read); `q`.
LATER THAN ITS OWN ROW: none found: the walk in 432-433 goes back over `before` and the count in 435 is the running count so far. (The whole-day value written to `lows_on_this_level` is a different column, at 505.)
KNOWN-AT WORD: `root/swing_lows.py:143` AT_THE_ENTRY.

#### above_given, higher_given, back_given
MADE AT: `lows` 477-483 (one statement for all three).
STATEMENTS: 477 `        given = the_starts(w, k, ways["next_other"])`; 478 `        sets = {"at_the_low": (k, low)}`; 479 `        for name in STARTS:`; 480 `            g = given[name]`; 481 `            f[f"{name}_given"] = g is not None`; 482 `            if g is None:`; 483 `                continue`.
READS: `the_starts` output (477) for the three starts.
LATER THAN ITS OWN ROW: 477 calls `the_starts`, which reads later prints (346-361; see the_starts). A `False` is set at 481 from the absence of a print, which is found only by the later reads.
KNOWN-AT WORD: `root/swing_lows.py:189` `("given", "true where the low gave this start before the trade day ended", "true: " + AT_THE_START),`; the words of AT_THE_START at `root/swing_lows.py:113-116` (quoted under the_starts above).

#### above_print_number, higher_print_number, back_print_number
MADE AT: `lows` 484 `            p = g["print"]`; 486 `            f.update({f"{name}_position_on_tape": int(s["position"][p]), f"{name}_print_number": p, f"{name}_received_ns": int(s["time"][p]),`.
READS: `g["print"]` from `the_starts` (348, 357, 361); `s["position"]`, `s["time"]`.
LATER THAN ITS OWN ROW: the print itself is a later print: `above` = `a` (346-348, the first later print at another price); `higher` = `a + new[i+1]` (349-357); `back` = `back` (359-361).
KNOWN-AT WORD: `root/swing_lows.py:191` `("print_number", "that print's number among the trade day's prints", AT_THE_START),` (AT_THE_START, 113-116).

#### higher_low_steps_from_the_low
MADE AT: `lows` 495 `                f.update(higher_low_steps_from_the_low=g["levels"][1] - low, higher_first_rise_steps_from_the_low=g["first_rise"] - low)` (inside the `elif name == "higher":` branch, 493).
READS: `g["levels"][1]` = `int(dipped[i])` (the_starts 357).
LATER THAN ITS OWN ROW: 349-357 (the dip is taken from prints after `a`, up to the break: `life = q[a:broke]`, `np.minimum.reduceat(life, new)`).
KNOWN-AT WORD: `root/swing_lows.py:201` `("higher_low_steps_from_the_low", "THE HIGHER LOW: ...", AT_THE_START),`.

#### higher_first_rise_steps_from_the_low
MADE AT: `lows` 495 (same statement as above).
READS: `g["first_rise"]` = `int(life[new[i]])` (the_starts 357).
LATER THAN ITS OWN ROW: 349-353 (`life`, `highest`, `new` over later prints from `a` to the break).
KNOWN-AT WORD: `root/swing_lows.py:202-203` AT_THE_START.

#### back_deepest_steps_below_the_low
MADE AT: `lows` 498 `                f.update(back_deepest_steps_below_the_low=low - g["levels"][0], back_break_position_on_tape=int(s["position"][g["broke"]]))` (in the `else:` branch 496 for `back`).
READS: `g["levels"][0]` = `int(q[broke:back].min())` (the_starts 361); `g["broke"]` (361).
LATER THAN ITS OWN ROW: 361 `q[broke:back].min()` (from the break print to the back print, both later than the low); 359 `_first` (forward search for `back`).
KNOWN-AT WORD: `root/swing_lows.py:204-205` AT_THE_START.

#### <prefix>_bail_level_steps_from_the_low (five prefixes: at_the_low, above, higher_under_the_low, higher_under_the_higher_low, back)
MADE AT: `lows` 500 `            f[f"{prefix}_bail_level_steps_from_the_low"] = level - low`; `sets` built at 478 (`"at_the_low": (k, low)`), 492 (`sets["above"] = (p, g["levels"][0])`), 494 (`sets["higher_under_the_low"], sets["higher_under_the_higher_low"] = (p, g["levels"][0]), (p, g["levels"][1])`), 497 (`sets["back"] = (p, g["levels"][0])`); the loop 499 `        for prefix, (p, level) in sets.items():`.
Per prefix: at_the_low: level = `low` (478). above: `g["levels"]` = `(low,)` (348). higher_under_the_low: `g["levels"][0]` = `low` (357). higher_under_the_higher_low: `g["levels"][1]` = `int(dipped[i])` (357). back: `g["levels"][0]` = `int(q[broke:back].min())` (361).
READS: the `sets` values above; `low` (423).
LATER THAN ITS OWN ROW: for `higher_under_the_higher_low` and `back` the level is read from the_starts' later reads (349-361). For at_the_low and the two levels equal to the low (above, higher_under_the_low) none found in 500 itself.
KNOWN-AT WORD: `root/swing_lows.py:208-209` (OUTCOME bail_level_steps_from_the_low) "THE BAIL LEVEL of this start ... below it bails", AT_THE_START.

#### <prefix>_print_bail_print_number (five prefixes)
MADE AT: `came` 371 `    bail = _first(q, start + 1, lambda v: v < level)`; 379 `        f.update(print_bail_position_on_tape=int(s["position"][bail]), print_bail_print_number=bail, print_bail_received_ns=int(s["time"][bail]),`; placed under the prefix by `lows` 501 `            f.update({f"{prefix}_{name}": value for name, value in came(s, r, ways, sd, low, p, level).items()})`.
READS: `q`; `_first` (`swing_bails.py`, not read); `s["position"]`, `s["time"]`.
LATER THAN ITS OWN ROW: 371 (the first print after the start below the level: a later print, or none to the trade day's end). Check 502 `checks.need(f["at_the_low_print_bail_print_number"] == (broke if broke < n else None), "the low's print bail is not its first break")` reads the at_the_low value against the first break (`broke`, 454).
KNOWN-AT WORD: `root/swing_lows.py:217` `("print_bail_print_number", "its number among the trade day's prints", AT_ITS_TICK),`; AT_ITS_TICK at 118: "at its own tick where it came; that it did NOT come is known only at the trade day's end".

#### Other lows columns that read later rows (named in the brief's list only where listed above; these are the rest of the lows statements that do read later rows, for the caller)
- `lows_this_way_in_the_event` and `lows_on_this_level`: `root/swing_lows.py:504-505` `for f in out:` / `f["lows_this_way_in_the_event"], f["lows_on_this_level"] = in_event[f["_event"]], touches[f["_level"]]`: whole-trade-day final counts, set after the loop (LATER). Known: `root/swing_lows.py:139` AT_THE_EVENT_END; `root/swing_lows.py:144` A_KEY.
- `level_size_printed_in_the_event`, `event_end_*`, `settled_*`, `level_at_the_event_end`, `level_size_at_the_event_end`, `level_orders_at_the_event_end`: 449-465 read the low's own event end `last = int(ends[e])` (450): LATER (the event's end); 455 `inside = broke < n and int(row[broke]) <= last` reads the first break's row (LATER).
- `next_print_position_on_tape`, `before_the_next_print_*`, `own_quote_steps_before_the_next_print`, `level_*_before_the_next_print`: 467-475 read `trade_rows[t]` (the next print) and `ends[nxt]` (LATER). Known: `root/swing_lows.py:178-186` AT_THE_NEXT_PRINT (111-112).
- `level_first`/`place_in_the_event`/`exchange_event`: 429 and 436: own row and running counts (no later read).
- `print_stood`, `own_quote_size_before_the_print`, `other_quote_size_before_the_print`, `level_size_before_the_print`, `level_orders_before_the_print`: 439-447 read the print's own row `i = int(row[k])` (none later).
- `seconds_since_the_trade_day_opened`, `seconds_left_in_the_trade_day`: 427 use `opens` and `closes` (trade-day bounds from `trade_day_bounds`, 740; a calendar figure, not a row).

### families (the second table: `research-swing-lows-candidates-<day>.parquet`)
MADE AT: `root/swing_lows.py:509-566` (called by `run` at 745).
THE STATEMENTS:
- 512 `    place = {int(p): i for i, p in enumerate(s["position"])}`
- 513 `    steps = np.round(s["price"] * PS.STEPS_PER_DOLLAR).astype(np.int64)`
- 514 `    first_of_stay = PS.stays(steps)[0]`
- 515 `    nearest = {sd: SC._nearest(sd * steps) for sd in (1, -1)}`
- 516 `    low_of_print = {(f["print_number"], f["direction"]): f["low_line"] for f in made}`
- 518-521 `def row_event(position):` / `i = int(np.searchsorted(r["position"], position))` / `checks.need(i < len(r["position"]) and int(r["position"][i]) == position, "the row that stood at a candidate is not a stored row of the trade day")` / `return int(r["event"][i])`
- 522-523 (quoted under WHAT MAKES A PRINT A LOW)
- 524 `    out, on_level, on_break = [], {}, {}`
- 525 `    for number in range(len(step3["candidate"])):`
- 526 `        direction = step3["direction"][number]`
- 527 `        sd = PS.WAYS[direction]`
- 528 `        q = sd * steps`
- 529 `        low_at = place[step3["low_position_on_tape"][number]]`
- 530 `        low = int(q[low_at])`
- 531 `        root = low_at`
- 532-533 `        while nearest[sd][0][root] >= 0 and q[nearest[sd][0][root]] == low:` / `            root = int(nearest[sd][0][root])`
- 534 `        broke = int(nearest[sd][1][low_at])`
- 535 `        first = int(first_of_stay[np.searchsorted(first_of_stay, low_at, "right") - 1])       # the first print of the low's own stay at its price`
- 536 `        f = {name: step3[name][number] for name in ("candidate", "direction", "line", "hump", "print_position_on_tape", "low_price",`
- 537 `                                                    "low_position_on_tape", "steps_from_the_low")}`
- 538-539 `checks.need(int(round(f["low_price"] * PS.STEPS_PER_DOLLAR)) == sd * low and place[f["print_position_on_tape"]] >= low_at and broke > place[f["print_position_on_tape"]], "a candidate of step 3's table does not stand on its low")`
- 540 `        f.update(trade_day=day, candidate_line=number, low_line=low_of_print.get((first, direction)), why_no_low_line=None,`
- 541 `                 level_first_position_on_tape=int(s["position"][root]),`
- 542 `                 print_break_position_on_tape=int(s["position"][broke]) if broke < len(steps) else None,`
- 543 `                 exchange_event=row_event(step3["row_position_on_tape"][number]), _level=(direction, root),`
- 544 `                 _break=(direction, broke) if broke < len(steps) else None)`
- 545-546 `        if f["low_line"] is None:` / `            f["why_no_low_line"] = NO_LOW_OPENING if first == 0 else NO_LOW`
- 547-549 (quoted under WHAT MAKES A PRINT A LOW)
- 550 `        on_level[f["_level"]] = on_level.get(f["_level"], 0) + 1`
- 551-552 `        if f["_break"] is not None:` / `            on_break[f["_break"]] = on_break.get(f["_break"], 0) + 1`
- 553 `        out.append(f)`
- 554 `    came_over = {}`
- 555-557 `    for f in out:` / `        f["candidates_on_this_level"], broke = on_level[f.pop("_level")], f.pop("_break")` / `        f["candidates_on_this_break"] = None if broke is None else on_break[broke]`
- 558-559 `        if f["candidate"] == SC.KINDS[1] and f["low_line"] is not None:` / `            came_over.setdefault(f["low_line"], []).append(f)`
- 560-565 `    for f in made:` / `        mine = came_over.get(f["low_line"], [])` / `        furthest = max(mine, key=lambda c: (c["steps_from_the_low"], -c["candidate_line"]), default=None)` / `        far = furthest is not None and furthest["steps_from_the_low"] > 0` / `        f.update(lines_came_over_on_this_low=len(mine), furthest_entry_steps_from_the_low=furthest["steps_from_the_low"] if far else 0,` / `                 furthest_entry_candidate_line=furthest["candidate_line"] if far else f["low_line"])`
- 566 `    return out`

Columns of the second file (FAMILY_NAMES, `root/swing_lows.py:245-269`), each with what fills it, the read, the later-than-row, and its known-at word:
- trade_day: 540 `trade_day=day`. Later: none. Known: 246 AT_THE_ENTRY.
- candidate_line: 540 `candidate_line=number` (the index in step 3's table). Later: none in the statement. Known: 247 A_KEY.
- candidate, direction, line, hump, print_position_on_tape, low_price, low_position_on_tape, steps_from_the_low: 536-537 read step 3's own columns of the same name (the step-3 table is read whole at `step_3`, 727). Later: none in 536-537; step 3's own known-at is in `swing_candidates.py` (not read). Known: 248-255 AT_THE_ENTRY.
- low_line: 540 `low_of_print.get((first, direction))` from 516 (built over the whole `made`) and 535 `first` (a whole-array `np.searchsorted(first_of_stay, low_at, "right")`). Later: 516 and 535 are whole-table; the key found is an earlier print. Known: 256-258 AT_THE_ENTRY.
- why_no_low_line: 545-546 (`NO_LOW_OPENING`, `NO_LOW`). Later: uses `first` (535). Known: 259 AT_THE_ENTRY.
- level_first_position_on_tape: 531-533 walk back over `nearest[sd][0]` (earlier prints) and 541 `s["position"][root]`. Later: none found in the walk (backward). Known: 260 AT_THE_ENTRY.
- candidates_on_this_level: 550 accumulates over every candidate of the loop; 556 `on_level[f.pop("_level")]` after the loop. Later: whole table. Known: 261 A_KEY.
- print_break_position_on_tape: 534 `broke = int(nearest[sd][1][low_at])` (the first later print below the low, from `SC._nearest`) and 542. Later: 534 (a later print: the first break). Known: 262-263 AT_ITS_TICK.
- candidates_on_this_break: 551-552 and 557. Later: whole table count after the loop. Known: 264-265 A_KEY.
- exchange_event: 543 `row_event(step3["row_position_on_tape"][number])`; 518-521 search the whole `r["position"]` (lands on the candidate's own row) and read `r["event"][i]`. Later: 519 whole-table search (own row). Known: 266-267 AT_THE_ENTRY.
- ALSO WRITTEN INTO THE LOWS TABLE (not the second file): lines_came_over_on_this_low, furthest_entry_steps_from_the_low, furthest_entry_candidate_line at 564-565; built from the whole gather at 558-559 and 561-562. LATER: whole-table over every candidate (the candidates are later prints than their lows). Known: `root/swing_lows.py:145-149` A_KEY.

### step_3
MADE AT: `root/swing_lows.py:726-727`.
THE STATEMENTS: 726 `def step_3(rows_folder: Path, day: str) -> dict:`; 727 `    return LR.table(rows_folder / "afterwards" / "swing-candidates" / f"research-swing-candidates-{day}.parquet", STEP_3_COLUMNS)`.
READS: the file in the INPUTS list above; the columns used later in this file: candidate, direction, line, hump, print_position_on_tape, low_price, low_position_on_tape, steps_from_the_low (536-537), direction and low_position_on_tape (526, 529), low_price and print_position_on_tape (538), row_position_on_tape (543), seconds_fell, line20_stands, line60_stands (`run` 746; `counts_of` 665, 669). Loaded but not read in these lines: began_received_ns, began_by.
LATER THAN ITS OWN ROW: none found in 726-727. The whole table is taken at once (every candidate of the day), and `run` 746 takes `step3[name][:len(made)]` for the three pieces, whole.
KNOWN-AT WORD: none said in these lines (STEP_3_COLUMNS, `root/swing_lows.py:90-91`, carries no known-at word).

### SETS, STARTS, START_WORDS, NO_LOW, NO_LOW_OPENING (constants)
- SETS, `root/swing_lows.py:97-99`: `SETS = (("at_the_low", "at_the_low", "under the low"), ("above", "above", "under the low"),` / `        ("higher_under_the_low", "higher", "under the first low"), ("higher_under_the_higher_low", "higher", "under the higher low"),` / `        ("back", "back", "under the deepest print of the stay below the low"))`. Used at 240-242 (column names), 499 is via `sets` not SETS; 677 (`counts_of`), 778 (receipt).
- STARTS, `root/swing_lows.py:96`: `STARTS = ("above", "higher", "back")`. Used at 239-240 and 479.
- START_WORDS, `root/swing_lows.py:100-105`: `START_WORDS = dict(` / `    at_the_low="AT THE LOW: the low's own print",` / `    above="ABOVE: the first print above the low, before the low broke",` / `    higher="HIGHER: a higher low (a print above the low, a dip below the highest print so far whose lowest print stayed above the "` / `           "low, then a print above that highest print: the start is that print), before the low broke",` / `    back="BACK: back over after a break (the low broke, and price printed back at or above the low: the start is that print)")`. Used at 239, 241, 775.
- NO_LOW, `root/swing_lows.py:106`: `NO_LOW = "price came up into the low the line came out of: no lower print made it, so no line of this table is its low"`. Used at 259 (text) and 546.
- NO_LOW_OPENING, `root/swing_lows.py:107`: `NO_LOW_OPENING = "its low is the trade day's opening stay: no print stood before it, so no line of this table is its low"`. Used at 259 and 546.
- No LATER or KNOWN-AT statements for these constants (they are words); the known-at words of the columns they name are at `root/swing_lows.py:109-121` (AT_THE_ENTRY, AT_THE_EVENT_END, AT_THE_NEXT_PRINT, AT_THE_START, AT_THE_START_SETTLED, AT_ITS_TICK, AT_ITS_EVENT_END, AFTERWARDS, A_KEY).

(D) NAMED THINGS NOT FOUND, in lines 1-814: none of the named things is missing. Not found as a swing list of `price_swings` read anywhere in lines 1-814: no variable or call named as a swing list. The only `price_swings` reads are `PS.stays` (`root/swing_lows.py:514`), `PS.WAYS` (527; also 611 and 634, not named), `PS.STEPS_PER_DOLLAR` (87, 314, 459-460, 513, 538), `PS.refuse_the_test_day` (734), `parse_trade_day` (79, 733), `NS_PER_SECOND` (79, 427). Not found: any statement in the named things that says when `SC.new_prices` picks a print as a low (the rule is delegated to `swing_candidates.py` at 416).

(E) OTHER PROGRAMS CALLED in the making of a named thing (`module.function`, calling line):
- `tape.stored_row_files`: `root/swing_lows.py:278` (stored_rows)
- `tape.rows_for_calculations`: `root/swing_lows.py:280` (stored_rows)
- `SC._nearest` (swing_candidates): `root/swing_lows.py:328` (by_way), `515` (families)
- `SC.new_prices` (swing_candidates): `root/swing_lows.py:416` (lows)
- `SC.KINDS` (swing_candidates): `root/swing_lows.py:522`, `523`, `558` (families)
- `PS.stays` (price_swings): `root/swing_lows.py:514` (families)
- `PS.WAYS` (price_swings): `root/swing_lows.py:527` (families)
- `PS.STEPS_PER_DOLLAR` (price_swings): `root/swing_lows.py:314` (by_way), `513` (families), `538` (families), `459-460` (lows)
- `_first` (swing_bails): `root/swing_lows.py:359` (the_starts), `371` and `385` (came)
- `LR.table` (leg_renders): `root/swing_lows.py:727` (step_3)
- `LR.stored` (leg_renders): `root/swing_lows.py:739` (run; not a named thing)
- `LR.PRICE_UNIT` (leg_renders): `root/swing_lows.py:87` (STEP_UNIT, used by stored_rows at 292-293)
- `trade_day_bounds` (trade_renders): `root/swing_lows.py:740` (run; feeds lows 427)
- `checks.need`: `root/swing_lows.py:282, 288, 292` (stored_rows); `301` (held); `317, 320` (by_way); `470, 502` (lows); `520, 522, 538, 548` (families)
- In-file calls among named things: `held` (296), `by_way` (411), `the_starts` (477), `came` (501), `_line_at` (457, 471), `_whole` (406, 445-447), `SC.new_prices` (416), `families` (745), `step_3` (743), `lows` (744), `stored_rows` (742), `counts_of` (747; not named).

(F) GAPS:
- Read in full, but not traced as named things (not assigned as named): `_went` (`root/swing_lows.py:569-573`), `_readings` (576-600), `_record` (603-619), `thirds` (622-626), `counts_of` (629-679), `HOW_THE_COUNTS_ARE_NAMED` (682-723), `run` (730-800; its statements at 733-798 read as called), `main` (803-814). Several of these read later rows over whole groups (for example `_readings` 584-600 and `counts_of` 665-678); they are not traced here.
- Not read (other programs, not assigned): `swing_candidates.py` (`new_prices`, `_nearest`, `KINDS`, `STANDS`), `price_swings.py` (`stays`, `WAYS`, `STEPS_PER_DOLLAR`, `refuse_the_test_day`, `parse_trade_day`, `NS_PER_SECOND`), `swing_bails.py` (`_first`), `leg_renders.py` (`stored`, `table`, `PRICE_UNIT`), `tape.py` (`stored_row_files`, `rows_for_calculations`), `trade_renders.py` (`trade_day_bounds`), `checks.py` (`need`). Whether `SC.new_prices`, `SC._nearest`, `PS.stays` and `_first` read a later row is NOT known from these lines.
- Step 3's known-at word and the step-3 program (`swing_candidates.py`) were not read.
- Not opened: no daily file, no parquet, no `architect-options-20261226` folder; no program run.
