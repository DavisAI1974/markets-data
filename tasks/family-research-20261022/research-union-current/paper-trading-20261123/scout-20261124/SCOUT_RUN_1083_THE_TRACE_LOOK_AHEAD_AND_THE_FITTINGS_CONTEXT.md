# Scout run 1083 (Haiku; 2026-12-27 UTC, fiftieth session): the trace of what the 42 pieces of the 86 stacks need, the lower programs (after scout runs 1077 to 1080): root/look_ahead.py, lines 1 to 350 and 739 to 770, and root/swing_fitting.py, lines 100 to 470: its hand-back, word for word

# Scout run 1083: hand-back

(A) LINES READ
- root/look_ahead.py lines 1 to 350: one Read (offset 1, limit 350), complete, not cut.
- root/look_ahead.py lines 739 to 770: one Read (offset 739, limit 32), complete, not cut.
- root/swing_fitting.py lines 100 to 350: one Read (offset 100, limit 251), complete, not cut.
- root/swing_fitting.py lines 351 to 470: one Read (offset 351, limit 120), complete, not cut.
- All assigned lines are covered. Copies read: /home/user/out/s50/programs/root/look_ahead.py and /home/user/out/s50/programs/root/swing_fitting.py. Nothing under /home/user/Markets was read. No parquet, packed file or architect-options folder was opened. No program was run. Trade days 2023-10-18 and 2023-10-16 were not opened.
- Also read, as the brief directs: the common head.md and the table WHAT_THE_42_PIECES_READ_20261227.md.

(B) INPUTS OPENED (statements in the assigned lines that open or take a stored file or table)
- root/look_ahead.py:132 `table = pa.concat_tables([pq.read_table(p, columns=WALK_COLUMNS) for p in tape.stored_row_files(rows_folder, trade_day)])`. Files: the trade day's stored row files from `tape.stored_row_files` (name pattern in tape.py, not read). Columns: WALK_COLUMNS (lines 99-102), 21 names: position_on_tape, received_time_ns, exchange_event, ends_exchange_event, action, side, price, best_bid, best_ask, best_bid_size, best_ask_size, bid_total_size, ask_total_size, bid_levels, ask_levels, touched_price, touched_line_size_before, touched_line_size_after, left_price, left_line_size_before, left_line_size_after.
- root/look_ahead.py:134 `gated = np.fromiter((p for p, _ in tape.rows_for_calculations(rows_folder, trade_day, [])), np.int64)`. The stored rows through the calculation gate of root/tape.py (not read). Takes the position of each row passed.
- root/look_ahead.py:226 `files = sorted(Path(rows_folder).glob(f"book-pictures-{trade_day:%Y%m%d}-part*.parquet"))`. Book-picture files in the daily-files folder.
- root/look_ahead.py:230 `f = pq.ParquetFile(path)`; 232 `t = f.read_row_group(g, columns=["picture_position", "why", "side", "price", "size"])`.
- root/look_ahead.py:279 `trades = LR.table(folder / f"crypto-ng-tick-tape-trades-{day}.parquet", ["position_on_tape", "received_time_ns", "side", "size", "price"])`, where folder is `rows_folder / "crypto-ng-tick"` (278) and day is the YYYYMMDD string (run, 763).
- root/look_ahead.py:290 `(file_60, seconds_60), (file_20, seconds_20) = LR.LINES["dipole"], LR.LINES["exhaustion"]`. The stored line files and their spans are taken from leg_renders (not read here).
- root/look_ahead.py:301 `stored = LR.table(folder / f"{file}-{day}.parquet", ["moment_received_ns", "bought", "sold", "nothing_traded"])`. Runs only when upto is None (line 300). Used only for the check at 302-306.
- root/swing_fitting.py:372 `t = LR.table(rows_folder / "crypto-ng-tick" / f"crypto-ng-tick-tape-trades-{day}.parquet", ["position_on_tape", "side", "size"])`. This is `tape_sides`.
- No direct stored-file open in look_ahead.py 739-770. `run` (760-767) calls make; `write` (770) is only its header line here.

(C) NAMED THINGS

