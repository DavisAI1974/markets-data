# Scout run 1080 (Haiku; 2026-12-27 UTC, fiftieth session): the trace of what the 42 pieces of the 86 stacks need, after Greg's words of 2026-12-27 on entry N-28 (a real-time ROOT that makes only the necessary calculations; a new list from scratch): root/swing_trades.py, whole (lines 1 to 812): its hand-back, word for word

# Scout run 1080: hand-back

Program read: `/home/user/out/s50/programs/root/swing_trades.py` (byte copy of Markets `697d49e`). Pointers are `root/swing_trades.py:<line>`. Other modules are named as they are imported (`SL` = swing_lows, `SB` = swing_bails, `PS` = price_swings, `LR` = leg_renders, `ST` = swing_turns, `SC` = swing_candidates).

## (A) LINES READ

root/swing_trades.py lines 1-300, 301-550 and 551-812 (three Reads by offset and limit, none cut). Every assigned line 1-812 was read. Also read: the brief, `head.md`, and `WHAT_THE_42_PIECES_READ_20261227.md`.

## (B) INPUTS OPENED (in the assigned lines)

- root/swing_trades.py:266 `glob(f"calc-research_columns-{day}-part*.parquet")` in the daily files folder; 268 `pq.read_table(p, columns=["position_on_tape", "exhaustion_20s", "dipole_60s"])`. Called from `run` at 764 (`lines_at_the_ticks`, 261-273).
- root/swing_trades.py:739 `rows_folder / "afterwards" / "swing-rides" / f"research-swing-rides-{day}.parquet"`; 741 `pq.read_table(path, columns=RIDES_COLUMNS)`. Called from `run` at 769 (`rides_table`, 737-742).
- root/swing_trades.py:765 `LR.table(rows_folder / "afterwards" / "swing-lows" / f"research-swing-lows-{day}.parquet", LOWS_COLUMNS)`.
- root/swing_trades.py:766 `LR.table(rows_folder / "afterwards" / "swing-candidates" / f"research-swing-candidates-{day}.parquet", STEP_3_COLUMNS)`.
- root/swing_trades.py:759 `s = LR.stored(rows_folder, day)`: opens the day's stored trades; file pattern not in these lines (gap).
- root/swing_trades.py:760 `s["by_tape_place"] = ST.by_tape_place(rows_folder, day, s)`: gap.
- root/swing_trades.py:763 `r = SL.stored_rows(rows_folder, trade_day)`: stored rows; gap.
- Not inputs: writes at 771-773 and 797; 785 reads back the file it wrote (its sha256).

## (C) THE NAMED THINGS

### trade_line
MADE AT: `trades`, root/swing_trades.py:404-582 (record `f` created at 425, filled by `f.update` at 458-483, line 459 holds it); numbering from `the_starts`, 310-329.
THE STATEMENTS:
- 410 `    made = the_starts(lows, ways)`
- 314 `    checks.need(lows["low_line"] == list(range(len(lows["low_line"]))), "the lows table's lines are not numbered from 0 in order")`
- 327 `    for (p, kind, minus_sd, level) in sorted(found):`
- 417 `    for number, t in enumerate(made):`
- 459 `            trade_day=day, trade_line=number, kind=KINDS[prefix], direction="up" if sd == 1 else "down",`
READS: `lows["low_line"]` (LOWS_COLUMNS, 129; line 314 only); `found` (315-325, built from `lows["direction"]` 316, `lows["print_number"]` 317, `ways[sd]["q"]` 318, `lows["low_price"]` 319, `lows[f"{start}_given"]` 322, `lows[f"{start}_print_number"]` 324, `lows[f"{prefix}_bail_level_steps_from_the_low"]` 325); `made`; `number` (from 417).
LATER THAN ITS OWN ROW: line 327 `sorted(found)`: a sort over the keys of every start of the trade day, before any number is given. Line 314: a check over the whole lows table.
KNOWN-AT WORD: root/swing_trades.py:149 `("trade_line", "A KEY: the line's number in this table, from 0, in the order of the start prints", A_KEY)`; A_KEY = "a key, never a reading" (145).

### kind
MADE AT: `the_starts`, root/swing_trades.py:310-329 (prefix in 328); `trades` 418 and 459.
THE STATEMENTS:
- 328 `        out.append(dict(p=int(p), prefix=ORDER[kind], sd=-minus_sd, level=int(level), lows=found[(p, kind, minus_sd, level)]))`
- 418 `        p, sd, level, prefix, mine = t["p"], t["sd"], t["level"], t["prefix"], t["lows"]`
- 459 `            trade_day=day, trade_line=number, kind=KINDS[prefix], direction="up" if sd == 1 else "down",`
- 96-98 `KINDS = {"at_the_low": "at the low", "above": "above", "higher_under_the_low": "higher, under the low",` / `"higher_under_the_higher_low": "higher, under the higher low", "back": "back"}` / `ORDER = list(KINDS)`
READS: `ORDER` (98), `KINDS` (96-97), `found` keys (325), `lows["print_number"]` (317), `lows["direction"]` (316), `START_OF` (99, built from `SL.SETS`, not read), `lows[*_given]` (322), `lows[*_print_number]` (324).
LATER THAN ITS OWN ROW: 327 `sorted(found)` (sort over every start of the day), as for trade_line.
KNOWN-AT WORD: root/swing_trades.py:150 `("kind", "THE KIND OF START: " + ...`, AT_THE_START. AT_THE_START (140) = "at the start print's own tick: nothing of the tape later than the start print is in it".

