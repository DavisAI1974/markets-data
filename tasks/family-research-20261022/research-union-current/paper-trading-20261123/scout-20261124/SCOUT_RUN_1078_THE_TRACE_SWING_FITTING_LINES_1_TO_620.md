# Scout run 1078 (Haiku; 2026-12-27 UTC, fiftieth session): the trace of what the 42 pieces of the 86 stacks need, after Greg's words of 2026-12-27 on entry N-28 (a real-time ROOT that makes only the necessary calculations; a new list from scratch): root/swing_fitting.py, lines 1 to 620: its hand-back, word for word

# Scout run 1078: hand-back

(A) LINES READ
File: /home/user/out/s50/programs/root/swing_fitting.py (byte copy of Markets 697d49e). Two Reads: lines 1 to 300 (offset 1, limit 300) and lines 301 to 620 (offset 301, limit 320). Both returned whole, not cut. Every assigned line, 1 to 620, is covered. Also read whole: the brief run-1078.md, head.md, and the_real-time-calculations-s50/WHAT_THE_42_PIECES_READ_20261227.md. No Read, Grep or Glob under /home/user/Markets. No search run. No stored file opened. No program run.

(B) INPUTS OPENED (lines 1 to 620)
- root/swing_fitting.py:372, in tape_sides (370-376): `LR.table(rows_folder / "crypto-ng-tick" / f"crypto-ng-tick-tape-trades-{day}.parquet", ["position_on_tape", "side", "size"])`. File pattern: `<the trade day's daily files>/crypto-ng-tick/crypto-ng-tick-tape-trades-<trade day>.parquet`. Columns: position_on_tape, side, size. Lines 373-376 take arrays from it.
- No other statement in lines 1 to 620 opens or takes a stored file. context() (379-400) receives s, r, e20, d60, lows, humps, step3, kin, sides, look as arguments; the files behind them are opened by callers not in these lines.
- Imports at 52-62 are code, not stored files. PAGE (66-67) names a markdown document as provenance; this program does not open it.

(C) NAMED THINGS MADE IN LINES 1 TO 620

### b2
MADE AT: root/swing_fitting.py ways_out (468-569); statements at 510-512; close() body at 482-502 (quoted under b2 and not repeated).
THE STATEMENTS:
- 510: `    i = _first(w["back_q"], int(np.searchsorted(w["back"], origin, "right")), lambda v: v < level)`
- 511: `    tick_of["b2"] = int(w["back"][i]) if i < len(w["back"]) else None`
- 512: `    close("b2", tick_of["b2"])`
- close() body, 482-502:
  482 `    def close(name, at, word=CLOSED):`
  483 `        if at is None:`
  484 `            f[name], f[f"{name}_result"] = OPEN, OPEN`
  485 `            return`
  486 `        e, j = int(np.searchsorted(ends, at, "left")), int(standing[at])`
  487 `        change = lambda a, b: None if np.isnan(a) or np.isnan(b) else int(b - a)`
  488 `        moved = change(own[settled], own[e])`
  489 `        f.update({name: word, f"{name}_position_on_tape": int(position[at]), f"{name}_received_ns": int(received[at]),`
  490 `                  f"{name}_print_position_on_tape": int(s["position"][j]), f"{name}_print_steps_from_the_start": int(q[j] - q[p]),`
  491 `                  f"{name}_event_end_position_on_tape": int(position[ends[e]]),`
  492 `                  f"{name}_own_quote_steps_from_the_origin": moved, f"{name}_other_quote_steps_from_the_origin": change(other[settled], other[e]),`
  493 `                  f"{name}_result": RESULTS[4] if moved is None else RESULTS[0] if moved > 0 else RESULTS[1] if moved == 0 else RESULTS[2],`
  494 `                  f"{name}_line20": STANDS[int(w["s20"][at])], f"{name}_line60": STANDS[int(w["s60"][at])],`
  495 `                  f"{name}_seconds_from_the_origin": (int(received[at]) - int(received[origin])) / NS_PER_SECOND,`
  496 `                  f"{name}_ticks_from_the_origin": int(at) - origin, f"{name}_exchange_events_from_the_origin": e - settled,`
  497 `                  f"{name}_prints_from_the_origin": j - int(standing[origin])})`
  498 `        if name in STR.BAILS:                               # the join table's A8 again, at the print standing at the bail's place`
  499 `            there, distinct = STR.lows_standing(w, j)`
  500 `            above, place = STR.above_the_low_so_far(w, j)`
  501 `            f.update({f"{name}_earlier_lows_unbroken": there, f"{name}_earlier_lows_unbroken_distinct_prices": distinct,`
  502 `                      f"{name}_steps_above_the_trade_days_low_so_far": above, f"{name}_place_in_the_trade_days_range_so_far": place})`
