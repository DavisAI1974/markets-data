# Scout run 1092 (Haiku; 2026-12-27 UTC, fiftieth session): before the plan of the real-time ROOT (after scout runs 1077 to 1083): HOW THE TWO LINES ARE MADE, READ BY READ AND AT THE TICK: crypto_ng/tick.py lines 1 to 135, root/crypto_ng_tick.py whole (1 to 833), root/leg_renders.py whole (1 to 388), paper_platform/inputs.py whole (1 to 102), and the statements of root/ that assign `exhaustion_20s` and `dipole_60s`: its hand-back, word for word

# Scout run 1092: hand-back

(A) LINES READ
- /home/user/out/s50/programs/crypto_ng/tick.py 1-135, whole (one Read).
- /home/user/out/s50/programs/root/crypto_ng_tick.py 1-833, whole (Reads 1-300, 301-600, 601-833).
- /home/user/out/s50/programs/root/leg_renders.py 1-388, whole (Reads 1-200, 201-388).
- /home/user/out/s50/programs/paper_platform/inputs.py 1-102, whole.
- /home/user/out/s50/programs/root/research_columns.py 1-240, whole (Reads 1-150, 150-270; the file ends at 240). It holds the function `run` (81-225) that assigns the two columns.
- /home/user/out/s50/programs/root/research_threads.py: 146-190 (parts, standing, the_lines, line_at), 210-219 (quote_at), 286-294 (nearest), 296-363 (the_humps, which holds the statement at 331), and 74 (TRADE_READ) and 52-66 (imports) from the grep. Not whole: the rest of the file was not read.
- /home/user/out/s50/programs/root/tape.py 229-248 (rows_for_calculations). Not whole.
- Grep `exhaustion_20s|dipole_60s` over /home/user/out/s50/programs/root/ (36 hits, listed in (C)). Grep `^def |^class` over research_threads.py. Both searches covered program copies only; no daily file lies in that folder, and nothing of 2023-10-16 or 2023-10-18 was opened.
- Not read: crypto_ng/tick.py 136 onward; the rest of tape.py; the rest of research_threads.py.

(B) INPUTS OPENED (statements in the assigned lines that open or take a stored file or table)
- root/crypto_ng_tick.py:205 `for position, row in tape.rows_for_calculations(rows_folder, trade_day, READS):` (in `read`, 202-209; columns READS, line 77: received_time_ns, action, side, size, price, best_bid, best_ask).
- root/crypto_ng_tick.py:259 `files = sorted(Path(rows_folder).glob(f'calc-leg_peaks-{day}-part*.parquet'))` and :263 `table = pq.read_table(path, columns=['position_on_tape', 'leg_number'])` (in `legs_under_way`, 256-270; called at :497).
- root/crypto_ng_tick.py:323-327 `files = sorted(Path(rows_folder).glob(f'calc-flow_peak-{day}-part*.parquet'))` and `stored = [... pq.read_table(path, columns=[c]) ...]` for columns position_on_tape, flow_bought_20s, flow_sold_20s (in `against_stored_flow`, 317-343; called at :428, check only).
- root/crypto_ng_tick.py:687 `pq.read_table(out / f'crypto-ng-tick-line-20s-{day}.parquet', columns=['moment_received_ns', 'flow'])` and :700 `pq.read_table(out / f'crypto-ng-tick-program-trades-{day}.parquet').to_pylist()` (in `print_stretch`, 680-725; only from main --stretch).
- root/crypto_ng_tick.py:739 `pq.read_table(out / f'crypto-ng-tick-line-20s-{day}.parquet', columns=['moment_received_ns', 'flow'])`, :743 `pq.read_table(out / f'crypto-ng-tick-tape-trades-{day}.parquet').to_pylist()` (all columns), :755 `pq.read_table(out / f'crypto-ng-tick-program-trades-{day}.parquet').to_pylist()` (in `print_one`, 728-808; only from main --moment/--trade/--tape).
- root/crypto_ng_tick.py:528 `rules_file_git_blob_id=blob(RULES_FILE.read_bytes())` (the program file crypto_ng/tick.py, for a fingerprint; RULES_FILE at :81).
- root/crypto_ng_tick.py writes (save, 221-228): :431-432 the two line files; :436-441 turns; :456-458 program trades; :491-492 tape trades; :507-509 humps; :423 and :589 the json receipts.
- root/leg_renders.py:121 `trades = table(tick / f'crypto-ng-tick-tape-trades-{day}.parquet', ['position_on_tape', 'received_time_ns', 'price'])` where `tick = rows_folder / 'crypto-ng-tick'` (:120).
- root/leg_renders.py:128 `line = table(tick / f'{file}-{day}.parquet', ['moment_received_ns', 'flow'])`, for file in crypto-ng-tick-lean-60s (dipole) and crypto-ng-tick-line-20s (exhaustion) (:127).
- root/leg_renders.py:115 `return pq.read_table(path, columns=columns).to_pydict()` (inside `table`, 112-115).
- root/leg_renders.py:139 `files = sorted(Path(rows_folder).glob(f'calc-leg_peaks-facts-{day}-part*.parquet'))` and :143 `pq.read_table(path, columns=FACTS)` (in `legs_as_stored`, 136-157; called at :261).
- root/leg_renders.py writes at :332 (index parquet), :369 (receipt json), and the pictures in draw_one (:247).
- paper_platform/inputs.py: none in lines 1-102 (no file is opened).
- root/research_columns.py:56-59 `a_line`: `pq.read_table(folder / 'crypto-ng-tick' / f'{file}-{day}.parquet', columns=['moment_received_ns', 'what', 'position_on_tape', 'flow'])` (called at :98 for both lines).
- root/research_columns.py:90 `tape.rows_for_calculations(rows_folder, trade_day, ['received_time_ns'])`.
- root/research_columns.py:99-100 `pq.read_table(rows_folder / 'info-measure' / f'info-measure-{day}.parquet', columns=[source for _, source, _ in MEASURE])`.
- root/research_columns.py:115-116 `pq.read_table(rows_folder / 'crypto-ng-tick' / f'crypto-ng-tick-tape-trades-{day}.parquet', columns=['position_on_tape', 'read_20s', 'flow_20s_at'])`.
- root/research_columns.py:69 (in `research`, called at :136 and :149) `pq.read_table(folder / 'research-threads' / f'{stem}-{day}.parquet')`; :185 `pq.read_table(path, columns=[tape.ROW_POSITION])` for each file of tape.stored_row_files (:184).
- root/research_threads.py:172-180 `the_lines` (not called by research_columns): `LR.table(rows_folder / 'crypto-ng-tick' / f'{file}-{day}.parquet', ['moment_received_ns', 'what', 'position_on_tape', 'flow'])`.
- root/research_threads.py:297-298 (in `the_humps`, 295-361): `LR.table(tick / f'crypto-ng-tick-humps-{day}.parquet', ...)` and `LR.table(tick / f'crypto-ng-tick-tape-trades-{day}.parquet', ['position_on_tape', 'received_time_ns', 'side'])`.