### direction
MADE AT: `the_starts` 316 and 328; `trades` 459.
THE STATEMENTS:
- 316 `        sd = PS.WAYS[lows["direction"][i]]`
- 328 (as in kind, `sd=-minus_sd`)
- 459 `            trade_day=day, trade_line=number, kind=KINDS[prefix], direction="up" if sd == 1 else "down",`
READS: `lows["direction"]` (LOWS_COLUMNS 129, read at 316); `PS.WAYS` (316); `sd` (418).
LATER THAN ITS OWN ROW: none found in lines 316 and 459; the sort at 327 applies to the whole set as for trade_line.
KNOWN-AT WORD: root/swing_trades.py:151 `("direction", "up: bought at a low; down: sold at a high (the same trade turned over)", AT_THE_START)`.

### no_start
MADE AT: `trades`, root/swing_trades.py:452-455 (loop), 466 (field), 484-486 (the early `continue`).
THE STATEMENTS:
- 423 `        settled = int(eop[p])`
- 452 `        j, no_start = p + 1, False`
- 453 `        while j < n and eop[j] == settled:                  # the prints of the start's own event after the start print`
- 454 `            no_start = no_start or bool(q[j] < level)`
- 455 `            j += 1`
- 466 `            origin_position_on_tape=int(position[origin]), origin_received_ns=int(received[origin]), no_start=NO_START if no_start else "",`
- 484-486 `        if no_start:` / `            out.append(f)` / `            continue`
READS: `eop` (406, `ways["end_of_print"]`), `settled` (423), `n` (407), `q` (420, `w["q"]`), `level` (418).
LATER THAN ITS OWN ROW: 453-455 read each later print after the start print while `eop[j] == settled`, i.e. the prints of the start's own exchange event, which ends at the origin (424). Reads stop at the origin row; none beyond it in this statement.
KNOWN-AT WORD: root/swing_trades.py:172-173 `("no_start", "empty, or " + repr(NO_START) + ...", AT_THE_ORIGIN_KNOWN)`. AT_THE_ORIGIN_KNOWN (141) = "at the origin (the last row of the start print's own exchange event): nothing of the tape later than that row is in it".

### origin_position_on_tape
MADE AT: `trades`, root/swing_trades.py:466; origin set at 424.
THE STATEMENTS:
- 406 `    ends, row, eop, standing = ways["ends"], ways["row"], ways["end_of_print"], ways["standing"]`
- 408 `    position, received, at = r["position"], r["received"], s["time"].astype(np.int64)`
- 423 `        settled = int(eop[p])`
- 424 `        origin = int(ends[settled])`
- 466 `            origin_position_on_tape=int(position[origin]), origin_received_ns=int(received[origin]), no_start=NO_START if no_start else "",`
READS: `ways["ends"]`, `ways["end_of_print"]`, `ways["row"]`, `ways["standing"]` (all from `SL.by_way` via `prepared`, 276-307; not read); `r["position"]` (SL.stored_rows, not read); `p` (418).
LATER THAN ITS OWN ROW: none found in lines 406, 408, 423, 424, 466 (the origin is the row of the start's own event's end, indexed through `eop`/`ends`).
KNOWN-AT WORD: root/swing_trades.py:170 `("origin_position_on_tape", "THE ORIGIN: the last row of the start print's own exchange event. The trade begins here", AT_THE_ORIGIN_KNOWN)`.

### origin_received_ns
MADE AT: `trades`, root/swing_trades.py:466 (`origin_received_ns=int(received[origin])`); same origin as above (424).
THE STATEMENTS: 408 and 424 as above; 466 `origin_received_ns=int(received[origin])`.
READS: `r["received"]` (SL.stored_rows, not read); `origin` (424).
LATER THAN ITS OWN ROW: none found in lines 408, 424, 466.
KNOWN-AT WORD: root/swing_trades.py:171 `("origin_received_ns", "its received time", AT_THE_ORIGIN_KNOWN)`.

### origin_best_bid
MADE AT: `trades`, root/swing_trades.py:467; `dollars` lambda at 414.
THE STATEMENTS:
- 414 `    dollars = lambda steps: None if np.isnan(steps) else float(steps) / PS.STEPS_PER_DOLLAR`
- 424 `        origin = int(ends[settled])`
- 467 `            origin_best_bid=dollars(r["best_bid"][origin]), origin_best_ask=dollars(r["best_ask"][origin]),`
READS: `r["best_bid"]` (SL.stored_rows, not read), `origin` (424), `PS.STEPS_PER_DOLLAR` (414).
LATER THAN ITS OWN ROW: none found in lines 414, 424, 467 (reads the origin row only).
KNOWN-AT WORD: root/swing_trades.py:174 `("origin_best_bid", "the best bid at the origin, dollars (empty: none)", AT_THE_ORIGIN_KNOWN)`.