- Companion statements in the same function, not named (b2_by_the_clock_*), 514-522:
  514 `    j0, key = int(standing[origin]), places["key"]`
  515 `    lo, hi = int(np.searchsorted(key, 2 * j0 + 1, "left")), int(np.searchsorted(key, 2 * j0 + 1, "right"))`
  516 `    after_origin = lo + int(np.searchsorted(places["moment"][lo:hi], received[origin], "right"))`
  517 `    i = _first(w["clock_q"], int(np.searchsorted(w["clock"], after_origin, "left")), lambda v: v < level)`
  518 `    if i < len(w["clock"]):`
  519 `        moment = int(places["moment"][w["clock"][i]])`
  520 `        f["b2_by_the_clock_received_ns"] = moment`
  521 `        if tick_of["b2"] is not None:`
  522 `            f["b2_by_the_clock_seconds_before_the_tick"] = (int(received[tick_of["b2"]]) - moment) / NS_PER_SECOND`
READS: w["back_q"], w["back"] (510-511), origin, level, ends (486), standing (486, 497), own (488, 492 via settled and e), other (492), position (489, 491), received (489, 495-496), s["position"] (490), q and p (490, 497 from 486-497), w["s20"], w["s60"] (494-495), STANDS, RESULTS, NS_PER_SECOND (price_swings), STR.BAILS (498), STR.lows_standing (499), STR.above_the_low_so_far (500).
LATER THAN ITS OWN ROW: 510 searches forward over w["back_q"] from the first entry of w["back"] after origin (searchsorted "right" on origin), so the search runs over later entries. 511 reads that later entry. 486 searches ends for the closing tick `at` (the tick found at 511, a row after origin), so 486, 488, 489, 491, 492, 493, 494, 495, 496 and 497 all read at or from that later tick and its event end. 499-500 read the print standing at the closing tick (bodies not in these lines). Companion 515-517 search the places table and w["clock_q"] forward from after_origin.
KNOWN-AT WORD: none said in lines 468-569 (docstring 468-471 gives none). The calls-table columns b2, b2_position_on_tape and b2_result take their known-at text from STR.PER_OUT through CALL_OUT (291-292), not in these lines.

### b3
MADE AT: root/swing_fitting.py ways_out, statements at 504-505 and 523-530; close() body as quoted under b2 (482-502).
THE STATEMENTS:
- 504: `    j1 = _first(q, p + 1, lambda v: v < level)`
- 505: `    tick_of["b1"] = int(row[j1]) if j1 < n else None`
- 523: `    tick_of["b3"] = None`
- 524: `    if j1 < n:`
- 525: `        u = int(np.searchsorted(w["up"], j1, "right"))`
- 526: `        if u < len(w["up"]):`
- 527: `            j3 = int(w["after"][int(w["up"][u]) - 1])`
- 528: `            if j3 < n:`
- 529: `                tick_of["b3"] = int(row[j3])`
- 530: `    close("b3", tick_of["b3"])`
READS: q, p, level, n, row, w["up"], w["after"], j1 (from 504), and close() as under b2.
LATER THAN ITS OWN ROW: 504 searches q forward from p+1 (the start print), not from the origin, so it can reach prints standing between the call's tick and origin as well as after the origin; the statement does not say which. 525 searches the whole w["up"] table at j1. 527 reads the w["after"] entry at the index before u. 529 reads row[j3]. close() then reads at that tick, as under b2.
KNOWN-AT WORD: none said in lines 468-569. The calls-table column b3, b3_position_on_tape and b3_result take their known-at text from STR.PER_OUT (CALL_OUT, 291-292), not in these lines.

### x1
MADE AT: root/swing_fitting.py ways_out, statements at 531-533; close() body as quoted under b2 (482-502).
THE STATEMENTS:
- 531: `    i = int(np.searchsorted(w["exit"], origin, "right"))`
- 532: `    tick_of["x1"] = int(w["exit"][i]) if i < len(w["exit"]) else None`
- 533: `    close("x1", tick_of["x1"])`
READS: w["exit"], origin, and close() as under b2.
LATER THAN ITS OWN ROW: 531 searches the whole w["exit"] table for the first entry after origin (side "right"); 532 reads that entry. The table w["exit"] is made in STR.prepared (called at 382, body not in these lines). close() then reads at that tick, as under b2.
KNOWN-AT WORD: none said in lines 468-569. The calls-table columns x1, x1_position_on_tape and x1_result take their known-at text from STR.PER_OUT (CALL_OUT, 291-292), not in these lines.

