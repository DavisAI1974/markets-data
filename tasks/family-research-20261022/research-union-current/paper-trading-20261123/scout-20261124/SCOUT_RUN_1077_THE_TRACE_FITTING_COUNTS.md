# Scout run 1077 (Haiku; 2026-12-27 UTC, fiftieth session): the trace of what the 42 pieces of the 86 stacks need, after Greg's words of 2026-12-27 on entry N-28 (a real-time ROOT that makes only the necessary calculations; a new list from scratch): root/fitting_counts.py, whole (lines 1 to 1004): its hand-back, word for word

# Scout run 1077: hand-back

Program read: `root/fitting_counts.py` (copy `/home/user/out/s50/programs/root/fitting_counts.py`, Markets 697d49e). Pointers below are `root/fitting_counts.py:<line>`. Quotes are exact; where a quote is a description string inside an f-string or a made-reading tuple, the text after the description is quoted and the description is marked `[...]`.

## (A) LINES READ
- `root/fitting_counts.py` lines 1 to 1004, whole, in three Reads: 1-350, 351-700, 701-1004. Every assigned line is covered.
- Also read whole: the brief `run-plans/briefs-s50-20261227/run-1077.md` (1-25), `head.md` (1-48), and `the-real-time-calculations-s50/WHAT_THE_42_PIECES_READ_20261227.md` (1-132).
- No file under `/home/user/Markets` was read. No file of trade day 2023-10-16 or 2023-10-18 was opened. No program was run. Only Read was used.