### the_book (root/look_ahead.py:122-212)
MADE AT: root/look_ahead.py:122-212, `def the_book(rows_folder: Path, trade_day, upto=None) -> dict`. Called from make (742). Helpers: `_whole` (117-119), nested `put` (158-168), `_stands` (213-220), `_seat` (223-248).
THE STATEMENTS that assign (verbatim):
- 130 `import pyarrow as pa`; 131 `import pyarrow.parquet as pq`
- 132 `    table = pa.concat_tables([pq.read_table(p, columns=WALK_COLUMNS) for p in tape.stored_row_files(rows_folder, trade_day)])`
- 133 `    position = table.column("position_on_tape").to_numpy().astype(np.int64)`
- 134 `    gated = np.fromiter((p for p, _ in tape.rows_for_calculations(rows_folder, trade_day, [])), np.int64)`
- 136 `        table = table.slice(0, int(np.searchsorted(position, upto, "right")))`
- 137 `        position, gated = position[:table.num_rows], gated[gated <= upto]`
- 138 `    n = table.num_rows`
- 139 `    keep = np.isin(position, gated)`
- 141 `    action, side = table.column("action").to_pylist(), table.column("side").to_pylist()`
- 142 `    ends = np.array(table.column("ends_exchange_event").to_pylist(), bool)`
- 143 `    col = {name: _whole(table, name) for name in WALK_COLUMNS[6:]}`
- 144 `    touched, before, after = col["touched_price"].tolist(), col["touched_line_size_before"].tolist(), col["touched_line_size_after"].tolist()`
- 145 `    left, left_before, left_after = col["left_price"].tolist(), col["left_line_size_before"].tolist(), col["left_line_size_after"].tolist()`
- 146 `    best = (col["best_bid"].tolist(), col["best_ask"].tolist())`
- 147 `    best_size = (col["best_bid_size"].tolist(), col["best_ask_size"].tolist())`
- 148 `    totals = (col["bid_total_size"].tolist(), col["ask_total_size"].tolist())`
- 149 `    levels = (col["bid_levels"].tolist(), col["ask_levels"].tolist())`
- 150 `    lines, prices, total = ({}, {}), ([], []), [0, 0]`
- 151 `    seated = None`
- 153 `        _seat(rows_folder, trade_day, int(position[0]), lines, prices, total)`
- 154 `        seated = "after" if _stands(lines, prices, total, 0, best, best_size, totals, levels) else "before"`
- 155 `    depth = np.zeros((2, len(LEVELS), n), np.int64)`
- 156 `    ends_list, deepest = ends.tolist(), LEVELS[-1]`
- 158-168 nested `put(s, price, was, now, at)`: `held = lines[s].get(price, 0)`; `checks.need(held == was, ...)`; `if now:` / `if not held:` / `bisect.insort(prices[s], price)` / `lines[s][price] = now`; `elif held:` / `del lines[s][price]` / `prices[s].pop(bisect.bisect_left(prices[s], price))`; `total[s] += now - held`
- 170 `    for i in range(n):`
- 171-172 `if action[i] == CLEAR:` / `lines[0].clear(); lines[1].clear(); prices[0].clear(); prices[1].clear(); total[0] = total[1] = 0`
- 173-178 `elif touched[i] != NO and not (i == 0 and seated == "after"):` / `if side[i] in (BUY, SELL):` / `s = 0 if side[i] == BUY else 1` / `put(s, touched[i], before[i], after[i], int(position[i]))` / `if left[i] != NO:` / `put(s, left[i], left_before[i], left_after[i], int(position[i]))`
- 179-181 `else:` / `checks.need(before[i] == after[i] and left[i] == NO and before[i] in (lines[0].get(touched[i], 0), lines[1].get(touched[i], 0)), ...)`
- 182-183 `checks.need(_stands(lines, prices, total, i, best, best_size, totals, levels), ...)`
- 184-194 `if ends_list[i]:` / `for s in (0, 1):` / `top = prices[s][:-deepest - 1:-1] if s == 0 else prices[s][:deepest]` / `running, k = 0, 0` / `for j, price in enumerate(top):` / `running += lines[s][price]` / `if j + 1 == LEVELS[k]:` / `depth[s, k, i] = running` / `k += 1` / `for k in range(k, len(LEVELS)):` / `depth[s, k, i] = running`
- 195-198 `r = dict(position=position[keep], received=table.column("received_time_ns").to_numpy()[keep].astype(np.int64), event=table.column("exchange_event").to_numpy()[keep].astype(np.int64), ends=ends[keep], trade=np.array([a == TRADE for a in action], bool)[keep], rows_walked=n, rows_outside_the_trade_day=int(n - keep.sum()), seated="the files begin at a cleared book" if seated is None else f"from the stored picture of the first written row (the book {seated} that row's own change)")`
- 202-205 `for name in ("price", "best_bid", "best_ask"):` / `there = (col[name][keep] != NO) & (r["trade"] if name == "price" else True)` / `r[name] = np.where(there, col[name][keep] // STEP_UNIT, np.nan).astype(float)`
- 206-207 `for name in ("best_bid_size", "best_ask_size", "bid_total_size", "ask_total_size", "bid_levels", "ask_levels"):` / `r[name] = col[name][keep]`
- 208 `    r["end_rows"] = np.flatnonzero(r["ends"])`
- 209 `    r["depth"] = depth[:, :, keep][:, :, r["end_rows"]]`
- 210 `    return r`
READS: the table's columns (WALK_COLUMNS, 132); `tape.stored_row_files` (132); `tape.rows_for_calculations` (134); `_whole` (143); `_seat` (153); `_stands` (154, 182); `LEVELS` (155, 156); `STEP_UNIT` (204-205); `NO`, `CLEAR`, `BUY`, `SELL`, `TRADE` (constants 89, 103); the walk's own state `lines`, `prices`, `total`; `checks.need` (140, 160, 180, 182, 199, 201, 204).
LATER THAN ITS OWN ROW: none found in the walk body, lines 170 to 194 (each statement reads row i, or the walk state built from rows up to i). Whole-table at once, found in lines 132 to 209:
- 132 the whole trade day's stored rows are loaded into one table before the walk.
- 133 `position` is a whole array; 134 `gated` is the whole trade day's gate list; 139 `keep = np.isin(position, gated)` is a whole-table membership test.
- 136-137 (only when upto is given) `np.searchsorted(position, upto, "right")` over the whole position array cuts the table; 137 `gated[gated <= upto]`.
- 141-149 whole columns converted with `.to_pylist()` / `.tolist()` at once.
- 202-205 and 206-207 whole columns indexed by `keep`.
- 208 `r["end_rows"] = np.flatnonzero(r["ends"])` (whole array index); 209 `depth[:, :, keep][:, :, r["end_rows"]]` (whole array selection).
- Checks that read the next row (checks only, not values): 199 `checks.need(bool(np.all(np.diff(r["position"]) > 0)) and bool(np.all(np.diff(r["received"]) >= 0)), "the stored rows are not in tape order")`; 200 `checks.need(np.array_equal(r["ends"], np.r_[r["event"][1:] != r["event"][:-1], True]), ...)` (reads row i+1's exchange_event to check row i's end flag).
KNOWN-AT WORD: none said on the_book itself. Docstring 123-124: "Every stored row of the trade day's files is walked once (the rows outside the trade day only seat the book: nothing is calculated on them)." Module 51-53: "WHEN A COLUMN IS KNOWN is on every column of the receipt. The tables lie in `afterwards/` and are never handed to a decider as they are. The rows outside the trade day are read for ONE thing, seating the order book; nothing is calculated on them."

### upto (inside the_book, the cut)
MADE AT: root/look_ahead.py:135-137 (a parameter of the_book, line 122).
THE STATEMENTS: 135 `    if upto is not None:`; 136 `        table = table.slice(0, int(np.searchsorted(position, upto, "right")))`; 137 `        position, gated = position[:table.num_rows], gated[gated <= upto]`.
READS: `position` (133), `gated` (134).
LATER THAN ITS OWN ROW: 136 is a searchsorted over the whole position array (a cut at the place given by `upto`). It cuts the table; it does not read a value of a later row into a row's value. Docstring 128-129: "`upto` (a place on the tape, the last row of an exchange event) cuts the tape there: the check's own use." In production upto is None (run 763-767 and make 742 pass none).
KNOWN-AT WORD: docstring 128-129 quoted above.

### the keys the_book returns (r dict)
Keys, each with its source: position (195, from `position[keep]`); received (195); event (196); ends (196); trade (197); rows_walked (197, n); rows_outside_the_trade_day (197); seated (198, a text); price (202-205, float steps, NaN where not a trade); best_bid (202-205, float steps, NaN where empty); best_ask (202-205, float steps, NaN where empty); best_bid_size (207); best_ask_size (207); bid_total_size (207); ask_total_size (207); bid_levels (207); ask_levels (207); end_rows (208); depth (209, array shape (2, 5, end rows): side, then LEVELS index).