### x2
MADE AT: root/swing_fitting.py ways_out, statements at 534-541; close() body as quoted under b2 (482-502).
THE STATEMENTS:
- 534: `    found = STR.ride_exit(w, row, p, origin, level)`
- 535: `    tick_of["x2"] = None if found is None else int(row[found[0]])`
- 536: `    close("x2", tick_of["x2"])`
- 537: `    if found is not None:`
- 538: `        j, high = found`
- 539: `        higher, lower = _first(q, j + 1, lambda v: v > high), _first(q, j + 1, lambda v: v < level)`
- 540: `        f.update(x2_ride_high_steps_from_the_start=high - int(q[p]),`
- 541: `                 x2_then=THEN[3] if q[j] < level else THEN[2] if higher == n and lower == n else THEN[0] if higher < lower else THEN[1])`
READS: w, row, p, origin, level (534 passes them to STR.ride_exit); found (535, 538); q, j, high, n (539-541); THEN (541); close() as under b2.
LATER THAN ITS OWN ROW: 534 hands the whole ways dict w and the row table to STR.ride_exit (body not in these lines). 539 searches q forward from j+1 for the first print above high and the first below level, so it reads prints after the ride's found print. close() reads at the tick row[found[0]] as under b2.
KNOWN-AT WORD: none said in lines 468-569. The calls-table columns x2, x2_position_on_tape and x2_result take their known-at text from STR.PER_OUT (CALL_OUT, 291-292), not in these lines.