(C) ONE BLOCK FOR EACH NAMED THING

### reads
MADE AT: crypto_ng/tick.py `reads`, lines 77-112 (docstring 78-80 not quoted; it says: "Every read of one line, in order. ... Gives, per read: its moment; the trade received at it (its place among the sided trades, NONE when the read is a moment trades left); how many trades left at it; the size bought and sold inside the span after it.")
THE STATEMENTS (all, quoted whole):
- 81 `    n = len(received)`
- 82 `    moment, trade, left, bought, sold = [], [], [], [], []`
- 83 `    b = s = 0`
- 84 `    i = j = 0                                          # the next trade to arrive; the next trade to leave`
- 85 `    while True:`
- 86 `        arrives = int(received[i]) if i < n else None`
- 87 `        leaves = int(received[j]) + span_ns if j < i else None`
- 88 `        if leaves is not None and leaves >= until_ns:  # the trade day is over: nothing is read past its end`
- 89 `            leaves = None`
- 90 `        if arrives is None and leaves is None:`
- 91 `            break`
- 92 `        gone = 0`
- 93 `        if leaves is not None and (arrives is None or leaves <= arrives):`
- 94 `            while j < i and int(received[j]) + span_ns == leaves:`
- 95 `                if is_buy[j]:`
- 96 `                    b -= int(size[j])`
- 97 `                else:`
- 98 `                    s -= int(size[j])`
- 99 `                j += 1`
- 100 `                gone += 1`
- 101 `            if arrives is None or leaves < arrives:    # a moment with no trade: the read of the trades leaving`
- 102 `                moment.append(leaves); trade.append(NONE); left.append(gone); bought.append(b); sold.append(s)`
- 103 `                continue`
- 104 `        if is_buy[i]:                                  # a trade is received (those leaving at this nanosecond`
- 105 `            b += int(size[i])                          # have left first)`
- 106 `        else:`
- 107 `            s += int(size[i])`
- 108 `        moment.append(arrives); trade.append(i); left.append(gone); bought.append(b); sold.append(s)`
- 109 `        i += 1`
- 110 `    as_ints = lambda x: np.array(x, np.int64)`
- 111 `    return dict(moment=as_ints(moment), trade=as_ints(trade), left=as_ints(left), bought=as_ints(bought),`
- 112 `                sold=as_ints(sold))`
READS: the arguments `received` (the sided trades' received times, in tape order), `is_buy`, `size`, `span_ns`, `until_ns`; the trades' own earlier entries `received[j]` (87, 94) and `is_buy[j]`, `size[j]` (95-98); the next untaken trade `received[i]` (86) and `is_buy[i]`, `size[i]` (104, 107).
LATER THAN ITS OWN ROW: crypto_ng/tick.py:86 `arrives = int(received[i]) if i < n else None` reads the next sided trade not yet received; when the read being filled is a moment with no trade it is a row after that read. The same next trade is compared at :93 `if leaves is not None and (arrives is None or leaves <= arrives):` and :101 `if arrives is None or leaves < arrives:`. Also `until_ns` (:88) is the caller's whole-day end: crypto_ng_tick.py:385 `until = max(closes, int(received[-1]) + 1)` (reads the trade day's last tick; the caller passes it at :407-408). Statements :87 and :94 read only trades already received (j < i): none later.
KNOWN-AT WORD: crypto_ng/tick.py:25-28 "A line is READ: after every trade with a side is received (one read per trade, in tape order, also when several share one nanosecond), and at every moment trades leave the span (one read per moment; trades that leave at the very nanosecond a trade is received leave first and are read with that trade). The same convention as the stored 20-second flow of piece 1 (`root/calcs/flow_peak.py`)." Also crypto_ng/tick.py:9-10 "THE 20-SECOND LINE ... over the trades received in the last 20 seconds." Return keys (:111-112): moment, trade, left, bought, sold. A read by a trade: trade != NONE (:108). A read by trades leaving: trade == NONE, moment = received[j] + span_ns (:87, :102).