### _stands (root/look_ahead.py:213-220)
MADE AT: root/look_ahead.py:213-220, `def _stands(lines, prices, total, i, best, best_size, totals, levels) -> bool`. Returns True or False (a check of the walked book at row i).
THE STATEMENTS: 214 `    for s in (0, 1):`; 215 `        if total[s] != totals[s][i] or len(prices[s]) != levels[s][i]:`; 216 `            return False`; 217 `        top = (prices[s][-1] if s == 0 else prices[s][0]) if prices[s] else NO`; 218 `        if top != best[s][i] or (top != NO and lines[s][top] != best_size[s][i]):`; 219 `            return False`; 220 `    return True`.
READS: `total`, `totals[s][i]`, `prices[s]`, `levels[s][i]`, `best[s][i]`, `lines[s][top]`, `best_size[s][i]` (the walk state and the row i's stored figures only).
LATER THAN ITS OWN ROW: none found in lines 213 to 220.
KNOWN-AT WORD: none said.

### _seat (root/look_ahead.py:223-248)
MADE AT: root/look_ahead.py:223-248, `def _seat(rows_folder: Path, trade_day, first_position: int, lines, prices, total) -> None`, called from the_book 153 with first_position = position[0]. Docstring 224: "The book as the stored picture of the first written row holds it: every order of the whole book, summed by line."
THE STATEMENTS: 225 `    import pyarrow.parquet as pq`; 226 `    files = sorted(Path(rows_folder).glob(f"book-pictures-{trade_day:%Y%m%d}-part*.parquet"))`; 227 `    checks.need(files, "the stored rows do not begin at a cleared book and no book picture is beside them")`; 228 `    found = False`; 229 `    for path in files:`; 230 `        f = pq.ParquetFile(path)`; 231 `        for g in range(f.metadata.num_row_groups):`; 232 `            t = f.read_row_group(g, columns=["picture_position", "why", "side", "price", "size"])`; 233 `            at = t.column("picture_position").to_numpy()`; 234 `            pick = np.flatnonzero((at == first_position) & (np.array(t.column("why").to_pylist(), object) == "first written row"))`; 235 `            if len(pick):`; 236 `                found = True`; 237 `                sides, price, size = t.column("side").to_pylist(), t.column("price").to_pylist(), t.column("size").to_pylist()`; 238 `                for k in pick.tolist():`; 239 `                    s = 0 if sides[k] == BUY else 1`; 240 `                    lines[s][price[k]] = lines[s].get(price[k], 0) + size[k]`; 241 `                    total[s] += size[k]`; 242 `            elif found or (len(at) and int(at[0]) > first_position):`; 243 `                break`; 244 `        if found:`; 245 `            break`; 246 `    checks.need(found, f"no stored picture of the first written row (position {first_position}) to seat the book from")`; 247 `    for s in (0, 1):`; 248 `        prices[s].extend(sorted(lines[s]))`.
READS: book-picture file rows (232-237): picture_position, why, side, price, size.
LATER THAN ITS OWN ROW: the seat reads the picture AT first_position (the first row of the table, row 0), not a later row. It searches the picture file's row groups in order, from the first, and stops at the match or at the first group whose first `picture_position` is past first_position: 242 `elif found or (len(at) and int(at[0]) > first_position):` reads a later picture's position only to stop. Whole-file search: 226-232 (the glob and all row groups until the stop).
KNOWN-AT WORD: none said. Line 224 docstring as quoted above.

### the_lines (root/look_ahead.py:272-313)
MADE AT: root/look_ahead.py:272-313, `def the_lines(rows_folder: Path, day: str, r: dict, closes: int, upto=None) -> dict`. Called from make (743). Returns dict with keys: line_20s, line_60s, flow_300s, prints. Each line key has: moment, position, side, turn, reads, value, quiet. prints has: position, received, steps.
THE STATEMENTS:
- 278 `    folder = rows_folder / "crypto-ng-tick"`
- 279 `    trades = LR.table(folder / f"crypto-ng-tick-tape-trades-{day}.parquet", ["position_on_tape", "received_time_ns", "side", "size", "price"])`
- 280 `    t_position, t_recv = np.array(trades["position_on_tape"], np.int64), np.array(trades["received_time_ns"], np.int64)`
- 281 `    side, size, price = np.array(trades["side"], object), np.array(trades["size"], np.int64), np.array(trades["price"], float)`
- 283 `        cut = t_position <= upto`
- 284 `        t_position, t_recv, side, size, price = t_position[cut], t_recv[cut], side[cut], size[cut], price[cut]`
- 286 `    sided = (side == BOUGHT) | (side == SOLD)`
- 287 `    s_recv, s_buy, s_size, s_position = t_recv[sided], side[sided] == BOUGHT, size[sided], t_position[sided]`
- 288 `    until = max(closes, int(r["received"][-1]) + 1) if upto is None else int(r["received"][-1]) + 1`
- 289 `    out = {}`
- 290 `    (file_60, seconds_60), (file_20, seconds_20) = LR.LINES["dipole"], LR.LINES["exhaustion"]      # the stored lines' own files and spans`
- 291 `    for name, file, seconds in (("line_20s", file_20, seconds_20), ("line_60s", file_60, seconds_60), ("flow_300s", None, FLOW_SECONDS)):`
- 292 `        span = seconds * NS_PER_SECOND`
- 293 `        made = reads_of_a_line(s_recv, s_buy, s_size, span, until)`
- 294 `        made = {key: np.asarray(made[key], np.int64) for key in ("moment", "trade", "bought", "sold")}`
- 295 `        flow, quiet = line_of_the_reads(made["bought"], made["sold"])`
- 296-299 `if file is None:` / `again = _counted_again(s_recv, s_buy, s_size, span, made)` / `checks.need(np.array_equal(again[0], made["bought"]) and np.array_equal(again[1], made["sold"]), "the flow over 300 seconds differs from its second count (running totals and two look-ups on the clock)")`
- 300-306 `elif upto is None:` / `stored = LR.table(folder / f"{file}-{day}.parquet", ["moment_received_ns", "bought", "sold", "nothing_traded"])` / `checks.need(np.array_equal(made["moment"], np.array(stored["moment_received_ns"], np.int64)) and np.array_equal(made["bought"], np.array(stored["bought"], np.int64)) and np.array_equal(made["sold"], np.array(stored["sold"], np.int64)) and np.array_equal(quiet, np.array(stored["nothing_traded"], bool)), f"the stored {file} is not what crypto_ng.tick makes from the stored tape trades")`
- 307-309 `out[name] = dict(moment=made["moment"], position=np.where(made["trade"] >= 0, s_position[np.maximum(made["trade"], 0)], NO) if len(s_position) else np.full(len(flow), NO), side=np.where(quiet, 0, np.sign(flow)).astype(np.int8), turn=_turn(flow, quiet), reads=int(len(flow)), value=flow, quiet=quiet)`
- 310 `    out["prints"] = dict(position=t_position, received=t_recv, steps=np.round(price * PS.STEPS_PER_DOLLAR).astype(np.int64))`
- 311 `    return out`
- Also 285 `checks.need(set(side.tolist()) <= {BOUGHT, SOLD, None}, "a stored tape trade names a side this program does not know")` and 298-299, 302-306 are checks.
READS: stored tape trades (279-281: position_on_tape, received_time_ns, side, size, price); `r["received"]` (288); `closes` (argument); `LR.LINES` (290); `FLOW_SECONDS` (82); `NS_PER_SECOND` (73, from price_swings); `reads_of_a_line` (68, crypto_ng.tick.reads); `line_of_the_reads` (68, crypto_ng.tick.line); `_counted_again` (314-322); `_turn` (259-269); `PS.STEPS_PER_DOLLAR` (310); stored line files (300-306, check only, upto None).
LATER THAN ITS OWN ROW (found in lines 272 to 313):
- 288 `until = max(closes, int(r["received"][-1]) + 1) if upto is None else int(r["received"][-1]) + 1`: the trade day's last row (or the trade day's close) bounds the timeline the reads run over, passed into 293. This is a trade day's end value, not a row's own value.
- 293 `made = reads_of_a_line(s_recv, s_buy, s_size, span, until)`: the whole trade day's sided trades are passed at once; the reads' internals are in crypto_ng.tick (not read, see F).
- 295 `flow, quiet = line_of_the_reads(made["bought"], made["sold"])`: whole arrays at once (other module).
- 297 `again = _counted_again(s_recv, s_buy, s_size, span, made)`: check only (298-299), reads the whole trades arrays (see _counted_again block below).
- 302-306: the whole stored file of the trade day is compared with the made lines (check only, upto None). The stored file is not used as the value.
- 307 `s_position[np.maximum(made["trade"], 0)]`: maps each read to the trade index that the reads function gave it; whether that index can ever be a later trade is inside crypto_ng.tick.reads (not read).
- 309 `turn=_turn(flow, quiet)`: see _turn below (reads earlier rows only).
KNOWN-AT WORD: none said on the_lines. Docstring 273-277: "The 20-second and the 60-second line are made again here from the stored tape trades and must equal the stored ones read for read: that shows the trades, their sides and the end of the reads are the stored lines' own before the 300-second span is trusted. On a cut tape (`upto`: the check's own use) the reads end at the cut's last tick and the stored lines, which were made on the whole trade day, are not compared here: the check compares them itself." Module 51-53 applies; module 76-77: PLACE = "afterwards/look-ahead/", WHY_PLACE = "what price did after a reading came over, and when a reading came with a move after it, are known only afterwards".