## (B) INPUTS OPENED (statements in lines 1-1004 that open or take a stored file or table)
- 110 `    table, out, lists = pq.read_table(path), {}, []` inside `columns_of` (103-124); all columns of the file taken. Called at 163, 164, 248.
- 163 `    T, lists = columns_of(join_path)`: the join table. Its path is `SF.placed(rows_folder, day)["join"]` (929). Docstring line 8: "the placed join table (afterwards/swing-trades/)". All columns.
- 164 `    more, more_lists = columns_of(starts_path)`: `research-fitting-starts-<day>.parquet` (929). All columns.
- 248 `    T, lists = columns_of(calls_path)`: `research-fitting-calls-<day>.parquet` (929). All columns.
- 914 `    path = Path(rows_folder) / "crypto-ng-tick" / f"crypto-ng-tick-tape-trades-{day}.parquet"`; 915 `    prints = LR.table(path, ["position_on_tape", "price"])`: columns `position_on_tape`, `price`.
- 907-908 `sha`: `path.read_bytes()`. Called at 919 (net_way file), 932 (`sha(Path(__file__))`, the program's own bytes), 933 (the join, starts and calls files), 969 (each output file).
- 768 `self.size = self.files[-1].stat().st_size if self.files[-1].exists() else 0`: output file metadata.
- Writes (open output files; not reads): 764-765 (`pq.ParquetWriter`, `research-fitting-counts-{table}-{day}-part{NN}.parquet`); 895-904 `write_groups` (`pq.write_table`, called 964); 967 `pq.write_table(pa.Table.from_pylist(profile), sets_path, compression="zstd")`; 986 `(out / f"FITTING-COUNTS-{day}.json").write_text(...)`.
- 929 `    read = dict(join=SF.placed(rows_folder, day)["join"], starts=fitting / f"research-fitting-starts-{day}.parquet", calls=fitting / f"research-fitting-calls-{day}.parquet")`.

## (C) NAMED THINGS

### starts_table
MADE AT: `starts_table`, `root/fitting_counts.py:160-244`. Called at 931 `    starts = starts_table(read["join"], read["starts"], calls["T"])`; the calls dict is passed in (from 930 `calls_table`).
THE STATEMENTS that assign it (table columns and entries; description strings elided as `[...]`):
- 163 `    T, lists = columns_of(join_path)`
- 164 `    more, more_lists = columns_of(starts_path)`
- 165 `    checks.need(np.array_equal(T["trade_line"], more["trade_line"]) and np.array_equal(T["trade_line"], np.arange(len(T["trade_line"]))),`
- 167 `    clash = sorted(set(T) & set(more) - {"trade_day", "trade_line"})`
- 169 `    T.update(more)`
- 170 `    N = len(T["trade_line"])`
- 171 `    known = {name: word for name, _, word in STR.COLUMNS}`
- 172 `    known.update(SF.START_KNOWN)`
- 173 `    apart = T["no_start"] != EMPTY`
- 177 `        last, stands = T[f"{line}_last_call_is"], T[f"{line}_last_call_still_stands"]`
- 184 `            v = T[f"{line}_last_call_{SF.STANDING_COLUMN[s]}"].copy()`
- 186 `            made[f"{line}_last_call_with_the_trade_{SF.STANDING_COLUMN[s]}"] = (v, [...], None)`
- 187 `        nxt = T[f"{line}_next_call_with_line"]`
- 191 `        tick[~np.isnan(nxt)] = calls["tick_position_on_tape"][nxt[~np.isnan(nxt)].astype(np.int64)]`
- 192 `        T[f"{line}_next_call_with_position_on_tape"] = tick`
- 193 `        b1 = T["b1_position_on_tape"]`
- 201 `        first[apart] = EMPTY`
- 210 `    life = np.where(T["bq"] == STR.NO_LIFE, "no life at the quote", "life at the quote").astype(object)`
- 213 `    events = T["bq_exchange_events_from_the_origin"]         # M5 [...]`
- 215 `    quote_bail = np.where(T["bq"] == STR.NO_LIFE, QUOTE_BAIL[0], np.where(events == 1, QUOTE_BAIL[1], QUOTE_BAIL[2])).astype(object)`
- 219 `    next_tick = np.where(T["x1_ticks_from_the_origin"] == 1, "true", "false").astype(object)`
- 222 `    first_second = np.where(T["seconds_since_the_trade_day_opened"] < 1, "in the first second after 18:00", "after it").astype(object)`
- 224 `    of = T["back_of_at_the_low_trade_line"]                # S7 [...]`
- 228 `        v[has] = T[f"back_in_{tail}"][of[has].astype(np.int64)]`; tails at 226: `for tail in [f"{m}_after_bail_2" for m in SF.HOW_LONG] + ["print_steps_from_bail_2", "own_quote_steps_from_bail_2", "other_quote_steps_from_bail_2"]:`
- 229 `        made[f"back_of_{tail}"] = (v, [...], None)`
- 230 `    back_of = T["back_of_is"]  [...]`
- 231 `    at_the_origin = np.where(np.isin(back_of, SF.BACK_OF[2:4]), BACK_OF_NOT_CLOSED, back_of).astype(object)`
- 236-238 `    for name, (values, what, later) in made.items():` / `        checks.need(name not in T, ...)` / `        T[name] = values`
- 239 `        known[name] = SF.AFTERWARDS if name in afterwards else SF.AT_ITS_TICK if later else SF.AT_THE_ORIGIN_KNOWN`
- 240 `    T["_gap"] = T["origin_other_quote_steps_from_the_bail_level"] - T["origin_own_quote_steps_from_the_bail_level"]`
- 241 `    cell = np.array([f"{way} | {kind}" for way, kind in zip(T["direction"], T["kind"])], dtype=object)`
- 242-244 `    return dict(name="starts", T=T, N=N, known=known, lists=lists + more_lists, apart=apart, cell=cell, key="trade_line",` / `                order=np.lexsort((T["trade_line"], T["origin_position_on_tape"])), made={n: w for n, (_, w, _) in made.items()},` / `                later_of={n: l for n, (_, _, l) in made.items() if l})`
- Made readings assigned as `made[...]` at 182 (`{line}_last_call_in_four_words`), 189 (`{line}_next_call_with_is`, later `{line}_next_call_with`), 202 (`{line}_next_call_with_or_the_level_broke_first`, later None), 208 (`{line}_next_call_with_before_the_level_broke`, later `{line}_next_call_with`), 212 (`life_at_the_quote`), 217 (`the_quote_bail_at_the_origin_or_the_first_event`), 221 (`the_exit_state_closed_at_the_next_tick`), 223 (`the_first_second_after_the_open`), 232 (`back_of_is_at_the_origin`).
READS: `T["no_start"]` (173); `T["trade_line"]` (165, 170, 242-243); `T["{line}_last_call_is"]`, `T["{line}_last_call_still_stands"]` (177, both for line in SF.LINES, loop 176); `T["{line}_last_call_{STANDING_COLUMN[s]}"]` (184, for s in SF.STANDINGS); `T["{line}_next_call_with_line"]` (187); `calls["tick_position_on_tape"]` (191, the calls dict); `T["b1_position_on_tape"]` (193); `T["bq"]` (210, 214, 215); `T["bq_exchange_events_from_the_origin"]` (213); `T["x1_ticks_from_the_origin"]` (219); `T["seconds_since_the_trade_day_opened"]` (222); `T["back_of_at_the_low_trade_line"]` (224); `T["back_in_{tail}"]` (228); `T["back_of_is"]` (230); `T["origin_other_quote_steps_from_the_bail_level"]`, `T["origin_own_quote_steps_from_the_bail_level"]` (240); `T["direction"]`, `T["kind"]` (241); `T["origin_position_on_tape"]` (243). The `made` readings also read `T` columns through the lines above. Also STR.COLUMNS (171), SF.START_KNOWN (172), SF.HOW_LONG (226), SF.BACK_OF (231), SF.STANDING_COLUMN (184), SF.STANDINGS (183), SF.LINES (176), SF.AFTERWARDS / SF.AT_ITS_TICK / SF.AT_THE_ORIGIN_KNOWN (239).
LATER THAN ITS OWN ROW:
- 191 `calls["tick_position_on_tape"][nxt[...].astype(np.int64)]`: reads a row of the calls table by the index held in `{line}_next_call_with_line`. The text at 189 says the next call is "whether a next call of {line} to the trade's side, seen at its tick, came after the origin (S1)".
- 228 `v[has] = T[f"back_in_{tail}"][of[has].astype(np.int64)]`: reads another row of this same table by index `back_of_at_the_low_trade_line` (224: "on a back line, what lay between bail 2 of its low's start at the low and this back start").
- 243 `order=np.lexsort((T["trade_line"], T["origin_position_on_tape"]))`: sort over the whole table.
- Same-row columns holding a result after the origin (not a row read; quoted for the record): 193 `b1 = T["b1_position_on_tape"]` (the print bail's closing tick); 213 `events = T["bq_exchange_events_from_the_origin"]`; 219 `T["x1_ticks_from_the_origin"]`. The program's own words: 202 "KNOWN ONLY AFTERWARDS"; 218 "KNOWN ONE EXCHANGE EVENT LATER than the origin"; 221 "KNOWN ONE TICK LATER".
KNOWN-AT WORD: 3-4 (docstring) "every group here (a tenth, a third, a sign, a word) is made from a whole cell of a trade day and is known only afterwards; nothing of it is handed to a decider"; 189 "whether a next call ... came after the origin (S1)"; 202 "KNOWN ONLY AFTERWARDS"; 218 "KNOWN ONE EXCHANGE EVENT LATER than the origin"; 221 "KNOWN ONE TICK LATER"; 239 sets known to `SF.AFTERWARDS` (for the names in tuple 234-235), `SF.AT_ITS_TICK` (where a `later` is given), otherwise `SF.AT_THE_ORIGIN_KNOWN`; 234-235 tuple: `afterwards = ("the_exit_state_closed_at_the_next_tick", "line20_next_call_with_or_the_level_broke_first", "line60_next_call_with_or_the_level_broke_first", "the_quote_bail_at_the_origin_or_the_first_event")`.
Columns `apart`, `key`, `N`, `name`, `known`, `_gap`: `apart` = line 173 `T["no_start"] != EMPTY`; `key` = "trade_line" (242); `N` = line 170 `len(T["trade_line"])`; `name` = "starts" (242); `known` = STR.COLUMNS (171) then SF.START_KNOWN (172), then the made names (239); `_gap` = line 240 `origin_other_quote_steps_from_the_bail_level` less `origin_own_quote_steps_from_the_bail_level`.

### calls_table
MADE AT: `calls_table`, `root/fitting_counts.py:247-275`. Called at 930 `    calls = calls_table(read["calls"])`.
THE STATEMENTS that assign it:
- 249 `    N = len(T["call_line"])`
- 250 `    checks.need(np.array_equal(T["call_line"], np.arange(N)), "the table of calls is not numbered by its lines")`
- 251 `    known = dict(SF.CALL_KNOWN)`
- 252 `    sd = np.where(T["direction"] == "up", 1.0, -1.0)`
- 255 `        T[f"count_with_less_against_{form}"] = sd * T[f"flips_buying_less_selling_{form}"]`
- 256 `        made[f"count_with_less_against_{form}"] = "the count of flips of the call's own line at the call, form `{form}`, the call's way counted up"`
- 257 `        known[f"count_with_less_against_{form}"] = SF.AT_THE_CALL`
- 263 `        v[there] = sd[there] * T[f"flips_buying_less_selling_{form}"][at]`
- 264 `        T[f"count_at_the_origin_with_less_against_{form}"] = v`
- 265-266 `        made[f"count_at_the_origin_with_less_against_{form}"] = (f"the count of flips of the call's own line AT THE CALL'S ORIGIN, form `{form}`, the call's way counted up: "` / `                                                                 "the count on the line `origin_last_call_line` names (the count turning is read from this one)")`
- 267 `        known[f"count_at_the_origin_with_less_against_{form}"] = SF.AT_THE_ORIGIN_KNOWN`
- 268 `    T["contract_figure_with_less_against"] = sd * T["steps_a_contract_moved_price_buying_less_selling"]`
- 269 `    made["contract_figure_with_less_against"] = "the contract figure at the call, the call's way counted up"`
- 270 `    known["contract_figure_with_less_against"] = SF.AT_THE_CALL`
- 271 `    T["_gap"] = T["origin_other_quote_steps_from_the_bail_level"] - T["origin_own_quote_steps_from_the_bail_level"]`
- 272 `    apart = T["no_way_out_read"] != EMPTY`
- 273 `    cell = np.array([f"{way} | {line} | {'a flip' if flip == 'true' else 'not a flip'}" for way, line, flip in zip(T["direction"], T["line"], T["is_a_flip"])], dtype=object)`
- 274-275 `    return dict(name="calls", T=T, N=N, known=known, lists=lists, apart=apart, cell=cell, key="call_line",` / `                order=np.lexsort((T["hump"], T["line"] == "line60")), made=made, later_of={})`
- 258 `    last = T["origin_last_call_line"]` (names the origin's count line); 259 `    there = ~np.isnan(last)`; 260 `    at = last[there].astype(np.int64)`.
READS: `call_line` (249, 250, 274); `direction` (252, 273); `flips_buying_less_selling_{form}` for form in SF.FORMS (255, 263); `origin_last_call_line` (258-260); `steps_a_contract_moved_price_buying_less_selling` (268); `origin_other_quote_steps_from_the_bail_level`, `origin_own_quote_steps_from_the_bail_level` (271); `no_way_out_read` (272); `line`, `is_a_flip` (273); `hump`, `line` (275). SF.FORMS (254, 261), SF.CALL_KNOWN (251), SF.AT_THE_CALL (257, 270), SF.AT_THE_ORIGIN_KNOWN (267).
LATER THAN ITS OWN ROW:
- 263 `v[there] = sd[there] * T[f"flips_buying_less_selling_{form}"][at]`: reads the count column at row index `at` (260), the row named by `origin_last_call_line` (258: "THE COUNT AT THE ORIGIN: the count on the line the call's key names"). This statement does not state whether that row is earlier or later than the call's own row.
- 275 `order=np.lexsort((T["hump"], T["line"] == "line60"))`: sort over the whole table.
- Same-row: 268 `steps_a_contract_moved_price_buying_less_selling` (a price-steps column; no time stated in the text).
KNOWN-AT WORD: 257 and 270 `SF.AT_THE_CALL`; 267 `SF.AT_THE_ORIGIN_KNOWN`; 256 "the count of flips of the call's own line at the call"; 265 "the count of flips of the call's own line AT THE CALL'S ORIGIN".
Columns: `apart` = 272 `T["no_way_out_read"] != EMPTY`; `key` = "call_line" (274); `N` = 249 `len(T["call_line"])`; `name` = "calls" (274); `known` = SF.CALL_KNOWN (251) plus the three entries 257, 267, 270; `_gap` = 271.

### base_way
MADE AT: `base_way`, `root/fitting_counts.py:352-366`. Called at 844 (`first_lays`) `W = dict(base={x: base_way(X, x) for x in STR.OUT_NAMES}, ...)`.
THE STATEMENTS that assign it:
- 355 `    T = X["T"]`
- 356 `    word, result = T[x], T[f"{x}_result"]`
- 357 `    cat = np.full(X["N"], -1, np.int8)`
- 358-359 `    for i, said in enumerate(RESULTS):` / `        cat[result == said] = i`
- 360 `    cat[word == STR.AT_THE_ORIGIN], cat[word == STR.NO_LIFE], cat[X["apart"]] = AT_ORIGIN, NO_LIFE, APART`
- 361 `    checks.need((cat >= 0).all(), f"a line's result under `{x}` is none of the words")`
- 362 `    own = T[f"{x}_own_quote_steps_from_the_origin"]`
- 363 `    w = dict(name=x, made_of=(x,), read_from=FROM_THE_ORIGIN, cat=cat, pos=T[f"{x}_position_on_tape"], own=own, other=T[f"{x}_other_quote_steps_from_the_origin"],`
- 364 `             more=(cat == ABOVE) & (own > T["_gap"]))`
- 365 `    w.update({m: T[f"{x}_{m}_from_the_origin"] for m in SF.HOW_LONG})`
- 366 `    return w`
READS: `T[x]` (the way out's own word column, e.g. `b3`), `T[f"{x}_result"]` (356), `RESULTS` (358, = STR.RESULTS, line 56), `STR.AT_THE_ORIGIN` and `STR.NO_LIFE` (360), `X["apart"]` (360), `X["N"]` (357), `T[f"{x}_own_quote_steps_from_the_origin"]` (362 -> `own`), `T[f"{x}_position_on_tape"]` (363 -> `pos`), `T[f"{x}_other_quote_steps_from_the_origin"]` (363 -> `other`), `T["_gap"]` (364), `T[f"{x}_{m}_from_the_origin"]` for m in SF.HOW_LONG (365; this gives the `seconds` (and the other how-long) entries of `w`). `cat` is made from the result words and `word` at 358-360; `own` from 362; `pos` from 363; `other` from 363; `more` from 364.
LATER THAN ITS OWN ROW: none found as a row index, sort or whole-table statement in 352-366. The read is of the way out's own columns, which are the stored row's close columns; the program's own text: 363 `read_from=FROM_THE_ORIGIN` with 69 `FROM_THE_ORIGIN = "the origin"`. The result strings: 353-354 "the result's group, with 'closed at the origin' and 'no life at the quote' apart ... and the lines that are no start".
KNOWN-AT WORD: 363 `read_from=FROM_THE_ORIGIN` (the origin); 69 `FROM_THE_ORIGIN = "the origin"`. Otherwise none said in 352-366.

### CLOSED_LATER
MADE AT: module level, line 64.
THE STATEMENTS: 64 `CLOSED_LATER = (ABOVE, UNCHANGED, BELOW, NO_QUOTE)     # closed after the origin (with an own-side quote to read or without)`. Values from line 57: `ABOVE, UNCHANGED, BELOW, OPEN, NO_QUOTE = range(5)` (ABOVE=0, UNCHANGED=1, BELOW=2, OPEN=3, NO_QUOTE=4); so CLOSED_LATER = (0, 1, 2, 4).
READS: ABOVE, UNCHANGED, BELOW, NO_QUOTE (57). Used at 388, 433, 437, 493, 494, 553, 582 (`np.isin(... CLOSED_LATER ...)`), and in 553 as `CLOSED_LATER + (AT_ORIGIN, NO_LIFE)`.
LATER: none found in 64. KNOWN-AT: none said (comment at 64 only).

### AT_ORIGIN
MADE AT: module level, line 58: `AT_ORIGIN, NO_LIFE, APART, NOT_WITH, BEFORE, NEVER = range(5, 11)` (AT_ORIGIN=5). Used at 360, 396, 397, 401, 435, 468, 553.
READS: none (range). LATER: none found in line 58. KNOWN-AT: none said.

### NO_LIFE
MADE AT: module level, line 58 (NO_LIFE=6). Same statement as AT_ORIGIN. Used at 210 (`np.where(T["bq"] == STR.NO_LIFE, ...)`), 360, 396-397, 401, 435, 468, 553, 215. Its label appears in CATS (line 60-61 `STR.NO_LIFE`), and in QUOTE_BAIL (95). LATER: none found. KNOWN-AT: none said.

### APART
MADE AT: module level, line 58 (APART=7). Used at 360, 378, 399, 403, 450, 470, 503 (`cat[X["apart"]] = APART`), 201, 207, 211, 216, 220 (set to EMPTY where apart, as a row mask). LATER: none found. KNOWN-AT: none said. Line 71 comment: "under a way out, the lines that cannot be read: no start, the count not with the trade, closed by then, never came". Line 71 defines `UNREADABLE = (APART, NOT_WITH, BEFORE, NEVER)`.

### NOT_WITH
MADE AT: module level, line 58 (NOT_WITH=8). Used at 377 (`cat[~(count > 0)] = NOT_WITH`), 398, 435, 468, 502. CATS line 61 "apart: the count is not with the trade at the origin". LATER: none found. KNOWN-AT: none said.

### EARLY
MADE AT: module level, line 72: `EARLY = {SF.AT_THE_CALL, SF.AT_THE_CALLS_TICK, SF.AT_THE_START, SF.AT_THE_ORIGIN_KNOWN, STR.AT_THE_START, STR.AT_THE_ORIGIN_KNOWN}`.
READS: the SF and STR constants named in the set. Used at 307 (`known.get(name) in EARLY`) and 311 (`later=later if known.get(name) not in EARLY else None`). LATER: none found. KNOWN-AT: none said in 72.

### TURNING
MADE AT: module level, line 70: `TURNING, THEN_WAY, BACK_IN_WAY = "the count turning", "what came after the first going back", "the way back in"` (comment: "what a way out is made of, beside the ten"). Used at 379 (`made_of=(TURNING,)`), 505 (`made_of=("b2", BACK_IN_WAY, TURNING)`), 801 (`TURNING in w["made_of"]`). LATER: none. KNOWN-AT: none said.

### EMPTY
MADE AT: module level, line 53: `EMPTY = "empty"`. Used in columns_of (119, 121), starts_table (173, 201, 207, 211, 216, 220, 241?), calls_table (272), members_of (through `EMPTY` in 153 / 201 etc.), sign_words (153, 154 default), label (780, 781). LATER: none. KNOWN-AT: none said.

### members_of
MADE AT: `members_of`, `root/fitting_counts.py:290-315`. Called at 960 (`laid, not_laid = members_of(X)`).
THE STATEMENTS that assign it:
- 293 `    T, known = X["T"], X["known"]`
- 294 `    laid, not_laid, below = {}, {name: NOT_LAID_LIST for name in X["lists"]}, []`
- 295 `    for name, values in T.items():`
- 296-297 `        if name.startswith("_"):` / `            continue`
- 298 `        later = next((tick for prefix, tick in LATER.items() if name.startswith(prefix)), None) or X["later_of"].get(name)`
- 299-300 `        a_key = (known.get(name) == SF.A_KEY or name in CELL_WORDS or name == X["key"] or (name == "is_a_flip" and X["name"] == "calls")` / `                 or name.endswith(("_position_on_tape", "_received_ns", "_line", "_print_number", "_trade_line", "hump")))`
- 301-302 `        if a_key and name != "why_no_low_line":` / `            not_laid[name] = NOT_LAID_KEY`
- 303-304 `        elif name in DOLLARS:` / `            not_laid[name] = NOT_LAID_DOLLARS`
- 305-306 `        elif name == "first_going_back_then":` / `            not_laid[name] = NOT_LAID_CAME`
- 307 `        elif known.get(name) in EARLY or (later and X["name"] == "starts") or name in X["made"] or (name in STACK_NAMED and X["name"] == "starts"):`
- 308 `            how = "words" if not is_number(values) else "sign" if both_sides(name, X["name"]) else "third"`
- 309-310 `            if how == "third" and (values < 0).any():` / `                below.append(name)`
- 311 `            laid[name] = dict(how=how, later=later if known.get(name) not in EARLY else None, known=known.get(name), count=count_form(X, name))`
- 312-313 `        else:` / `            not_laid[name] = NOT_LAID_CAME`
- 314 `    checks.need(not below, f"these numbers stand below zero on a line and are not named among the numbers of both sides: {below}")`
- 315 `    return laid, not_laid`
READS: every column of the table `T.items()` (295); `known` (known.get, 299, 307, 311); `X["name"]`, `X["key"]`, `X["later_of"]` (298), `X["made"]` (307); `values` (308 `is_number`, 309 `(values < 0).any()`: a whole-column test); `both_sides` (131-134); `count_form` (311).
LATER THAN ITS OWN ROW: 309 `(values < 0).any()`, a whole-column check run for each number column whose how is "third"; no other sort or row index in 290-315.
HOW / KNOWN / LATER are decided as follows: `how` (308): "words" if the column is not float64; "sign" if `both_sides(name, X["name"])` (131-134: false for names ending in `_standing` or `_standing_mean_of_the_four` or in NEVER_BELOW_ZERO for the table; otherwise true if a BOTH_SIDES part is in the name, 77-81); else "third". `known` (311): `known.get(name)`, the table's dict (171-172 or 251, plus the made names at 239, 257, 267, 270). `later` (298, 311): from LATER (93, prefixes `line20_next_call_with_`, `line60_next_call_with_`, `first_going_back_`) or `X["later_of"]` (244); then set to None when `known` is in EARLY (311). Laid (307) when `known` is in EARLY, or `later` is set on starts, or the name is in `X["made"]`, or it is STACK_NAMED (97) on starts; otherwise not laid (313, NOT_LAID_CAME).
KNOWN-AT WORD: 3-4 and 950-951 in the receipt: `known_said="In `members_laid`, `known` is when the member's VALUE is known. Its third and its tenth are made from the whole cell of the trade day and are known only at the trade day's end."` (the receipt text at 950-951).

### sign_words
MADE AT: `sign_words`, `root/fitting_counts.py:152-155`. Called at 334 (groups_of, `group = sign_words(values) if m["how"] == "sign" else ...`).
THE STATEMENTS:
- 153 `    out = np.full(len(values), EMPTY, dtype=object)`
- 154 `    out[values > 0], out[values == 0], out[values < 0] = SIGN_WORDS`
- 155 `    return out`
READS: `values` (argument), `EMPTY` (153), `SIGN_WORDS` (54 `("above zero", "zero", "below zero")`).
LATER: none found in 152-155 (element-wise).
KNOWN-AT: none said.

### by_change
MADE AT: `by_change`, `root/fitting_counts.py:346-349`. Callers: 375 (`turning_way`), 394 (`first_of`), 431 (`later`), 466 (`line_by_line`), 500 (`back_in_then_turning`).
THE STATEMENTS:
- 347 `    cat = np.full(len(own), NO_QUOTE, np.int8)`
- 348 `    cat[own > 0], cat[own == 0], cat[own < 0] = ABOVE, UNCHANGED, BELOW`
- 349 `    return cat`
READS: the argument `own` only; the constants NO_QUOTE, ABOVE, UNCHANGED, BELOW (57).
LATER: none found in 346-349.
KNOWN-AT: none said.

### net_way
MADE AT: `net_way`, `root/fitting_counts.py:911-919`. Called at 955 (in the receipt `the_trade_days_own_net_way=net_way(rows_folder, day)`).
THE STATEMENTS:
- 914 `    path = Path(rows_folder) / "crypto-ng-tick" / f"crypto-ng-tick-tape-trades-{day}.parquet"`
- 915 `    prints = LR.table(path, ["position_on_tape", "price"])`
- 916 `    checks.need(len(prints["price"]) > 1 and all(b > a for a, b in zip(prints["position_on_tape"], prints["position_on_tape"][1:])), "the stored prints are not in tape order")`
- 917 `    first, last = prints["price"][0], prints["price"][-1]`
- 918-919 `    return dict(way="up" if last > first else "down" if last < first else "unchanged", the_first_print=first, the_last_print=last, prints=len(prints["price"]),` / `                read_from=dict(file=path.name, sha256=sha(path)), said="the last stored print of the trade day against its first; it is in no count and no group")`
READS: `position_on_tape`, `price` of the trade day's stored prints (915, via `LR.table`); `sha(path)` (919) reads the file's bytes.
LATER: 917 `first, last = prints["price"][0], prints["price"][-1]`: the trade day's first and last print (the whole day at once). 916: a whole-column order test over all prints.
KNOWN-AT: 912-913 (docstring): "THE TRADE DAY'S OWN NET WAY (section 5 of the page: 'its last print against its first, read from the stored prints when the counts are made'). It enters no count and no group: it is written beside them, for the claims that name it." 919: "it is in no count and no group".

### THE TEN MEMBERS

General facts for all ten (apply to each block):
- Nothing in lines 1-1004 makes a column of these names, except M9 (264). The others are read from the stored tables: starts from 164 and 169 (`T.update(more)`), calls from 248. They are laid by `members_of` (290-315) and grouped by `groups_of` (318-341). Common statements: 329 `        values = T[name]`; 334 `        group = sign_words(values) if m["how"] == "sign" else np.full(N, EMPTY, dtype=object)`; 336 `            tenth[idx] = part_of(values[idx], 10)`; 338 `                third = part_of(values[idx], 3)`. Line 336 runs for every number member over the whole cell; 338 for every third-form member over the whole cell (LATER: a tenth and a third are taken over the cell, not one row). `part_of` (137-149) is the per-cell rank: `np.sort(v)` (145) and `np.searchsorted` (146-147).
- `later` is None for all ten: no name carries a LATER prefix (93) and none is in `X["later_of"]` (244). Their `later` (311) is therefore None.
- Laid (307) only if `known` for the name is in EARLY; the `known` value comes from the table's dict (171-172, 251). Those values are not in lines 1-1004. Stacks check membership at 684 (`checks.need(name in laid, ...)`).
- `count` form detection: `count_form` (278-287) and its call at 311.

#### line60_last_call_low_steps_from_the_bail_level
MADE AT: not made in 1-1004; a stored starts column (164, 169). Named by f-string at 648 and 649 with `line` = "line60" from the loop 633 (`for line in ("line60",):`).
THE STATEMENTS: none assign it in 1-1004.
NAMING / PLACE:
- 648 `one(f"{line}_last_call_low_steps_from_the_bail_level"), ago],` (stack S2 members; S2 = 646-649, `people=waits`, stack name "S2").
- 649 `claim=[[(four, "words")]] + [[(four, "words"), (f"{line}_last_call_low_steps_from_the_bail_level", "sign"), (s, "tenth")] for s in st_last], compare=[]))` (S2 claim).
- 77 `BOTH_SIDES = (... "_steps_from_the_bail_level", ...)` makes its `how` "sign" (308; both_sides 131-134).
READS: its own column `T[name]` (329).
LATER: 336 `tenth[idx] = part_of(values[idx], 10)` (groups_of 333-336, tenth over the cell). 334 `sign_words(values)` (element-wise).
KNOWN-AT: none said in 1-1004 for this name; `known` from the table dict (171-172).

#### origin_line20_flips_with_less_against_the_mean_of_the_four_weighted
MADE AT: not made in 1-1004; a stored starts column. Named only by formula: 285 `if X["name"] == "starts" and name == f"origin_{line}_flips_with_less_against_{form}":` (count_form, 278-287) with `line` from `for line in SF.LINES:` (284) and `form` from `for form in SF.FORMS:` (281).
THE STATEMENTS: 285 and 286 `return (f"{line}_", form)`. No literal in 1-1004.
NAMING: the form `the_mean_of_the_four_weighted` would be a `{s}_weighted` of `NO_SIZE` (98: `NO_SIZE = [SF.EVERY] + [f"{s}_weighted" for s in SF.STANDINGS]`) if `the_mean_of_the_four` is in SF.STANDINGS (external, not read).
HOW: "sign" (77 `"_with_less_against"`).
STACKS: none in 1-1004. The line60 stacks (633-672) use `line60` only; the calls stacks (618-628) use calls forms only.
READS: its own column (329); `count_form` (311).
LATER: 336 (tenth over the cell) as M1.
KNOWN-AT: none said.

#### origin_size_of_the_best_3_levels
MADE AT: not made in 1-1004; a stored column (starts from 164/169, calls from 248). It is named as a literal in the stacks' claim sets:
- 626 `+ [[("origin_size_at_the_best_quote", "words"), ("origin_size_of_the_best_2_levels", "words"), ("origin_size_of_the_best_3_levels", "words")],` (calls stack "THE FLIP ALONE", claim, 623-627).
- 671 `[("origin_size_at_the_best_quote", "words"), ("origin_size_of_the_best_2_levels", "words"), ("origin_size_of_the_best_3_levels", "words")],` (stack S3, claim, 668-672).
- It is also a candidate of `readings` (621 calls; 667 starts) if `LA.READINGS` contains the name (external, look_ahead.py, not read).
HOW: "third" (not in BOTH_SIDES; 308, numeric).
READS: its own column; claim sets 626, 671 read it as "words" (checked 687: `by == laid[name]["how"]`).
LATER: 338 `third = part_of(values[idx], 3)` over the cell (groups_of 333-340).
KNOWN-AT: none said.

#### origin_size_at_the_best_quote
MADE AT: not made in 1-1004; a stored column (starts and calls). Named at:
- 626 `[("origin_size_at_the_best_quote", "words"), ...]` (calls stack "THE FLIP ALONE" claim).
- 657 `one("origin_size_at_the_best_quote")],` (stack "S4, the first second after 18:00, apart", 655-658, members).
- 658 `claim=[[("origin_size_at_the_best_quote", "words")]], compare=[]))` (same stack, claim).
- 669 `claim=[[("origin_size_at_the_best_quote", "words"), ("life_at_the_quote", "words")],` (S3 claim, 668-672).
- 670 `[("origin_size_at_the_best_quote", "words"), ("the_quote_bail_at_the_origin_or_the_first_event", "words")],` (S3 claim).
- 671 `[("origin_size_at_the_best_quote", "words"), ("origin_size_of_the_best_2_levels", "words"), ("origin_size_of_the_best_3_levels", "words")],` (S3 claim).
HOW: "third" (308).
READS: its own column; claims read it as "words" (checked at 687).
LATER: 338 third over the cell.
KNOWN-AT: none said.

#### dipole_with_at_the_origin
NOT FOUND in lines 1-1004 by this name (read whole). The starts' dipole is `origin_line60` in this file: 640 `people=T["origin_line60"] != STR.STANDS[1]` (S1, "the starts whose dipole is not with the trade at the origin"), 665 `one("origin_line60")` (S8), 679 `one("origin_line60")` (S6), 681 `("origin_line60", "words")` (S6 claim). Without a literal `dipole_with_at_the_origin` in 1-1004, the rest of its block is none.

#### origin_line20
MADE AT: not made in 1-1004; a stored starts column (164, 169). Named at:
- 679 `members=[one("origin_line20"), one("origin_line60"), one("origin_hold_state"), one("life_at_the_quote"), one("the_exit_state_closed_at_the_next_tick")],` (stack S6, 678-681).
- 681 `[("origin_line20", "words"), ("origin_line60", "words"), ("origin_hold_state", "words"), ("life_at_the_quote", "words")]],` (S6 claim).
- Possibly a reading at 621/622/667 if in LA.READINGS (external).
HOW: "third" (not in BOTH_SIDES; 308).
READS: its own column.
LATER: 338 third over the cell.
KNOWN-AT: none said.

#### origin_line20_flips_with_less_against_print_steps_weighted
MADE AT: not made in 1-1004; a stored starts column. Named only by formula: 285 (count_form, line20 prefix, form from SF.FORMS) and, as a NO_SIZE form, 98 if `print_steps` is in SF.STANDINGS (external).
THE STATEMENTS: none assign it.
STACKS: none in 1-1004 (line20 is not used in any stack list).
HOW: "sign" (77 `"_with_less_against"`).
READS: own column (329); count_form (311).
LATER: 336 tenth over the cell.
KNOWN-AT: none said.

#### origin_line20_flips_with_less_against_print_steps_at_0_3
MADE AT: not made in 1-1004; a stored starts column. Named only by formula: 285 (form `print_steps_at_0_3` would come from SF.FORMS, external).
THE STATEMENTS: none. STACKS: none in 1-1004.
HOW: "sign" (77).
READS: own column; count_form (311).
LATER: 336 tenth over the cell.
KNOWN-AT: none said.

#### count_at_the_origin_with_less_against_the_mean_of_the_four_at_0_9
MADE AT: `calls_table`, `root/fitting_counts.py:261-264` (the form loop, `for form in SF.FORMS:` at 261; `v = np.full(N, np.nan)` 262).
THE STATEMENTS:
- 262 `        v = np.full(N, np.nan)`
- 263 `        v[there] = sd[there] * T[f"flips_buying_less_selling_{form}"][at]`
- 264 `        T[f"count_at_the_origin_with_less_against_{form}"] = v`
- 265-266 (the made text) and 267 `        known[f"count_at_the_origin_with_less_against_{form}"] = SF.AT_THE_ORIGIN_KNOWN`
READS: `flips_buying_less_selling_{form}` (263, read at row index `at`, 260, from `origin_last_call_line`, 258); `sd` (252); `there` (259).
NAMING / STACKS: 620 `count = dict(forms=[f"count_at_the_origin_with_less_against_{f}" for f in SF.FORMS], no_size=[f"count_at_the_origin_with_less_against_{f}" for f in NO_SIZE])` (calls stack "THE FLIP ALONE"); 624 `members=[standings, one("began_by"), count, readings, one("starts_standing_at_the_call")], only_tied=tied,` (member list). The form is in `no_size` only if it is SF.EVERY or a `{s}_weighted` (98).
SIGN-WORD RECORD: 282 `        if X["name"] == "calls" and name == f"count_at_the_origin_with_less_against_{form}":` / 283 `            return ("", form)`.
HOW: "sign" (77 `"_with_less_against"`; the calls NEVER_BELOW_ZERO entry is `()`, 84-85).
LATER: 263 reads row `at` (the origin's count line, 258-260), as quoted under calls_table; 336 tenth over the cell.
KNOWN-AT: 267 `SF.AT_THE_ORIGIN_KNOWN`; 265 "the count of flips of the call's own line AT THE CALL'S ORIGIN, form `{form}` ... (the count turning is read from this one)".

#### origin_line60_flips_with_less_against_the_mean_of_the_four_at_0_9
MADE AT: not made in 1-1004; a stored starts column (164, 169). Named by formula at 637 and in the stack lists:
- 637 `    count = dict(forms=[f"origin_{line}_flips_with_less_against_{f}" for f in SF.FORMS], no_size=[f"origin_{line}_flips_with_less_against_{f}" for f in NO_SIZE])` (line60; 633 loop).
- 651 `members=[count, one(f"origin_{line}_first_flip_is"), one("later_extreme_so_far"), ...` (stack S4, 650-654).
- 660 `members=[one("back_of_is"), one("back_of_is_at_the_origin"), one(four), dict(forms=st_last, no_size=st_last), count, one("back_of_print_steps_from_bail_2"),` (stack S7, 659-663).
- 285 (count_form, starts, line60 prefix) returns `("line60_", form)` for this name.
- Receipt text at 976-977 names "origin_line60_flips_with_less_against_<form>".
- Not in 656 (that uses `SF.EVERY`, not this form).
THE STATEMENTS that assign it: none in 1-1004 (formula only at 637).
HOW: "sign" (77 `"_with_less_against"`). Known: from the starts dict (171-172). It is laid (307) only if that known is in EARLY (see members_of).
READS: own column; count_form (311).
LATER: 336 tenth over the cell (groups_of). The count's turning reads (ways_for 817-833) are not named here.
KNOWN-AT: none said in 1-1004 for this name.

## (D) NAMED THINGS NOT FOUND
- `dipole_with_at_the_origin`: no literal or formula in lines 1-1004 (read whole). Related: `origin_line60` at 640, 665, 679, 681.
- The `m__` prefix does not appear in lines 1-1004 (the stack-lines column names of the table in WHAT_THE_42 are made in `stack_layers.py`, not here).
- Found only by formula (no literal in 1-1004, and in no stack's member or claim list of 1-1004): `origin_line20_flips_with_less_against_the_mean_of_the_four_weighted` (285), `origin_line20_flips_with_less_against_print_steps_weighted` (285, and 98 if the standing is in SF.STANDINGS), `origin_line20_flips_with_less_against_print_steps_at_0_3` (285).
- `origin_size_of_the_best_3_levels`, `origin_size_at_the_best_quote`, `origin_line20`, `line60_last_call_low_steps_from_the_bail_level`, `count_at_the_origin_with_less_against_the_mean_of_the_four_at_0_9`, `origin_line60_flips_with_less_against_the_mean_of_the_four_at_0_9`: found (see blocks).
- Constants all found: CLOSED_LATER, AT_ORIGIN, NO_LIFE, APART, NOT_WITH, EARLY, TURNING, EMPTY. Also `sign_words`, `by_change`, `net_way`, `base_way`, `members_of`, `calls_table`, `starts_table` found.

## (E) OTHER PROGRAMS CALLED in the making of a named thing (module.function, calling line)
- `checks.need`: 165, 168 (starts_table); 214 (starts_table, M5 check); 237 (starts_table); 250 (calls_table); 314 (members_of); 361 (base_way); 684, 687 (stacks_of); 916 (net_way).
- `LR.table` (leg_renders.table): 915 (net_way).
- `SF.placed` (swing_fitting.placed): 929 (run, the join path).
- `PS.refuse_the_test_day`, `PS.parse_trade_day` (price_swings): 927 (run; not a named thing).
- `LA.READINGS` (look_ahead.READINGS, a name list read, not a call): 621, 622, 667.
- `STR.COLUMNS` (swing_trades): 171 (starts_table). `STR.RESULTS` (56), `STR.AT_THE_ORIGIN`/`STR.NO_LIFE` (210, 360), `STR.STANDS` (174, 640, 665), `STR.KINDS` (631, 659), `STR.OUT_NAMES` (820, 844), `STR.AT_THE_START`/`STR.AT_THE_ORIGIN_KNOWN` (72).
- `SF.*` constants (swing_fitting), read by name: PLACE 50, PAGE 51, LINES 176/284, STANDINGS 98/183/619, STANDING_COLUMN 184/619/625/634, FORMS 254/261/281/620/637, EVERY 98/656, HOW_LONG 226/365/381/418, START_KNOWN 172, CALL_KNOWN 251, AFTERWARDS 234/239, AT_ITS_TICK 239, AT_THE_ORIGIN_KNOWN 72/239/267, AT_THE_CALL 257/270, AT_THE_CALLS_TICK 72, AT_THE_START 72, BACK_OF 231, BACK_IN 495, GOING_BACK_THEN 62/448, A_KEY 299.
- Modules imported (43-48): `checks`, `leg_renders as LR`, `look_ahead as LA`, `price_swings as PS`, `swing_fitting as SF`, `swing_trades as STR`.
- Local functions called by the named things (not other programs): `columns_of` (163, 164, 248), `both_sides` (308), `part_of` (336, 338), `sign_words` (334), `by_change` (375, 394, 431, 466, 500), `count_form` (311), `later_tick`, `later`, `turning_way`, `first_of`, `line_by_line`, `ways_for`, `lay`, `codes_of`, `side` (read in 1-1004 but not named in the brief).

## (F) GAPS
- None of the assigned lines was left unread: 1-1004 read whole.
- Not in lines 1-1004 and so not verified here: `SF`, `STR`, `LA`, `LR`, `PS` and `checks` (imported; their contents and the values of SF.FORMS, SF.STANDINGS, SF.HOW_LONG, SF.LINES, STR.COLUMNS, SF.START_KNOWN, SF.CALL_KNOWN, LA.READINGS are not read); so the `known` values of the ten members, whether `print_steps`, `the_mean_of_the_four`, `at_0_9`, `at_0_3` are forms, and whether `origin_size_of_the_best_3_levels` or the line20 names are in LA.READINGS are NOT stated here.
- Not named by the brief, read in 1-1004, recorded for the caller (their later-row statements were not requested; not quoted in full): `back_in_then_turning` (482-508, reads `T["origin_position_on_tape"]` at 492 by index `back_in_trade_line` at 490, and `own`/`other` of bail 2 on the same row); `groups_of` (318-341, the cell-wide tenth and third at 336 and 338); `lay` (537-597, sorted counts over a whole cell: `np.argsort` at 586 and 588, `np.roll` (567, 579) and the slides of the cell's order); `first_lays` (842-890); `ways_for` (817-833).
- Brief's `m__` prefix and the WHAT table's stack-lines names are made in `stack_layers.py`, not in this file (not read here).