### line
MADE AT: crypto_ng/tick.py `line`, lines 115-122.
THE STATEMENTS (docstring 116-117 quoted as the text: "The July formula: bought minus sold over bought plus sold; 0 where nothing traded. Also gives where nothing traded, so the 0 is never stored as a reading."):
- 118 `    total = bought + sold`
- 119 `    out = np.zeros(len(total))`
- 120 `    some = total > 0`
- 121 `    out[some] = (bought[some] - sold[some]) / total[some]`
- 122 `    return out, ~some`
READS: the arguments `bought`, `sold` (sizes, per read). Nothing else.
LATER THAN ITS OWN ROW: none found in lines 115 to 122 (elementwise on the arrays given).
KNOWN-AT WORD: crypto_ng/tick.py:116-117 as quoted above; crypto_ng/tick.py:11 "Where nothing traded in them the July rule reads 0; a stored line is EMPTY there, never 0." Note: `nothing_traded` is `~some`, so it is true where the two size totals sum to 0 (not where a count of trades is 0).

### recount
MADE AT: crypto_ng/tick.py `recount`, lines 125-133 (second method; used only as a check by root/crypto_ng_tick.py:347 `recounted`).
THE STATEMENTS (docstring 126-128 quoted: "The second method: bought and sold at every read, from running totals and two look-ups on the clock. ..."):
- 129 `    cb = np.concatenate([[0], np.cumsum(np.where(is_buy, size, 0))])`
- 130 `    cs = np.concatenate([[0], np.cumsum(np.where(is_buy, 0, size))])`
- 131 `    through = np.where(r['trade'] != NONE, r['trade'] + 1, np.searchsorted(received, r['moment'], 'right'))`
- 132 `    gone = np.searchsorted(received, r['moment'] - span_ns, 'right')`
- 133 `    return cb[through] - cb[gone], cs[through] - cs[gone]`
READS: `is_buy`, `size`, `received` (whole arrays), `r['trade']`, `r['moment']` (the output of `reads`).
LATER THAN ITS OWN ROW: crypto_ng/tick.py:129-130 cumulative sums over the whole sided-trade array; :131 and :132 `np.searchsorted` over the whole `received` array. (These take only trades received at or before the read's moment, but the statements act on the whole table.)
KNOWN-AT WORD: none said.

### sides_of
MADE AT: root/crypto_ng_tick.py `sides_of`, lines 231-233.
THE STATEMENTS: 232 `    """Which side of zero the line stands on after each read: +1 buying, -1 selling, 0 at zero or empty."""`; 233 `    return np.where(np.isnan(values), 0, np.sign(values)).astype(int)`.
READS: `values` (argument: the line's flow per read; NaN where empty). Nothing else.
LATER THAN ITS OWN ROW: none found in lines 231 to 233.
KNOWN-AT WORD: none said beyond the docstring. Side when the line is zero or empty: NaN (empty) gives 0; exact zero gives np.sign(0) = 0. So empty and zero both give 0 here. (humps_table, :274-279, keeps empty and zero apart with its own `state` lambda at :279.)

### which trades enter a line
MADE AT: root/crypto_ng_tick.py `run`, lines 388-393.
THE STATEMENTS: 388 `    action, side = np.array(t['action'], object), np.array(t['side'], object)`; 390 `    trade = action == TRADE`; 391 `    sided = trade & ((side == BUY) | (side == SELL))`; 392 `    rows_sided = np.flatnonzero(sided)`; 393 `    s_recv, s_buy, s_size = received[sided], side[sided] == BUY, size[sided].astype(np.int64)`; 394 `    s_position = position[sided]`. Codes (crypto_ng_tick.py:78): `TRADE, BUY, SELL = 'T', 'B', 'A'`.
READS: the stored tape rows (action, side, size, received, position).
ANSWER AS THE CODE STATES IT: only trades with action 'T' AND side 'B' or 'A' enter either line (:391, :393, passed to `tick.reads` at :407-408 and `tick.line` at :409-410). A trade with action 'T' and no side is not in either line; it appears in the tape-trades file (:460-492) with side None (see below). Trades with another action do not appear in the tape-trades file either (:462 `rows_trade = np.flatnonzero(trade)`).
LATER THAN ITS OWN ROW: none found in 388-394.
KNOWN-AT WORD: crypto_ng/tick.py:25-26 "A line is READ: after every trade with a side is received".

### the stored 20-second and 60-second line files (writers)
MADE AT: root/crypto_ng_tick.py `line_table`, lines 308-314, called from `run` at 431-432 which writes each through `save` (221-228).
THE STATEMENTS (line_table):
- 309 `    at_trade = r['trade'] != tick.NONE`
- 310 `    return dict(zip(names_of(LINE_COLUMNS), [`
- 311 `        list(range(len(flow))), r['moment'].tolist(), [RECEIVED if a else LEFT for a in at_trade],`
- 312 `        [int(sided_position[i]) if a else None for i, a in zip(r['trade'], at_trade)], r['left'].tolist(),`
- 313 `        r['bought'].tolist(), r['sold'].tolist(), [None if q else float(v) for v, q in zip(flow, quiet)],`
- 314 `        quiet.tolist()]))`
THE STATEMENTS (run, the writes):
- 431 `    files = [save(out, f'crypto-ng-tick-line-20s-{day}.parquet', line_table(r20, flow, quiet20, s_position), {'what'}),`
- 432 `             save(out, f'crypto-ng-tick-lean-60s-{day}.parquet', line_table(r60, lean, quiet60, s_position), {'what'})]`
THE STATEMENTS (save, 221-228): `table = pa.Table.from_arrays([pa.array(v, type=pa.string() if k in text else None) for k, v in columns.items()], names=list(columns))` (:224-225); `pq.write_table(table, out / name, compression='zstd', compression_level=store.ZSTD_LEVEL)` (:226).
FILE NAMES: crypto-ng-tick-line-20s-<trade day>.parquet (20 seconds) and crypto-ng-tick-lean-60s-<trade day>.parquet (60 seconds).
COLUMNS (LINE_COLUMNS, 94-106; names in order): read; moment_received_ns; what; position_on_tape; trades_left; bought; sold; flow; nothing_traded. The text of `flow` (:103-104): "THE LINE: bought minus sold over bought plus sold. It holds this value until the next read. Empty where nothing with a side traded inside the span (the July rule wrote 0 there)."
READS: the `reads` output (r20 / r60), `flow` and `quiet` from `tick.line`, and `s_position`.
LATER THAN ITS OWN ROW: none found in 309-314 (line_table is a per-read list build). The reads it writes are those of `reads` (see its block: :86, :93, :101 look at the next trade).
KNOWN-AT WORD: none said for the writer; the line's own text at crypto_ng_tick.py:31 "`crypto-ng-tick-line-20s-<trade day>.parquet`, `crypto-ng-tick-lean-60s-<trade day>.parquet`: one line per read."

### the tape-trades file (writer)
MADE AT: root/crypto_ng_tick.py `run`, lines 460-492 (the write at 491-492 through `save`, 221-228). Columns TAPE_COLUMNS, 147-162.
THE STATEMENTS (all of 460-492):
- 460 `    # every trade on the tape, each on its own line`
- 461 `    place = np.cumsum(sided) - 1                        # a sided trade's place among the sided trades`
- 462 `    rows_trade = np.flatnonzero(trade)`
- 463 `    starts = {leg['onset_trade']: k for k, leg in enumerate(made)}`
- 464 `    ends = {leg['end_trade']: k for k, leg in enumerate(made) if leg['end_trade'] != tick.NONE}`
- 465 `    under, k = [], 0                                    # the trade of the program under way at each tape trade`
- 466 `    for row in rows_trade.tolist():`
- 467 `        at = int(received[row])`
- 468 `        while k < len(made) and made[k]['end_ns'] is not None and (`
- 469 `                made[k]['end_ns'] < at or (made[k]['end_trade'] != tick.NONE`
- 470 `                                           and rows_sided[made[k]['end_trade']] <= row)):`
- 471 `            k += 1`
- 472 `        on = k < len(made) and rows_sided[made[k]['onset_trade']] <= row`
- 473 `        under.append(k if on else None)`
- 474 `    flow_at = lambda rd: None if rd < 0 or quiet20[rd] else float(flow[rd])`
- 475 `    tape_lines = []`
- 476 `    for row, now in zip(rows_trade.tolist(), under):`
- 477 `        j = int(place[row]) if sided[row] else None`
- 478 `        rd = None if j is None else int(read20_of[j])`
- 479 `        if rd is None:                                 # a trade with no side: the line as it stands at its moment,`
- 480 `            standing = int(np.searchsorted(r20['moment'], received[row], 'right')) - 1   # before any sided trade`
- 481 `            later = int(place[row]) + 1                # that comes after it on the tape in the same nanosecond`
- 482 `            if later < len(read20_of):`
- 483 `                standing = min(standing, int(read20_of[later]) - 1)`
- 484 `            before = at_it = flow_at(standing)`
- 485 `        else:`
- 486 `            before, at_it = flow_at(rd - 1), flow_at(rd)`
- 487 `        tape_lines.append((int(position[row]), int(received[row]),`
- 488 `                           {BUY: SIDE_TEXT[1], SELL: SIDE_TEXT[-1]}.get(side[row]), int(size[row]),`
- 489 `                           t['price'][row] / PRICE_UNIT, rd, before, at_it, now,`
- 490 `                           None if j is None else starts.get(j), None if j is None else ends.get(j)))`
- 491 `    files.append(save(out, f'crypto-ng-tick-tape-trades-{day}.parquet', dict(zip(`
- 492 `        names_of(TAPE_COLUMNS), map(list, zip(*tape_lines)))), {'side'}))`
COLUMNS (TAPE_COLUMNS, 147-162): position_on_tape; received_time_ns; side; size; price; read_20s; flow_20s_before; flow_20s_at; program_trade_under_way; starts_program_trade; ends_program_trade.
WHAT A `side` OF None IS: 488 maps the tape side B to 'buy' and A to 'sell' with `.get(side[row])`, so any other tape side gives None. TAPE_COLUMNS:150 says "buy or sell: the tape's own aggressor side. Empty when the tape gives none." The `size` is `int(size[row])`; `price` is `t['price'][row] / PRICE_UNIT` (dollars, :489).
READS: `sided`, `trade`, `received`, `position`, `size`, `side`, `t['price']` (from `read`, 202-209), `made` (the whole-day list of program trades from `tick.trades`, :414, not read by me), `rows_sided`, `read20_of` (:443-445), `flow`, `quiet20`, `r20['moment']`, `place`.
LATER THAN ITS OWN ROW: crypto_ng_tick.py:468-470 read `made[k]['end_ns']` and `made[k]['end_trade']`, the end of a program trade taken from the whole-day list `made` (built at :414 over the whole trade day); the end of a trade is therefore read from a later row than the tape row being filled. :463-464 build whole-table dicts over `made`. :481 `later = int(place[row]) + 1` and :483 `standing = min(standing, int(read20_of[later]) - 1)` read the read of the NEXT sided trade (a row after) for a trade with no side. :472 reads the onset of the trade `made[k]` (`rows_sided[made[k]['onset_trade']]`).
KNOWN-AT WORD: root/crypto_ng_tick.py TAPE_COLUMNS text: read_20s (:153-154) "The read of the 20-second line made as this trade was received. Empty for a trade with no side (it is in neither bought nor sold, so the line does not change at it)."; flow_20s_before (:155-156) "The 20-second line as it stood just before this trade was received. Empty when nothing had traded in those 20 seconds."; program_trade_under_way (:158-159) "The trade of the program under way as this trade was received. Empty when the program held none."; starts_program_trade (:160) "The trade of the program this trade started (it filled it). Empty otherwise."; ends_program_trade (:161) "The trade of the program this trade ended. Empty otherwise."

### leg_renders: LINES, PRICE_UNIT, table, stored
MADE AT: root/leg_renders.py `LINES` (:73), `PRICE_UNIT` (:72), `table` (:112-115), `stored` (:118-133).
THE STATEMENTS:
- 72 `PRICE_UNIT = 10 ** 9                                   # the tape's prices are in billionths of a dollar`
- 73 `LINES = dict(dipole=('crypto-ng-tick-lean-60s', 60), exhaustion=('crypto-ng-tick-line-20s', 20))   # the stored line`
- 112 `def table(path: Path, columns: list) -> dict:`
- 113 `    import pyarrow.parquet as pq`
- 114 `    checks.need(path.is_file(), f'{path.name} is not beside the rows')`
- 115 `    return pq.read_table(path, columns=columns).to_pydict()`
- 118 `def stored(rows_folder: Path, day: str) -> dict:`
- 119 `    """Everything a picture is drawn from, as stored for the trade day. Nothing is worked out."""`
- 120 `    tick = rows_folder / 'crypto-ng-tick'`
- 121 `    trades = table(tick / f'crypto-ng-tick-tape-trades-{day}.parquet', ['position_on_tape', 'received_time_ns', 'price'])`
- 122 `    position = np.array(trades['position_on_tape'], np.int64)`
- 123 `    at = np.array(trades['received_time_ns'], np.int64)`
- 124 `    checks.need(len(at) and bool(np.all(np.diff(at) >= 0)) and bool(np.all(np.diff(position) > 0)),`
- 125 `                'the stored trades on the tape are not in tape order')`
- 126 `    s = dict(position=position, time=at, price=np.array(trades['price'], float))`
- 127 `    for name, (file, _) in LINES.items():              # the two crypto lines, each at every moment it changes`
- 128 `        line = table(tick / f'{file}-{day}.parquet', ['moment_received_ns', 'flow'])`
- 129 `        moments = np.array(line['moment_received_ns'], np.int64)`
- 130 `        checks.need(len(moments) and bool(np.all(np.diff(moments) >= 0)), f'the stored {file} is not in time order')`
- 131 `        s[name + '_at'] = moments`
- 132 `        s[name] = np.array([np.nan if v is None else v for v in line['flow']], float)`
- 133 `    return s`
FILES OPENED: `crypto-ng-tick-tape-trades-<day>.parquet` (columns position_on_tape, received_time_ns, price); `crypto-ng-tick-lean-60s-<day>.parquet` and `crypto-ng-tick-line-20s-<day>.parquet` (columns moment_received_ns, flow).
KEYS GIVEN BY `stored` (dict s): `position` (position_on_tape of the tape trade), `time` (received_time_ns), `price` (the tape price, already in dollars), `dipole_at` (moment_received_ns of the 60-second file), `dipole` (its flow, None as NaN), `exhaustion_at` (moment_received_ns of the 20-second file), `exhaustion` (its flow, None as NaN). The `LINES` keys are `dipole` and `exhaustion`; `LINES` values are the file stems and the spans 60 and 20 seconds.
READS: the stored files only; nothing is worked out (119; the text of leg_renders.py:16-18 "Both lines are READ FROM WHAT IS STORED ... Nothing is worked out here and no other line is drawn under these two names.").
LATER THAN ITS OWN ROW: none found as a per-row statement. Whole-table checks: :124 `np.all(np.diff(at) >= 0)` and `np.all(np.diff(position) > 0)`; :130 `np.all(np.diff(moments) >= 0)`.
KNOWN-AT WORD: leg_renders.py:119 "Nothing is worked out." (docstring above). Also :366 in run "Nothing is worked out, averaged, ranked, typed or labelled: stored values, drawn."

### the two per-tick columns in calc-research_columns (exhaustion_20s and dipole_60s)
MADE AT: root/research_columns.py `run`, lines 81-225 (whole function read); the assignments are at :108 (dipole_60s) and :110 (exhaustion_20s), inside the tick loop :104-114; the file is written at :186-191 (name at :189, `calc-research_columns-<day>-part<NNN>.parquet`, NAME at :43).
THE STATEMENTS THAT ASSIGN, plus those that feed them (quoted whole):
- 44 `LINES = dict(exhaustion_20s='crypto-ng-tick-line-20s', dipole_60s='crypto-ng-tick-lean-60s')   # the stored lines`
- 49-51 `AT_TICK = [('exhaustion_20s', 'THE EXHAUSTION LINE at this tick: bought minus sold over bought plus sold, the trades '` / `'of the last 20 seconds; the stored line read by place on the tape. Above zero buying, below selling.'),` / `('dipole_60s', 'THE DIPOLE LINE at this tick: the same figure over the last 60 seconds, read the same way.')] \` (the description of the column; a label, not a value)
- 89-91 `position, received = [], []` / `for at, (moment,) in tape.rows_for_calculations(rows_folder, trade_day, ['received_time_ns']):` / `position.append(at); received.append(moment)`
- 98 `    lines = {name: a_line(rows_folder, file, day) for name, file in LINES.items()}`
- 101-103 `    for name, _ in AT_TICK:` / `columns[name] = [None] * n` / `kinds[name] = pa.bool_() if name == DIVISION[0] else pa.int64() if 'pieces_with_a_trade' in name else pa.float64()`
- 104 `    for k in range(n):`
- 105 `        r = standing(lines['exhaustion_20s'], received[k], position[k])`
- 106 `        r60 = standing(lines['dipole_60s'], received[k], position[k])`
- 107 `        if r60 >= 0:`
- 108 `            columns['dipole_60s'][k] = lines['dipole_60s']['flow'][r60]`
- 109 `        if r >= 0:`
- 110 `            columns['exhaustion_20s'][k] = lines['exhaustion_20s']['flow'][r]`
- 186-188 `where = [place.get(p) for p in there]` / `arrays = [pa.array(there, type=pa.int64())] + [` / `pa.array([None if k is None else columns[name][k] for k in where], type=kinds[name]) for name in order]`
READS: `standing` (root/research_threads.py:157-169, quoted in full below) on the stored line dict from `a_line`; `received[k]` and `position[k]` (the tape gate's values, tape.py:243-248: `at` is the tape position); `lines[...]['flow'][r]` (the stored value; None where the line was empty).
WHICH READ A TICK TAKES: the read `standing` returns, quoted (root/research_threads.py):
- 157 `def standing(line: dict, at: int, position) -> int:`
- 158-163 (docstring): "The read of a stored line standing AT A TICK: the last one made before the tick's nanosecond, or at it and not after the tick on the tape (trades leaving at a nanosecond leave first; a trade's read counts when its place on the tape is at or before the tick's). With no tick (`position` empty: a moment trades left the span) only trades leaving at that nanosecond count. Below zero: none yet. NEVER BY TIME ALONE: several trades can share a nanosecond, and the last read at that nanosecond stands on trades that came after the tick (traced by `root/research_trace.py`, 2026-11-23)."
- 164 `    a, b = int(np.searchsorted(line['moments'], at, 'left')), int(np.searchsorted(line['moments'], at, 'right'))`
- 165 `    k = a - 1`
- 166 `    for r in range(a, b):`
- 167 `        if line['what'][r] != TRADE_READ or (position is not None and line['position'][r] <= position):`
- 168 `            k = r`
- 169 `    return k`
Consequences read from those lines (the code's own rule, not interpreted): reads strictly before the tick's nanosecond are all eligible and the last one stands (k = a - 1 at 165, then the last eligible one of the same nanosecond). Among reads at the tick's own nanosecond: a read of trades leaving (`what` not a trade read) is always taken (167); a trade's read is taken only when its tape position is at or before the tick's (167). Reads at a later nanosecond are never taken (164 bounds b). A tick whose own nanosecond has a later trade is therefore not given that trade's read. Any read of a trade with position equal to the tick is the tick's own trade and is taken. TRADE_READ = 'a trade was received' (research_threads.py:74).
- Trades leaving at a nanosecond on which a trade arrives are folded into that arriving trade's read (crypto_ng/tick.py:93, :101, :104-108), so they are carried by that read and are subject to the position test at :167.
- Reads of trades leaving at the tick's nanosecond with no arrival there are kept as their own reads (crypto_ng/tick.py:101-103) and are taken by :167.
The columns' lookup for a value, in the file: a None where `flow` is None (empty line).
LATER THAN ITS OWN ROW: none found in research_columns.py 104-110. In standing 157-169: :164 is a search over the whole day's reads (the look-up finds the moment's place; only reads inside [a, b) are considered). None found otherwise. The stored line itself is made by crypto_ng/tick.py `reads`, whose later-row statements are listed under the block `reads` (:86, :93, :101 and the caller's :385).
KNOWN-AT WORD: root/research_columns.py:8-10 "Nothing new is calculated on the tape: stored values are looked up at each tick BY PLACE ON THE TAPE (no trade that came after a tick is in its read) or set on the tick they belong to." and :13-14 "`exhaustion_20s`, `dipole_60s`: the stored natural gas exhaustion line (20 seconds) and dipole line (60 seconds) as they stood at that tick." Also research_columns.py:220-221 (checks text) "at every trade with a side the exhaustion line is that trade's own stored read".

### dipole_60s (the same block, the column's own statements)
MADE AT: root/research_columns.py `run` 81-225; the statements are :106 `r60 = standing(lines['dipole_60s'], received[k], position[k])`, :107-108 `if r60 >= 0:` / `columns['dipole_60s'][k] = lines['dipole_60s']['flow'][r60]`. Its READ rule and LATER findings are the same as for exhaustion_20s above (standing 157-169; a_line 56-61; stored file crypto-ng-tick-lean-60s; made by crypto_ng/tick.py `reads`, span 60 seconds, from the same trades).
KNOWN-AT WORD: root/research_columns.py:13-14 (quoted above).

### a_line
MADE AT: root/research_columns.py `a_line`, lines 56-61.
THE STATEMENTS: 57 `    import pyarrow.parquet as pq`; 58-59 `    held = pq.read_table(folder / 'crypto-ng-tick' / f'{file}-{day}.parquet',` / `columns=['moment_received_ns', 'what', 'position_on_tape', 'flow']).to_pydict()`; 60-61 `    return dict(moments=np.array(held['moment_received_ns'], np.int64), what=held['what'],` / `position=held['position_on_tape'], flow=held['flow'])`.
READS: the stored line file. LATER: none found in 56-61. KNOWN-AT: none said.

### whole_humps (not named; in the assigned file; cited because it reads later)
MADE AT: root/crypto_ng_tick.py:236-253.
STATEMENTS: 241 `    side = sides_of(values)`; 242 `    a = int(np.searchsorted(moments, first, 'left')) - 1       # the read standing just before the event starts`; 243 `    b = int(np.searchsorted(moments, last, 'right')) - 1       # the read standing as it ends`; 244 `    left, right = first, last`; 245-248 `if a >= 0 and side[a]:` / `while a > 0 and side[a - 1] == side[a]:` / `a -= 1` / `left = int(moments[a])`; 249-252 `if b >= 0 and side[b]:` / `while b + 1 < len(side) and side[b + 1] == side[b]:` / `b += 1` / `right = int(moments[b + 1]) if b + 1 < len(side) else closes`; 253 `    return max(left, opens), min(right, closes)`.
LATER THAN ITS OWN ROW: :250 `while b + 1 < len(side) and side[b + 1] == side[b]:` and :252 `right = int(moments[b + 1]) if b + 1 < len(side) else closes` walk forward to the hump's end (a later read); :243 is a search over the whole moments array.
KNOWN-AT WORD: root/crypto_ng_tick.py:236-240 docstring: "the left edge is the moment the hump standing just before the event began; the right edge is the moment the hump standing as it ends is over."

### humps_table (not named; writes the humps file; called at crypto_ng_tick.py:499)
MADE AT: root/crypto_ng_tick.py:273-305.
Later-row statements (quoted): :278 `side, moment = sides_of(values), r20['moment']`; :283 `while j + 1 < len(side) and side[j + 1] == side[k]:`; :286 `ended = int(moment[j + 1]) if j + 1 < len(side) else None`; :287-288 `lo = int(np.searchsorted(t_recv, began, 'left'))` / `hi = int(np.searchsorted(t_recv, ended, 'left')) if ended is not None else len(t_recv)`; :292 `after = state(j + 1) if ended is not None else STILL_ON`; :295-303 (the hump line: its trades from `lo` to `hi`, its legs `legs = [t_leg[i] for i in range(lo, hi) if t_leg[i] is not None]`, `some = hi > lo`, and the tuple ending `len(set(legs))`).
LATER THAN ITS OWN ROW: a hump's end, its trades and its legs (:283-303) are read from the read that ends the hump and the trades received up to that end; the hump's row is written when it ends.
KNOWN-AT WORD: root/crypto_ng_tick.py:56-59 "A HUMP is the time the 20-second line stays on one side of zero: it begins the moment the line comes onto that side and ends the moment it next stands at zero, is empty, or has crossed."

### research_threads.the_humps statement at 331 (assigns dipole_60s_at_<mark>; a different column from dipole_60s)
MADE AT: root/research_threads.py `the_humps` 295-361 (whole function read from 296 on; header from grep at :295).
THE STATEMENTS (quoted): 330 `            got[f'best_bid_at_{mark}'], got[f'best_ask_at_{mark}'] = quote_at(q, row_of, got[column], place)`; 331 `            got[f'dipole_60s_at_{mark}'] = line_at(lean, got[column], place)`; 327-329 `for mark, column in MARKS.items():` / `r = own.get(mark)` / `place = line['position'][r] if r is not None and line['what'][r] == TRADE_READ else None`. 337-338 `for when, after in (('next', True), ('last', False)):` / `for name in NEXT:`; 341 `k = nearest(s['position'], p0, after, on_a_trade)`; 352 `k = nearest(t['position'], p0, after, on_a_trade)`.
READS: `line_at` (research_threads.py:183-187) on `lean` (the stored 60-second line), `got[column]` (a moment), `place`; `nearest` (:286-292): `k = int(np.searchsorted(positions, p0, 'right'))` and `return k if k < len(positions) else None` for after; `k = int(np.searchsorted(positions, p0, 'left' if on_a_trade else 'right')) - 1` for before.
LATER THAN ITS OWN ROW: :289-290 (after=True) take the FIRST tick after a place on the tape (a later row); :337-338 and :341, :352 use after=True for 'next'. The whole-day `s`, `t` tables are searched.
KNOWN-AT WORD: none said in the function. research_threads.py:211-212 (quote_at): "The best bid and the best offer standing at a tick: once that tick was done. With no tick (a moment trades left the span): once the last tick received before that moment was done."

### Grep hits, exhaustion_20s or dipole_60s, over /home/user/out/s50/programs/root/ (36 lines)
- root/crypto_ng_excel.py:50, :75, :83
- root/research_columns.py:13, :44, :49, :51, :105, :106, :108, :110, :119
- root/research_excel.py:84, :98, :184, :185
- root/research_threads.py:75, :100, :104, :107, :108, :123, :127, :255, :304, :331
- root/research_trace.py:41, :54, :160, :190, :204
- root/swing_fitting.py:69
- root/swing_trades.py:19, :94, :268, :273
Assignments to a column named exactly exhaustion_20s or dipole_60s: root/research_columns.py:108 and :110 (block above). Assignments of a name or label, not a value of the column: research_columns.py:44, :49, :51; research_threads.py:75, :100, :104, :107, :108 (a table of descriptions), :127 (a description), research_trace.py:41. Assignment of a different column: research_threads.py:331 (block above). Reads: research_columns.py:105, :106, :119; research_threads.py:255, :304; research_trace.py:160, :190, :204; research_excel.py:184-185 (asserts); swing_trades.py:268 and :273 (read columns by name from calc-research_columns parts). research_excel.py:84, :98; crypto_ng_excel.py:50, :75, :83; research_trace.py:54; swing_fitting.py:69; swing_trades.py:19, :94 are text or name lists. The lines of research_excel.py, research_trace.py, crypto_ng_excel.py, swing_fitting.py and swing_trades.py were NOT read; their classification above is from the grep line text only.

(D) NAMED THINGS NOT FOUND
- A dedicated function that writes the two stored line files: not found as such. They are built by `line_table` (root/crypto_ng_tick.py:308-314) and written by `save` (:221-228) from `run` (:431-432).
- A `side` of None for an empty or sided-off line: none in `sides_of` (it gives 0, not None). The None side is in the tape-trades file only (:488).
- Any statement in `reads`, `line`, `recount`, `sides_of` that reads a later row only through the check at :93 is listed above; no other.
- `Flow.next_expiry_ns` is defined (inputs.py:23-25) but is not called anywhere in paper_platform/inputs.py lines 1-102.
- `recount` is not used in the value path; it is called only by crypto_ng_tick.py:347 inside `recounted`, a check.
- `turns` and `trades` (the functions that make `found` and `made`) are not in crypto_ng/tick.py lines 1-135: not found in the assigned lines.
- The 60-second turn finder inputs (`tick.turns`, `tick.trades`) and all of crypto_ng/tick.py from 136 on: not read.

(E) OTHER PROGRAMS CALLED in the making of a named thing
- root/crypto_ng_tick.py:73 `from crypto_ng import tick`; :74 `from root import checks, store, tape`; :75 `from root.calendar import EASTERN, NS_PER_SECOND, eastern_text, parse_trade_day, trade_day_bounds`.
- root/crypto_ng_tick.py:205 `tape.rows_for_calculations` (in `read`); its gate reads tape.py:229-248.
- root/crypto_ng_tick.py:402 `tick.half_spread_bps`; :407-408 `tick.reads(...)`; :409-410 `tick.line(...)`; :413 `tick.turns(lean)` (NOT read); :414 `tick.trades(r60, lean, found, s_recv, s_buy, mid_at_read, mid_at_trade, mid_at_moment, hs, int(received[-1]))` (NOT read); :347 `tick.recount` (inside `recounted`, :346-351).
- root/crypto_ng_tick.py:497 `legs_under_way` (:256-270); :499 `humps_table` (:273-305); :428 `against_stored_flow` (:317-343); :259-260 `checks.need`; :195 `eastern_text`, :380 `trade_day_bounds`.
- root/crypto_ng_tick.py:221-228 `save` calls `store.ZSTD_LEVEL` (root/store.py, not read).
- root/leg_renders.py:64 `from root import checks, store`; :65 `from root.calcs import leg_peaks as LP` (constants LP.UP, LP.DOWN, LP.STARTED, LP.ENDED used at :76, :145, :149; not read); :66 `from root.calendar import NS_PER_SECOND, parse_trade_day, trade_day_bounds`; :67 `from root.crypto_ng_tick import clock, clock_text, whole_humps`.
- root/leg_renders.py:121 and :128 call `table` (:112); :261 `legs_as_stored`.
- root/research_columns.py:38 `from root import checks, store, tape`; :40 `from root.research_excel import DIVISION, MEASURE, PINNED, TABLES, laid_out, measure_at` (not read); :41 `from root.research_threads import standing`; :90 `tape.rows_for_calculations`; :184 `tape.stored_row_files` (not read); :98 `a_line`; :105-106 `standing` (research_threads.py:157); :136 and :149 `research` (:64-78); :72 `measure_at` (research_excel; not read).
- root/research_threads.py:64 `from root import leg_renders as LR` (so `LR.table` is leg_renders.table, :175, :297-298); :66 `from root.crypto_ng_tick import HUMP_COLUMNS`; `line_at` (:186) calls `standing` (:157).
- root/research_threads.py:331 calls `line_at` and `quote_at` (:210-216, read); :341 and :352 call `nearest` (:286-292, read).
- paper_platform/inputs.py:6 `from crypto_ng.tick import LEAN_NS, LINE_NS, line` (`line` called at :20 by `Flow.change`; the constants at :46-47); :7 `from root.calendar import SETTLE_FROM_EASTERN, SETTLE_TO_EASTERN, eastern, to_ns, trade_day_bounds` (:50-52 in `StrategyInputs.__init__`); :8 `from root.calcs.quote_runs import FACT_NAMES, QuoteRuns` (`QuoteRuns()` at :48, `self.quotes.tick(pos, received, bid, ask)` at :78, `QuoteRuns()` at :80; the methods are NOT read); :9 `from root.calcs.leg_peaks import Legs` (`Legs()` at :49, `self.legs.trade(pos, received, raw["price"])` at :82, `self.legs.now()` at :101; NOT read).

(F) GAPS
- Assigned and read in full: crypto_ng/tick.py 1-135; root/crypto_ng_tick.py 1-833; root/leg_renders.py 1-388; paper_platform/inputs.py 1-102; the functions containing the two assignments (root/research_columns.py whole, read 1-240). Not assigned but called: tick.turns, tick.trades (not read).
- root/tape.py: only 229-248 read (rows_for_calculations). `calculation_eligible`, `label`, `stored_row_files`, `ROW_POSITION` not read.
- root/research_threads.py: only 74, 146-190, 210-219, 286-294, 296-363 read; `MARKS`, `NEXT`, `HUMP_NAMES`, and the rest of the file (the_moves, the_quote, the_counts, run) not read.
- root/research_columns.py: whole file read; its imports from root/research_excel.py (MEASURE, DIVISION, PINNED, TABLES, laid_out, measure_at) not read.
- root/crypto_ng_excel.py, root/research_excel.py, root/research_trace.py, root/swing_fitting.py, root/swing_trades.py: classified from grep line text only; not read.
- crypto_ng/tick.py lines 136 onward, root/calcs/quote_runs.py, root/calcs/leg_peaks.py, root/calendar.py, root/store.py: not read.
- No daily file, parquet or packed file was opened; no program was run; no data under 2023-10-16 or 2023-10-18 was touched.