### x3p
MADE AT: root/swing_fitting.py ways_out, statements at 542-549 (companion x3q at 544 and 546); close() body as quoted under b2 (482-502).
THE STATEMENTS:
- 542: `    by_print, by_quote, at_the_end = STR.the_guard(w, ways["eop_list"], p, settled, level, events)`
- 543: `    tick_of["x3p"] = None if by_print is None else int(row[by_print[0]])`
- 544: `    tick_of["x3q"] = None if by_quote is None else int(ends[by_quote[0]])`
- 545: `    close("x3p", tick_of["x3p"])`
- 546: `    close("x3q", tick_of["x3q"], AT_THE_ORIGIN if by_quote is not None and by_quote[0] == settled else CLOSED)`
- 547: `    for name, got in (("x3p", by_print), ("x3q", by_quote)):`
- 548: `        moves, guard = at_the_end if got is None else got[1:]`
- 549: `        f.update({f"{name}_guard_moves": moves, f"{name}_guard_steps_from_the_bail_level": guard - level})`
READS: w, ways["eop_list"], p, settled, level, events (542 passes them to STR.the_guard); by_print, by_quote, at_the_end (543-548); row, ends (543-544); level (549); close() as under b2.
LATER THAN ITS OWN ROW: 542 passes `settled` (the origin's event index) and events to STR.the_guard; the scan itself is in swing_trades and is not in these lines. No statement of its own in 542 to 549 scans a table; the returned tick (543) can be the origin's own event, since the search starts at `settled`. close() reads at that tick, as under b2.
KNOWN-AT WORD: none said in lines 468-569. The calls-table columns x3p, x3p_position_on_tape and x3p_result take their known-at text from STR.PER_OUT (CALL_OUT, 291-292), not in these lines.

### old_stretch_prints_standing, old_stretch_print_steps_its_way_standing, old_stretch_fall_into_the_low_steps_standing (three of the four standing columns; the fourth, old_stretch_contracts_its_way_standing, is not named)
MADE AT: root/swing_fitting.py standings (403-415). Its call sites, which hand it each figure column, are not in lines 1 to 620 (not in my lines). The column names are declared at 74-75 (FIGURES) and 234-236 (`f"{column}_standing"`), with STANDING_COLUMN at 77.
THE STATEMENTS (the function that makes the standing; quoted whole):
  403 `def standings(values: list, is_flip: list) -> list:`
  404 `    """For each value in order: among the FLIPS before it that hold a value, the share smaller plus half the share equal, as`
  405 `    an exact fraction (empty where no earlier flip holds one, or the value is empty)."""`
  406 `    seen, out = [], []`
  407 `    for v, flip in zip(values, is_flip):`
  408 `        if v is None or not seen:`
  409 `            out.append(None)`
  410 `        else:`
  411 `            lo, hi = bisect.bisect_left(seen, v), bisect.bisect_right(seen, v)`
  412 `            out.append(Fraction(lo + hi, 2 * len(seen)))`
  413 `        if flip and v is not None:`
  414 `            bisect.insort(seen, v)`
  415 `    return out`
READS: values, is_flip (arguments, whole columns walked in order), seen (a local list of earlier flips), bisect.bisect_left, bisect.bisect_right, bisect.insort, Fraction (stdlib).
LATER THAN ITS OWN ROW: none found in lines 403 to 415. Each value reads only `seen` (408-412), which holds only the flips before it; the row's own flip is added after its value is read (413-414).
KNOWN-AT WORD: the declared text at 234-236 is AT_THE_CALL (line 101): "at the call's own place on the tape (its first read): nothing later on the tape is in it". The definition at 234-236: "WHERE `{column}` STANDS, a number from 0 to 1, never a cut-off: among the FLIPS of the same line already made on the trade day before this call (both ways together) that hold the figure, the share whose figure is smaller plus half the share whose figure is equal; empty where no earlier flip holds it, or this call holds none".

(D) NAMED THINGS NOT FOUND IN THE ASSIGNED LINES, OR MADE IN LINES 621 TO 1173 (not in my lines)
STARTS table:
- kind: named only in JOIN_COLUMNS (root/swing_fitting.py:359), a list of join-table columns. Its writing statement: not in my lines.
- direction: JOIN_COLUMNS:359; calls-side declaration CALL_OWN:218. Not in my lines.
- no_start: JOIN_COLUMNS:360. Not in my lines.
- trade_line: declared START_OWN:304 (known-at AT_ITS... no: A_KEY, line 108 "a key, never a reading"). Not in my lines.
- origin_position_on_tape: JOIN_COLUMNS:360; CALL_OWN:261 (AT_THE_ORIGIN_KNOWN, line 104). Not in my lines.
- origin_received_ns: CALL_OWN:262 only; no starts-side declaration in lines 1 to 620. Not in my lines.
- origin_best_bid: CALL_OWN:267; origin_best_ask: CALL_OWN:268. No starts-side declaration in lines 1 to 620. Not in my lines.
- origin_line60: CALL_OWN:274 ("the 60-second dipole at the origin"). No starts-side declaration by that name in lines 1 to 620 (START_OWN, 303-340, has none). Not in my lines.
- origin_line20: CALL_OWN:273 ("the 20-second line at the origin"). Same as origin_line60 for starts. Not in my lines.
CALLS table:
- call_line: CALL_OWN:214 (A_KEY). Not in my lines.
- line: CALL_OWN:216 (AT_THE_CALL). Not in my lines.
- hump: CALL_OWN:217 (A_KEY). Not in my lines.
- began_by: CALL_OWN:220 (AT_THE_CALL). Not in my lines.
- direction: CALL_OWN:218 (AT_THE_CALL). Not in my lines.
- is_a_flip: CALL_OWN:222 (AT_THE_CALL). Not in my lines.
- seen_at_its_tick: CALL_OWN:255 (AT_THE_CALLS_TICK, line 102). Not in my lines.
- no_way_out_read: CALL_OWN:260 (AT_THE_ORIGIN_KNOWN, line 104). Not in my lines.
- tick_position_on_tape: CALL_OWN:252-253 (AT_THE_CALLS_TICK). Not in my lines.
- tick_received_ns: CALL_OWN:254 (AT_THE_CALLS_TICK). Not in my lines.
- old_stretch_standing_mean_of_the_four: declared CALL_OWN:237-238 (STANDING_COLUMN[MEAN], line 77; AT_THE_CALL). The mean is written in no statement in lines 1 to 620. Not in my lines.
- flips_buying_less_selling_the_mean_of_the_four_at_0_9: declared CALL_OWN:239-240 (AT_THE_CALL), form from FORMS:81 and TENTHS:79, meaning from _count_form_said:182-188. No statement in lines 1 to 620 assigns the value. Not in my lines.
- flips_buying_less_selling_fall_into_the_low_at_0_8: as above. Not in my lines.
- The code that makes every flips_buying_less_selling_<form> (51 forms, FORMS:81): no statement in lines 1 to 620 assigns the values. Not in my lines.
- placed: no `def placed` and no call in lines 1 to 620. Not in my lines.
- The writing of the two files (research-fitting-starts-<day>.parquet and research-fitting-calls-<day>.parquet): no write statement in lines 1 to 620. Not in my lines. The placing is declared at PLACE (64, "afterwards/swing-fitting/") and WHY_PLACE (65); the docstring at 33 says "Both tables lie in `afterwards/` and are never handed to a decider as they are." Inputs of the writing: not in my lines.
TEN MEMBERS:
- line60_last_call_low_steps_from_the_bail_level: declared START_OWN:318-319 (loop 305-331 over LINES, ST.LINES at line 72, AT_THE_ORIGIN_KNOWN). Not in my lines.
- origin_line20_flips_with_less_against_the_mean_of_the_four_weighted: declared START_OWN:333-336 (loop 332-336, FORMS:81, AT_THE_ORIGIN_KNOWN). Not in my lines.
- origin_size_of_the_best_3_levels: not found by name in lines 1 to 620. Nearest declared names: origin_own_quote_size (CALL_OWN:271) and origin_other_quote_size (CALL_OWN:272). Not in my lines.
- origin_size_at_the_best_quote: not found by name in lines 1 to 620. Nearest: origin_own_quote_size (CALL_OWN:271, "the size at the best own-side quote at the origin"). Not in my lines.
- dipole_with_at_the_origin: not found by name in lines 1 to 620. Nearest names: origin_line60 (CALL_OWN:274), dipole_first_with_position_on_tape (CALL_OWN:290), and the dipole's going-back columns (_going_back_columns, 137-151; START_COLUMNS:355). Not in my lines.
- origin_line20: declared CALL_OWN:273 (AT_THE_ORIGIN_KNOWN); no starts-side declaration by that name in lines 1 to 620. Not in my lines.
- origin_line20_flips_with_less_against_print_steps_weighted: declared START_OWN:333-336 (FORMS:81). Not in my lines.
- origin_line20_flips_with_less_against_print_steps_at_0_3: declared START_OWN:333-336 (FORMS:81). Not in my lines.
- count_at_the_origin_with_less_against_the_mean_of_the_four_at_0_9: not found by name in lines 1 to 620. Nearest: origin_<line>_flips_with_less_against_<form> (START_OWN:334-336) and {prefix}count_{form}_turned (_turned_columns, 195). Not in my lines.
- origin_line60_flips_with_less_against_the_mean_of_the_four_at_0_9: declared START_OWN:333-336 (FORMS:81). Not in my lines.

(E) OTHER PROGRAMS CALLED IN THE MAKING OF A NAMED THING (lines 1 to 620)
- swing_bails._first (imported at 61): called at 504, 506, 510, 517, 539 (b1 search, bq, b2, b2 clock, x2).
- swing_trades.lows_standing (STR.lows_standing, 58): called at 421 (in _so_far) and 499 (in close(), for BAILS names including b2 if b2 is in STR.BAILS).
- swing_trades.above_the_low_so_far: called at 500 (close(), for BAILS names).
- swing_trades.ride_exit: called at 534 (x2).
- swing_trades.the_guard: called at 542 (x3p and x3q).
- swing_trades.prepared: called at 382 in context() (379-400); it makes the ways dict (w["exit"], w["up"], w["after"], w["back"], w["back_q"], w["clock"], w["clock_q"], w["with60"], ways["eop_list"], ways["places"], ways["row"], ways["standing"], ways["ends"], ways["n"]) that the named way outs read.
- swing_trades constants used in ways_out and close(): STANDS, CLOSED, AT_THE_ORIGIN, OPEN, NO_LIFE (82), RESULTS, SPOKE, THEN (83), OUT_NAMES (84), BAILS (498), and in CALL_OUT (291-294) WAYS_OUT, PER_OUT, BAILS, EXTRA.
- price_swings.NS_PER_SECOND (imported at 60): used at 495-496 and 522.
- Stdlib only in standings (403-415): bisect.bisect_left, bisect.bisect_right, bisect.insort, fractions.Fraction.
- leg_renders.table (LR.table, 53): called at 372 (tape_sides), not in any named thing's making.
- swing_turns.LINES (ST.LINES, 59 and 72) and swing_candidates.KINDS (SC.KINDS, 56 and 73): names used for the ten members' line keys.

(F) GAPS
- Nothing assigned to lines 1 to 620 was left unread. Both Reads covered every line of the range.
- Named things made in lines 621 to 1173 are listed under (D) as not in my lines; scout run 1079 reads them.
- Not read (not in my lines): the bodies of STR.prepared, STR.lows_standing, STR.above_the_low_so_far, STR.ride_exit, STR.the_guard, and the swing_trades tables WAYS_OUT, PER_OUT, BAILS, EXTRA, OUT_NAMES, and the known-at texts they carry; swing_bails._first; look_ahead.READINGS (the names `_look_ahead_columns`, 154-163, turns into origin_<name> columns; whether one is line20 or line60 was not read); the call sites of standings(); the body of the flips count and of the mean.
- No search was run; no stored file opened; no program run; nothing under /home/user/Markets read.
