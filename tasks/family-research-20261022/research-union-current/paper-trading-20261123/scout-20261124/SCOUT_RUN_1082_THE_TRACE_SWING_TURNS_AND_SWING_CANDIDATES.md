# Scout run 1082 (Haiku; 2026-12-27 UTC, fiftieth session): the trace of what the 42 pieces of the 86 stacks need, the lower programs (after scout runs 1077 to 1080): root/swing_turns.py, whole (lines 1 to 441), and root/swing_candidates.py, whole (lines 1 to 496): its hand-back, word for word

# Scout run 1082: hand-back

Quotes below are the file text with leading indentation stripped. Pointers are `root/<file>.py:<line>` under the byte copies at `/home/user/out/s50/programs/root/` (Markets 697d49e). Nothing under `/home/user/Markets` was read. No 2023-10-16 or 2023-10-18 file was opened.

## (A) LINES READ

- `swing_turns.py` 1-250 (Read 1) and 251-441 (Read 2): the whole assigned range, every line.
- `swing_candidates.py` 1-250 (Read 1) and 251-496 (Read 2): the whole assigned range, every line.
- Also read whole, as the brief required: the brief, `head.md`, and `WHAT_THE_42_PIECES_READ_20261227.md` (132 lines).

## (B) INPUTS OPENED (every statement in the assigned lines that opens or takes a stored file or table)

`swing_turns.py`:
- 177, in `by_tape_place`: `LR.table(rows_folder / "crypto-ng-tick" / f"{LR.LINES[name][0]}-{day}.parquet", ["moment_received_ns", "position_on_tape"])`. Once per line (`line20` = exhaustion, `line60` = dipole). The file name is `LR.LINES[name][0]`, which is defined in `leg_renders.py` and was not read.
- 195, in `quote_rows`: `tape.rows_for_calculations(rows_folder, trade_day, ["received_time_ns", "best_bid", "best_ask"])`. The daily rows layer, through the rows gate.
- 398, in `run`: `LR.stored(rows_folder, day)`. The stored daily files for the trade day; columns not read by this scout.
- 401, in `run`: `PS.swings(day, s["position"], s["time"], s["price"])`. Takes arrays, names no file.
- 402 and 404, in `run`: call `by_tape_place` (opens 177) and `quote_rows` (opens 195).
- 409, 426, in `run`: writes the two parquet tables and the receipt JSON (outputs, not inputs).
- 410, in `run`: reads back the file it just wrote (`(out / name).read_bytes()`), for the sha256.

`swing_candidates.py`:
- 182, in `tick_layers`: `rows_folder.glob(f"{layer}-{day}-part*.parquet")`, for every layer name from `known_at.layers()`.
- 186, in `tick_layers`: `pq.ParquetFile(parts[0]).schema_arrow.names`. Schema of part 0 of each tick layer only.
- 201, in `stored_rows` (`read`): `pq.read_table(p, columns=columns)` for the given parts.
- 202, in `stored_rows`: rows layer, columns `position_on_tape`, `received_time_ns`.
- 207, in `stored_rows`: every other tick layer, column `position_on_tape`.
- 209, in `stored_rows`: `tape.rows_for_calculations(rows_folder, trade_day, [])`.
- 213, in `stored_rows`: `calc-book_totals` parts, columns `names` (every tick column of that layer except `position_on_tape`).
- 220, in `tape_trades`: `LR.table(rows_folder / "crypto-ng-tick" / f"crypto-ng-tick-tape-trades-{day}.parquet", ["position_on_tape", "side", "size"])`.
- `run`, 437: `LR.stored(rows_folder, day)`.
- `run`, 441: `ST.by_tape_place(rows_folder, day, s)` (opens 177 of `swing_turns.py`).
- `run`, 442: `ST.humps(day, swings, s, ST.quote_rows(rows_folder, trade_day))` (opens 195 of `swing_turns.py`).
- `run`, 443: `tick_layers(rows_folder, day)`. `run`, 444: `stored_rows(...)`. `run`, 445: `tape_trades(...)`.
- `run`, 453: `pq.ParquetFile(p).metadata.num_rows` for every part of every laid layer (footers only).
- `run`, 458-459: `pq.read_table(p, columns=some).take(pa.array(mine))` for every part of every tick layer, in batches of 48 columns. This reads every laid per-tick column of every stored part.
- `run`, 466 and 473 (write, then read back for sha256), 481 (write JSON): outputs.

## (C) NAMED THINGS

