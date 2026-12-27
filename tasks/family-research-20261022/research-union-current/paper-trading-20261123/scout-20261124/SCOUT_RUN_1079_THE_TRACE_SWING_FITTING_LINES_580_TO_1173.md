# Scout run 1079 (Haiku; 2026-12-27 UTC, fiftieth session): the trace of what the 42 pieces of the 86 stacks need, after Greg's words of 2026-12-27 on entry N-28 (a real-time ROOT that makes only the necessary calculations; a new list from scratch): root/swing_fitting.py, lines 580 to 1173: its hand-back, word for word

# Scout run 1079: hand-back

(A) LINES READ: `/home/user/out/s50/programs/root/swing_fitting.py` lines 580 to 1173, all of them, in three Reads: 580-754, 755-929, 930-1173. Nothing outside those lines was read. No search was run. Nothing of 2023-10-18 or 2023-10-16 was opened. No parquet, packed file or architect-options folder was touched. Lines 1 to 579 are not read (by design of the brief). Helpers defined outside 580-1173 are named below but their bodies are not read.

(B) INPUTS OPENED (statements in lines 580-1173 that open or take a stored file or table):
- `root/swing_fitting.py:1040` `r = LA.the_book(rows_folder, trade_day, upto)` (root.look_ahead; reads the daily files under rows_folder; file names not in these lines).
- `root/swing_fitting.py:1042` `readings = LA.the_readings(r, LA.the_lines(rows_folder, day, r, closes, upto))` (root.look_ahead; `LA.the_lines` opens the stored lines from rows_folder; file names not in these lines).
- `root/swing_fitting.py:1082-1088` `placed(rows_folder, day)` returns paths, each under `rows_folder/"afterwards"`: `swing-lows/research-swing-lows-{day}.parquet` (lows, 1085); `swing-lows/research-swing-lows-candidates-{day}.parquet` (kin, 1085); `swing-turns/research-line-humps-and-price-{day}.parquet` (humps, 1086); `swing-candidates/research-swing-candidates-{day}.parquet` (step3, 1087); `swing-trades/research-swing-trades-{day}.parquet` (join, 1088).
- `root/swing_fitting.py:1096` `s = LR.stored(rows_folder, day)` (the stored trade-day tables; not in these lines).
- `root/swing_fitting.py:1097` `s["by_tape_place"] = ST.by_tape_place(rows_folder, day, s)`.
- `root/swing_fitting.py:1100` `r = SL.stored_rows(rows_folder, trade_day)` (the stored rows).
- `root/swing_fitting.py:1101` `e20, d60 = STR.lines_at_the_ticks(rows_folder, day, r)`.
- `root/swing_fitting.py:1102` `files = placed(rows_folder, day)`.
- `root/swing_fitting.py:1103` `lows, kin = LR.table(files["lows"], STR.LOWS_COLUMNS), LR.table(files["kin"], KIN_COLUMNS)`.
- `root/swing_fitting.py:1104` `humps, step3 = LR.table(files["humps"], HUMP_COLUMNS), LR.table(files["step3"], STEP_3_COLUMNS)`.
- `root/swing_fitting.py:1105` `join = LR.table(files["join"], JOIN_COLUMNS)`.
- `root/swing_fitting.py:1106` `C = context(day, s, r, e20, d60, lows, humps, step3, kin, tape_sides(rows_folder, day, s), look_ahead_of(day, rows_folder, trade_day), opens, closes)` (`tape_sides` and `context` defined outside 580-1173).
- `root/swing_fitting.py:1133` `hashlib.sha256((out / name).read_bytes())` (reads back the file just written).
- `root/swing_fitting.py:1143` `hashlib.sha256(path.read_bytes())` over `files.values()` (reads the five placed files).
- `root/swing_fitting.py:1147` `hashlib.sha256(Path(__file__).read_bytes())` (the program's own file).
- Writes: `root/swing_fitting.py:1132` `pq.write_table(table, out / name, compression="zstd")`; `root/swing_fitting.py:1158` `(out / f"FITTING-{day}.json").write_text(...)`.

(C) NAMED THINGS

### STARTS: kind
MADE AT: not in my lines (no statement in 580-1173 assigns it). The starts row is created as `root/swing_fitting.py:946` `f = {name: None for name in START_NAMES}`, so it stays None unless set outside my lines.
THE STATEMENTS: none found in lines 580 to 1173 that assign `kind`.
READS: `root/swing_fitting.py:932` `if join["kind"][n] == STR.KINDS[kind]:`; `:935` `low_is_the_level = {STR.KINDS[x] for x in ("at_the_low", "above", "higher_under_the_low")}`; `:1003` `if join["kind"][n] in low_is_the_level:`; `:1021` `if join["kind"][n] == STR.KINDS["back"]:`; `:1067` `mine = [f for n, f in enumerate(starts) if join["kind"][n] == kind and join["direction"][n] == way]` (in counts_of).
LATER THAN ITS OWN ROW: none found in lines 580 to 1173 (the reads are of the same join row n).
KNOWN-AT WORD: none said in lines 580 to 1173.

### STARTS: direction
MADE AT: not in my lines (no assignment in 580-1173).
THE STATEMENTS: none found in lines 580 to 1173 that assign `direction`.
READS: `root/swing_fitting.py:777` `mine = [m for m in range(len(join["trade_line"])) if PS.WAYS[join["direction"][m]] == way and not join["no_start"][m]]`; `:782` `gave.setdefault((join["direction"][m], low), {})[KIND_OF[join["kind"][m]]] = m` (in the_calls); `:939` `sd = PS.WAYS[join["direction"][n]]`; `:1001` `way, sd = join["direction"][n], f["_sd"]`; `:1004` `back = back_of.get((way, join["earliest_low_line"][n]))`; `:1022` `first = at_the_low_of.get((way, join["earliest_low_line"][n]))`; `:934` `where[(join["direction"][n], low)] = n`; `:1057`/`:1066` `PS.WAYS` loops in counts_of.
LATER THAN ITS OWN ROW: none found in lines 580 to 1173.
KNOWN-AT WORD: none said.

### STARTS: no_start
MADE AT: not in my lines (no assignment in 580-1173).
THE STATEMENTS: none found in lines 580 to 1173 that assign `no_start`.
READS: `root/swing_fitting.py:777` (in the_calls, `not join["no_start"][m]`); `:947` `f.update(trade_day=C["day"], trade_line=n, _sd=sd, _origin=origin, _settled=settled, _started=not join["no_start"][n])`; `:1069` `no_start=sum(1 for f in mine if not f["_started"])` (counts_of, via `_started`).
LATER THAN ITS OWN ROW: none found in lines 580 to 1173.
KNOWN-AT WORD: none said.

### STARTS: trade_line
MADE AT: `root/swing_fitting.py:922-1032` `the_starts`, in the loop at 937-947.
THE STATEMENTS:
- `root/swing_fitting.py:937` `    for n in range(len(join["trade_line"])):`
- `root/swing_fitting.py:938` `        checks.need(join["trade_line"][n] == n, "the join table's lines are not numbered from 0 in order")`
- `root/swing_fitting.py:946` `        f = {name: None for name in START_NAMES}`
- `root/swing_fitting.py:947` `        f.update(trade_day=C["day"], trade_line=n, _sd=sd, _origin=origin, _settled=settled, _started=not join["no_start"][n])`
READS: `n` (the loop index, 937); `join["trade_line"]` (938); `C["day"]` (947).
LATER THAN ITS OWN ROW: none found in lines 937 to 947 (938 reads the join row n only). The pre-pass over the whole join table at 930-934 is not a statement of this column.
KNOWN-AT WORD: none said.

### STARTS: origin_position_on_tape
MADE AT: not in my lines (no assignment in 580-1173). Its value is read from the join table.
THE STATEMENTS: none found in lines 580 to 1173 that assign the starts column.
READS: `root/swing_fitting.py:927` `row_of = lambda place: int(np.searchsorted(position, place))`; `:942` `origin = row_of(join["origin_position_on_tape"][n])`; `:943` `checks.need(int(position[origin]) == join["origin_position_on_tape"][n] and bool(r["ends"][origin]), "a start's origin is not an exchange event's last row")`.
LATER THAN ITS OWN ROW: `root/swing_fitting.py:927` `row_of` is a `searchsorted` over the whole `position` column (the trade day's stored rows), used at 942 for every start's origin.
KNOWN-AT WORD: `root/swing_fitting.py:943` text "a start's origin is not an exchange event's last row" (a check message, not a time statement).
(The calls-table `origin_position_on_tape` is assigned at `root/swing_fitting.py:844`, see the calls blocks.)

### STARTS: origin_received_ns
MADE AT: not in my lines (no assignment in 580-1173; the starts row only gets values at 947 and in the blocks below).
THE STATEMENTS: none found in lines 580 to 1173.
READS: none found in lines 580 to 1173 for the starts column (the calls table reads `r["received"][origin]` at `root/swing_fitting.py:844`).
LATER THAN ITS OWN ROW: none found in lines 580 to 1173.
KNOWN-AT WORD: none said.

### STARTS: origin_best_bid
MADE AT: not in my lines.
THE STATEMENTS: none found in lines 580 to 1173.
READS: none found in lines 580 to 1173 for the starts column. (Calls-table version at `root/swing_fitting.py:845` `origin_best_bid=dollars(r["best_bid"][origin])`.)
LATER THAN ITS OWN ROW: none found in lines 580 to 1173.
KNOWN-AT WORD: none said.

### STARTS: origin_best_ask
MADE AT: not in my lines.
THE STATEMENTS: none found in lines 580 to 1173.
READS: none found in lines 580 to 1173 for the starts column. (Calls-table version at `root/swing_fitting.py:845` `origin_best_ask=dollars(r["best_ask"][origin])`.)
LATER THAN ITS OWN ROW: none found in lines 580 to 1173.
KNOWN-AT WORD: none said.

### STARTS: origin_line60
MADE AT: not in my lines (no starts statement in 580-1173 names it).
THE STATEMENTS: none found in lines 580 to 1173 for the starts column. (Calls-table version at `root/swing_fitting.py:847` below.)
READS: none found for the starts column.
LATER THAN ITS OWN ROW: none found in lines 580 to 1173 for the starts column.
KNOWN-AT WORD: none said.

### STARTS: origin_line20
MADE AT: not in my lines under this exact name for the starts table. The name exists as a calls-table column at `root/swing_fitting.py:847` (block below, "CALLS: origin_line20").
THE STATEMENTS: none found in lines 580 to 1173 for the starts column. The starts table builds only the prefixed names `{line}_last_call_*`, `origin_{line}_flips_with_less_against_{form}`, `origin_{line}_steps_a_contract_moved_price_with_less_against`, `origin_{line}_first_flip_is`, `origin_{line}_first_flip_seconds_before_the_origin` (lines 955-970).
READS: none for the bare starts column.
LATER THAN ITS OWN ROW: none found for the bare starts column.
KNOWN-AT WORD: none said.

### CALLS: call_line
MADE AT: `root/swing_fitting.py:884-886` in `the_calls` (784-917).
THE STATEMENTS:
- `root/swing_fitting.py:884` `        made.append(f)`
- `root/swing_fitting.py:885` `    for number, f in enumerate(made):`
- `root/swing_fitting.py:886` `        f["call_line"] = number`
- `root/swing_fitting.py:1130`? no; the column is written at `root/swing_fitting.py:1131` (see the writer block).
READS: `made` (the whole list of calls of the trade day, in step-3 order, built 784-884).
LATER THAN ITS OWN ROW: `root/swing_fitting.py:885-886` numbers every call of the trade day after the whole loop 784-884 has finished (a numbering over the whole table, so the number is the place in all of `made`, across both lines). Also `root/swing_fitting.py:906` and `:1011`? not for this column.
KNOWN-AT WORD: none said.

### CALLS: line
MADE AT: `root/swing_fitting.py:807` in `the_calls`.
THE STATEMENTS:
- `root/swing_fitting.py:787` `        line, hump = step3["line"][c], step3["hump"][c]`
- `root/swing_fitting.py:807` `        f.update(trade_day=C["day"], candidate_line=int(c), line=line, hump=hump, direction=way,`
READS: `step3["line"]` and `step3["hump"]` at row c (787); `c` from `root/swing_fitting.py:784` `    for c, candidate in enumerate(step3["candidate"]):`; `C["day"]` (807).
LATER THAN ITS OWN ROW: none found in the statements of this column. (`root/swing_fitting.py:784` loops over every row of the step-3 table, in order; each row c fills its own call. `root/swing_fitting.py:785-786` skip rows that are not "a line came over".)
KNOWN-AT WORD: none said.

### CALLS: hump
MADE AT: `root/swing_fitting.py:807` in `the_calls`.
THE STATEMENTS: `root/swing_fitting.py:787` `        line, hump = step3["line"][c], step3["hump"][c]`; `root/swing_fitting.py:807` `        f.update(trade_day=C["day"], candidate_line=int(c), line=line, hump=hump, direction=way,`
READS: `step3["hump"][c]` (787); `hump` (807).
LATER THAN ITS OWN ROW: none found in the statements of this column. The hump's row index `g` is looked up at `root/swing_fitting.py:788` `        g, d = hump_at[(line, hump)], reads[line]`, where `root/swing_fitting.py:766` `    hump_at = {(l, h): i for i, (l, h) in enumerate(zip(humps["line"], humps["hump"]))}` is a dictionary built over every row of the humps table before the loop.
KNOWN-AT WORD: none said.

### CALLS: began_by
MADE AT: `root/swing_fitting.py:808` in `the_calls`.
THE STATEMENTS:
- `root/swing_fitting.py:798` `        checks.need((humps["began_by"][g] == "trades leaving") == leaving, "a call's `began_by` is not its read's")`
- `root/swing_fitting.py:808` `                 began_received_ns=int(d["moments"][a]), began_by=humps["began_by"][g], came_from=humps["came_from"][g],`
READS: `humps["began_by"][g]` (808), `g` (788, via `hump_at` at 766), `humps["began_by"]` in the check at 798.
LATER THAN ITS OWN ROW: none found in lines 580 to 1173 for this column (`g` is the hump row of the call, see the HUMP block; 766 is the whole-table dictionary).
KNOWN-AT WORD: none said.

### CALLS: direction
MADE AT: `root/swing_fitting.py:791` (the value) and `:807` (the column), in `the_calls`.
THE STATEMENTS:
- `root/swing_fitting.py:789` `        a, _, sd = d["found"][hump]`
- `root/swing_fitting.py:791` `        way = "up" if sd == 1 else "down"`
- `root/swing_fitting.py:792-793` `checks.need(int(d["moments"][a]) == humps["began_received_ns"][g] == step3["began_received_ns"][c] and humps["direction"][g] == step3["direction"][c] == way,` / `"a call of step 3 is not its hump of step 2")`
- `root/swing_fitting.py:807` `        f.update(trade_day=C["day"], candidate_line=int(c), line=line, hump=hump, direction=way,`
READS: `d["found"]` (from `ST.humps_of(s[name])`, `root/swing_fitting.py:773`, defined outside 580-1173); `sd`; `humps["direction"]`, `step3["direction"]` (792-793).
LATER THAN ITS OWN ROW: none found in lines 789 to 807.
KNOWN-AT WORD: none said.

### CALLS: is_a_flip
MADE AT: `root/swing_fitting.py:804` (value) and `:807`/`:809` (column), in `the_calls`.
THE STATEMENTS:
- `root/swing_fitting.py:795-796` `        while since > 0 and side[since - 1] != sd:` / `            since -= 1`
- `root/swing_fitting.py:804` `        flip = bool(np.any(side[since:a] == -sd))`
- `root/swing_fitting.py:805` `        checks.need(flip == (humps["other_side_most_one_sided_value"][g] is not None), "a flip is not what step 2's other-side column says")`
- `root/swing_fitting.py:809` `                 is_a_flip=flip, value_at_the_beginning=humps["value_at_the_beginning"][g],`
- `root/swing_fitting.py:673` `    flips = [f["is_a_flip"] for f in mine]` (in `counted`; the flag is read back here)
- `root/swing_fitting.py:677` `        for f, v in zip(mine, standings([f[column] for f in mine], flips)):` (in `counted`)
READS: `side` (from `ST.humps_of`, 773); `since`, `sd`, `a` (the call's own read, 789); `humps["other_side_most_one_sided_value"]` (805).
LATER THAN ITS OWN ROW: the backward scan at 795-796 reads earlier reads (before `a`). `root/swing_fitting.py:804` `side[since:a]` reads the reads from `since` up to but not including `a` (the call's own read, earlier). `root/swing_fitting.py:677` `standings([f[column] for f in mine], flips)` reads the whole list of the line's calls at once (`standings` is defined outside 580-1173 and not read; its body is a gap).
KNOWN-AT WORD: none said.

### CALLS: seen_at_its_tick
MADE AT: `root/swing_fitting.py:834` (the False case) and `:837` and `:843` (the column), in `the_calls`.
THE STATEMENTS:
- `root/swing_fitting.py:834` `                f["seen_at_its_tick"] = False                   # the page: false where no tick follows`
- `root/swing_fitting.py:836` `            w = ways[sd]`
- `root/swing_fitting.py:837` `            seen = bool((w["s20"] if line == "line20" else w["s60"])[tick] == 1)`
- `root/swing_fitting.py:843` `            f.update(tick_position_on_tape=int(r["position"][tick]), tick_received_ns=int(r["received"][tick]), seen_at_its_tick=seen,`
READS: `w["s20"]` / `w["s60"]` at the tick (837); `r["position"]`, `r["received"]` at the tick (843); `ways` and `r` from `C`.
LATER THAN ITS OWN ROW: none found in lines 835 to 843 (the reads are at the call's own tick). The tick itself is set at `root/swing_fitting.py:827` (see tick_position_on_tape block).
KNOWN-AT WORD: `root/swing_fitting.py:834` comment "# the page: false where no tick follows".

### CALLS: no_way_out_read
MADE AT: `root/swing_fitting.py:883` in `the_calls`.
THE STATEMENTS:
- `root/swing_fitting.py:831` `        why = NO_LOW if level is None else None`
- `root/swing_fitting.py:832-833` `        if tick is None:` / `            why = why or NO_TICK`
- `root/swing_fitting.py:856-857` `            if not seen:` / `                why = why or NOT_SEEN`
- `root/swing_fitting.py:868` `                if why is None:`
- `root/swing_fitting.py:869` `                    j, broke = p + 1, bool(q[p] < level and int(row[p]) == tick)    # the tick itself, where it is a print below the level`
- `root/swing_fitting.py:870-872` `                    while j < n and eop[j] == settled:      # the prints of the origin's own event after the call's tick` / `                        broke = broke or bool(q[j] < level)` / `                        j += 1`
- `root/swing_fitting.py:873` `                    why = NO_START if broke else None`
- `root/swing_fitting.py:883` `        f["no_way_out_read"] = why or ""`
READS: `q`, `eop`, `row`, `settled`, `n`, `level`, `p`, `tick` (869-873); `NO_LOW`, `NO_TICK`, `NOT_SEEN`, `NO_START` (constants outside 580-1173, not read).
LATER THAN ITS OWN ROW: `root/swing_fitting.py:870-872` reads the prints AFTER the call's tick (`j` runs forward from `p + 1` while `eop[j] == settled`), i.e. later prints of the origin's exchange event.
KNOWN-AT WORD: `root/swing_fitting.py:870` comment "the prints of the origin's own event after the call's tick"; `:869` comment "the tick itself, where it is a print below the level".

### CALLS: tick_position_on_tape
MADE AT: `root/swing_fitting.py:827` (the tick) and `:843` (the column), in `the_calls`.
THE STATEMENTS:
- `root/swing_fitting.py:826` `        # THE CALL'S TICK: the trade's own row; for trades leaving the first tick received at or after that moment`
- `root/swing_fitting.py:827` `        tick = int(row[k]) if not leaving else int(np.searchsorted(r["received"], int(d["moments"][a]), "left"))`
- `root/swing_fitting.py:828-829` `        if tick >= len(r["received"]):` / `            tick = None`
- `root/swing_fitting.py:843` `            f.update(tick_position_on_tape=int(r["position"][tick]), tick_received_ns=int(r["received"][tick]), seen_at_its_tick=seen,`
READS: `row[k]` (k = `laid["print"][a]`, 799); `r["received"]` and `d["moments"][a]` (827); `r["position"][tick]` (843).
LATER THAN ITS OWN ROW: `root/swing_fitting.py:827` for trades leaving (`not leaving`) is a `searchsorted` over the WHOLE `r["received"]` column for the first tick received at or after the moment `d["moments"][a]`; that tick can be later than the call's own read. The comment at 826 says so.
KNOWN-AT WORD: `root/swing_fitting.py:826` "THE CALL'S TICK: the trade's own row; for trades leaving the first tick received at or after that moment".

### CALLS: tick_received_ns
MADE AT: `root/swing_fitting.py:843` in `the_calls` (tick from 827).
THE STATEMENTS: `root/swing_fitting.py:843` `            f.update(tick_position_on_tape=int(r["position"][tick]), tick_received_ns=int(r["received"][tick]), seen_at_its_tick=seen,`; the tick itself at 827 (quoted in the tick_position_on_tape block).
READS: `r["received"][tick]` (843).
LATER THAN ITS OWN ROW: the tick is chosen at `root/swing_fitting.py:827` by a `searchsorted` over the whole `r["received"]` column for leaving trades (quoted above).
KNOWN-AT WORD: `root/swing_fitting.py:826` as above.

### CALLS: old_stretch_prints_standing
MADE AT: `root/swing_fitting.py:893-895` (column name set from `STANDING_COLUMN`, a constant defined outside 580-1173 and not read), with the value from `counted` at `root/swing_fitting.py:670-701`.
THE STATEMENTS:
- `root/swing_fitting.py:890` `        counted(mine)`
- `root/swing_fitting.py:892-895` `    for f in made:` / `        for short, column in STANDING_COLUMN.items():` / `            v = f["_standing"][short]` / `            f[column] = None if v is None else float(v)`
- `root/swing_fitting.py:676-678` `    for short, column in FIGURES:` / `        for f, v in zip(mine, standings([f[column] for f in mine], flips)):` / `            f["_standing"][short] = v`
- `root/swing_fitting.py:684` `        f["_standing"][MEAN] = None if any(v is None for v in four) else sum(four) / 4`
READS: `FIGURES`, `STANDING_COLUMN`, `MEAN` (constants outside 580-1173); `standings` (outside); `f[column]` for each figure's source column (from the calls).
LATER THAN ITS OWN ROW: `root/swing_fitting.py:677` `standings([f[column] for f in mine], flips)` is applied to the whole list of one line's calls at once (the list `mine` built at 888; `standings` not read, see gaps). The running counts in `counted` (686-699) read earlier calls only.
KNOWN-AT WORD: none said.
(The name-to-short mapping for this column is in `STANDING_COLUMN`, outside my lines.)

### CALLS: old_stretch_print_steps_its_way_standing
MADE AT: `root/swing_fitting.py:893-895` and `:670-701` (`counted`), same statements as the block above.
THE STATEMENTS: same as `old_stretch_prints_standing` (676-678, 684, 890, 892-895). Column name from `STANDING_COLUMN` (outside).
READS: the figure's source column from the calls, via `FIGURES` (676) and `standings` (677); the source for print steps is `old_stretch_print_steps_its_way` (set at `root/swing_fitting.py:812`, quoted in the is_a_flip-adjacent statements of 807-814) and read in counted at `root/swing_fitting.py:696-697` `            if f["old_stretch_print_steps_its_way"] is not None:` / `                gained[-sd] += f["old_stretch_print_steps_its_way"]`.
LATER THAN ITS OWN ROW: as above (677 whole-list `standings`). `counted`'s `gained`/`traded` sums (680, 697-698, 701) are cumulative over earlier calls in tape order.
KNOWN-AT WORD: none said.

### CALLS: old_stretch_fall_into_the_low_steps_standing
MADE AT: `root/swing_fitting.py:893-895` and `:670-701`.
THE STATEMENTS: as above. The source column is `old_stretch_fall_into_the_low_steps`, set at `root/swing_fitting.py:822-823`: `            f.update(old_stretch_fall_into_the_low_steps=int(q[max(first - 1, 0):low_at + 1].max()) - level,` / `                     low_is=LOW_IS[0] if first <= low_at <= last else LOW_IS[1] if not leaving and low_at == k else LOW_IS[2])`.
READS: `q`, `first`, `low_at`, `level` (822); `FIGURES` and `standings` (676-677).
LATER THAN ITS OWN ROW: `root/swing_fitting.py:822` takes a `max` over `q[max(first - 1, 0):low_at + 1]`, a slice ending at the low's own print (earlier). `root/swing_fitting.py:677` whole-list `standings` as above.
KNOWN-AT WORD: none said.

### CALLS: old_stretch_standing_mean_of_the_four
MADE AT: `root/swing_fitting.py:684` (the mean) and `:893-895` (the column), `counted` at 670-701.
THE STATEMENTS: `root/swing_fitting.py:683` `        four = [f["_standing"][short] for short, _ in FIGURES]`; `:684` `        f["_standing"][MEAN] = None if any(v is None for v in four) else sum(four) / 4`; `:893-895` as above. Column name from `STANDING_COLUMN` (outside; the mapping of MEAN to this name is not read).
READS: `f["_standing"]` for each of the four `FIGURES` (683); `MEAN` (684).
LATER THAN ITS OWN ROW: `root/swing_fitting.py:677` whole-list `standings` as above; none found in 683-684.
KNOWN-AT WORD: none said.

### CALLS: flips_buying_less_selling_the_mean_of_the_four_at_0_9
MADE AT: `root/swing_fitting.py:897` (the column, name built from the form), with the count from `counted` `root/swing_fitting.py:679-699` and `_number` at 704-706.
THE STATEMENTS:
- `root/swing_fitting.py:679` `    count = {form: Fraction(0) for form in FORMS}`
- `root/swing_fitting.py:686-688` `        if f["is_a_flip"]:` / `            first = first or sd` / `            count[EVERY] += sd`
- `root/swing_fitting.py:689-695` (quoted in the code-block below)
- `root/swing_fitting.py:699` `        f["_counts"] = dict(count) if first is not None else None`
- `root/swing_fitting.py:896-897` `        counts = f["_counts"]` / `        f.update({f"flips_buying_less_selling_{form}": None if counts is None else _number(form, counts[form]) for form in FORMS})`
- `root/swing_fitting.py:704-706` `def _number(form: str, value):` / `    """A count as it is written: a whole number, but a weighted sum as a decimal."""` / `    return None if value is None else float(value) if form.endswith("_weighted") else int(value)`
The form `the_mean_of_the_four_at_0_9` is written by `root/swing_fitting.py:695` `count[f"{s}_at_0_{t}"] += sd` with s the mean key (MEAN, outside) and t = 9 (TENTHS, outside). Whether MEAN is in STANDINGS (outside) is not read.
READS: `f["is_a_flip"]` (686); `f["_standing"][s]` for each s in STANDINGS (690); `TENTHS` (693); `Fraction(t, 10)` (694); `counts[form]` (897).
LATER THAN ITS OWN ROW: none found in 686-699 (the count is a running sum over calls already passed in tape order; `counts` is copied per call at 699). Whole-list statements: `root/swing_fitting.py:673` `    flips = [f["is_a_flip"] for f in mine]` and `:677` `standings(...)` over the whole list of the line's calls (the call list `mine` is built at 888 for each line).
KNOWN-AT WORD: `root/swing_fitting.py:672` docstring "For the calls of ONE line in tape order: the four standings and their mean, the count of flips in its 51 forms ... each as it stands with that call counted (kept exactly, as fractions)."
Also in the starts table the same count is read at `root/swing_fitting.py:966` (see member 2 and 10 blocks).

### CALLS: flips_buying_less_selling_fall_into_the_low_at_0_8
MADE AT: `root/swing_fitting.py:897` and `:679-699`, `:704-706` as above.
THE STATEMENTS: same as the block above (the form `fall_into_the_low_at_0_8` is written by `root/swing_fitting.py:695` `count[f"{s}_at_0_{t}"] += sd` with s = `fall_into_the_low` (a key of STANDINGS, outside) and t = 8).
READS, LATER, KNOWN-AT: as the block above.

### CODE THAT MAKES EVERY flips_buying_less_selling_<form>
MADE AT: `root/swing_fitting.py:897` (the columns, one per FORM); the counts at `root/swing_fitting.py:679-699` (function `counted`, 670-701); `_number` at 704-706.
THE STATEMENTS: 679, 686-699, 704-706, 896-897 (as quoted above). Further form-building: `root/swing_fitting.py:692` `count[f"{s}_weighted"] += sd * v` and `:695` `count[f"{s}_at_0_{t}"] += sd`; `:688` `count[EVERY] += sd`. The list FORMS (outside) is not read.
READS: `FORMS`, `STANDINGS`, `TENTHS`, `EVERY` (outside 580-1173, not read).
LATER THAN ITS OWN ROW: 673 and 677 (whole-list, as above). Nothing else found.
KNOWN-AT WORD: none said beyond 672.

### CALLS: the ways out b2, b3, x1, x2, x3p, `<x>_position_on_tape` (one block for all five)
MADE AT: the value comes from `ways_out` (`root/swing_fitting.py:875`), which is defined outside 580-1173 and was not read. In my lines the columns enter the call row at `root/swing_fitting.py:876` `                    f.update(out)`.
THE STATEMENTS (in my lines):
- `root/swing_fitting.py:875` `                    out, tick_of, with_row = ways_out(C, sd, p, tick, level)`
- `root/swing_fitting.py:876` `                    f.update(out)`
- `root/swing_fitting.py:877` `                    f["dipole_first_with_position_on_tape"] = None if with_row is None else int(r["position"][with_row])`
- `root/swing_fitting.py:882` `                    f["_b2"] = tick_of["b2"]`
- `root/swing_fitting.py:633` `                f[f"{name}_{h}_prints_before"] = int(counted_so_far[int(np.searchsorted(rows, tick_of[name], "right"))])` (in `life`)
- `root/swing_fitting.py:641-642` `        if tick_of[name] is not None:` / `            f[f"{name}_hold_state_at_the_close"] = state_at(tick_of[name])[2]` (in `life`)
- `root/swing_fitting.py:993` `            tick_of = {name: None if join[f"{name}_position_on_tape"][n] is None else row_of(join[f"{name}_position_on_tape"][n]) for name in OUTS}` (starts: the ways out come from the JOIN table here)
READS: `tick_of`, `tick`, `level`, `p`, `sd` into `ways_out` (875); `OUTS` (constant, outside, lists the five names); `r["position"]` (877).
LATER THAN ITS OWN ROW: not determinable in my lines: `ways_out` (where `<x>_position_on_tape` is made) is outside 580-1173. In my lines `life` (584-665, called at 880) reads prints after the origin: `root/swing_fitting.py:613-615` `later = np.full(span + 1, np.iinfo(np.int64).min, np.int64)` / `    if span > 1:` / `        later[:span - 1] = np.maximum.accumulate(qs[1:span][::-1])[::-1]` (a cumulative from the end of the life, i.e. later prints); `:603-604` `upto = [j0, life_end] + [int(standing[tick_of[x]]) + 1 for x in OUTS if tick_of[x] is not None] + ...` / `hi = min(n, max(upto))`.
KNOWN-AT WORD: none said in lines 580 to 1173 for the ways out.

### CALLS: the ways out `<x>_result` (b2, b3, x1, x2, x3p)
MADE AT: none found in lines 580 to 1173 (the name `_result` does not occur in lines 580-1173). The `<x>_result` columns, if made, are in `ways_out` (outside, not read).
THE STATEMENTS: none found in lines 580 to 1173.
READS: none found.
LATER THAN ITS OWN ROW: none found in lines 580 to 1173.
KNOWN-AT WORD: none said.

### STARTS: flips counts for the members (origin_line20 and origin_line60 flips forms; see member blocks below). No separate block.

### MEMBER 1: line60_last_call_low_steps_from_the_bail_level
MADE AT: `root/swing_fitting.py:963`, in `the_starts` (922-1032), inside the loop over lines at 948-963.
THE STATEMENTS:
- `root/swing_fitting.py:948` `        for line in LINES:`
- `root/swing_fitting.py:949` `            b = lines[line]`
- `root/swing_fitting.py:950` `            decider = w["s20"] if line == "line20" else w["s60"]`
- `root/swing_fitting.py:951` `            i = int(np.searchsorted(b["ticks"], origin, "right")) - 1`
- `root/swing_fitting.py:952-953` `            if i >= 0:` / `                c = b["calls"][i]`
- `root/swing_fitting.py:963` `                          f"{line}_last_call_low_steps_from_the_bail_level": None if c["_level"] is None else sd * c["_sd"] * c["_level"] - level})`
- `root/swing_fitting.py:825` (in the_calls, the source of `c["_level"]`) `        f["_sd"], f["_level"] = sd, level`
- `root/swing_fitting.py:945` `        level = sd * int(round(join["bail_level_price"][n] * PS.STEPS_PER_DOLLAR)) ` (the start's bail level; `root/swing_fitting.py:939` `        sd = PS.WAYS[join["direction"][n]]`)
READS: `b["ticks"]` (951), `b["calls"]` (953), `c["_level"]`, `c["_sd"]` (963), `sd`, `level` (945), `origin` (942).
LATER THAN ITS OWN ROW: `root/swing_fitting.py:951` `i = int(np.searchsorted(b["ticks"], origin, "right")) - 1` is a `searchsorted` over the whole line's call-tick table (every call of that line in the trade day) to pick the last call at or before the origin. Its value `c["_level"]` (set at 825 from the humps low price at 819-821) is the call's own low.
KNOWN-AT WORD: none said.

### MEMBER 2: origin_line20_flips_with_less_against_the_mean_of_the_four_weighted
MADE AT: `root/swing_fitting.py:965-966`, in `the_starts`, for `line = "line20"` (948-966).
THE STATEMENTS:
- `root/swing_fitting.py:965` `                if c["_counts"] is not None:`
- `root/swing_fitting.py:966` `                    f.update({f"origin_{line}_flips_with_less_against_{form}": _number(form, sd * c["_counts"][form]) for form in FORMS})`
- (the call `c` and the search as in MEMBER 1: 951-953.)
READS: `c["_counts"]` (the count of the call `c`, set in `counted` at 699); `sd` (939); `_number` (704-706); `FORMS` (outside). The form `the_mean_of_the_four_weighted` is `{s}_weighted` with s = MEAN (692), not read.
LATER THAN ITS OWN ROW: `root/swing_fitting.py:951` (searchsorted over the whole line's call ticks, as MEMBER 1). The `_counts` of each call is a running count over calls up to and including itself (686-699), so it reads earlier calls only.
KNOWN-AT WORD: none said.

### MEMBER 3: origin_size_of_the_best_3_levels
MADE AT: not in my lines. No statement in lines 580-1173 makes a name `origin_size_of_the_best_3_levels` or a `size_of_the_best_3_levels` column.
THE STATEMENTS: none found in lines 580 to 1173.
READS: none found in lines 580 to 1173. (Nearest in my lines: the calls-table columns `origin_own_quote_size` and `origin_other_quote_size` at `root/swing_fitting.py:846`, from `w["own_size"][origin]` and `w["other_size"][origin]`; the name is not the same.)
LATER THAN ITS OWN ROW: none found in lines 580 to 1173.
KNOWN-AT WORD: none said.

### MEMBER 4: origin_size_at_the_best_quote
MADE AT: not in my lines. No statement in lines 580-1173 uses this name.
THE STATEMENTS: none found in lines 580 to 1173.
READS: none found in lines 580 to 1173. (Nearest in my lines: `root/swing_fitting.py:846` `                     origin_own_quote_size=whole(w["own_size"][origin]), origin_other_quote_size=whole(w["other_size"][origin]),`.)
LATER THAN ITS OWN ROW: none found in lines 580 to 1173.
KNOWN-AT WORD: none said.

### MEMBER 5: dipole_with_at_the_origin
MADE AT: not in my lines. No statement in lines 580-1173 uses this name.
THE STATEMENTS: none found in lines 580 to 1173.
READS: none found in lines 580 to 1173. (Nearest names in my lines: `root/swing_fitting.py:877` `f["dipole_first_with_position_on_tape"] = ...`; `root/swing_fitting.py:994` `with_row = None if join["dipole_first_with_position_on_tape"][n] is None else row_of(join["dipole_first_with_position_on_tape"][n])`; `root/swing_fitting.py:995` `f.update(life(C, sd, p, origin, level, tick_of, with_row, w["against60"]))`.)
LATER THAN ITS OWN ROW: none found in lines 580 to 1173 for this name.
KNOWN-AT WORD: none said.

### MEMBER 6: origin_line20
MADE AT: the calls-table column at `root/swing_fitting.py:847`, in `the_calls`. The starts-table exact name: not in my lines (see the STARTS origin_line20 block).
THE STATEMENTS:
- `root/swing_fitting.py:840-841` `            settled = int(np.searchsorted(ends, tick, "left"))` / `            origin = int(ends[settled])`
- `root/swing_fitting.py:847` `                     origin_line20=STANDS[int(w["s20"][origin])], origin_line60=STANDS[int(w["s60"][origin])],`
READS: `w["s20"][origin]` (847); `origin` (841, the first exchange event end at or after the tick); `STANDS` (outside).
LATER THAN ITS OWN ROW: `root/swing_fitting.py:840-841` take the origin as the first exchange-event end at or after the call's tick (`searchsorted` over the whole `ends` array), so the row read at 847 is the origin, which is later than the call's tick.
KNOWN-AT WORD: none said.

### MEMBER 7: origin_line20_flips_with_less_against_print_steps_weighted
MADE AT: `root/swing_fitting.py:966`, in `the_starts`, for `line = "line20"`.
THE STATEMENTS: `root/swing_fitting.py:966` (quoted in MEMBER 2); the form `print_steps_weighted` is `{s}_weighted` with s = `print_steps` (692, STANDINGS outside).
READS: `c["_counts"]` (`print_steps_weighted`); `sd`; `_number`.
LATER THAN ITS OWN ROW: as MEMBER 2 (951 searchsorted over the whole line's call ticks; counts are running, earlier calls only).
KNOWN-AT WORD: none said.

### MEMBER 8: origin_line20_flips_with_less_against_print_steps_at_0_3
MADE AT: `root/swing_fitting.py:966`, in `the_starts`, for `line = "line20"`.
THE STATEMENTS: `root/swing_fitting.py:966`; the form `print_steps_at_0_3` is `count[f"{s}_at_0_{t}"] += sd` (695) with s = `print_steps`, t = 3.
READS: `c["_counts"]`; `sd`; `_number` (704-706; int form).
LATER THAN ITS OWN ROW: as MEMBER 2.
KNOWN-AT WORD: none said.

### MEMBER 9: count_at_the_origin_with_less_against_the_mean_of_the_four_at_0_9
MADE AT: not in my lines. No statement in lines 580-1173 forms this name. The nearest names built in my lines are `root/swing_fitting.py:966` `origin_{line}_flips_with_less_against_{form}` and `root/swing_fitting.py:739` `        name = f"{prefix}count_{form}_turned"` (count_turnings; with prefix "" this is `count_{form}_turned`).
THE STATEMENTS: none found in lines 580 to 1173.
READS: none found.
LATER THAN ITS OWN ROW: none found in lines 580 to 1173 for this name.
KNOWN-AT WORD: none said.

### MEMBER 10: origin_line60_flips_with_less_against_the_mean_of_the_four_at_0_9
MADE AT: `root/swing_fitting.py:966`, in `the_starts`, for `line = "line60"` (948-966).
THE STATEMENTS: `root/swing_fitting.py:966` (quoted in MEMBER 2); the form `the_mean_of_the_four_at_0_9` is `count[f"{s}_at_0_{t}"] += sd` (695) with s = the mean key and t = 9.
READS: `c["_counts"]` for the line60 call `c` (953); `sd` (939); `_number`.
LATER THAN ITS OWN ROW: as MEMBER 2 (951).
KNOWN-AT WORD: none said.

### WRITING OF THE TWO FILES
MADE AT: `root/swing_fitting.py:1121-1159` `write`; `root/swing_fitting.py:1077-1079` `make`; `root/swing_fitting.py:1110-1118` `run`; `root/swing_fitting.py:1091-1107` `read`.
THE STATEMENTS:
- `root/swing_fitting.py:1078` `    calls, lines = the_calls(C, join)`
- `root/swing_fitting.py:1079` `    return calls, the_starts(C, lines, join)`
- `root/swing_fitting.py:1126` `    calls, starts = make(C, join)`
- `root/swing_fitting.py:1128` `    out.mkdir(parents=True, exist_ok=True)`
- `root/swing_fitting.py:1130` `    for name, made, names in ((f"research-fitting-calls-{day}.parquet", calls, CALL_NAMES), (f"research-fitting-starts-{day}.parquet", starts, START_NAMES)):`
- `root/swing_fitting.py:1131` `        table = pa.table({column: [f[column] for f in made] for column in names})`
- `root/swing_fitting.py:1132` `        pq.write_table(table, out / name, compression="zstd")`
- `root/swing_fitting.py:1158` `    (out / f"FITTING-{day}.json").write_text(json.dumps(receipt, indent=1) + "\n")`
- `root/swing_fitting.py:1114-1115` `    checks.need(rows_folder.resolve() not in [out.resolve(), *out.resolve().parents],` / `                "the output folder is inside the daily files: give a folder outside them")`
READS: `C`, `join`, `files` (from `read`, 1107); `CALL_NAMES`, `START_NAMES` (outside, not read: they define the columns written).
LATER THAN ITS OWN ROW: none found in the writing statements (the table is built from the already-made lists).
KNOWN-AT WORD: `root/swing_fitting.py:1153-1154` (in the receipt) "a call not seen at its tick still enters the count of flips and can be a start's last call (the page); a decider asked only at ticks never saw it, and the count turning may fall at such a call"; `root/swing_fitting.py:1155-1156` "the own-side quote is the side a trade would be closed at by taking, the other-side quote the side it would be opened at by taking. Which side a trade is opened or closed at is not said: each quote's change is its own".

(D) NAMED THINGS NOT FOUND IN MY LINES (580-1173), each by name:
- STARTS `direction`, `no_start`, `origin_received_ns`, `origin_best_bid`, `origin_best_ask`, `origin_line60`, `origin_line20` (bare starts name), `kind`: assigned in lines 1 to 579 or not at all in the code; not in my lines (they are read or pass through the join table, lines 932-1069).
- MEMBER `origin_size_of_the_best_3_levels`: not in my lines.
- MEMBER `origin_size_at_the_best_quote`: not in my lines.
- MEMBER `dipole_with_at_the_origin`: not in my lines.
- MEMBER `count_at_the_origin_with_less_against_the_mean_of_the_four_at_0_9`: not in my lines.
- `<x>_result` for b2, b3, x1, x2, x3p: not in my lines (not in lines 580-1173 at all).
- `<x>_position_on_tape` for b2, b3, x1, x2, x3p: made by `ways_out` (outside my lines, not read); only the update at 876 is in my lines.
- The names of the four standing columns and their mapping: `STANDING_COLUMN` (constant outside my lines).

(E) OTHER PROGRAMS CALLED from lines 580-1173 (`module.function`, calling line):
- `checks.need`: 716, 792, 798, 805, 815, 821, 824, 839, 889, 938, 943, 1099, 1114.
- `ST.humps_of`: 773. `ST.by_tape_place`: 1097.
- `STR.lows_standing`: 858. `STR.above_the_low_so_far`: 859. `STR.lines_at_the_ticks`: 1101. `STR.KINDS`: 932, 935, 1003, 1021, 1067. `STR.LOWS_COLUMNS`: 1103.
- `PS.STEPS_PER_DOLLAR`: 768, 821, 945, 1000? (no: 945 only plus 768, 821). `PS.WAYS`: 777, 939, 1057, 1066. `PS.refuse_the_test_day`: 1094, 1112.
- `LR.stored`: 1096. `LR.table`: 1103, 1104, 1105.
- `SL.stored_rows`: 1100.
- `LA.the_book`: 1040. `LA.the_readings`: 1042. `LA.the_lines`: 1042.
- `tape_sides`: 1106. `context`: 1106. `trade_day_bounds`: 1041, 1098. `parse_trade_day`: 1093, 1111.
- Helpers defined outside 580-1173 and called in my lines: `standings` (677), `hold_state` (638), `_first` (663-664), `_so_far` (863, 991), `_look_ahead_at` (850, 990), `ways_out` (875), `KIND_OF` (782), `A_LINE_CAME_OVER` (785), `hump_at` is local (766), `LOW_IS`/`NO_LOW`/`NO_TICK`/`NOT_SEEN`/`NO_START` (constants).
- In-module calls in my lines: `life` (880, defined 584), `counted` (890, defined 670), `by_line` (891, 709), `count_turnings` (916, 1031; 725), `_number` (966, 897; 704), `counts_of` (1127), `make` (1126), `the_calls` (1078), `the_starts` (1079), `write` (1118), `read` (1117), `look_ahead_of` (1106), `placed` (1102).

(F) GAPS:
- Lines 1 to 579 of `root/swing_fitting.py` were not read (by the brief's design).
- Not read because they are outside 580-1173: `standings`, `hold_state`, `_first`, `_so_far`, `_look_ahead_at`, `ways_out` (which makes the `<x>_position_on_tape` and `<x>_result` values), `context`, `tape_sides`, `trade_day_bounds`, `parse_trade_day`, and every module used: `root/look_ahead`, `root/stored` (`LR`), `ST`, `SL`, `STR`, `PS`, `LA`, `checks`. The constants FIGURES, STANDINGS, FORMS, TENTHS, MEAN, EVERY, STANDING_COLUMN, CALL_NAMES, START_NAMES, OUTS, LINES, STANDS, WITH, TO, LOW_IS, BACK_IN, BACK_OF, GOING_BACK_THEN, HOLD_STATES, KIND_OF, A_LINE_CAME_OVER, NO_LOW, NO_TICK, NOT_SEEN, NO_START, KIN_COLUMNS, HUMP_COLUMNS, STEP_3_COLUMNS, JOIN_COLUMNS, NS_PER_SECOND, PAGE, SOURCE, PLACE, WHY_PLACE were not read.
- Consequently the LATER-THAN-OWN-ROW verdict for `<x>_position_on_tape`, `<x>_result`, the four standings' values (`standings`) and the flip forms' names (FORMS, STANDINGS) is not settled by my lines.
- No parquet, daily file or stored table was opened; no program was run.