### _turn (root/look_ahead.py:259-269; called from the_lines 309)
MADE AT: root/look_ahead.py:259-269, `def _turn(value: np.ndarray, empty: np.ndarray) -> np.ndarray`.
THE STATEMENTS: 262 `    n = len(value)`; 263 `    moved = np.zeros(n, np.int8)`; 264 `    if n > 1:`; 265 `        both = ~empty[1:] & ~empty[:-1]`; 266 `        step = np.where(both, value[1:], 0.0) - np.where(both, value[:-1], 0.0)`; 267 `        moved[1:] = np.sign(step).astype(np.int8)`; 268 `    last = np.maximum.accumulate(np.where((moved != 0) | empty | np.r_[True, empty[:-1]], np.arange(n), 0))`; 269 `    return moved[last]`.
READS: value and empty (argument), each row k against row k-1 (266, 268).
LATER THAN ITS OWN ROW: none found in lines 259 to 269. 266 is a shift (row k less row k-1); 268 is a running maximum from the start, so each row carries the last earlier move. Nothing reads a row after its own.
KNOWN-AT WORD: docstring 260-261 "Which way the line last moved: +1 it rose, -1 it fell; carried while it stands still; 0 while it is empty and at the first read after an empty one."

### _counted_again (root/look_ahead.py:314-322; called from the_lines 297)
MADE AT: root/look_ahead.py:314-322.
THE STATEMENTS: 318 `    bought = np.r_[0, np.cumsum(np.where(is_buy, size, 0))]`; 319 `    sold = np.r_[0, np.cumsum(np.where(is_buy, 0, size))]`; 320 `    through = np.where(made["trade"] >= 0, made["trade"] + 1, np.searchsorted(received, made["moment"], "right"))`; 321 `    gone = np.searchsorted(received, made["moment"] - span, "right")`; 322 `    return bought[through] - bought[gone], sold[through] - sold[gone]`.
READS: the whole sided trades arrays (received, is_buy, size), the reads' `moment` and `trade` (made).
LATER THAN ITS OWN ROW: whole-array cumsum and a searchsorted over the whole received array (320-321). Searchsorted with side "right" at the read's own moment (and at moment minus span): it counts trades received at or before those moments. Used only as a check (298-299).
KNOWN-AT WORD: docstring 315-317: "A second count of the size bought and sold at every read, from running totals and two look-ups on the clock: at a trade's read every sided trade up to and including it, at a read of trades leaving every one received up to that moment; less, at both, every one received `span` or more before the read's moment."

### the_readings (root/look_ahead.py:325-345)
MADE AT: root/look_ahead.py:325-345, `def the_readings(r: dict, lines: dict) -> dict`. Called from make (744). Returns one dict per reading name in READINGS (12 names): each with moment, position, book, state, began.
THE STATEMENTS: 329 `    ends = r["end_rows"]`; 330 `    moment, position = r["received"][ends], r["position"][ends]`; 331 `    bid, ask = r["depth"][0], r["depth"][1]`; 332 `    there = ~np.isnan(r["best_bid"][ends]) & ~np.isnan(r["best_ask"][ends])`; 333 `    out = {}`; 334 `    for k, name in enumerate(BOOK_READINGS[:-1]):`; 335 `        out[name] = dict(moment=moment, position=position, book=True, state=np.where(there, np.sign(bid[k] - ask[k]), 0).astype(np.int8))`; 336 `    whole = np.sign(r["bid_total_size"][ends] - r["ask_total_size"][ends])`; 337 `    out[BOOK_READINGS[-1]] = dict(moment=moment, position=position, book=True, state=np.where(there, whole, 0).astype(np.int8))`; 338-339 `checks.need(np.array_equal(bid[0][there], r["best_bid_size"][ends][there]) and np.array_equal(ask[0][there], r["best_ask_size"][ends][there]), "the walked size at the best quote is not the stored one at an event's end")`; 340 `    for line in ("line_20s", "line_60s", "flow_300s"):`; 341 `        for part in ("side", "turn"):`; 342 `            out[f"{line}_{part}"] = dict(moment=lines[line]["moment"], position=lines[line]["position"], book=False, state=lines[line][part])`; 343 `    for name in READINGS:`; 344 `        out[name]["began"] = _runs(out[name]["state"])`; 345 `    return out`.
READS: r["end_rows"], r["received"], r["position"], r["depth"] (the_book 209), r["best_bid"], r["best_ask"], r["bid_total_size"], r["ask_total_size"], r["best_bid_size"], r["ask_best_size"] (the ask: r["best_ask_size"]), `lines` from the_lines (line_20s, line_60s, flow_300s: moment, position, side, turn), BOOK_READINGS (91), READINGS (93), `_runs` (253-256).
LATER THAN ITS OWN ROW: none found in lines 325 to 345 that reads a later row's value. Whole-array operations: 329-337 index whole arrays by end rows and take the sign per end row; 338-339 check only; 344 `_runs` (253-256: `change = np.r_[True, state[1:] != state[:-1]]` and `np.maximum.accumulate(np.where(change, np.arange(len(state)), 0))`) gives for each reading the start of its unbroken state, from earlier places only.
KNOWN-AT WORD: none said on the_readings. Docstring 326-328: "Every reading as a state that stands from one of its moments to the next: `moment` (received, nanoseconds), `state` (+1 up, -1 down, 0 no reading), `position` (its place on the tape, or none for a read of trades leaving), `book` (true: its moments are the exchange events' ends, in their order), `began` (where its unbroken state began)." Module 14: "THE BOOK, read at the settled quote only (the last row of an exchange event: the book after the whole event)". Constant 112 (AT_THE_READING = "at the reading's own moment: nothing of the tape later than it is in it"), used where not in the lines read.