### origin_best_ask
MADE AT: `trades`, root/swing_trades.py:467 (ask part); `dollars` 414.
THE STATEMENTS: 414, 424 as above; 467 (the ask part `origin_best_ask=dollars(r["best_ask"][origin])`).
READS: `r["best_ask"]` (SL.stored_rows, not read); `origin`.
LATER THAN ITS OWN ROW: none found in lines 414, 424, 467.
KNOWN-AT WORD: root/swing_trades.py:175 `("origin_best_ask", "the best ask at the origin, dollars (empty: none)", AT_THE_ORIGIN_KNOWN)`.

### start_print_position_on_tape (start print's own column)
MADE AT: `trades`, root/swing_trades.py:460; `p` from `the_starts` 317-328 (324 for the print).
THE STATEMENTS:
- 317 `        k = lows["print_number"][i]`
- 324 `            p = k if start == "at_the_low" else lows[f"{start}_print_number"][i]`
- 408 (position, as above)
- 418 `        p, sd, level, prefix, mine = t["p"], t["sd"], t["level"], t["prefix"], t["lows"]`
- 460 `            start_print_position_on_tape=int(s["position"][p]), start_print_number=p, start_received_ns=int(at[p]), start_price=float(s["price"][p]),`
READS: `s["position"]` (LR.stored, not read); `p`; `lows["print_number"]` (317); `lows[f"{start}_print_number"]` (324; LOWS_COLUMNS 130-133 `higher_print_number`, `above_print_number`, `back_print_number`).
LATER THAN ITS OWN ROW: none found in line 460 (reads the start print's own row).
KNOWN-AT WORD: root/swing_trades.py:152 `("start_print_position_on_tape", "THE START PRINT. ...", AT_THE_START)`.

### start_print_number
MADE AT: `trades`, root/swing_trades.py:460 (`start_print_number=p`).
THE STATEMENTS: 324 and 418 as above; 460 `start_print_number=p`.
READS: `p` (from `the_starts` 324/328).
LATER THAN ITS OWN ROW: none found in line 460.
KNOWN-AT WORD: root/swing_trades.py:153 `("start_print_number", "that print's number among the trade day's prints, from 0", AT_THE_START)`.

### start_received_ns
MADE AT: `trades`, root/swing_trades.py:460 (`start_received_ns=int(at[p])`).
THE STATEMENTS: 408 `    position, received, at = r["position"], r["received"], s["time"].astype(np.int64)`; 460 as above.
READS: `s["time"]` (LR.stored, not read); `at` (408); `p`.
LATER THAN ITS OWN ROW: none found in line 408 or 460.
KNOWN-AT WORD: root/swing_trades.py:154 `("start_received_ns", "that print's received time: KNOWN, the second of the start's two times (the page's B8)", AT_THE_START)`.

### start_price
MADE AT: `trades`, root/swing_trades.py:460 (`start_price=float(s["price"][p])`).
THE STATEMENTS: 460 as above.
READS: `s["price"]` (LR.stored, not read); `p`.
LATER THAN ITS OWN ROW: none found in line 460.
KNOWN-AT WORD: root/swing_trades.py:155 `("start_price", "that print's price, dollars", AT_THE_START)`.

### bail_level_price
MADE AT: `the_starts`, root/swing_trades.py:310-329 (level in 325, stored in 328); `trades` 418 (`level`) and 461 (`bail_level_price`).
THE STATEMENTS:
- 317 `        k = lows["print_number"][i]`
- 318 `        low = int(ways[sd]["q"][k])`
- 319 `        checks.need(low == sd * int(round(lows["low_price"][i] * PS.STEPS_PER_DOLLAR)), "a low of the lows table is not at its print's price")`
- 320 `        for prefix in ORDER:`
- 321 `            start = START_OF[prefix]`
- 322 `            if start != "at_the_low" and not lows[f"{start}_given"][i]:`
- 323 `                continue`
- 324 `            p = k if start == "at_the_low" else lows[f"{start}_print_number"][i]`
- 325 `            found.setdefault((p, ORDER.index(prefix), -sd, low + lows[f"{prefix}_bail_level_steps_from_the_low"][i]), []).append(i)`
- 328 `        out.append(dict(p=int(p), prefix=ORDER[kind], sd=-minus_sd, level=int(level), lows=found[(p, kind, minus_sd, level)]))`
- 418 (as above)
- 436-437 `        checks.need(int(q[seen]) - low == lows["higher_low_steps_from_the_low"][first] and int(q[top]) - low == lows["higher_first_rise_steps_from_the_low"][first],` / `f"line {number}: the higher low found here is not the lows table's")`
- 441 `        checks.need(int(q[seen]) == level, f"line {number}: the deepest print of the stay below is not the bail level")`
- 442 `        checks.need(level == int(q[seen if prefix in ("higher_under_the_higher_low", "back") else k]), f"line {number}: the bail level is not its kind's")`
- 461 `            bail_level_price=sd * level / PS.STEPS_PER_DOLLAR, start_steps_from_the_bail_level=int(q[p]) - level,`
Per kind, as the statements give it (START_OF is from SL.SETS, not read; the branches at 428-438 test the values "at_the_low", "above", "higher" and else "back"):
- at the low: p = k (324); level = low + `at_the_low_bail_level_steps_from_the_low` (325); checked against q[k] (442).
- above: p = `above_print_number` (324, gate `above_given` 322); level = low + `above_bail_level_steps_from_the_low` (325); checked against q[k] (442).
- higher, under the low: p = `higher_print_number` (324, gate `higher_given` 322); level = low + `higher_under_the_low_bail_level_steps_from_the_low` (325); checked against q[k] (442).
- higher, under the higher low: p = `higher_print_number` (324); level = low + `higher_under_the_higher_low_bail_level_steps_from_the_low` (325); seen from 430-434; checked against q[seen] (442).
- back: p = `back_print_number` (324, gate `back_given` 322); level = low + `back_bail_level_steps_from_the_low` (325); seen from 438-440; checked against q[seen] (441, 442).
READS: `lows["print_number"]`, `lows["low_price"]` (319), `lows[*_given]` (322), `lows[*_print_number]` (324), `lows[*_bail_level_steps_from_the_low]` for all five prefixes (325), `lows["higher_low_steps_from_the_low"]` and `lows["higher_first_rise_steps_from_the_low"]` (436); `ways[sd]["q"]` (318); `ways["next_other"]` (431, `a = int(ways["next_other"][k])`); `w["after"]` (439, `broke = int(w["after"][k])`; from SL.by_way, not read).
LATER THAN ITS OWN ROW: 327 `sorted(found)` (whole-day sort). The higher and back searches read prints up to the start print p, not after it: 432 `run = q[a:p]`; 433 `top = a + int(np.argmax(run))`; 434 `seen = top + int(np.argmin(q[top:p]))`; 439 `broke = int(w["after"][k])`; 440 `seen = broke + int(np.argmin(q[broke:p]))`. None of these reads a print after p.
KNOWN-AT WORD: root/swing_trades.py:156-157 `("bail_level_price", "THE BAIL LEVEL, dollars: the low for 'at the low', 'above' and 'higher, under the low'; the higher low for 'higher, under the higher low'; the deepest print of the stay below for 'back'. It is the trade's valley", AT_THE_START)`.

### b1 (print bail), with its closing tick
MADE AT: `trades`, root/swing_trades.py:512-513 (closing tick), 519 (`close("b1", ...)`); `close`, 488-503 (`<x>`, `<x>_position_on_tape`, `<x>_result`).
THE STATEMENTS:
- 512 `        j1 = _first(q, p + 1, lambda v: v < level)`
- 513 `        tick_of["b1"] = int(row[j1]) if j1 < n else None`
- 514 `        checks.need(lows[f"{prefix}_print_bail_print_number"][first] == (j1 if j1 < n else None), f"line {number}: the print bail is not the lows table's")`
- 519 `        close("b1", tick_of["b1"])`
- 488-491 `        def close(name, tick, word=CLOSED):` / `            if tick is None:` / `                f[name], f[f"{name}_result"] = OPEN, OPEN` / `                return`
- 492 `            e, j = int(np.searchsorted(ends, tick, "left")), int(standing[tick])`
- 493 `            change = lambda a, b: None if np.isnan(a) or np.isnan(b) else int(b - a)`
- 494 `            moved = change(own[settled], own[e])`
- 495 `            f.update({name: word, f"{name}_position_on_tape": int(position[tick]), f"{name}_received_ns": int(received[tick]),`
- 496 `                      f"{name}_print_position_on_tape": int(s["position"][j]), f"{name}_print_steps_from_the_start": int(q[j] - q[p]),`
- 497 `                      f"{name}_event_end_position_on_tape": int(position[ends[e]]),`
- 498 `                      f"{name}_own_quote_steps_from_the_origin": moved, f"{name}_other_quote_steps_from_the_origin": change(other[settled], other[e]),`
- 499 `                      f"{name}_result": RESULTS[4] if moved is None else RESULTS[0] if moved > 0 else RESULTS[1] if moved == 0 else RESULTS[2],`
READS: `q`, `row`, `n`, `level`, `p`, `first`, `number`, `prefix`, `lows[f"{prefix}_print_bail_print_number"]` (LOWS_COLUMNS 133-134, read at 514); `ends`, `standing` (406); `own`, `other`, `q` (420, from `ways[sd]`); `settled` (423); `position` (408); `s["position"]` (496).
LOWS COLUMNS READ: `{prefix}_print_bail_print_number` (514).
LATER THAN ITS OWN ROW: 512 `_first(q, p + 1, ...)`: a forward search from the start print for the first later print below the level (the closing tick is that print's row, 513). 492 `np.searchsorted(ends, tick, "left")`: finds the closing tick's exchange event over the event-end table. 494 `moved = change(own[settled], own[e])` and 499 `_result`: read the own-side quote at the END of the closing tick's exchange event, a row at or after the closing tick. 497 `position[ends[e]]`: the same event end.
KNOWN-AT WORD: root/swing_trades.py:142 AT_ITS_TICK = "at the closing tick where it closed; that it did NOT close is known only at the trade day's end"; `b1_position_on_tape` (PER_OUT 212) AT_ITS_TICK; `b1_result` (PER_OUT 221-224) AT_ITS_EVENT_END = "at the end of the closing tick's own exchange event where it closed; that it did NOT close is known only at the trade day's end" (root/swing_trades.py:143).

### b2, with its closing tick
MADE AT: arrays in `prepared`, root/swing_trades.py:289-300; closing tick 521-524; `close` 488-503; the beside-the-tick clock version 525-533.
THE STATEMENTS:
- 282 `    ways["standing"] = np.searchsorted(row, np.arange(total), "right") - 1    # the print standing at every tick (-1: none yet)`
- 289 `        s20 = np.where(np.isnan(e20), 0, np.sign(sd * e20)).astype(np.int8)`
- 290 `        s60 = np.where(np.isnan(d60), 0, np.sign(sd * d60)).astype(np.int8)`
- 291 `        back = np.flatnonzero((s20 == -1) & (s60 != 1) & (ways["standing"] >= 0))`
- 300 `        w.update(s20=s20, s60=s60, back=back, back_q=q[ways["standing"][back]], exit=np.flatnonzero((s20 == -1) & (s60 == 1)),`
- 522 `        i = _first(w["back_q"], int(np.searchsorted(w["back"], origin, "right")), lambda v: v < level)`
- 523 `        tick_of["b2"] = int(w["back"][i]) if i < len(w["back"]) else None`
- 524 `        close("b2", tick_of["b2"])`
- beside the tick, 525 `        j0, key = int(standing[origin]), places["key"]      # beside it, the same state at any place on the tape after the origin`; 526 `        lo, hi = int(np.searchsorted(key, 2 * j0 + 1, "left")), int(np.searchsorted(key, 2 * j0 + 1, "right"))`; 527 `        after_origin = lo + int(np.searchsorted(places["moment"][lo:hi], received[origin], "right"))`; 528 `        i = _first(w["clock_q"], int(np.searchsorted(w["clock"], after_origin, "left")), lambda v: v < level)`; 529-533 `if i < len(w["clock"]):` / `moment = int(places["moment"][w["clock"][i]])` / `f["b2_by_the_clock_received_ns"] = moment` / `if tick_of["b2"] is not None:` / `f["b2_by_the_clock_seconds_before_the_tick"] = (int(received[tick_of["b2"]]) - moment) / NS_PER_SECOND`
- 292 and 301 (clock arrays): `        clock = np.flatnonzero((places["side"]["line20"] * sd == -1) & (places["side"]["line60"] * sd != 1))` and `clock=clock, clock_q=q[places["print"][clock]],`
- The close body is 492-499 as in b1.
READS: `e20`, `d60` (lines_at_the_ticks, 268, calc-research_columns); `sd`; `q` (w["q"]); `row`; `standing` (282); `origin` (424); `level`; `places` (284, `SB.tape_places`); `received` (408); `key`, `moment`, `side` (SB.tape_places, not read).
LATER THAN ITS OWN ROW: 282 is a whole-tick `searchsorted` over the entire tick array (`np.arange(total)`). 291 `np.flatnonzero` over every tick of the day. 300 `q[ways["standing"][back]]`, an index over the whole day. 522 `np.searchsorted(w["back"], origin, "right")` over the whole array, then `_first` over `w["back_q"]` from the origin forward until the first hit: the closing tick is the first later tick that holds the state (reads later ticks to find it). Did-not-close is known only at the trade day's end (142). The clock version (526-528) searches later places on the tape.
KNOWN-AT WORD: `b2` (PER_OUT 212) AT_ITS_TICK, root/swing_trades.py:142. `b2_by_the_clock_received_ns` and `b2_by_the_clock_seconds_before_the_tick` (EXTRA 240-243): AT_ITS_TICK, quoted as "BESIDE THE TICK: the moment bail 2's state first held with the print standing below the bail level AT ANY PLACE ON THE TAPE after the origin ... A decider is asked at ticks, so the tick is the place; this is written beside".

### b3, with its closing tick
MADE AT: `prepared` 302 (the rises array), `trades` 535-542; `close` 488-503.
THE STATEMENTS:
- 302 `        up=np.flatnonzero(np.r_[False, q[1:] > q[:-1]]),` (inside the `w.update` of 305 region; the line as written)
- 535 `        tick_of["b3"] = None`
- 536 `        if j1 < n:`
- 537 `            u = int(np.searchsorted(w["up"], j1, "right"))`
- 538 `            if u < len(w["up"]):`
- 539 `                j3 = int(w["after"][int(w["up"][u]) - 1])`
- 540 `                if j3 < n:`
- 541 `                    tick_of["b3"] = int(row[j3])`
- 542 `        close("b3", tick_of["b3"])`
READS: `j1` (512, the print bail's print: b3 is computed only where j1 < n, 536); `w["up"]` (302); `w["after"]` (SL.by_way, not read); `row`; `n`; `q` (420).
LATER THAN ITS OWN ROW: 302 `q[1:] > q[:-1]` over the whole trade day. 537 `np.searchsorted(w["up"], j1, "right")` over the whole rises array, for the first rise after j1. 539 `w["after"][...]` reads a print later than the rise's preceding print. The program's own text of b3 (root/swing_trades.py:113-115): "BAIL 3, A SECOND LOWER LOW: after the print bail, the first print above the print before it (a bounce of any size), then the first print below the lowest print before that bounce". The code: 536 `if j1 < n:` means b3 is only searched after the b1 print exists; it is not gated on b1's close.
KNOWN-AT WORD: `b3` (PER_OUT 212) AT_ITS_TICK (root/swing_trades.py:142).

### x1, with its closing tick
MADE AT: `prepared` 300 (`exit`); `trades` 544-546; `close` 488-503.
THE STATEMENTS:
- 300 `        w.update(s20=s20, s60=s60, back=back, back_q=q[ways["standing"][back]], exit=np.flatnonzero((s20 == -1) & (s60 == 1)),`
- 544 `        i = int(np.searchsorted(w["exit"], origin, "right"))`
- 545 `        tick_of["x1"] = int(w["exit"][i]) if i < len(w["exit"]) else None`
- 546 `        close("x1", tick_of["x1"])`
READS: `s20`, `s60` (289-290); `w["exit"]` (300); `origin` (424).
LATER THAN ITS OWN ROW: 300 `np.flatnonzero` over every tick of the day; 544 `np.searchsorted` over that whole array to the first tick after the origin.
KNOWN-AT WORD: `x1` (PER_OUT 212) AT_ITS_TICK; WAYS_OUT 115-116 "THE EXIT STATE (entry X-04): the first tick after the origin at which the 20-second line is against the trade and the 60-second dipole is with it".

### x2 (ride exit), with its closing tick
MADE AT: `ride_exit`, root/swing_trades.py:349-362 (the search); `trades` 548-554 (closing tick and `x2_then`); `close` 488-503.
THE STATEMENTS:
- 349-362 (ride_exit, whole): `def ride_exit(w: dict, row: np.ndarray, p: int, origin: int, level: int):` / 350-351 docstring / 352 `    q, n = w["q"], len(w["q"])` / 353 `    high, lo, width = int(q[p]), p + 1, 64` / 354 `    while lo < n:` / 355 `        piece = q[lo:lo + width]` / 356 `        highest = np.maximum(np.maximum.accumulate(piece), high)             # the trade's highest print up to and with each print` / 357 `        rows = row[lo:lo + width]` / 358 `        hit = np.flatnonzero((piece < highest) & (highest > level) & (2 * piece < highest + level) & w["both_against"][rows] & (rows > origin))` / 359 `        if len(hit):` / 360 `            return lo + int(hit[0]), int(highest[hit[0]])` / 361 `        high, lo, width = int(highest[-1]), lo + width, width * 2` / 362 `    return None`
- 548 `        found = ride_exit(w, row, p, origin, level)`
- 549 `        close("x2", None if found is None else int(row[found[0]]))`
- 550-554 `        if found is not None:` / `            j, high = found` / `            higher, lower = _first(q, j + 1, lambda v: v > high), _first(q, j + 1, lambda v: v < level)` / `            f.update(x2_ride_high_steps_from_the_start=high - int(q[p]),` / `                     x2_then=THEN[3] if q[j] < level else THEN[2] if higher == n and lower == n else THEN[0] if higher < lower else THEN[1])`
READS: `w["q"]`; `row`; `level`; `origin`; `w["both_against"]` (301: `both_against=(s20 == -1) & (s60 == -1)`); `p`; `q[p]`.
LATER THAN ITS OWN ROW: 354-361 walk the prints AFTER p in blocks of 64 that double (361 `width * 2`); 356 `np.maximum.accumulate(piece)` is a forward running maximum over each block; 358 reads each later print's flags and its row, `rows > origin` included. 552 `_first(q, j + 1, ...)` (twice) searches all prints after the closing print (x2_then, AFTERWARDS). Closing `x2_*` columns via 494 read the own quote at the closing tick's event end (later than the tick, see b1).
KNOWN-AT WORD: `x2` (PER_OUT 212) AT_ITS_TICK. `x2_ride_high_steps_from_the_start` (EXTRA 244): AT_ITS_TICK. `x2_then` (EXTRA 245): AFTERWARDS = "only afterwards" (144).

### the trade's highest print of x2 (the ride high)
MADE AT: `ride_exit` return value, root/swing_trades.py:360 (`int(highest[hit[0]])`), set up at 353 and carried at 361; the column at 553.
THE STATEMENTS:
- 353 `    high, lo, width = int(q[p]), p + 1, 64`
- 356 `        highest = np.maximum(np.maximum.accumulate(piece), high)             # the trade's highest print up to and with each print`
- 360 `            return lo + int(hit[0]), int(highest[hit[0]])`
- 361 `        high, lo, width = int(highest[-1]), lo + width, width * 2`
- 553 `            f.update(x2_ride_high_steps_from_the_start=high - int(q[p]),`
READS: `q[p]` (353, the start print); `q` in blocks (355); `high` carried.
LATER THAN ITS OWN ROW: 356 and 361: the running maximum is taken over prints after p, block by block, up to the hit print (the hit is a later print, 358-360). The highest is the trade's highest print from the start print on, up to and with the hit print (per 356 comment).
KNOWN-AT WORD: `x2_ride_high_steps_from_the_start` (root/swing_trades.py:244): AT_ITS_TICK, "the trade's highest print at the ride exit's close less the start print, in price steps".

### x3p (print form of the guard), with its closing tick
MADE AT: `the_guard`, root/swing_trades.py:365-401 (the walk); `trades` 556-561; `close` 488-503 (word CLOSED by default, 488).
THE STATEMENTS:
- 556 `        by_print, by_quote, at_the_end = the_guard(w, ways["eop_list"], p, settled, level, events)`
- 557 `        close("x3p", None if by_print is None else int(row[by_print[0]]))`
- 559-561 `        for name, got in (("x3p", by_print), ("x3q", by_quote)):` / `            moves, guard = at_the_end if got is None else got[1:]` / `            f.update({f"{name}_guard_moves": moves, f"{name}_guard_steps_from_the_bail_level": guard - level})`
- the_guard, whole, root/swing_trades.py:365-401: 365 `def the_guard(w: dict, eop: list, p: int, settled: int, level: int, events: int):`; 369 `    q, own, n = w["q_list"], w["own_list"], len(w["q_list"])`; 370 `    state = [level, q[p], None, 0]                         # the guard, the highest print, the dip's lowest print, the guard's moves`; 372-378 `    def book(v):` / `        if v > state[1]:` / `            if state[2] is not None and state[2] > state[0]:` / `                state[0], state[3] = state[2], state[3] + 1` / `            state[1], state[2] = v, None` / `        elif v < state[1] and (state[2] is None or v < state[2]):` / `            state[2] = v`; 379 `    j = p + 1`; 380-382 `    while j < n and eop[j] == settled:                     # the prints of the start's own event after the start print: the bookkeeping only` / `        book(q[j])` / `        j += 1`; 383 `    by_print = by_quote = None`; 384-385 `    if own[settled] < state[0]:                            # AT THE ORIGIN the guard is as it stands after those prints` / `        by_quote = (settled, state[3], state[0])`; 386 `    nxt = settled + 1`; 387 `    while j < n and (by_print is None or by_quote is None):`; 388 `        e = eop[j]`; 389-390 `        if by_quote is None and e > nxt and min(own[nxt:e]) < state[0]:      # the events' ends between two prints: the guard as the prints before left it` / `            by_quote = (next(i for i in range(nxt, e) if own[i] < state[0]), state[3], state[0])`; 391 `        while j < n and eop[j] == e:                        # the prints of this event, each against the guard as it stood before it`; 392-393 `            if by_print is None and q[j] < state[0]:` / `                by_print = (j, state[3], state[0])`; 394 `            book(q[j])`; 395 `            j += 1`; 396-397 `        if by_quote is None and own[e] < state[0]:          # this event's own end: the guard after every print of it` / `            by_quote = (e, state[3], state[0])`; 398 `        nxt = e + 1`; 399-400 `    if by_quote is None and nxt < events and min(own[nxt:events]) < state[0]:    # the events' ends after the trade day's last print` / `        by_quote = (next(i for i in range(nxt, events) if own[i] < state[0]), state[3], state[0])`; 401 `    return by_print, by_quote, (state[3], state[0])`
READS: `row` (557), `q_list`, `own_list` (369, from `prepared` 305), `eop_list` (306, `ways["end_of_print"].tolist()`), `settled`, `level`, `events` (407), `p`.
LATER THAN ITS OWN ROW: the walk 387-400 runs forward from the start's event over every later print and event until both forms are found (387). 389 `min(own[nxt:e])` and 399 `min(own[nxt:events])` take a minimum over later events, and 399-400 search the trade day's remaining events. 392 reads each later print's price against the guard. At 557 `row[by_print[0]]` is the row of that later print. When neither form closes, 560 takes `at_the_end` (401), the state at the trade day's end.
KNOWN-AT WORD: `x3p` (PER_OUT 212) AT_ITS_TICK; `x3p_guard_moves` (EXTRA 246) AT_ITS_TICK: "how many times the guard had moved up before the print form's close (or by the trade day's end)"; `x3p_guard_steps_from_the_bail_level` (247) AT_ITS_TICK.

### the guard of x3p (its value at the close)
MADE AT: `the_guard`, root/swing_trades.py:370-378 (state), 393 (value at the print), 401 (end state).
THE STATEMENTS: 370 `    state = [level, q[p], None, 0]`; 372-378 `book` (quoted in the x3p block); 375 `                state[0], state[3] = state[2], state[3] + 1`; 393 `                by_print = (j, state[3], state[0])`; 394 `            book(q[j])`; 401 `    return by_print, by_quote, (state[3], state[0])`; 561 `            f.update({f"{name}_guard_moves": moves, f"{name}_guard_steps_from_the_bail_level": guard - level})`.
READS: `level`; `q[p]`; `q[j]` at each later print; `own` values in 384, 389, 396, 399.
LATER THAN ITS OWN ROW: the guard at the close is the state after the walk up to the closing print. Line 393 takes `state[0]` BEFORE `book(q[j])` (394) at the same print, so it is the guard as it stood before that print. Walks over later prints as in the x3p block.
KNOWN-AT WORD: `x3p_guard_steps_from_the_bail_level` (root/swing_trades.py:247): AT_ITS_TICK, "the guard at that close less the bail level, in price steps".

## (D) NAMED THINGS NOT FOUND (in lines 1-812)

- Every named join-table column, bail level and way out (b1, b2, b3, x1, x2, x3p, and the x2 highest and the x3p guard) was found. None is absent.
- RIDES_COLUMNS: none of the 13 is read by any named thing. They are read only by `the_holds` (root/swing_trades.py:648-700: `new_high_of_the_ride` 658, `the_peak` and `after_the_peak` 660, `steps_still_to_come` 677, `seconds_to_the_low_breaking` 661, `steps_below_the_high_so_far` 659 and 663, `steps_up_so_far` 663, `print_is` 664, `seconds_riding` and `tape_trades_riding` 676, `step_3_direction` 648-649, `direction` 648 and 682, `print_position_on_tape` 649 and 654) and by `rides_table` (741).
- STEP_3_COLUMNS: none read by a named thing. Read elsewhere: `seconds_fell` and `steps_fell` (480, low_seconds_of_the_way_in and low_steps_of_the_way_in, not named), `candidate` (642), `direction` (644), `print_position_on_tape` (644), `line20_stands` and `line60_stands` (647).
- LOWS_COLUMNS: `back_deepest_steps_below_the_low` is not read anywhere in lines 1-812. Read by named things: `print_number` (317), `direction` (316), `low_price` (319, check), `low_line` (314, check), `{start}_given` for above, higher, back (322), `{start}_print_number` for above, higher, back (324), `{prefix}_bail_level_steps_from_the_low` for all five prefixes (325), `{prefix}_print_bail_print_number` (514, check for b1). Not named but read: `quote_bail_position_on_tape` (517-518), `level_at_the_event_end`, `level_size_before_the_print`, `level_size_at_the_event_end` (478-479), `higher_low_steps_from_the_low` and `higher_first_rise_steps_from_the_low` (436).

## (E) OTHER PROGRAMS CALLED in the making of the named things

- `swing_lows.by_way` (`SL.by_way`): root/swing_trades.py:280 (inside `prepared`, 276-307, which `make` calls at 747 and `run` at 767). Supplies `ways["row"]`, `ways["ends"]`, `ways["end_of_print"]`, `ways["n"]`, `ways["standing"]` (built at 282 here), per-way `q`, `own`, `other`, `own_size`, `other_size`, `after`, `next_other`, `end_rows`. None of these is defined in lines 1-812.
- `swing_bails.tape_places` (`SB.tape_places`): root/swing_trades.py:284. Supplies `places["print"]`, `places["leaving"]`, `places["moment"]`, `places["key"]` (284) and `places["side"]["line20"]`, `places["side"]["line60"]` (292).
- `swing_bails._first` (imported at 85): called at 512 (b1), 515 (bq), 522 (b2), 528 (b2 clock), 552 (x2_then).
- `swing_bails.STANDS` (`SB.STANDS`): root/swing_trades.py:100; used at 471, 500 (`_line20`, `_line60`) and 181-182.
- `swing_lows.SETS` (`SL.SETS`): root/swing_trades.py:99 (`START_OF`), read at import.
- `swing_lows.stored_rows` (`SL.stored_rows`): root/swing_trades.py:763 (r; `position`, `received`, `best_bid`, `best_ask`, `end_rows`).
- `leg_renders.stored` (`LR.stored`): root/swing_trades.py:759 (s; `position`, `time`, `price`).
- `leg_renders.table` (`LR.table`): root/swing_trades.py:765 (lows table), 766 (step 3 table).
- `swing_turns.by_tape_place` (`ST.by_tape_place`): root/swing_trades.py:760.
- `price_swings.WAYS` (`PS.WAYS`): root/swing_trades.py:316 (named: direction), 594, 681.
- `price_swings.STEPS_PER_DOLLAR` (`PS.STEPS_PER_DOLLAR`): root/swing_trades.py:319, 414, 461.
- `price_swings.NS_PER_SECOND` (imported 84): used in 465, 472, 483, 501, 533.
- `price_swings.parse_trade_day` (753) and `price_swings.refuse_the_test_day` (754).
- `trade_renders.trade_day_bounds` (761).
- `checks.need`: root/swing_trades.py:267, 271, 296, 314, 319, 436, 441, 442, 514, 518, 646, 651, 655, 740, 756, 762.
- Own functions, for the named things: `the_starts` (410), `prepared` (747), `ride_exit` (548), `the_guard` (556), `lows_standing` (444, 505), `above_the_low_so_far` (451, 506), `lines_at_the_ticks` (764), `rides_table` (769), `the_holds` (769), `counts_of` (768).
- `look_ahead._tenths` (`_tenths`, imported 83): used only in `_spread` (586) and the counts, not in any named thing.

## (F) GAPS

- Not read, and they make named things: everything `SL.by_way` returns (row, ends, end_of_print, n, q, own, other, own_size, other_size, after, next_other, end_rows) and every key of `SB.tape_places` (print, leaving, moment, key, side). Their definitions are in `root/swing_lows.py` and `root/swing_bails.py`, not in the assigned lines.
- `SB._first`, `SL.SETS` (the mapping that gives `START_OF`), `PS.WAYS`, `PS.STEPS_PER_DOLLAR`, and the readers `LR.stored`, `LR.table`, `ST.by_tape_place`, `SL.stored_rows`: not read, so the file patterns of the stored trades, rows and quotes and the mapping of the price sign are not stated here.
- The copy was read only; the Markets tree was not opened and the sha of the copy was not checked.
- Nothing of trade day 2023-10-18 or 2023-10-16 was opened.
- `ways["s20"]`-like keys are read in `w.update` (300-305); the words `"after"` and `"next_other"` are defined in `root/swing_lows.py` (gap as above).