### humps_of (`swing_turns.py` 157-163)
MADE AT: `humps_of`, `swing_turns.py` 157-161 (the function's statements end at 161; 162-163 are blank).
THE STATEMENTS: 159 `side = sides_of(values)`; 160 `edges = np.r_[0, np.flatnonzero(np.diff(side) != 0) + 1, len(side)]`; 161 `return side, [(int(a), int(b) - 1, int(side[a])) for a, b in zip(edges[:-1], edges[1:]) if side[a]]`.
READS: `values` (argument); `sides_of` (`root.crypto_ng_tick`, imported at `swing_turns.py:64`); `side` (159-161); `np.diff(side)` (160); `edges` (160-161).
LATER THAN ITS OWN ROW: 160, `np.diff(side)` over the whole array in one call (the whole table at once). 161, `int(b) - 1`: `b` is the next edge after the hump, so each hump's last read is fixed only by the first read of the next stretch (a later row). Quoted: `(int(a), int(b) - 1, int(side[a]))`.
KNOWN-AT WORD: none said in 157-163 (docstring 158: "Which side of zero the line stands on after each read, and every hump as (first read, last read, side).").

### by_tape_place (`swing_turns.py` 168-190)
MADE AT: `by_tape_place`, `swing_turns.py` 168-188; returns at 188.
THE STATEMENTS: 174 `place = {int(p): i for i, p in enumerate(s["position"])}`; 175 `out = {}`; 176 `for line, name in LINES.items():`; 177 `kept = LR.table(rows_folder / "crypto-ng-tick" / f"{LR.LINES[name][0]}-{day}.parquet", ["moment_received_ns", "position_on_tape"])`; 178 `moments = np.array(kept["moment_received_ns"], np.int64)`; 179 `checks.need(np.array_equal(moments, s[name + "_at"]), f"the stored {name} line was read twice and differs")`; 180 `made_by = np.array([-1 if p is None else place[int(p)] for p in kept["position_on_tape"]], np.int64)`; 181 `leaving = made_by < 0`; 182 `checks.need(np.array_equal(s["time"][made_by[~leaving]], moments[~leaving]), "a read is not at its own trade's nanosecond")`; 183 `checks.need(not bool(np.isin(moments[leaving], s["time"]).any()), "a read of trades leaving shares a nanosecond with a print")`; 184 `standing = np.where(leaving, np.searchsorted(s["time"], moments, "right") - 1, made_by)`; 185 `key = 2 * standing + leaving`; 186 `checks.need(bool(np.all(np.diff(key) >= 0)) and bool(np.all(np.diff(key[~leaving]) > 0)), "the reads are not in tape order")`; 187 `out[line] = dict(print=standing, leaving=leaving, key=key)`; 188 `return out`.
The three keys it gives: `print` (`standing`, 187), `leaving` (`leaving`, 187), `key` (`key`, 185, 187).
READS: `s["position"]` (174); `LR.LINES[name][0]` (177); `kept["moment_received_ns"]`, `kept["position_on_tape"]` (178, 180); `s[name + "_at"]` (179); `s["time"]` (182, 183, 184); `moments` (179, 182-184); `made_by` (180-184); `leaving` (181-185); `key` (185-187); `checks.need` (179, 182, 183, 186).
LATER THAN ITS OWN ROW: 174 builds a dict over the whole position column at once. 178-180 load whole columns. 182-183 are whole-array tests (indexing and `isin`). 184 `np.searchsorted(s["time"], moments, "right")` searches the whole time table for every leaving read (the print it returns is at or before that read's moment). 186 `np.diff(key)` and `np.diff(key[~leaving])` are whole-array diffs (a check, not a value filled into a row).
KNOWN-AT WORD: none said in 168-190 (docstring 169-173: "Where every read of the two stored lines stands AMONG THE PRINTS, by place on the tape.").

### quote_rows (`swing_turns.py` 191-204)
MADE AT: `quote_rows`, `swing_turns.py` 191-204.
THE STATEMENTS: 194 `held = dict(position=[], received=[], bid=[], ask=[])`; 195 `for position, (received, bid, ask) in tape.rows_for_calculations(rows_folder, trade_day, ["received_time_ns", "best_bid", "best_ask"]):`; 196 `held["position"].append(position), held["received"].append(received), held["bid"].append(bid), held["ask"].append(ask)`; 197 `position, received = np.array(held["position"], np.int64), np.array(held["received"], np.int64)`; 198 `checks.need(len(received) and bool(np.all(np.diff(received) >= 0)), "the received time goes backwards")`; 199 `out = {}`; 200 `for name in ("bid", "ask"):`; 201 `price = np.array([np.nan if v is None else v for v in held[name]], float)`; 202 `there = ~np.isnan(price)`; 203 `out[name] = dict(position=position[there], received=received[there], price=price[there] / LR.PRICE_UNIT)`; 204 `return out`.
READS: `tape.rows_for_calculations` (195; the rows gate: received_time_ns, best_bid, best_ask); `LR.PRICE_UNIT` (203); `held` (194-197); `checks.need` (198).
LATER THAN ITS OWN ROW: 195-196 hold the whole trade day's rows in lists before anything is filled. 197-203 are whole-array operations (np.diff at 198; list comprehension at 201; masks at 202-203).
KNOWN-AT WORD: none said in 191-204 (docstring 192-193: "The best bid and the best ask of every stored row of the trade day that has one, through the rows gate ... (for the quote ON THE ROW OF A TICK).").

### turns (`swing_turns.py` 207-264)
MADE AT: `turns`, `swing_turns.py` 207-262 (the list `out` is appended at 261; `return out` at 262). Called from `run`, 403 (`made = turns(rows, s)`); `rows` is the swing list `PS.swings(...)` (401).
THE STATEMENTS: 209 `place = {int(p): i for i, p in enumerate(s["position"])}`; 210 `steps = np.round(s["price"] * PS.STEPS_PER_DOLLAR).astype(np.int64)`; 211 `read = {}`; 212 `for line, name in LINES.items():`; 213 `moments, values = s[name + "_at"], s[name]`; 214 `side, humps = humps_of(values)`; 215 `first = np.full(len(side), -1)                  # for every read on a side: the first read of its hump`; 216 `for a, b, _ in humps:`; 217 `first[a:b + 1] = a`; 218 `starts = {sd: np.array([a for a, _, hs in humps if hs == sd], np.int64) for sd in SIDE}`; 219 `read[line] = (moments, values, side, first, starts, s["by_tape_place"][line])`; 220 `out = []`; 221 `for r in rows:`; 222 `turn = PS.WAYS[r["direction"]]`; 223 `t0, o = r["origin_first_received_ns"], place[r["origin_first_position_on_tape"]]`; 224 `gone = None if r["left_position_on_tape"] is None else place[r["left_position_on_tape"]]`; 225 `made = {name: r[name] for name in FROM_THE_LIST}`; 226 `for line, (moments, values, side, first, starts, laid) in read.items():`; 227 `before = int(np.searchsorted(laid["key"], 2 * o, "left")) - 1      # the last read standing before the origin's first print`; 228 `at = int(np.searchsorted(laid["key"], 2 * o, "right")) - 1         # the read made by that print, else that same read`; 229 `left = -1 if gone is None else int(np.searchsorted(laid["key"], 2 * gone, "right")) - 1`; 230 `here = int(side[at]) if at >= 0 else 0`; 231 `f = {name: None for name, _ in PER_LINE}`; 232 `f["value_before_the_origin"] = _number(values[before]) if before >= 0 else None`; 233 `f["value_at_the_origin"] = _number(values[at]) if at >= 0 else None`; 234 `f["value_at_the_leaving"] = _number(values[left]) if left >= 0 else None`; 235 `f["side_at_the_origin"] = "with" if here == turn else "against" if here == -turn else "neither"`; 236 `if here == turn:`; 237 `came = int(first[at])`; 238 `else:`; 239 `later = starts[turn][np.searchsorted(starts[turn], at, "right"):]`; 240 `came = int(later[0]) if len(later) else None`; 241 `if came is not None:`; 242 `when = int(moments[came])`; 243 `k = int(laid["print"][came])                                # the print standing when that read was made`; 244 `f["with_began_received_ns"] = when`; 245 `f["with_came_by_the_origin"] = here == turn`; 246 `f["with_seconds_from_the_origin"] = (when - t0) / NS_PER_SECOND`; 247 `if k >= 0:`; 248 `f["with_tape_trades_from_the_origin"] = k - o`; 249 `f["with_ticks_from_the_origin"] = int(s["position"][k]) - int(s["position"][o])`; 250 `f["with_steps_from_the_origin"] = int(turn * (steps[k] - steps[o]))`; 251 `f["with_came_after_the_furthest"] = bool(laid["key"][came] > 2 * place[r["furthest_position_on_tape"]])`; 252 `f["with_came_after_the_break"] = bool(r["broken"] and laid["key"][came] > 2 * place[r["break_position_on_tape"]])`; 253 `if here == -turn:`; 254 `a = int(first[at])`; 255 `far = a + int(np.argmax(np.abs(values[a:at + 1])))`; 256 `f["against_began_received_ns"] = int(moments[a])`; 257 `f["against_seconds_before_the_origin"] = (t0 - int(moments[a])) / NS_PER_SECOND`; 258 `f["against_most_one_sided_value"] = float(values[far])`; 259 `f["against_most_one_sided_seconds_before_the_origin"] = (t0 - int(moments[far])) / NS_PER_SECOND`; 260 `made.update({f"{line}_{name}": value for name, value in f.items()})`; 261 `out.append(made)`; 262 `return out`.
READS: from the swing list (the `rows` argument): `direction` (222), `origin_first_received_ns` (223), `origin_first_position_on_tape` (223), `left_position_on_tape` (224), every key of FROM_THE_LIST (225; copied whole), `furthest_position_on_tape` (251), `broken` (252), `break_position_on_tape` (252). From `s`: `position` (209, 249), `price` (210), `time` (via `moments`). From `read`: `key` (227-229), `print` (243), `leaving` (not read here). `values`, `side`, `first`, `starts` (from 213-219). `humps_of` (214). `PS.WAYS` (222), `PS.STEPS_PER_DOLLAR` (210), `NS_PER_SECOND` (246, 257, 259).
THE FROM-THE-LIST FIELDS (`FROM_THE_LIST`, `swing_turns.py` 71-74, all 21 names, copied at 225): trade_day, direction, swing, touch, touches, first_touch_swing, origin_price, origin_first_position_on_tape, origin_first_received_ns, left_position_on_tape, left_received_ns, furthest_price, furthest_position_on_tape, furthest_received_ns, steps, steps_into_the_origin, seconds_to_the_furthest, broken, break_position_on_tape, break_received_ns, far_end_read_back. Only the ones listed in READS are read by the statements; the rest are copied and not read in 207-262.
LATER THAN ITS OWN ROW:
- 215-217: `first` is filled over every hump at once; 216 `for a, b, _ in humps:` and 217 `first[a:b + 1] = a` use the hump's last read `b`, which is a later row for every read inside the hump.
- 227-229: `np.searchsorted(laid["key"], ...)` over the whole key table (results: the last read at or before the origin's print, at 227-228; the read at or before the leaving print at 229).
- 229 `left = ... np.searchsorted(laid["key"], 2 * gone, "right") - 1`: the leaving print (`gone`) comes after the origin, so `left` is a read later than the origin's row.
- 234 `f["value_at_the_leaving"] = _number(values[left]) if left >= 0 else None`: reads the later read.
- 239-240 `later = starts[turn][np.searchsorted(starts[turn], at, "right"):]` and `came = int(later[0]) if len(later) else None`: a forward search over the later hump starts, for a line not with the swing at the origin. Its result can be a later row (the first such hump after the origin).
- 241-250 use `came`, which can be later than `at`: `when = int(moments[came])` (242), `k = int(laid["print"][came])` (243), `s["position"][k]` (249), `steps[k]` (250).
- 251-252: compare `laid["key"][came]` with the swing's later print positions `furthest_position_on_tape` and `break_position_on_tape` (the swing's own later prints).
- 253-259: reads `values` and `moments` only up to `at` (earlier or at the origin). No later row found here.
- 209-210 and 215-218: whole-array builds (place dict, steps, starts) over the whole table at once.
KNOWN-AT WORD: none said in 207-264 (docstring 208: "THE TURNS: one line for every line of the swing list ..."). The module head, lines 41-42: "KNOWN ONLY AFTERWARDS as a whole (a swing and what came after a hump began are known when they are over): the files belong in `afterwards/swing-turns/` of the trade day's daily files and are never handed to a decider." The receipt, line 419: `the_turns_are_known="only afterwards, every column: a line of the swing list exists only once its swing is over"`.

### humps (`swing_turns.py` 265-333)
MADE AT: `humps`, `swing_turns.py` 265-333; called from `run`, 404 (`found = humps(day, rows, s, quote_rows(rows_folder, trade_day))`).
DOES `humps` READ THE SWING LIST OR THE OUTPUT OF `turns`? It reads the SWING LIST: the argument `rows` (the `PS.swings` output), in 271-274. It does not call `turns` and does not read `made`.
THE STATEMENTS (all of 265-333; the one `f.update` at 294-302 is quoted once here and cited for each column under it):
267 `place = {int(p): i for i, p in enumerate(s["position"])}`; 268 `steps = np.round(s["price"] * PS.STEPS_PER_DOLLAR).astype(np.int64)`; 269 `at, n = s["time"], len(s["time"])`; 270 `origins = {}`; 271 `for direction in PS.WAYS:`; 272 `mine = [r for r in rows if r["direction"] == direction]`; 273 `origins[direction] = (np.array([place[r["origin_first_position_on_tape"]] for r in mine], np.int64),`; 274 `np.array([place[r["origin_last_position_on_tape"]] for r in mine], np.int64), mine)`; 275 `def standing(name, by, value):   # the quote on the last stored row, up to that row, that had one`; 276 `i = int(np.searchsorted(quotes[name][by], value, "right")) - 1`; 277 `return float(quotes[name]["price"][i]) if i >= 0 else None`; 278 `out = []`; 279 `for line, name in LINES.items():`; 280 `moments, values = s[name + "_at"], s[name]`; 281 `side, found = humps_of(values)`; 282 `laid = s["by_tape_place"][line]`; 283 `for number, (a, b, sd) in enumerate(found):`; 284 `direction = "up" if sd == 1 else "down"`; 285 `began = int(moments[a])`; 286 `ended = int(moments[b + 1]) if b + 1 < len(side) else None`; 287 `since = a`; 288 `while since > 0 and side[since - 1] != sd:`; 289 `since -= 1`; 290 `other = [i for i in range(since, a) if side[i] == -sd]`; 291 `far = max(other, key=lambda i: abs(values[i])) if other else None      # the first of equals`; 292 `own = a + int(np.argmax(np.abs(values[a:b + 1])))`; 293 `f = {column: None for column in HUMP_NAMES}`; 294-302 `f.update(trade_day=day, line=line, hump=number, side=SIDE[sd], direction=direction, began_received_ns=began, came_from="the first read" if a == 0 else "the other side" if side[a - 1] == -sd else "zero or empty", not_on_this_side_since_received_ns=int(moments[since]) if since < a else None, seconds_not_on_this_side=(began - int(moments[since])) / NS_PER_SECOND if since < a else None, other_side_most_one_sided_value=None if far is None else float(values[far]), other_side_most_one_sided_received_ns=None if far is None else int(moments[far]), value_at_the_beginning=float(values[a]), ended_received_ns=ended, length_seconds=None if ended is None else (ended - began) / NS_PER_SECOND, most_one_sided_value=float(values[own]), began_by="trades leaving" if laid["leaving"][a] else "a trade")`; 303 `k = int(laid["print"][a])  # the print that made the first read, or the last before trades leaving`; 304 `by = ("received", began) if laid["leaving"][a] else ("position", int(s["position"][k]))`; 305 `f.update(best_bid=standing("bid", *by), best_ask=standing("ask", *by))`; 306 `if k >= 0:`; 307 `q = sd * steps`; 308 `w = 0 if since == 0 else (int(laid["key"][since]) + 1) // 2      # the first print of the stretch off this side`; 309 `f["nothing_printed_in_the_stretch"] = w > k`; 310 `w = min(w, k)`; 311 `low = int(q[w:k + 1].min())`; 312 `low_at = w + int(np.flatnonzero(q[w:k + 1] == low)[-1])`; 313 `beyond = np.flatnonzero(q[k + 1:] < low)`; 314 `broke = k + 1 + int(beyond[0]) if len(beyond) else None`; 315 `end = n if broke is None else broke`; 316 `top_at = k + int(np.argmax(q[k:end]))`; 317 `first, last, mine = origins[direction]`; 318 `c = int(np.searchsorted(first, low_at, "right")) - 1`; 319 `swing = mine[c] if c >= 0 and low_at <= last[c] else None`; 320-331 `f.update(print_position_on_tape=int(s["position"][k]), print_price=float(s["price"][k]), low_price=float(s["price"][low_at]), low_position_on_tape=int(s["position"][low_at]), low_received_ns=int(at[low_at]), seconds_from_the_low=(began - int(at[low_at])) / NS_PER_SECOND, tape_trades_from_the_low=k - low_at, steps_from_the_low=int(q[k] - low), low_is_swing=None if swing is None else swing["swing"], low_swing_touch=None if swing is None else swing["touch"], low_swing_steps=None if swing is None else swing["steps"], low_swing_steps_into_the_origin=None if swing is None else swing["steps_into_the_origin"], steps_still_to_go=int(q[top_at] - q[k]), furthest_position_on_tape=int(s["position"][top_at]), seconds_to_the_furthest=(int(at[top_at]) - began) / NS_PER_SECOND, steps_dipped_first=int(q[k] - q[k:top_at + 1].min()), low_broken=broke is not None, seconds_to_the_break=None if broke is None else (int(at[broke]) - began) / NS_PER_SECOND)`; 332 `out.append(f)`; 333 `return out`.
READS: swing list `rows` (271-274, 319 via `mine`, `last`); `quotes` (276-277); `humps_of` (281); `s["by_tape_place"][line]` (282; its `print`, `leaving`, `key`); `s["time"]`, `s["price"]`, `s["position"]` (267-269, 320-331); `values`, `moments`, `side` (280-292); `PS.WAYS` (271); `PS.STEPS_PER_DOLLAR` (268); `NS_PER_SECOND`.
LATER THAN ITS OWN ROW:
- 267-274, 281: whole-table builds (place dict, steps, origin arrays over the whole swing list, `humps_of` over the whole line).
- 286 `ended = int(moments[b + 1])`: the first read after the hump (a later row). Feeds 301 `length_seconds` (AFTERWARDS).
- 292 `own = a + int(np.argmax(np.abs(values[a:b + 1])))`: the hump's own later reads up to `b`. Feeds 302 `most_one_sided_value` (AFTERWARDS).
- 313-316: `beyond = np.flatnonzero(q[k + 1:] < low)` (every print after the hump's beginning, to the trade day's last print), `broke`, `end`, `top_at = k + int(np.argmax(q[k:end]))` (later prints up to the break or the end).
- 317-319: `first, last, mine = origins[direction]`; `c = int(np.searchsorted(first, low_at, "right")) - 1` (a search over the whole list of origins); `low_at <= last[c]` reads the swing's origin stay end, which can be a later print than the hump's beginning.
- 320-331: `steps_still_to_go`, `furthest_position_on_tape`, `seconds_to_the_furthest`, `steps_dipped_first`, `low_broken`, `seconds_to_the_break` all read `top_at` or `broke` (later prints). `low_is_swing`, `low_swing_touch`, `low_swing_steps`, `low_swing_steps_into_the_origin` read `mine[c]`, the swing list entry (the whole list was built at once).
- 275-277 and 305: `standing` searches the whole quote table, returning the quote at or before its key (earlier or at).
- 288-291: looks back only (earlier). 308 `w` looks back to the stretch's first print (earlier).
KNOWN-AT WORD: `AT_ITS_BEGINNING` for the AT-tagged columns (quoted under AT_ITS_BEGINNING below) and `AFTERWARDS` for the AFTERWARDS-tagged ones (`swing_turns.py` 136-151 in `HUMP_COLUMNS`). Module head 41-42 as quoted above.

### line (humps column)
MADE AT: `humps`, `swing_turns.py` 294 (the `f.update`, quoted under `humps`). Value: `line` from the loop variable of 279.
THE STATEMENTS: 279 `for line, name in LINES.items():`; 294 (in the f.update above) `line=line`.
READS: `LINES` (279).
LATER THAN ITS OWN ROW: none found in 279 or 294.
KNOWN-AT WORD: `HUMP_COLUMNS` 107 (`("line", "line20: the stored 20-second line (exhaustion); line60: the stored 20-second line ...", AT_ITS_BEGINNING)`) = AT_ITS_BEGINNING.

### hump (humps column)
MADE AT: `humps`, `swing_turns.py` 283 and 294 (in the f.update above).
THE STATEMENTS: 283 `for number, (a, b, sd) in enumerate(found):`; 294 `hump=number`.
READS: `found` (from `humps_of`, 281; the whole-table list from `swing_turns.py:160`).
LATER THAN ITS OWN ROW: the number is the position in a list that `humps_of` builds over the whole line at once (281, and `swing_turns.py:160` `np.diff(side)` over the whole array). No later read is made by the number's own statements.
KNOWN-AT WORD: `HUMP_COLUMNS` 108 = AT_ITS_BEGINNING.

### direction (humps column)
MADE AT: `humps`, `swing_turns.py` 284 and 294.
THE STATEMENTS: 284 `direction = "up" if sd == 1 else "down"`; 294 `direction=direction`.
READS: `sd` from `found` (283).
LATER THAN ITS OWN ROW: none found in 284 or 294.
KNOWN-AT WORD: `HUMP_COLUMNS` 110 = AT_ITS_BEGINNING.

### began_received_ns (humps column)
MADE AT: `humps`, `swing_turns.py` 285 and 294.
THE STATEMENTS: 285 `began = int(moments[a])`; 294 `began_received_ns=began`.
READS: `moments` (`s[name + "_at"]`, 280), `a` (283).
LATER THAN ITS OWN ROW: none found in 285 or 294.
KNOWN-AT WORD: `HUMP_COLUMNS` 111 = AT_ITS_BEGINNING ("the moment of the first read on this side: the line CAME OVER here").

### began_by (humps column)
MADE AT: `humps`, `swing_turns.py` 302 (in the f.update above).
THE STATEMENTS: 302 `began_by="trades leaving" if laid["leaving"][a] else "a trade"`.
READS: `laid["leaving"]` (`by_tape_place`, 282) at `a`.
LATER THAN ITS OWN ROW: none found.
KNOWN-AT WORD: `HUMP_COLUMNS` 119 = AT_ITS_BEGINNING.

### came_from (humps column)
MADE AT: `humps`, `swing_turns.py` 295 (in the f.update above).
THE STATEMENTS: 295 `came_from="the first read" if a == 0 else "the other side" if side[a - 1] == -sd else "zero or empty"`.
READS: `a`, `side` (earlier reads only, `side[a - 1]`).
LATER THAN ITS OWN ROW: none found.
KNOWN-AT WORD: `HUMP_COLUMNS` 112-113 = AT_ITS_BEGINNING.

### value_at_the_beginning (humps column)
MADE AT: `humps`, `swing_turns.py` 300 (in the f.update above).
THE STATEMENTS: 300 `value_at_the_beginning=float(values[a])`.
READS: `values` at `a`.
LATER THAN ITS OWN ROW: none found.
KNOWN-AT WORD: `HUMP_COLUMNS` 118 = AT_ITS_BEGINNING.

### other_side_most_one_sided_value (humps column)
MADE AT: `humps`, `swing_turns.py` 288-291 (`since`, `other`, `far`) and 298 (in the f.update above).
THE STATEMENTS: 288-289 `while since > 0 and side[since - 1] != sd:` / `since -= 1`; 290 `other = [i for i in range(since, a) if side[i] == -sd]`; 291 `far = max(other, key=lambda i: abs(values[i])) if other else None      # the first of equals`; 298 `other_side_most_one_sided_value=None if far is None else float(values[far])`.
READS: `side`, `values` over `range(since, a)` only (earlier reads).
LATER THAN ITS OWN ROW: none found in 288-291 or 298 (the search runs backward from `a`, and `range(since, a)` excludes `a`).
KNOWN-AT WORD: `HUMP_COLUMNS` 116 = AT_ITS_BEGINNING.

### print_price (humps column)
MADE AT: `humps`, `swing_turns.py` 320-321 (in the f.update 320-331 above).
THE STATEMENTS: 320 `f.update(print_position_on_tape=int(s["position"][k]), print_price=float(s["price"][k]),`
READS: `s["price"]`, `s["position"]` at `k`; `k` is `int(laid["print"][a])` (303).
LATER THAN ITS OWN ROW: none found in 303 or 320. (`laid["print"][a]` is set by `by_tape_place` via `searchsorted` over the whole time table, `swing_turns.py:184`, which returns a print at or before the read.)
KNOWN-AT WORD: `HUMP_COLUMNS` 122 = AT_ITS_BEGINNING.

### low_price (humps column)
MADE AT: `humps`, `swing_turns.py` 311-312 (the low) and 321 (in the f.update 320-331 above).
THE STATEMENTS: 308 `w = 0 if since == 0 else (int(laid["key"][since]) + 1) // 2      # the first print of the stretch off this side`; 310 `w = min(w, k)`; 311 `low = int(q[w:k + 1].min())`; 312 `low_at = w + int(np.flatnonzero(q[w:k + 1] == low)[-1])`; 321 `low_price=float(s["price"][low_at]),`.
READS: `q` (307); `laid["key"][since]` (308); `k` (303); `q[w:k + 1]` (up to `k`).
LATER THAN ITS OWN ROW: none found in 308-312 or 321 (every read is at or before `k`).
KNOWN-AT WORD: `HUMP_COLUMNS` 129-130 = AT_ITS_BEGINNING ("THE LOW IT CAME OUT OF ... up to the print at the beginning, dollars").

### low_position_on_tape (humps column)
MADE AT: `humps`, `swing_turns.py` 312 and 321.
THE STATEMENTS: 312 (above); 321 `low_position_on_tape=int(s["position"][low_at]),`.
READS: `low_at`, `s["position"]`.
LATER THAN ITS OWN ROW: none found.
KNOWN-AT WORD: `HUMP_COLUMNS` 131 = AT_ITS_BEGINNING.

### low_received_ns (humps column)
MADE AT: `humps`, `swing_turns.py` 322.
THE STATEMENTS: 322 `low_received_ns=int(at[low_at]), seconds_from_the_low=(began - int(at[low_at])) / NS_PER_SECOND,` (the statement 322-323 as one `f.update` line group).
READS: `at` (`s["time"]`), `low_at`.
LATER THAN ITS OWN ROW: none found.
KNOWN-AT WORD: `HUMP_COLUMNS` 132 = AT_ITS_BEGINNING.

### seconds_from_the_low (humps column)
MADE AT: `humps`, `swing_turns.py` 322.
THE STATEMENTS: 322 (above), `seconds_from_the_low=(began - int(at[low_at])) / NS_PER_SECOND`.
READS: `began` (285), `at`, `low_at`.
LATER THAN ITS OWN ROW: none found.
KNOWN-AT WORD: `HUMP_COLUMNS` 133 = AT_ITS_BEGINNING.

### tape_trades_from_the_low (humps column)
MADE AT: `humps`, `swing_turns.py` 323.
THE STATEMENTS: 323 `tape_trades_from_the_low=k - low_at, steps_from_the_low=int(q[k] - low),`.
READS: `k`, `low_at`.
LATER THAN ITS OWN ROW: none found.
KNOWN-AT WORD: `HUMP_COLUMNS` 134 = AT_ITS_BEGINNING.

### steps_from_the_low (humps column)
MADE AT: `humps`, `swing_turns.py` 323.
THE STATEMENTS: 323 `steps_from_the_low=int(q[k] - low),`.
READS: `q`, `k`, `low`.
LATER THAN ITS OWN ROW: none found.
KNOWN-AT WORD: `HUMP_COLUMNS` 135 = AT_ITS_BEGINNING.

### low_is_swing (humps column)
MADE AT: `humps`, `swing_turns.py` 317-319 (the swing lookup) and 324.
THE STATEMENTS: 317 `first, last, mine = origins[direction]`; 318 `c = int(np.searchsorted(first, low_at, "right")) - 1`; 319 `swing = mine[c] if c >= 0 and low_at <= last[c] else None`; 324 `low_is_swing=None if swing is None else swing["swing"],`.
READS: `origins[direction]` (the whole swing list of that direction, built at 271-274); `last[c]` (the swing's origin stay end, `origin_last_position_on_tape`); `swing["swing"]` (the swing list).
LATER THAN ITS OWN ROW: 271-274 build the list over the whole swing list at once. 319 `low_at <= last[c]` reads the origin stay's last print, which can be after the hump's beginning. 324 reads a field of a swing list entry (the swing list is one whole-day list; `HUMP_COLUMNS` line 139 says the number is known afterwards).
KNOWN-AT WORD: `HUMP_COLUMNS` 139 = AFTERWARDS ("the number, in the swing list, of the swing of this direction whose origin that low is ...").

### low_swing_touch (humps column)
MADE AT: `humps`, `swing_turns.py` 325.
THE STATEMENTS: 325 `low_swing_touch=None if swing is None else swing["touch"],`.
READS: `swing["touch"]` (swing list entry chosen at 319).
LATER THAN ITS OWN ROW: the swing list is whole-day (271-274, 317); the swing's `touch` is a whole-swing value. Not found as a later-row read in 325 itself.
KNOWN-AT WORD: `HUMP_COLUMNS` 140 = AFTERWARDS.

### low_swing_steps (humps column)
MADE AT: `humps`, `swing_turns.py` 326.
THE STATEMENTS: 326 `low_swing_steps=None if swing is None else swing["steps"],`.
READS: `swing["steps"]`.
LATER THAN ITS OWN ROW: same as low_swing_touch (a whole-swing value of the swing list).
KNOWN-AT WORD: `HUMP_COLUMNS` 141 = AFTERWARDS.

### low_swing_steps_into_the_origin (humps column)
MADE AT: `humps`, `swing_turns.py` 327.
THE STATEMENTS: 327 `low_swing_steps_into_the_origin=None if swing is None else swing["steps_into_the_origin"],`.
READS: `swing["steps_into_the_origin"]`.
LATER THAN ITS OWN ROW: as low_swing_touch (a whole-swing value).
KNOWN-AT WORD: `HUMP_COLUMNS` 142 = AFTERWARDS.

### low_broken (humps column)
MADE AT: `humps`, `swing_turns.py` 313-315 and 330.
THE STATEMENTS: 313 `beyond = np.flatnonzero(q[k + 1:] < low)`; 314 `broke = k + 1 + int(beyond[0]) if len(beyond) else None`; 315 `end = n if broke is None else broke`; 330 `steps_dipped_first=int(q[k] - q[k:top_at + 1].min()), low_broken=broke is not None,`.
READS: `q[k + 1:]` (every print after `k` to the day's end).
LATER THAN ITS OWN ROW: 313 reads the whole remainder of the trade day after the hump's beginning; `broke` is the first later print below the low.
KNOWN-AT WORD: `HUMP_COLUMNS` 150 = AFTERWARDS ("true: price traded beyond the low by the trade day's last print").

### print_position_on_tape (humps, for reference to `candidates`)
Named as a column of `candidates` (see below). In `humps`: `swing_turns.py` 320 `print_position_on_tape=int(s["position"][k])`; `HUMP_COLUMNS` 120 = AT_ITS_BEGINNING. No later read found in 320.

### LINES (`swing_turns.py` 69)
MADE AT: module constant, `swing_turns.py` 69: `LINES = dict(line20="exhaustion", line60="dipole")      # our column prefix: the name root.leg_renders.stored gives the line`.
THE STATEMENTS: 69 (above).
READS: none.
LATER THAN ITS OWN ROW: none found in 69.
KNOWN-AT WORD: none said.

### AT_ITS_BEGINNING (`swing_turns.py` 102-103)
MADE AT: module constant, `swing_turns.py` 102-103. The text: `AT_ITS_BEGINNING = ("at the hump's beginning: it uses nothing that stands after the hump's first read on the tape (no later print, read or tick, not even of the same nanosecond)")`.
THE STATEMENTS: 102-103 (above).
READS: none.
LATER THAN ITS OWN ROW: none found in 102-103.
KNOWN-AT WORD: the constant's own text (quoted above). Used by `HUMP_COLUMNS` (106-151) and `KNOWN` (154).

### KINDS (`swing_candidates.py` 66)
MADE AT: module constant, `swing_candidates.py` 66: `KINDS = ("a new price", "a line came over")`.
THE STATEMENTS: 66 (above).
READS: none. Used at 296 (`KINDS[0]`) and 302 (`KINDS[1]`).
LATER THAN ITS OWN ROW: none found.
KNOWN-AT WORD: none said.

### LATER_THAN_ITS_TICK (`swing_candidates.py` 140-145, whole)
MADE AT: module constant, `swing_candidates.py` 140-145. Whole text:
140 `LATER_THAN_ITS_TICK = {     # placed at the tick by the known-at table, yet filled only when the next row arrives (reviewer run 1038, A)`
141 `("calc-research_columns", "humps_begun_between_ticks"):`
142-144 `"its own writer counts the humps begun AFTER this tick and BEFORE THE NEXT (root/research_columns.py): on the row of a tick it is settled only when the next row arrives, so it is NOT laid as standing at the tick. The known-at table's entry for it is to be changed to afterwards (a builder's job, before any run)",`
145 `}`
READS: none. Consumed at 157 (`NOT_LAID`) and 187 (`tick_layers`, excludes the column).
LATER THAN ITS OWN ROW: none found in 140-145.
KNOWN-AT WORD: the text quoted above (the entry is "to be changed to afterwards").

### tick_layers (`swing_candidates.py` 175-193)
MADE AT: `tick_layers`, `swing_candidates.py` 175-193. Called from `run`, 443.
THE STATEMENTS: 178 `import pyarrow.parquet as pq`; 179 `from tools.kgraph import known_at`; 180 `out = []`; 181 `for layer in known_at.layers():`; 182 `parts = sorted(rows_folder.glob(f"{layer}-{day}-part*.parquet"))`; 183 `entry = known_at.placing_entry(layer)`; 184 `if not parts or entry is None or entry["kind"] != "tick":`; 185 `continue`; 186 `names = pq.ParquetFile(parts[0]).schema_arrow.names`; 187 `columns = [c for c in known_at.split(layer, names)["tick"] if (layer, c) not in LATER_THAN_ITS_TICK]`; 188 `if "position_on_tape" not in columns:         # not one line a tick (the book pictures): named in NOT_LAID, gone back to`; 189 `checks.need(layer == "book-pictures", f"{layer}: a per-tick layer with no place on the tape among its columns")`; 190 `continue`; 191 `out.append((layer, parts, columns))`; 192 `checks.need(out and out[0][0] == "rows", "the stored rows are not the first per-tick layer")`; 193 `return out`.
READS: `known_at.layers()` (181), `known_at.placing_entry` (183), `known_at.split` (187), `LATER_THAN_ITS_TICK` (187), the part-file listing (182), the schema of part 0 (186), the name `position_on_tape` (188).
LATER THAN ITS OWN ROW: none found. Reads no table rows: the glob (182), the sort of the file names (182), and the parquet schema (186) are file-level. The `sorted` is of file names, not rows.
KNOWN-AT WORD: docstring 176-177: "Every stored per-tick layer and its columns that the known-at table places at the row's own tick, as (layer, parts, columns): the stored rows first, then the others in the table's order."

### stored_rows (`swing_candidates.py` 196-215)
MADE AT: `stored_rows`, `swing_candidates.py` 196-215. Called from `run`, 444.
THE STATEMENTS: 199 `import pyarrow as pa`; 200 `import pyarrow.parquet as pq`; 201 `read = lambda parts, columns: pa.concat_tables([pq.read_table(p, columns=columns) for p in parts])`; 202 `rows = read(layers[0][1], ["position_on_tape", "received_time_ns"])`; 203 `position = rows.column("position_on_tape").to_numpy()`; 204 `received = rows.column("received_time_ns").to_numpy()`; 205 `checks.need(bool(np.all(np.diff(position) > 0)) and bool(np.all(np.diff(received) >= 0)), "the stored rows are not in tape order")`; 206 `for layer, parts, _ in layers[1:]:`; 207 `checks.need(np.array_equal(read(parts, ["position_on_tape"]).column("position_on_tape").to_numpy(), position),`; 208 `f"{layer}: its rows are not the stored rows' places on the tape")`; 209 `gated = np.fromiter((p for p, _ in tape.rows_for_calculations(rows_folder, trade_day, [])), np.int64)`; 210 `book = [(l, p, c) for l, p, c in layers if l == "calc-book_totals"]`; 211 `checks.need(len(book) == 1, "the stored book totals are not among the per-tick layers")`; 212 `names = [c for c in book[0][2] if c != "position_on_tape"]`; 213 `totals = read(book[0][1], names)`; 214 `return dict(position=position, received=received, gated=np.isin(position, gated), book_names=names,`; 215 `book=np.column_stack([totals.column(c).to_numpy(zero_copy_only=False).astype(float) for c in names]))`.
READS: `layers[0][1]` (rows layer parts), `position_on_tape`, `received_time_ns` (202); `position`, `received` (203-205); every other layer's `position_on_tape` (207); `tape.rows_for_calculations` (209; the rows gate's places); `calc-book_totals` columns `names` (212-215).
LATER THAN ITS OWN ROW: 202-215 load every stored row and every book total column for the whole trade day at once; 205 `np.diff(position)`, `np.diff(received)` over the whole table; 207 compares the whole column of each layer to `position`; 209 iterates the whole trade day through the gate; 214-215 `np.isin` and `np.column_stack` over whole columns.
KNOWN-AT WORD: docstring 197-198: "The place on the tape and the received time of EVERY stored row (the rows layer), which of them the rows gate passes, and the book totals so far on every row. Every per-tick layer is held to the same places."

### tape_trades (`swing_candidates.py` 218-230)
MADE AT: `tape_trades`, `swing_candidates.py` 218-230. Called from `run`, 445.
THE STATEMENTS: 220 `kept = LR.table(rows_folder / "crypto-ng-tick" / f"crypto-ng-tick-tape-trades-{day}.parquet", ["position_on_tape", "side", "size"])`; 221 `checks.need(np.array_equal(np.array(kept["position_on_tape"], np.int64), s["position"]), "the stored tape trades were read twice and differ")`; 222 `size = np.array(kept["size"], np.int64)`; 223 `which = {"bought": "buy", "sold": "sell", "no_side": None}`; 224 `checks.need(set(kept["side"]) <= set(which.values()), "a stored tape trade has a side that is not buy, sell or none")`; 225 `out = {}`; 226 `for name, word in which.items():`; 227 `mine = np.array([v == word for v in kept["side"]], bool)`; 228 `out[name] = np.r_[0, np.cumsum(np.where(mine, size, 0))]`; 229 `out["prints_" + name] = np.r_[0, np.cumsum(mine)]`; 230 `return out`.
READS: `crypto-ng-tick-tape-trades` columns `position_on_tape`, `side`, `size` (220-229); `s["position"]` (221).
LATER THAN ITS OWN ROW: 220-229 load and cumulate the whole trade day at once. The cumulative arrays (228, 229) start at 0 and index `j` holds the sum of the prints before `j` (`np.r_[0, ...]`). In `candidates`, `trades[name][k + 1]` (382-383) therefore includes print `k`, the candidate's own print (a fact of the index arithmetic, stated for the caller).
KNOWN-AT WORD: docstring 219: "The stored tape trades' side and size, held to the trades `root.leg_renders.stored` read; with running sums." None known-at.

### new_prices (`swing_candidates.py` 233-237)
MADE AT: `new_prices`, `swing_candidates.py` 233-237.
THE STATEMENTS: 235 `steps = np.round(s["price"] * PS.STEPS_PER_DOLLAR).astype(np.int64)`; 236 `change = np.sign(np.diff(steps))`; 237 `return [(int(k) + 1, int(-change[k])) for k in np.flatnonzero(change != 0)]`.
READS: `s["price"]` (235); `PS.STEPS_PER_DOLLAR` (235); `change` (236-237).
LATER THAN ITS OWN ROW: 236 `np.diff(steps)` and 237 `np.flatnonzero(change != 0)` are whole-array operations over the whole trade day. Each candidate (print `k + 1`) uses `change[k]`, which compares print `k + 1` with print `k` (earlier), so no later print enters a candidate's own value.
KNOWN-AT WORD: docstring 234: "Every 'a new price' candidate, as (the print, +1 up or -1 down), in tape order." None known-at.

### _nearest (`swing_candidates.py` 240-250)
MADE AT: `_nearest`, `swing_candidates.py` 240-250. Called from `candidates`, 293 (`nearest = {sd: _nearest(sd * steps) for sd in (1, -1)}`).
THE STATEMENTS: 243 `n = len(q)`; 244 `before, after, stack = np.full(n, -1, np.int64), np.full(n, n, np.int64), []`; 245 `for k in range(n):`; 246 `while stack and q[stack[-1]] > q[k]:`; 247 `after[stack.pop()] = k`; 248 `before[k] = stack[-1] if stack else -1`; 249 `stack.append(k)`; 250 `return before, after`.
READS: `q` (argument: the mirrored price steps).
LATER THAN ITS OWN ROW: 247 `after[stack.pop()] = k` writes into an EARLIER print's slot the index of the LATER print `k` that first went below it. So `after[j]` (the first print after `j` below its price) is only known when a later print arrives. 245 is a forward pass over the whole trade day (the whole table at once). `before[k]` (248) is set from earlier prints only.
KNOWN-AT WORD: docstring 241-242 defines `before` ("the last print before it at or below its price (-1: none)") and `after` ("the first print after it below its price (len: none)"). None known-at. (`after` is read at 334, and in `candidates` only for the "a new price" branch.)

### line_states (`swing_candidates.py` 253-269)
MADE AT: `line_states`, `swing_candidates.py` 253-269. Called from `candidates`, 292.
THE STATEMENTS: 256 `out = {}`; 257 `for line, name in ST.LINES.items():`; 258 `values = s[name]`; 259 `side = ST.sides_of(values)`; 260 `index = np.arange(len(side))`; 261 `new = np.r_[True, side[1:] != side[:-1]]`; 262 `stay = np.maximum.accumulate(np.where(new, index, 0))` (as part of the dict at 262-263: `d = dict(moments=s[name + "_at"], values=values, side=side, stay=np.maximum.accumulate(np.where(new, index, 0)),`); 263 `humps=ST.humps_of(values)[1], **s["by_tape_place"][line])`; 264 `for sd in (1, -1):`; 265 `off = side != sd`; 266 `first = off & np.r_[True, ~off[:-1]]`; 267 `d[("off", sd)] = np.where(off, np.maximum.accumulate(np.where(first, index, 0)), -1)`; 268 `out[line] = d`; 269 `return out`.
READS: `s[name]` (258); `ST.sides_of` (= `root.crypto_ng_tick.sides_of`, 259); `s[name + "_at"]` (262); `ST.humps_of` (263; `swing_turns.py:157`); `s["by_tape_place"][line]` (263: `print`, `leaving`, `key`).
LATER THAN ITS OWN ROW: none in the content. Whole-array operations at once: 261 is a shift that compares each read with the one before it (`side[j] != side[j - 1]`, earlier); 262 and 267 are `np.maximum.accumulate` from the start of the trade day (each entry is the first index of the current stay or of the current off-stretch, at or before the read); 266 is a shift (`~off[:-1]`, earlier). 263 `ST.humps_of(values)` is whole-array (`swing_turns.py:160`).
KNOWN-AT WORD: none said.

### read_at (`swing_candidates.py` 272-278)
MADE AT: `read_at`, `swing_candidates.py` 272-278. Called from `candidates`, 350.
THE STATEMENTS: 275 `if key % 2 == 0:`; 276 `return int(np.searchsorted(d["key"], key, "right")) - 1`; 277 `lo, hi = int(np.searchsorted(d["key"], key, "left")), int(np.searchsorted(d["key"], key, "right"))`; 278 `return lo + int(np.searchsorted(d["moments"][lo:hi], moment, "right")) - 1`.
READS: `d["key"]` (276-277), `d["moments"]` (278); `key`, `moment` (arguments; `moment` is the candidate's `began`).
LATER THAN ITS OWN ROW: none in the content. Each result is the last read at or before the place (276-277, `searchsorted` over the whole key table) or at or before the candidate's moment (278).
KNOWN-AT WORD: docstring 273-274: "The last read of a line up to a place on the tape (`key` as `root.swing_turns.by_tape_place` numbers it; among reads of trades leaving after the same print, those up to `moment`). -1: none yet."

### candidates (`swing_candidates.py` 281-395)
MADE AT: `candidates`, `swing_candidates.py` 281-393; the list `out` (304) gets one dict `r` per candidate at 392. Called from `run`, 445.
INPUTS: `swings` (the swing list, `PS.swings`, 440): read at 285-288 (`direction`, `origin_first_position_on_tape`, `origin_last_position_on_tape`) and at 342-343 (`swing`, `touch`, `steps`). `found` (the step-2 humps, `ST.humps`, 442): read at 298-303 (`line`, `hump`, `side`, `began_received_ns`, `direction`), and in full as `step2=f` (303), copied at 329-331 (14 keys). `stored`, `trades`, `s`.

THE STATEMENTS (all of 282-392, quoted without indentation):
282 `"""One line a candidate: the columns of OWN, PER_LINE for both lines, `over.` for the four stretches, and CAME."""` (docstring)
283 `place = {int(p): i for i, p in enumerate(s["position"])}`
284 `# step 1's swings of each way, by the prints their origin stays at` (comment)
285 `for sd, way in ((1, "up"), (-1, "down")):`
286 `mine = [w for w in swings if w["direction"] == way]`
287 `origins[sd] = (np.array([place[w["origin_first_position_on_tape"]] for w in mine], np.int64),`
288 `np.array([place[w["origin_last_position_on_tape"]] for w in mine], np.int64), mine)`
289 `row_of = {int(p): i for i, p in enumerate(stored["position"])}`
290 `steps = np.round(s["price"] * PS.STEPS_PER_DOLLAR).astype(np.int64)`
291 `at, n = s["time"], len(s["time"])`
292 `lines = line_states(s)`
293 `nearest = {sd: _nearest(sd * steps) for sd in (1, -1)}`
294 `made = []`
295 `for k, sd in new_prices(s):`
296 `made.append(dict(candidate=KINDS[0], sd=sd, k=k, key=2 * k, began=int(at[k]), leaving=False, line=None, hump=None, a=None, step2=None))`
297 `for f in found:`
298 `d = lines[f["line"]]`
299 `a, _, side = d["humps"][f["hump"]]              # the hump's own first read, by its number in step 2's table`
300 `checks.need(int(d["moments"][a]) == f["began_received_ns"] and ST.SIDE[side] == f["side"],`
301 `"a hump of step 2 was not found among the line's reads")`
302 `made.append(dict(candidate=KINDS[1], sd=1 if f["direction"] == "up" else -1, k=int(d["print"][a]), key=int(d["key"][a]),`
303 `began=f["began_received_ns"], leaving=bool(d["leaving"][a]), line=f["line"], hump=f["hump"], a=a, step2=f))`
304 `out = []`
305 `for c in made:`
306 `sd, k, began = c["sd"], c["k"], c["began"]`
307 `q = sd * steps`
308 `r = {name: None for name, _, _ in OWN + CAME}`
309 `if c["leaving"] or k < 0:`
310 `row = int(np.searchsorted(stored["received"], began, "right")) - 1`
311 `else:`
312 `row = row_of[int(s["position"][k])]`
313 `checks.need(row >= 0 and bool(stored["gated"][row]), "a candidate's row is not one the rows gate passes")`
314 `r.update(trade_day=day, candidate=c["candidate"], direction="up" if sd == 1 else "down", line=c["line"], hump=c["hump"],`
315 `began_received_ns=began, began_by="trades leaving" if c["leaving"] else "a trade",`
316 `row_position_on_tape=int(stored["position"][row]), row_received_ns=int(stored["received"][row]),`
317 `row_shares_the_moment=bool(stored["received"][row] == began) if c["leaving"] else None, _row=row)`
318 `if k >= 0:`
319 `r.update(print_position_on_tape=int(s["position"][k]), print_price=float(s["price"][k]))`
320 `j = int(nearest[sd][0][k])`
321 `if j < k - 1:                               # a way in: prints above the candidate's price since price was last at or below it`
322 `high = int(q[j + 1:k].max())`
323 `high_at = j + 1 + int(np.flatnonzero(q[j + 1:k] == high)[-1])`
324 `r.update(price_last_at_or_below="not on this trade day" if j < 0 else "at this price" if q[j] == q[k] else "below it",`
325 `fell_from_price=float(s["price"][high_at]), fell_from_position_on_tape=int(s["position"][high_at]),`
326 `steps_fell=int(high - q[k]), seconds_fell=(began - int(at[high_at])) / NS_PER_SECOND, tape_trades_fell=k - high_at)`
327 `f = c["step2"]`
328 `if f is not None:`
329 `for name in ("low_price", "low_position_on_tape", "steps_from_the_low", "seconds_from_the_low", "tape_trades_from_the_low",`
330 `"steps_still_to_go", "furthest_position_on_tape", "seconds_to_the_furthest", "steps_dipped_first", "low_broken",`
331 `"seconds_to_the_break", "low_is_swing", "low_swing_touch", "low_swing_steps"):`
332 `r[name] = f[name]`
333 `else:`
334 `broke = int(nearest[sd][1][k])`
335 `top_at = k + int(np.argmax(q[k:broke]))`
336 `r.update(low_price=float(s["price"][k]), low_position_on_tape=int(s["position"][k]), steps_from_the_low=0,`
337 `seconds_from_the_low=0.0, tape_trades_from_the_low=0, steps_still_to_go=int(q[top_at] - q[k]),`
338 `furthest_position_on_tape=int(s["position"][top_at]), seconds_to_the_furthest=(int(at[top_at]) - began) / NS_PER_SECOND,`
339 `steps_dipped_first=0, low_broken=broke < n, seconds_to_the_break=None if broke >= n else (int(at[broke]) - began) / NS_PER_SECOND)`
340 `first, last, mine = origins[sd]`
341 `w = int(np.searchsorted(first, k, "right")) - 1`
342 `if w >= 0 and k <= last[w]:                 # the candidate's print is in the stay a swing of step 1 came out of`
343 `r.update(low_is_swing=mine[w]["swing"], low_swing_touch=mine[w]["touch"], low_swing_steps=mine[w]["steps"])`
344 `starts = {}                                     # each stretch: (its first print, the last row before it, its first moment)`
345 `for span, seconds in SPANS.items():`
346 `starts[span] = (int(np.searchsorted(at, began - seconds * NS_PER_SECOND, "right")),`
347 `int(np.searchsorted(stored["received"], began - seconds * NS_PER_SECOND, "right")) - 1,`
348 `began - seconds * NS_PER_SECOND)`
349 `for line, d in lines.items():`
350 `i = c["a"] if c["line"] == line else read_at(d, c["key"], began)`
351 `starts["off" + line[4:]] = None`
352 `if i < 0:`
353 `continue`
354 `here = int(d["side"][i])`
355 `stay = int(d["stay"][i])`
356 `r.update({f"{line}_value_at": _f(d["values"][i]), f"{line}_stands": STANDS[here * sd], f"{line}_stood_so_since_received_ns": int(d["moments"][stay]),`
357 `f"{line}_seconds_stood_so": (began - int(d["moments"][stay])) / NS_PER_SECOND})`
358 `before = i - 1 if (c["line"] == line and i > 0) else i if here != sd else -1`
359 `since = int(d[("off", sd)][before]) if before >= 0 else -1`
360 `if since < 0:`
361 `continue`
362 `last = before`
363 `other = [x for x in range(since, last + 1) if d["side"][x] == -sd]`
364 `far = max(other, key=lambda x: abs(d["values"][x])) if other else None`
365 `moment = int(d["moments"][since])`
366 `r.update({f"{line}_off_this_side_since_received_ns": moment, f"{line}_seconds_off_this_side": (began - moment) / NS_PER_SECOND,`
367 `f"{line}_off_since_the_days_first_read": since == 0,`
368 `f"{line}_most_one_sided_off_this_side": None if far is None else float(d["values"][far])})`
369 `key = int(d["key"][since])`
370 `if key % 2 == 0:  # a trade took the line off this side: the stretch begins with that trade's tick`
371 `starts["off" + line[4:]] = (key // 2, row_of[int(s["position"][key // 2])] - 1, moment)`
372 `else:  # trades leaving took it off: the stretch begins after that moment`
373 `starts["off" + line[4:]] = ((key + 1) // 2, int(np.searchsorted(stored["received"], moment, "right")) - 1, moment)`
374 `for stretch in STRETCHES:`
375 `if starts[stretch] is None or k < 0:`
376 `continue`
377 `w, row0, moment = starts[stretch]`
378 `w = min(w, k + 1)`
379 `o = {"seconds": (began - moment) / NS_PER_SECOND}`
380 `for name in TAPE_SIDES:`
381 `o[name] = int(trades[name][k + 1] - trades[name][w])`
382 `o["prints_" + name] = int(trades["prints_" + name][k + 1] - trades["prints_" + name][w])`
383 `o["steps_moved"] = int(q[k] - q[w - 1]) if w >= 1 else None`
384 `inside = q[w:k + 1]`
385 `o["steps_above_the_low_inside"] = int(q[k] - inside.min()) if len(inside) else None`
386 `o["steps_below_the_high_inside"] = int(inside.max() - q[k]) if len(inside) else None`
387 `if 0 <= row0 <= row:  # empty where the stretch reaches back before the trade day's first tick`
388 `o.update({name: None if np.isnan(v) else int(v)`
389 `for name, v in zip(stored["book_names"], stored["book"][row] - stored["book"][row0])})`
390 `r.update({f"over.{stretch}.{name}": v for name, v in o.items()})`
391 `out.append(r)`
392 `return out`

HOW A ROW OF KIND "a line came over" IS MADE (in order, `candidates`): 297-303 create the candidate (its print `k` and `key` from `d["print"][a]` and `d["key"][a]`, its `began` from step-2's `f["began_received_ns"]`, `leaving` from `d["leaving"][a]`, `step2 = f`). 305-317: the row (`_row`) is the last stored row received up to `began` if trades left the span (309-310), else the stored row of the print (312). 319 print position and price. 320-326: the way in (`seconds_fell`, `steps_fell`, and the `fell_from`, `price_last_at_or_below`, `tape_trades_fell` columns), only if `j < k - 1`. 327-332: the step-2 CAME columns are copied from the step-2 row (the `else` branch 333-343 is NOT run for this kind). 344-391: the stretches and the `over.` columns (for each line, `read_at` or `c["a"]`, and the stretches 20s, 60s, off20, off60). 392 appends.

READS (every column, array, table, function): `swings` (285-288, 342-343); `found` entries `line`, `hump`, `side`, `began_received_ns`, `direction` (298-303), `f` (327-332); `d["humps"]`, `d["moments"]`, `d["print"]`, `d["key"]`, `d["leaving"]` (298-303); `stored["position"]`, `stored["received"]`, `stored["gated"]`, `stored["book"]`, `stored["book_names"]` (289, 310-317, 313, 347, 388-389); `s["position"]`, `s["price"]`, `s["time"]` (283, 290-291, 312, 319, 325, 338); `trades` (381-382); `lines` (line_states, 292); `nearest` (320, 334); `origins` (340-343); `read_at` (350); `_f` (356); `STANDS` (356); `STRETCHES`, `SPANS`, `TAPE_SIDES` (module constants); `ST.SIDE` (300); `PS.STEPS_PER_DOLLAR` (290); `NS_PER_SECOND`; `checks.need` (300, 313).

LATER THAN ITS OWN ROW:
- 292-293: `line_states(s)` and `_nearest` run over the whole trade day at once (whole-array; see those blocks). `_nearest`'s `after` values are later prints (see `_nearest`, line 247).
- 285-288 and 297-303: the swing list and the humps list are whole-day lists read by index (`mine`, `d["humps"][f["hump"]]`).
- 310: `np.searchsorted(stored["received"], began, "right")` over the whole table (result at or before `began`).
- 327-332 (a line came over): copies FROM the step-2 table the fields `steps_still_to_go`, `furthest_position_on_tape`, `seconds_to_the_furthest`, `steps_dipped_first`, `low_broken`, `seconds_to_the_break`, `low_is_swing`, `low_swing_touch`, `low_swing_steps`, which `swing_turns.py` `humps` builds from LATER reads (`swing_turns.py:313-331`; `swing_turns.py:139-141`, AFTERWARDS). So these columns of a "line came over" row are later values, copied.
- 334-339 (a new price only): `broke = int(nearest[sd][1][k])` (the first print after `k` below its price: a later print), `top_at = k + int(np.argmax(q[k:broke]))`, `low_broken=broke < n`, `seconds_to_the_break`.
- 341-343 (a new price only): `k <= last[w]` reads the swing's origin stay end (`origin_last_position_on_tape`), which can be later than `k`; `mine[w]["swing"]`, `["touch"]`, `["steps"]` are whole-swing values.
- 344-348: `np.searchsorted(at, ...)` and `np.searchsorted(stored["received"], ...)` over the whole table, results at or before `began - seconds`.
- 350, 358-373: `read_at` and `d[("off", sd)]`, `d["stay"]`, `d["side"]` are earlier-or-at reads.
- 381-382: `trades[name][k + 1]` (the cumulative at `k + 1`, which includes print `k`, the candidate's own print; the tape_trades block).
- 387-389: `stored["book"][row] - stored["book"][row0]`: the book total on the candidate's row less the total at the stretch's first row (`row0 <= row`).
- Everything in 309-326, 356-368, 383-386 is at or before the candidate. None found later.

KNOWN-AT WORD: 17-18: "BESIDE EACH CANDIDATE, KNOWN AT ITS TICK (nothing later of the tape is in any of these; a read of a line and a row are laid by their place on the tape, never by the nanosecond alone):". 70: `AT_THE_TICK = "at the candidate's tick: nothing of the tape later than the candidate is in it"`. 37-38: "AFTERWARDS (known only once price has printed beyond the low, or the trade day has ended): how far price went the candidate's way before that, when, and whether the low was passed. FURTHER IS BETTER; there is no pass mark." 71: `AFTERWARDS = "only afterwards: once price has printed beyond the low or the trade day has ended"`.

### candidate (step-3 column)
MADE AT: `candidates`, `swing_candidates.py` 296 (kind 0), 302 (kind 1, `candidate=KINDS[1]`), 314 (`candidate=c["candidate"]`).
THE STATEMENTS: 296 `made.append(dict(candidate=KINDS[0], ...))`; 302 `made.append(dict(candidate=KINDS[1], ...`; 314 `r.update(trade_day=day, candidate=c["candidate"], ...`.
READS: `KINDS` (66).
LATER THAN ITS OWN ROW: none found in 296, 302, 314.
KNOWN-AT WORD: OWN line 77: `("candidate", "the kind of candidate: 'a new price' or 'a line came over'", AT_THE_TICK)`, AT_THE_TICK (line 70).

### line (step-3 column)
MADE AT: `candidates`, `swing_candidates.py` 302-303 (`line=f["line"]`) and 314 (`line=c["line"]`).
THE STATEMENTS: 302-303 `..., line=f["line"], hump=f["hump"], a=a, step2=f))` (the second line of the statement); 314 `line=c["line"]`.
READS: `f["line"]` (step-2 `ST.humps` 294, `line=line`); `c["line"]`.
LATER THAN ITS OWN ROW: none found.
KNOWN-AT WORD: OWN line 79 (AT_THE_TICK).

### hump (step-3 column)
MADE AT: `candidates`, `swing_candidates.py` 303 (`hump=f["hump"]`) and 314 (`hump=c["hump"]`).
THE STATEMENTS: 303 (above); 314 `hump=c["hump"]`.
READS: `f["hump"]` = the `number` in `swing_turns.py:283` (from `enumerate(found)` over `humps_of`'s whole list, 160).
LATER THAN ITS OWN ROW: none in the candidate statements. The number is a position in a list built over the whole line at once (`swing_turns.py:160`).
KNOWN-AT WORD: OWN line 80 (AT_THE_TICK).

### direction (step-3 column)
MADE AT: `candidates`, `swing_candidates.py` 302 (`sd=1 if f["direction"] == "up" else -1`) and 314 (`direction="up" if sd == 1 else "down"`).
THE STATEMENTS: 302 (above); 314 `r.update(trade_day=day, candidate=c["candidate"], direction="up" if sd == 1 else "down", line=c["line"], hump=c["hump"],`.
READS: `f["direction"]` (step-2 `swing_turns.py:284`); `sd`.
LATER THAN ITS OWN ROW: none found in these statements. For a new price, `sd` comes from `new_prices` (236, a whole-array diff; each candidate uses an earlier print pair).
KNOWN-AT WORD: OWN line 78 (AT_THE_TICK).

### began_received_ns (step-3 column)
MADE AT: `candidates`, `swing_candidates.py` 296 (`began=int(at[k])`), 303 (`began=f["began_received_ns"]`), 315 (`began_received_ns=began`).
THE STATEMENTS: 296 (above); 303 (above); 315 `began_received_ns=began, began_by="trades leaving" if c["leaving"] else "a trade",`.
READS: `at` (`s["time"]`, 291); `f["began_received_ns"]` (step-2 `swing_turns.py:294`, `moments[a]`).
LATER THAN ITS OWN ROW: none found.
KNOWN-AT WORD: OWN line 81 (AT_THE_TICK): "the candidate's moment: its print's received time, or the moment trades left the line's span".

### print_position_on_tape (step-3 column)
MADE AT: `candidates`, `swing_candidates.py` 319 (`r.update(print_position_on_tape=int(s["position"][k]), print_price=float(s["price"][k]))`); `k` from 296 (`k` of `new_prices`) or 302 (`k=int(d["print"][a])`).
THE STATEMENTS: 319 (above); 302 `k=int(d["print"][a])`.
READS: `s["position"]`, `s["price"]` at `k`; `d["print"]` (`by_tape_place`, `swing_turns.py:184`, a `searchsorted` over the whole time table giving a print at or before the read).
LATER THAN ITS OWN ROW: none found in 319 or 302. (Upstream: `by_tape_place` searches the whole time table, `swing_turns.py:184`.)
KNOWN-AT WORD: OWN line 83 (AT_THE_TICK): "the print standing at the candidate: its own print, or the last before trades leaving".

### seconds_fell (step-3 column)
MADE AT: `candidates`, `swing_candidates.py` 326 (inside the way-in `if j < k - 1:` branch, 321).
THE STATEMENTS: 320 `j = int(nearest[sd][0][k])`; 321 `if j < k - 1:  # a way in: prints above the candidate's price since price was last at or below it`; 322 `high = int(q[j + 1:k].max())`; 323 `high_at = j + 1 + int(np.flatnonzero(q[j + 1:k] == high)[-1])`; 326 `steps_fell=int(high - q[k]), seconds_fell=(began - int(at[high_at])) / NS_PER_SECOND, tape_trades_fell=k - high_at)`.
READS: `nearest[sd][0]` (`before`, the last print before `k` at or below its price, set at `_nearest` 248); `q[j + 1:k]` (earlier prints only); `at[high_at]`; `began`.
LATER THAN ITS OWN ROW: none found in 320-326. Every read is before `k`.
KNOWN-AT WORD: OWN line 100 (AT_THE_TICK): "seconds from that high's print to the candidate".

### steps_fell (step-3 column)
MADE AT: `candidates`, `swing_candidates.py` 326 (same branch as seconds_fell).
THE STATEMENTS: 326 `steps_fell=int(high - q[k]),` (above).
READS: `high` (322), `q[k]`.
LATER THAN ITS OWN ROW: none found.
KNOWN-AT WORD: OWN line 99 (AT_THE_TICK).

### line20_stands (step-3 column, built by a name)
MADE AT: `candidates`, `swing_candidates.py` 356 (`f"{line}_stands": STANDS[here * sd]`), with `line = "line20"`. Named in `own_columns`, 399-400 (`names += [(f"{line}_{name}", ...)` with `PER_LINE` name `stands`, line 105).
THE STATEMENTS: 350 `i = c["a"] if c["line"] == line else read_at(d, c["key"], began)`; 354 `here = int(d["side"][i])`; 356 `r.update({f"{line}_value_at": _f(d["values"][i]), f"{line}_stands": STANDS[here * sd], ...` (above). `STANDS` (69): `{1: "on this side", -1: "on the other side", 0: "at zero or empty"}`.
READS: `c["a"]` (a hump's own first read, for its own line); `read_at` (350, `swing_candidates.py:272-278`); `d["side"]` (`line_states` 259-263); `sd`.
LATER THAN ITS OWN ROW: none found in 350, 354, 356. `read_at` returns a read at or before the candidate (see `read_at`). `d["side"]` comes from `ST.sides_of` (259), not read here.
KNOWN-AT WORD: `own_columns` 400 gives the per-line columns `AT_THE_TICK`. PER_LINE line 105: "where the line stands at the candidate: on this side (the candidate's), on the other side, at zero or empty".
Note for the caller: the literal name `line20_stands` does not appear in the code; it is built (see MADE AT).

### line60_stands (step-3 column, built by a name)
MADE AT: as line20_stands, with `line = "line60"`: `swing_candidates.py` 350, 354, 356, and the names at 399-400.
THE STATEMENTS: as for line20_stands.
READS: as for line20_stands, with `line60` (`ST.LINES` 257 maps `line60` to `dipole`).
LATER THAN ITS OWN ROW: none found.
KNOWN-AT WORD: as for line20_stands.

## (D) NAMED THINGS NOT FOUND AS WRITTEN

- None of the named things is missing from the assigned lines. All of them were found: `humps_of` (157-163), `by_tape_place` (168-190), `quote_rows` (191-204), `turns` (207-264), `FROM_THE_LIST` (71-74), `humps` (265-335), `HUMP_COLUMNS` (105-152), `LINES` (69), `AT_ITS_BEGINNING` (102-103), `KINDS` (66), `LATER_THAN_ITS_TICK` (140-145), `tick_layers` (175-193), `stored_rows` (196-215), `tape_trades` (218-230), `new_prices` (233-237), `_nearest` (240-250), `line_states` (253-269), `read_at` (272-278), `candidates` (281-393), and the step-3 columns `candidate`, `line`, `hump`, `direction`, `began_received_ns`, `print_position_on_tape`, `seconds_fell`, `steps_fell` (all as literal names in `OWN`, 76-101).
- `line20_stands` and `line60_stands` are not literal strings in the code. They are built by f-string at `swing_candidates.py:356` and by `own_columns` at 399-400 (`f"{line}_{name}"`, with the PER_LINE name `stands`, line 105).
- In `humps`, the names `low_is_swing`, `low_swing_touch`, `low_swing_steps` and the rest are in `HUMP_COLUMNS` (139-141) and are assigned at 324-327.

## (E) OTHER PROGRAMS CALLED IN THE MAKING OF A NAMED THING

`swing_turns.py`:
- `root.crypto_ng_tick.sides_of`: 159 (`humps_of`); imported at 64.
- `root.leg_renders.table` (`LR.table`): 177 (`by_tape_place`). `LR.LINES` (dict; `LR.LINES[name][0]`): 177. `LR.PRICE_UNIT`: 203 (`quote_rows`). `LR.stored`: 398 (`run`).
- `root.tape.rows_for_calculations`: 195 (`quote_rows`).
- `root.price_swings.swings` (`PS.swings`): 401 (`run`). `PS.WAYS`: 222 (`turns`), 271 (`humps`). `PS.STEPS_PER_DOLLAR`: 210 (`turns`), 268 (`humps`). `PS.refuse_the_test_day`: 393 (`run`).
- `root.calendar` `NS_PER_SECOND`: 63 (import); used at 246, 257, 259 (`turns`), 294-331 (`humps`). `parse_trade_day` 392 (`run`); `trade_day_bounds` 399 (`run`).
- `root.checks.need` (`checks.need`): 179, 182, 183, 186 (`by_tape_place`); 198 (`quote_rows`); 400 (`run`).
- `swing_turns.humps_of`: 214 (`turns`), 281 (`humps`).
- `swing_turns.by_tape_place`: 402 (`run`). `swing_turns.quote_rows`: 404 (`run`). `swing_turns.turns`: 403 (`run`). `swing_turns.humps`: 404 (`run`).
- `_number` (local, 164-165): 232-234 (`turns`).

`swing_candidates.py`:
- `root.price_swings.STEPS_PER_DOLLAR` (`PS.STEPS_PER_DOLLAR`): 235 (`new_prices`), 290 (`candidates`). `PS.swings`: 440 (`run`). `PS.refuse_the_test_day`: 432 (`run`).
- `root.leg_renders.table` (`LR.table`): 220 (`tape_trades`). `LR.stored`: 437 (`run`).
- `root.swing_turns.sides_of` (= `root.crypto_ng_tick.sides_of`, via `ST`): 259 (`line_states`).
- `root.swing_turns.humps_of` (`ST.humps_of`): 263 (`line_states`).
- `root.swing_turns.LINES` (`ST.LINES`): 257 (`line_states`), 399 (`own_columns`).
- `root.swing_turns.SIDE` (`ST.SIDE`): 300 (`candidates`).
- `root.swing_turns.by_tape_place` (`ST.by_tape_place`): 441 (`run`).
- `root.swing_turns.humps` (`ST.humps`): 442 (`run`). `root.swing_turns.quote_rows` (`ST.quote_rows`): 442 (`run`).
- `tools.kgraph.known_at.layers`: 181 (`tick_layers`). `known_at.placing_entry`: 183. `known_at.split`: 187.
- `trade_renders.trade_day_bounds` (`trade_day_bounds`): 438 (`run`).
- `root.tape.rows_for_calculations`: 209 (`stored_rows`), 442 via `ST.quote_rows`.
- `root.checks.need` (`checks.need`): 189, 192 (`tick_layers`); 205-208, 211 (`stored_rows`); 221, 224 (`tape_trades`); 300-301, 313 (`candidates`); 400, 434-435 (`run`).
- `root.calendar` `NS_PER_SECOND` (import at 59, via `price_swings`).

## (F) GAPS

- NOT READ (outside the assigned lines, by design): `root/price_swings.py` (`swings`, `WAYS`, `STEPS_PER_DOLLAR`, `side`, `refuse_the_test_day`); `root/leg_renders.py` (`stored`, `table`, `LINES`, `PRICE_UNIT`); `root/tape.py` (`rows_for_calculations`); `root/crypto_ng_tick.py` (`sides_of`: whether it is a whole-array or a per-read function is unknown to this scout); `root/checks.py`; `root/calendar.py`; `root/trade_renders.py` (`trade_day_bounds`); `tools/kgraph/known_at.py` (`layers`, `placing_entry`, `split`, and the tick entries); `root/research_columns.py` (named only inside a string at `swing_candidates.py:142-143`).
- The timing of the swing list's own fields (`touch`, `steps`, `steps_into_the_origin`, `swing`, `furthest_*`, `broken`, `break_*`, `origin_last_position_on_tape`) is taken from the program's own text only (`swing_turns.py:419`), not from `price_swings.py`.
- Assigned, read whole, not named, so without a block: `swing_turns.py` `when_the_line_came_over` (343-353), `WORDS` (356-357), `_count` (336-340), `counts_of` (360-386), `run` (389-427), `main` (430-441). `swing_candidates.py` `_f` (171-172), `own_columns` (396-412), `how_far` (415-425), `run` (428-482), `main` (485-495). Their file-opening statements are in (B). `swing_candidates.py` `run` 449-450 (`np.argsort` of the candidate rows) and 452-462 (take of every laid column from every part) are whole-table operations not blocked here.
- The per-line statement quotes for `humps` columns sit under the one `f.update` (294-302) and the one `f.update` (320-331), which are quoted once and cited by line.
- Per the brief, no program was run, and nothing was interpreted beyond the program's own statements.