### size_at_the_best_quote (a reading name, BOOK_READINGS[0], root/look_ahead.py:91; made at the_readings 334-335 with k = 0)
MADE AT: root/look_ahead.py:335 (k = 0 of the_readings, 325-345), reading depth made at the_book 184-194 (the level-1 running size, LEVELS[0] = 1).
THE STATEMENTS: 91 `BOOK_READINGS = (["size_at_the_best_quote"] + [f"size_of_the_best_{k}_levels" for k in LEVELS[1:]] + ["size_of_the_best_whole_book"])` (note: the file's text at 91 reads `["size_of_the_whole_book"]` as the final element, see the exact text in the block for BOOK_READINGS below); 335 `        out[name] = dict(moment=moment, position=position, book=True, state=np.where(there, np.sign(bid[k] - ask[k]), 0).astype(np.int8))`; depth stored at 191 `                        depth[s, k, i] = running` and 194 `                    depth[s, k, i] = running` (in the_book, with k = 0 for the best level).
Correction to the line above: the exact text of line 91 is `BOOK_READINGS = (["size_at_the_best_quote"] + [f"size_of_the_best_{k}_levels" for k in LEVELS[1:]] + ["size_of_the_whole_book"])`.
READS: `bid` = r["depth"][0] and `ask` = r["depth"][1] at index k = 0 (the best level's size); `there` (332).
VALUE: a state per end-of-event row: +1 where the best bid's size is larger than the best ask's size, -1 where smaller, 0 where equal or where either best quote is empty (`there` False). It is a side, not an amount. In swing_fitting it is turned into a word by `WITH[state * sd]` (swing_fitting 441-450).
LATER THAN ITS OWN ROW: none found in lines 334-335 and 184-194 (the level sums use the walk's current state at the end row i).
KNOWN-AT WORD: docstring 14-15 "THE BOOK, read at the settled quote only (the last row of an exchange event: the book after the whole event)"; constant 105-108 and 109 apply to moves (used outside the lines read).

### size_of_the_best_3_levels (a reading name, BOOK_READINGS[2]; made at root/look_ahead.py:335 with k = 2)
MADE AT: root/look_ahead.py:335 (k = 2, the_readings 325-345), reading depth[s, 2, i] made at the_book 184-194 (LEVELS[2] = 3).
THE STATEMENTS: the same as above, with k = 2: 335 `        out[name] = dict(moment=moment, position=position, book=True, state=np.where(there, np.sign(bid[k] - ask[k]), 0).astype(np.int8))`; depth 186-194 for k = 2 (the running size of the 3 best levels of a side, or all levels where a side has fewer: 193-194 `                for k in range(k, len(LEVELS)):` / `                    depth[s, k, i] = running`).
READS: bid[2] and ask[2] (the 3-level running sums of the bids and asks), `there` (332).
VALUE: a state per end-of-event row: +1 where the bid's 3-level size exceeds the ask's, -1 where less, 0 where equal or no quote. Side, not an amount.
LATER THAN ITS OWN ROW: none found in lines 334-335 and 184-194.
KNOWN-AT WORD: as for size_at_the_best_quote (docstring 14-17: "size_of_the_best_K_levels: K = 2, 3, 5, 10: the size of the K best price levels of the bids against the asks (all of a side's levels where it has fewer); no weighting, no mid price").

### BOOK_READINGS (root/look_ahead.py:91)
MADE AT: root/look_ahead.py:91, module constant.
THE STATEMENT (verbatim): `BOOK_READINGS = (["size_at_the_best_quote"] + [f"size_of_the_best_{k}_levels" for k in LEVELS[1:]] + ["size_of_the_whole_book"])`
READS: LEVELS (81). Its names: index 0 size_at_the_best_quote; 1 size_of_the_best_2_levels; 2 size_of_the_best_3_levels; 3 size_of_the_best_5_levels; 4 size_of_the_best_10_levels; 5 size_of_the_whole_book.
LATER: none found (module constant).
KNOWN-AT WORD: none said.

### LEVELS (root/look_ahead.py:81)
MADE AT: root/look_ahead.py:81, `LEVELS = (1, 2, 3, 5, 10)`, with the comment `# the best K price levels of a side, each its own reading`.
THE STATEMENT (verbatim): `LEVELS = (1, 2, 3, 5, 10)                              # the best K price levels of a side, each its own reading`
READS: nothing. Used at 155, 156, 190-194 (the_book) and 91.
LATER: none found.
KNOWN-AT WORD: none said.

### READINGS (root/look_ahead.py:93)
MADE AT: root/look_ahead.py:93.
THE STATEMENT (verbatim): `READINGS = BOOK_READINGS + LINE_READINGS`
READS: BOOK_READINGS (91), LINE_READINGS (92: `["line_20s_side", "line_20s_turn", "line_60s_side", "line_60s_turn", "flow_300s_side", "flow_300s_turn"]`).
LATER: none found (constant). Note: 6 + 6 = 12 readings (docstring line 434 of swing_fitting says "twelve").
KNOWN-AT WORD: none said.

### make (root/look_ahead.py:739-749)
MADE AT: root/look_ahead.py:739-749, `def make(day: str, rows_folder: Path, trade_day, upto=None) -> dict`.
THE STATEMENTS: 740 `    PS.refuse_the_test_day(trade_day)`; 741 `    opens, closes = trade_day_bounds(trade_day)`; 742 `    r = the_book(rows_folder, trade_day, upto)`; 743 `    lines = the_lines(rows_folder, day, r, closes, upto)`; 744 `    readings = the_readings(r, lines)`; 745 `    moves = the_moves(r, lines)`; 746 `    return dict(r=r, lines=lines, readings=readings, moves=moves, made=moves_table(day, moves, readings),`; 747 `                came=readings_table(day, moves, readings), opens=opens, closes=closes)`.
READS: the_book, the_lines, the_readings, the_moves (not read: lies at 351 onward), moves_table, readings_table (not read), trade_day_bounds, PS.refuse_the_test_day.
LATER THAN ITS OWN ROW: none found in lines 739 to 749 in its own statements. the_moves and the table makers lie outside the assigned lines (gap).
KNOWN-AT WORD: none said.

(The helpers `_arrow`, 750-757, and `run`, 760-767, are also in the 739-770 range and are not named; see F.)

### _look_ahead_columns (root/swing_fitting.py:154-163)
MADE AT: root/swing_fitting.py:154-163, `def _look_ahead_columns() -> list`. It makes declarations (name, description, known-at), not values. Used in CALL_OWN (280) and START_OWN (340).
THE STATEMENTS: 155 `    out = []`; 156 `    for name in LA.READINGS:`; 157-159 `        out += [(f"origin_{name}", f"THE LOOK-AHEAD (entry D-08), the reading `{name}` of root.look_ahead at the origin: " + "; ".join(repr(x) for x in WITH.values())` / `+ ". A book reading is the one at the origin's own settled quote; a line's is its last read made before the origin's nanosecond, "` / `"or at it and not after the origin on the tape (a turn stands since the line's direction last changed)", AT_THE_ORIGIN_KNOWN),`; 160 `                (f"origin_{name}_seconds", "how long it had stood so at the origin, seconds (from the first event's end or read of its unbroken state)", AT_THE_ORIGIN_KNOWN),`; 161 `                (f"origin_{name}_exchange_events", "the same in exchange events ended after that moment, up to and with the origin's", AT_THE_ORIGIN_KNOWN),`; 162 `                (f"origin_{name}_prints", "the same in prints received after that moment, up to the origin", AT_THE_ORIGIN_KNOWN)]`; 163 `    return out`.
Values are made in _look_ahead_at (433-463).
READS: LA.READINGS (156, the look_ahead module's READINGS, root/look_ahead.py:93); WITH (157, defined outside 100 to 470: gap).
Names produced for the two named readings: origin_size_at_the_best_quote, origin_size_at_the_best_quote_seconds, origin_size_at_the_best_quote_exchange_events, origin_size_at_the_best_quote_prints; origin_size_of_the_best_3_levels and its _seconds, _exchange_events, _prints.
LATER: none found in lines 154 to 163 (declaration only).
KNOWN-AT WORD: AT_THE_ORIGIN_KNOWN (swing_fitting:104): "at the origin (the last row of the tick's own exchange event): nothing of the tape later than that row is in it". The text at 158-159 quoted above.

### _look_ahead_at (root/swing_fitting.py:433-463)
MADE AT: root/swing_fitting.py:433-463, `def _look_ahead_at(C: dict, sd: int, origin: int) -> dict`. Docstring 434: "The twelve readings of root.look_ahead at an origin (a row that ends an exchange event), the trade's way counted up."
THE STATEMENTS: 435 `    look, r, s = C["look"], C["r"], C["s"]`; 436 `    recv, pos = int(r["received"][origin]), int(r["position"][origin])`; 437 `    settled = int(np.searchsorted(look["end_positions"], pos))`; 438 `    checks.need(settled < len(look["end_positions"]) and int(look["end_positions"][settled]) == pos, "an origin is not an exchange event's end of the look-ahead's rows")`; 439 `    prints_upto = int(np.searchsorted(s["position"], pos, "right"))`; 440 `    f = {}`; 441 `    for name in LA.READINGS:`; 442 `        g = look["readings"][name]`; 443-444 `        if g["book"]:` / `            i = settled`; 445-447 `        else:` / `            i = int(np.searchsorted(g["moment"], recv, "right")) - 1` / `            while i >= 0 and g["position"][i] != LA.NO and g["position"][i] > pos:       # a read made by a later trade of the same nanosecond` / `                i -= 1`; 448 (blank in source); 449 `        state = int(g["state"][i]) * sd if i >= 0 else 0`; 450 `        f[f"origin_{name}"] = WITH[state]`; 451-453 `if i < 0:` / `f.update({f"origin_{name}_seconds": None, f"origin_{name}_exchange_events": None, f"origin_{name}_prints": None})` / `continue`; 454 `        b = int(g["began"][i])`; 455 `        moment, place = int(g["moment"][b]), int(g["position"][b])`; 456-458 `if place != LA.NO:` / `events = settled + 1 - int(np.searchsorted(look["end_positions"], place, "right"))` / `prints = prints_upto - int(np.searchsorted(s["position"], place, "right"))`; 459-461 `else:` / `events = settled + 1 - int(np.searchsorted(look["end_received"], moment, "left"))` / `prints = prints_upto - int(np.searchsorted(C["at"], moment, "left"))`; 462 `        f.update({f"origin_{name}_seconds": (recv - moment) / NS_PER_SECOND, f"origin_{name}_exchange_events": events, f"origin_{name}_prints": prints})`; 463 `    return f`.
READS: C["look"], C["r"] (received, position), C["s"] (position), C["at"]; look["end_positions"], look["end_received"], look["readings"][name] (book, moment, position, state, began) (produced by look_ahead; the caller that builds `look` is outside 100 to 470); LA.READINGS, LA.NO; NS_PER_SECOND (name only).
VALUES: origin_<name> is a word from WITH[state] (WITH not defined in 100-470); origin_<name>_seconds is a number (seconds, float); origin_<name>_exchange_events is a whole number; origin_<name>_prints is a whole number. The state is the reading's state at the origin times sd (the trade's way: +1 up, -1 down).
LATER THAN ITS OWN ROW: 447 `            while i >= 0 and g["position"][i] != LA.NO and g["position"][i] > pos:` reads a reading's own tape position that is LATER than the origin (position greater than pos) and steps back past it, so that a read made by a later trade of the same nanosecond is excluded. 437 and 439 are whole-array searchsorted over end_positions and s["position"] (the origin's own place, to find the settled event and the prints up to the origin). 446 `i = int(np.searchsorted(g["moment"], recv, "right")) - 1` is a whole-array search for the last read at or before the origin's moment. 459-461 and 456-458 count from the began place (earlier) up to settled or prints_upto (the origin). Otherwise none found in lines 433 to 463.
KNOWN-AT WORD: AT_THE_ORIGIN_KNOWN (104), quoted above; 158-159 (in _look_ahead_columns) states the line's rule.

### _so_far (root/swing_fitting.py:418-430)
MADE AT: root/swing_fitting.py:418-430, `def _so_far(C: dict, sd: int, p: int, origin: int) -> dict`.
THE STATEMENTS: 419 `    w, at, r = C["ways"][sd], C["at"], C["r"]`; 420 `    when = int(r["received"][origin])`; 421 `    highs, prices = STR.lows_standing(C["ways"][-sd], p)`; 422-424 `    f = dict(seconds_since_the_trade_day_opened=(when - C["opens"]) / NS_PER_SECOND, later_extreme_so_far=None,` / `             seconds_since_the_low_so_far=None, seconds_since_the_high_so_far=None, start_earlier_highs_unbroken=highs,` / `             start_earlier_highs_unbroken_distinct_prices=prices, start_steps_from_the_trade_days_first_print=int(w["q"][p] - w["q"][0]))`; 425 `    a, b = int(w["low_at_before"][p]), int(w["high_at_before"][p])`; 426-427 `    if a >= 0:` / `        f.update(seconds_since_the_low_so_far=(when - int(at[a])) / NS_PER_SECOND, seconds_since_the_high_so_far=(when - int(at[b])) / NS_PER_SECOND)`; 428-429 `        if w["q"][a] != w["q"][b]:` / `            f["later_extreme_so_far"] = EXTREME[0] if a > b else EXTREME[1]`; 430 `    return f`.
READS: C["ways"][sd] (w: "q", "low_at_before", "high_at_before" set in context 388-398), C["at"], C["r"]["received"], C["opens"], STR.lows_standing (outside 100 to 470), C["ways"][-sd], EXTREME (outside), NS_PER_SECOND (name only).
KEYS of f: seconds_since_the_trade_day_opened (number), later_extreme_so_far (word 'the low' / 'the high' or empty), seconds_since_the_low_so_far, seconds_since_the_high_so_far (numbers or empty), start_earlier_highs_unbroken (from STR.lows_standing), start_earlier_highs_unbroken_distinct_prices (from STR.lows_standing), start_steps_from_the_trade_days_first_print (whole number).
LATER THAN ITS OWN ROW: none found in lines 418 to 430 in its own statements: w["q"][0] is the trade day's first print (earlier than p), w["low_at_before"][p] and w["high_at_before"][p] are the prints before p (built in context 388-398 as earlier-only values), at[a] and at[b] are earlier prints. Line 421 `STR.lows_standing(C["ways"][-sd], p)` is an outside call whose body is not read (F).
KNOWN-AT WORD: _so_far_columns docstring lines 167-168: "`at_the_start_print`: when a reading of the prints BEFORE the start print is known. On a start, at the start print's own tick; on a call, at the call's tick (a call made by trades leaving has its start print BEFORE the call: at that print's tick there is no call)." Declarations at 170-179 give the known-at of each column (AT_THE_ORIGIN_KNOWN, or AT_THE_START / AT_THE_CALLS_TICK for the start-print columns).

### context (root/swing_fitting.py:379-400)
MADE AT: root/swing_fitting.py:379-400, `def context(day: str, s: dict, r: dict, e20: np.ndarray, d60: np.ndarray, lows: dict, humps: dict, step3: dict, kin: dict, sides: tuple, look: dict, opens: int, closes: int) -> dict`.
THE STATEMENTS: 382 `    ways = STR.prepared(s, r, e20, d60, lows)`; 383 `    for sd in (1, -1):`; 384 `        w = ways[sd]`; 385 `        w["against60"], w["against20"] = np.flatnonzero(w["s60"] == -1), np.flatnonzero(w["s20"] == -1)`; 386 `        w["with20"] = np.flatnonzero(w["s20"] == 1)`; 387 `        q, n = w["q"].tolist(), len(w["q"])`; 388 `        low_at, high_at = np.full(n, -1, np.int64), np.full(n, -1, np.int64)     # for each print: the last print BEFORE it at the lowest (highest) price so far`; 389 `        lo = hi = None`; 390 `        a = b = -1`; 391 `        for k in range(n):`; 392 `            low_at[k], high_at[k] = a, b`; 393 `            v = q[k]`; 394-395 `            if lo is None or v <= lo:` / `                lo, a = v, k`; 396-397 `            if hi is None or v >= hi:` / `                hi, b = v, k`; 398 `        w["low_at_before"], w["high_at_before"] = low_at, high_at`; 399-400 `    return dict(day=day, s=s, r=r, e20=e20, d60=d60, lows=lows, humps=humps, step3=step3, kin=kin, sign=sides[0], size=sides[1], look=look,` / `                ways=ways, opens=opens, closes=closes, at=s["time"].astype(np.int64))`.
KEYS of the returned dict (16), and where each comes from: day (argument, 379); s (argument); r (argument); e20 (argument); d60 (argument); lows (argument); humps (argument, passed through, not read in the body); step3 (argument, passed through, not read in the body); kin (argument, passed through, not read in the body); sign (sides[0], the tape_sides result, 399); size (sides[1], tape_sides result, 399); look (argument); ways (STR.prepared at 382, then given keys in the loop 384-398); opens (argument); closes (argument); at (s["time"] as int64, 400).
Keys added to each ways[sd] dict (inner, not the returned dict): against60 (385), against20 (385), with20 (386), low_at_before (398), high_at_before (398).
READS: s["time"], s, r, e20, d60, lows (to STR.prepared), w["s60"], w["s20"], w["q"] (STR.prepared's output, not read).
LATER THAN ITS OWN ROW: 385-386 whole-array flatnonzero over the whole trade day's w["s60"] / w["s20"] (lists of all prints of the trade day with the value; a whole-trade-day set at once). 382 STR.prepared is given the whole trade day arrays; its body is not read (F). 387-398 is a forward loop: 392 `low_at[k], high_at[k] = a, b` stores the value of a and b before they are updated at 394-397, so each print reads only earlier prints. None found in 387 to 398 that reads a later print.
KNOWN-AT WORD: none said on context itself. Docstring 381: "Everything the two tables read, from the tape as handed (the check hands a tape cut short at an event's end)."

### tape_sides (root/swing_fitting.py:370-376)
MADE AT: root/swing_fitting.py:370-376, `def tape_sides(rows_folder: Path, day: str, s: dict) -> tuple`. Docstring 371: "For every print: +1 bought, -1 sold, 0 no side (the tape's own mark, as the lines' formula reads it), and its size."
THE STATEMENTS: 372 `    t = LR.table(rows_folder / "crypto-ng-tick" / f"crypto-ng-tick-tape-trades-{day}.parquet", ["position_on_tape", "side", "size"])`; 373 `    position = np.array(t["position_on_tape"], np.int64)`; 374 `    checks.need(np.array_equal(position[:len(s["position"])], s["position"]), "the stored tape trades were read twice and differ")`; 375 `    side = np.array(t["side"], object)[:len(s["position"])]`; 376 `    return (np.where(side == LA.BOUGHT, 1, np.where(side == LA.SOLD, -1, 0)).astype(np.int64), np.array(t["size"], np.int64)[:len(s["position"])])`.
READS: the stored trade-day tape trades (372: position_on_tape, side, size); s["position"] (374-376); LA.BOUGHT, LA.SOLD (376, from look_ahead).
LATER THAN ITS OWN ROW: none found in lines 370 to 376 that reads a later print's value. Whole-column work at once: 373, 375 and 376 convert the whole trade-day columns (`np.array(t[...])`) and then keep only the first len(s["position"]) entries; the check at 374 compares that prefix's positions with s["position"].
KNOWN-AT WORD: none said.

### hold_state (NOT FOUND, see D)
Nearest statements in lines 100 to 470: _hold_columns (swing_fitting.py:115-134): 116-117 `    out = [("origin_hold_state", "THE HOLD STATE at the origin itself, by the print standing and the two lines there: " + "; ".join(repr(x) for x in HOLD_STATES), AT_THE_ORIGIN_KNOWN)]`. This declares origin_hold_state; no function or assignment named hold_state is in lines 100 to 470.

### origin_size_at_the_best_quote (declared in CALL_OWN and START_OWN)
MADE AT (declaration): root/swing_fitting.py:280 `+ _so_far_columns(AT_THE_CALLS_TICK) + _look_ahead_columns()` (inside CALL_OWN, lines 212-290) and root/swing_fitting.py:340 `START_OWN += _look_ahead_columns() + _so_far_columns(AT_THE_START)`, both through _look_ahead_columns (154-163). Value made at root/swing_fitting.py:441-450 (_look_ahead_at): 450 `        f[f"origin_{name}"] = WITH[state]`.
THE STATEMENTS that assign the value: 441 `    for name in LA.READINGS:`; 442 `        g = look["readings"][name]`; 449 `        state = int(g["state"][i]) * sd if i >= 0 else 0`; 450 `        f[f"origin_{name}"] = WITH[state]` (name = "size_at_the_best_quote").
READS: look["readings"]["size_at_the_best_quote"] (the book reading, state at settled, 443-444 `if g["book"]: i = settled`), sd.
LATER THAN ITS OWN ROW: none for the book reading (i = settled, the origin's own event end, 437-444). The line-readings path has 447 (see _look_ahead_at block).
KNOWN-AT WORD: AT_THE_ORIGIN_KNOWN (104); the declaration text at 157-159.

### origin_size_of_the_best_3_levels (declared in CALL_OWN and START_OWN)
MADE AT (declaration): as for origin_size_at_the_best_quote (swing_fitting.py:154-163 via 280 and 340). Value at swing_fitting.py:450 with name = "size_of_the_best_3_levels".
THE STATEMENTS: as above with name "size_of_the_best_3_levels".
READS: look["readings"]["size_of_the_best_3_levels"] (book reading, i = settled).
LATER: none found for the book reading.
KNOWN-AT WORD: AT_THE_ORIGIN_KNOWN (104).

### origin_line20 (declared in CALL_OWN only, lines 212-290)
MADE AT (declaration): root/swing_fitting.py:273 `       ("origin_line20", "the 20-second line at the origin: " + "; ".join(repr(x) for x in STANDS.values()), AT_THE_ORIGIN_KNOWN),`.
THE STATEMENT: as above (declaration only).
READS: STANDS (outside 100 to 470).
VALUE-MAKING statement: not in lines 100 to 470 (see D and F).
LATER: none found (declaration).
KNOWN-AT WORD: AT_THE_ORIGIN_KNOWN (104).

### origin_line60 (declared in CALL_OWN only)
MADE AT (declaration): root/swing_fitting.py:274 `       ("origin_line60", "the 60-second dipole at the origin, said the same way", AT_THE_ORIGIN_KNOWN),`.
READS: nothing beyond the same STANDS convention ("said the same way").
VALUE-MAKING statement: not in lines 100 to 470.
LATER: none found (declaration).
KNOWN-AT WORD: AT_THE_ORIGIN_KNOWN (104).

### origin_last_call_line (declared in CALL_OWN only)
MADE AT (declaration): root/swing_fitting.py:263-266, quoted whole: `       ("origin_last_call_line", "A KEY: the `call_line` of the LAST CALL OF THE SAME LINE whose tick is at or before this call's origin (several calls of "` / `                                 "a line can share one tick, so it is this call or a later one). THE COUNT AT THE ORIGIN is that line's "` / `                                 "`flips_buying_less_selling_<form>`: it, not this line's own count, says whether the count was with the trade at "` / `                                 "the origin (THE COUNT TURNING). Empty where no way out is read", AT_THE_ORIGIN_KNOWN),`
READS (as declared): the call's origin, the calls of the same line (call_line), the line's count columns flips_buying_less_selling_<form>.
VALUE-MAKING statement: not in lines 100 to 470.
LATER: none found (declaration).
KNOWN-AT WORD: AT_THE_ORIGIN_KNOWN (104).

### old_stretch_prints, old_stretch_contracts_its_way, old_stretch_print_steps_its_way, old_stretch_fall_into_the_low_steps (declared in CALL_OWN, lines 226-233)
MADE AT (declarations): root/swing_fitting.py:226-233. Quoted whole:
- 226-227 `     ("old_stretch_prints", "THE OLD STRETCH: the prints from the line's first read OFF the call's side before this hump (that read's print in it; from "` / `                            "the trade day's first print where the line was never on this side) up to, and not with, the print that made the call's own read", AT_THE_CALL),`
- 228-229 `     ("old_stretch_contracts_its_way", "the contracts sold less the contracts bought over those prints, for a call to buying (the tape's own side "` / `                                       "marks; a print with no side counts nothing)", AT_THE_CALL),`
- 230-231 `     ("old_stretch_print_steps_its_way", "the print standing just before the stretch began less the last print of the stretch, in price steps, a fall "` / `                                         "counted up for a call to buying (0 where the stretch holds no print; empty where it holds prints and none stood before it)", AT_THE_CALL),`
- 232-233 `     ("old_stretch_fall_into_the_low_steps", "the highest print from the print standing just before the stretch began up to the low's print, less "` / `                                             "the low, in price steps (empty: no low)", AT_THE_CALL)]`
What each is said to be: the four quoted texts above.
VALUE-MAKING statement: not in lines 100 to 470 (declaration only).
LATER: none found (declaration).
KNOWN-AT WORD: AT_THE_CALL (101): "at the call's own place on the tape (its first read): nothing later on the tape is in it".

### KIN_COLUMNS (root/swing_fitting.py:365)
MADE AT: root/swing_fitting.py:365, `KIN_COLUMNS = ["candidate_line", "low_line", "why_no_low_line", "low_position_on_tape"]`. Whole list.
LATER: none found (list). KNOWN-AT WORD: none said.

### HUMP_COLUMNS (root/swing_fitting.py:362-363)
MADE AT: root/swing_fitting.py:362-363, whole list: `HUMP_COLUMNS = ["line", "hump", "direction", "began_received_ns", "came_from", "began_by", "value_at_the_beginning", "other_side_most_one_sided_value",` / `                "seconds_not_on_this_side", "low_price", "low_position_on_tape", "nothing_printed_in_the_stretch"]`.
LATER: none found (list). KNOWN-AT WORD: none said.

### STEP_3_COLUMNS (root/swing_fitting.py:364)
MADE AT: root/swing_fitting.py:364, whole list: `STEP_3_COLUMNS = ["candidate", "direction", "line", "hump", "began_received_ns"]`.
LATER: none found (list). KNOWN-AT WORD: none said.

### JOIN_COLUMNS (root/swing_fitting.py:359-361)
MADE AT: root/swing_fitting.py:359-361, quoted whole: `JOIN_COLUMNS = (["trade_line", "kind", "direction", "start_print_number", "start_print_position_on_tape", "bail_level_price", "origin_position_on_tape",` / `                 "no_start", "low_lines", "earliest_low_line", "dipole_first_with_position_on_tape"]` / `                + [f"{name}{tail}" for name in OUTS for tail in ("", "_position_on_tape")])`. OUTS is defined outside 100 to 470.
LATER: none found (list). KNOWN-AT WORD: none said.

Other functions in the swing_fitting range that the named things use (not named, read in full): _count_form_said (182-188), _turned_columns (191-205), _standing_copies (208-209), _hold_columns (115-134), _going_back_columns (137-151), standings (403-415), the count-column declarations (CALL_OWN 212-290, START_OWN 303-356, START_BACK_IN 341-353, CALL_AFTER 296-298, CALL_OUT 291-294), and the list constants START_COLUMNS (354-355), CALL_COLUMNS (299-300), START_NAMES (356), CALL_NAMES (301), CALL_KNOWN (357), START_KNOWN (358), WAY_OUT_NAMES (295). standings (403-415) reads only earlier flips (seen is filled after each value, 413-414).

(D) NAMED THINGS NOT FOUND in the assigned lines
- hold_state: no def and no assignment named hold_state in root/swing_fitting.py lines 100 to 470. Nearest: origin_hold_state declared at swing_fitting.py:116-117 in _hold_columns.
- size_at_the_best_quote and size_of_the_best_3_levels are not defs: they are names inside BOOK_READINGS (look_ahead.py:91) and are made in the_readings 334-335 by index (k = 0 and k = 2).
- origin_line20 and origin_line60 (CALL_OWN declarations at swing_fitting.py:273-274): the statements that make their values are not in lines 100 to 470.
- origin_last_call_line (CALL_OWN, swing_fitting.py:263-266): value-making statement not in lines 100 to 470.
- old_stretch_prints, old_stretch_contracts_its_way, old_stretch_print_steps_its_way, old_stretch_fall_into_the_low_steps (CALL_OWN, swing_fitting.py:226-233): declared only; value-making statements not in lines 100 to 470.
- Names used in the read lines but defined outside them (not found in the lines read): WITH, STANDS, HOLD_STATES, LINES, OUTS, FORMS, STANDINGS, FIGURES, STANDING_COLUMN, MEAN, HOW_LONG, FOLLOWED, EXTREME, GOING_BACK_THEN, BACK_IN, BACK_OF, LOW_IS, NO_LOW, NO_TICK, NOT_SEEN, NO_START, EVERY, STR (module), STR.ORDER, STR.KINDS, STR.WAYS_OUT, STR.PER_OUT, STR.BAILS, STR.PER_BAIL, STR.EXTRA, STR.prepared, STR.lows_standing, STR.AT_THE_START, LA (module), LR (module), PS (module), checks (module), NS_PER_SECOND (in swing_fitting), TEXT and YES_NO (look_ahead.py _arrow, 752 and 757).

(E) OTHER PROGRAMS CALLED in the making of a named thing (module.function, calling line)
- look_ahead.py:68 imports crypto_ng.tick.line as line_of_the_reads and crypto_ng.tick.reads as reads_of_a_line. Called at 293 (reads_of_a_line) and 295 (line_of_the_reads) in the_lines.
- look_ahead.py:69-74 imports checks, leg_renders (LR), price_swings (PS), tape, price_swings.NS_PER_SECOND, trade_renders.trade_day_bounds.
- tape.stored_row_files: 132 (the_book).
- tape.rows_for_calculations: 134 (the_book).
- LR.table: 279 and 301 (the_lines); swing_fitting.py:372 (tape_sides).
- LR.LINES: 290 (the_lines).
- PS.STEPS_PER_DOLLAR: 310 (the_lines). PS.refuse_the_test_day: 740 (make), 762 (run).
- trade_day_bounds: 741 (make).
- the_moves, moves_table, readings_table: 745-747 (make).
- checks.need: 140, 160, 180-183, 199-204, 227, 246 (the_book, _seat); 285, 298-306, 338 (the_lines, the_readings); 374 (tape_sides); 438 (_look_ahead_at).
- _seat: 153 (the_book). _stands: 154, 182 (the_book). _runs: 344 (the_readings). _turn: 309 (the_lines). _counted_again: 297 (the_lines). _whole: 143 (the_book).
- swing_fitting.py: STR.prepared 382 (context). STR.lows_standing 421 (_so_far). LA.READINGS 156, 441; LA.NO 447, 456; LA.BOUGHT / LA.SOLD 376 (tape_sides). WITH[state] 450 (_look_ahead_at). NS_PER_SECOND 422, 427, 428-429 and 462. pyarrow: 132, 226-232 (pq.read_table, pq.ParquetFile).

(F) GAPS
- look_ahead.py lines 351 to 738 and 771 onward were not read (outside the assignment). the_moves, moves_table, readings_table, write, and the rest of the file lie there.
- look_ahead.py 750-757 (_arrow) and 760-767 (run) are in the assigned range and read, but not named; run calls write(day, make(...), out, began) at 767; the body of write (770 onward) is not read.
- Not read: tape.stored_row_files, tape.rows_for_calculations (tape.py); crypto_ng.tick.reads and crypto_ng.tick.line; leg_renders (LR.table, LR.LINES, LR.PRICE_UNIT); price_swings (PS.refuse_the_test_day, PS.STEPS_PER_DOLLAR, parse_trade_day, STEPS_PER_DOLLAR); trade_renders.trade_day_bounds; checks.need; swing_fitting's imports and its module-level constants; swing_trades/STR module (STR.prepared, STR.lows_standing) and its body.
- swing_fitting.py lines 471 onward not read. ways_out (468) is read only as its header and docstring first line; its body lies beyond 470.
- Values of origin_line20, origin_line60, origin_last_call_line and the four old_stretch_* figures are made outside lines 100 to 470 and were not read.
- WITH (the word for each look-ahead state) is not defined in the read lines.
- The look dict that _look_ahead_at receives (keys end_positions, end_received, readings) is built by a caller outside the assigned lines.
- Nothing of the Markets working copy was read; all reads are of the copies under /home/user/out/s50/programs/root/.
