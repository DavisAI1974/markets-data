# Scout run 1091 (Haiku; 2026-12-27 UTC, fiftieth session): before the plan of the real-time ROOT (after scout runs 1077 to 1083): HOW THE FEED HANDS THE ROWS AND THE THREE LAYERS FORWARD: tools/decider/feed_rows.py, whole (lines 1 to 985): its hand-back, word for word

# Scout run 1091: hand-back

Read source: `/home/user/out/s50/programs/tools-decider/feed_rows.py` (byte copy of Markets `697d49e` `tools/decider/feed_rows.py`; the copy has 985 lines, last line 985 `raise SystemExit(main())`). Line numbers below are the copy's, which match the repository's.

(A) LINES READ
- `/home/user/out/s50/programs/tools-decider/feed_rows.py` lines 1-350 (Read offset 1, limit 350), 351-700 (offset 351, limit 350), 701-985 (offset 701, limit 285). Every assigned line 1-985 was read. No cut.
- Also read whole: the brief `briefs-s50-20261227/run-1091.md`; `briefs-s50-20261227/head.md`; `the-real-time-calculations-s50/WHAT_THE_42_PIECES_READ_20261227.md` (132 lines). These are read, not feed_rows lines; cited below only as pointers.
- Nothing under `/home/user/Markets` or `/home/user/paper-trading-platform` was opened. No search was run. No 2023-10-16 or 2023-10-18 file was opened.

(B) INPUTS OPENED (statements in lines 1-985 that open or take a stored file, a table, a go file, a platform file or a git path)
- L79-102 `layer_files`: L86 `Path(folder).rglob("*")` lists every file under the rows folder (names only). L93 `_names(path)` opens the schema of EVERY `.parquet` under the folder outside `afterwards/` (columns: schema names only), before the trade-day tag test at L98. Pattern: `<layer>-<YYYYMMDD>[-partNNN].parquet`, `.jsonl.gz`, `.png`, documents (classify L51-63; `_NAME` L42 `^(?P<layer>.*?)-(?P<day>\d{8})(?:-part\d+)?$`).
- L73-76 `unread_afterwards`: L73 `top = Path(folder) / AFTERWARDS`; L74 `top.is_dir()`; L76 `top.rglob("*")` counts files by name, nothing opened.
- L105-107 `_names`: `pq.ParquetFile(path).schema_arrow.names` (schema only).
- L117 `pq.ParquetFile(path).iter_batches(batch_size=part_rows)`: all columns of a stored rows file `rows-<day>-partNNN.parquet`, forward by batches (called from L153).
- L120 `pq.write_table(...)` writes `f"{path.stem}-{k:06d}.parquet"` into scratch.
- L134 `pq.read_table(path, columns=[POSITION, RECEIVED, EVENT, EXCHANGE])` (= `position_on_tape`, `received_time_ns`, `exchange_event`, `exchange_time_ns`), whole key columns of each stored rows file, L133 `tape.stored_row_files(rows_folder, trade_day)`.
- L149 `pq.read_table(path).take(pa.array(idx))`: WHOLE stored rows file, all columns; only when `part_rows` is None, i.e. `whole=True` (L241).
- L150 `pq.write_table(table, Path(dest) / path.name)`.
- L183 `pq.ParquetFile(path).iter_batches(batch_size=batch_rows, columns=self.columns)`: per-tick layer file, forward by batches (`_Forward.__init__`).
- L240 `tempfile.mkdtemp(prefix="stretch-", dir=scratch)`: scratch copy of the stretch's rows (outside git only by the `--scratch` argument; default system temp).
- L242 `tape.stored_row_files(self._tmp, trade_day)[0]`; L243 `_names(first)`.
- L244 `tape.rows_for_calculations(self._tmp, trade_day, [RECEIVED])`: gate pass over the copy.
- L249-252 gate pass consumed whole: `for p, (r,) in gate: flat.extend((p, r))` (or L246 when whole).
- L271 `unread_afterwards(self.rows_folder)`.
- L277 `ka.split("rows", self.columns)`.
- L282 `layer_files(self.rows_folder, self.trade_day)`.
- L308 `_names(paths[0])` (schema of first file of each layer); L309 `ka.split(layer, names)`; L310 `ka.placing_entry(layer)`.
- L333 `pq.read_table(path, columns=[spec["key"]]).column(0)`: WHOLE key column of a per-tick file (in `_per_tick_rows`, used at L451 and L495).
- L337 `pq.read_table(path, columns=spec["columns"]).filter(mask).to_pylist()`: rows at the key range, whole file read.
- L349 `pq.read_table(path, columns=need).to_pylist()`: WHOLE fact file (in `_fact_rows`, used at L424 fallback and L496).
- L390 `pq.ParquetFile(path).iter_batches(batch_size=self.batch_rows, columns=[spec["key"]])`: key pass over a per-tick file (`_key_order`).
- L413 `pq.ParquetFile(path).iter_batches(batch_size=self.batch_rows, columns=columns)`: fact file, forward by batches (`_fact_forward`, `rows()`), read once for keys (L417) and again for rows (L430).
- L459 and L501 `tape.rows_for_calculations(self._tmp, self.trade_day, self.columns)`: the walk's tick stream over the copy, all stored columns.
- L651 `(Path(path) / "paper_platform" / "engine.py").exists()`; L655 `from paper_platform.engine import Engine` (in `load_engine`, `platform_dir` = `--platform`).
- L728 `load_engine(platform_dir)(trade_day, run_id)`: the platform's Engine constructed.
- L881 `Path(path).read_bytes()` and L884 `json.loads(raw)`: the go file (`--go`), in `go_limits`.
- L909 `read_go(path, "tools.decider.feed_rows", dict(...))`: the go file read by the platform's `read_go` (`paper_platform/answers.py:328` per the file's own docstring at L902).
- L829 `tape.rows_for_calculations(rows_folder, trade_day, [RECEIVED])` (`count_rows`): the REAL rows folder (not the copy), received column only.
- L834 same call in `end_of_first`: the REAL rows folder, received column, then `sorted(...)`.
- L920 `subprocess.run(["git", "-C", str(p), "rev-parse", "--is-inside-work-tree"], ...)` (`inside_git`, called at L963).
- L775-778 `out_dir.mkdir`, `open(out_dir / "ticks.jsonl", "w")`: WRITE. L819 `summary.json` write; L820 `header.json` write.
- L976 `json.loads((Path(args.out) / "summary.json").read_text())` and L978 re-write of `summary.json`.
- Output files: `ticks.jsonl`, `summary.json`, `header.json` under `--out`.
- Columns of the stored rows named in the text: `received_time_ns` (RECEIVED), `exchange_time_ns` (EXCHANGE), `position_on_tape` (POSITION), `exchange_event` (EVENT), `best_bid`, `best_ask`, `action`, `price`, `side`, `size`, `order_number`, `flags`, `sequence_number`, `order_size_before`, `order_size_after`, `left_price`, `touched_price`, `first_entered_position`, `what_happened`, `best_bid_moved_to`, `best_ask_moved_to`, `row_label`, `trade_day`, `raw_file_fingerprint` (L598-640); `exhaustion_20s` and `dipole_60s` (L669, L747-749); `calc-research_columns` (L744); `ends_exchange_event` (L545 comment only).

(C) BLOCKS

### classify
- MADE AT: `classify(name)` L51-63 (docstring L52: "(kind, layer) of one stored file named by its path inside the branch. kind: rows, parquet, jsonl, picture, document.").
- THE STATEMENTS: L54-55 `if base.endswith(".png"): return "picture", f"pictures:{folder or '.'}"`; L56-58 `if base.endswith(".jsonl.gz"): m = _NAME.match(...); return "jsonl", m.group("layer") if m else base`; L59-62 `if base.endswith(".parquet"): m = _NAME.match(...); layer = ...; return ("rows" if layer == "rows" else "parquet"), layer`; L63 `return "document", "documents"`.
- READS: `_NAME` (L42), `base`, `folder` (L53 `folder, _, base = name.rpartition("/")`).
- LATER THAN ITS OWN ROW: none found in lines 51-63.
- KNOWN-AT WORD: none said.

### unread_afterwards
- MADE AT: L69-76; signature `unread_afterwards(folder: Path) -> dict | None`; docstring first line: "The subfolder `afterwards/` at the TOP of a trade day's folder of daily files (Greg, 2026-11-30: "afterwards subfolder"),".
- THE STATEMENTS: L73 `top = Path(folder) / AFTERWARDS`; L74-75 `if not top.is_dir(): return None`; L76 `return dict(folder=f"{AFTERWARDS}/", files=sum(1 for p in top.rglob("*") if p.is_file()))`.
- READS: `folder`, `AFTERWARDS` (L66 `AFTERWARDS = "afterwards"`), the filesystem (names only).
- LATER THAN ITS OWN ROW: none found in lines 69-76.
- KNOWN-AT WORD: L70-72 docstring: "where what is known only afterwards is kept. The feed never opens it. Returns {folder, files} (files counted by name only, nothing opened), or None when there is no such folder."

### layer_files
- MADE AT: L79-102; signature `layer_files(folder: Path, trade_day: dt.date) -> dict`; docstring first line: "{layer: (kind, [paths in part order])} for every stored file of the trade day under `folder`. THE WALL: a file known only".
- THE STATEMENTS: L84 `tag = f"{trade_day:%Y%m%d}"`; L85 `out: dict = {}`; L86 `for path in sorted(p for p in Path(folder).rglob("*") if p.is_file()):`; L87 `rel = path.relative_to(folder).as_posix()`; L88-89 `if rel.split("/")[0] == AFTERWARDS: continue`; L90-91 `checks.need(not path.name.startswith("after-ticks-"), f"...refused")`; L92-95 `if path.name.endswith(".parquet"): late = [n for n in _names(path) if n.startswith("after.")]; checks.need(not late, ...)`; L96-97 `if "_stretch" in rel.split("/")[0]: continue`; L98-99 `if tag not in path.name and path.name not in ("FILES.md",): continue`; L100 `kind, layer = classify(rel)`; L101 `out.setdefault(layer, (kind, []))[1].append(path)`; L102 `return out`.
- READS: `Path(folder).rglob`, `_names` (L93: schema of every parquet outside `afterwards/`, before the tag test at L98), `classify` (L100), `checks.need` (L90, L94).
- LATER THAN ITS OWN ROW: none found as a row read. Whole-folder pass before the walk: L86 (sorted list of every file), L93 (schema of every parquet, all days, before the tag test at L98).
- KNOWN-AT WORD: docstring L80-83: "THE WALL: a file known only afterwards is REFUSED, never skipped and never taken, ANYWHERE BUT the subfolder `afterwards/` at the top of the folder (that one is never opened and the walk's receipt says it was left unread): any file whose name begins `after-ticks-` (what `root/research_after.py` writes) and any parquet file, wherever under the folder it lies, that has a column whose name begins `after.`."

### _names
- MADE AT: L105-107; `_names(path)`; no docstring.
- THE STATEMENTS: L106 `import pyarrow.parquet as pq`; L107 `return pq.ParquetFile(path).schema_arrow.names`.
- READS: the parquet schema of `path`.
- LATER THAN ITS OWN ROW: none found in lines 105-107 (schema only).
- KNOWN-AT WORD: none said.

### _write_parts
- MADE AT: L110-122; signature `_write_parts(path, idx, dest, part_rows)`; docstring first line: "The rows `idx` (rising) of one stored rows file into files of at most `part_rows` rows whose names sort in the rows'".
- THE STATEMENTS: L113-115 imports; L116 `want, at, k = np.asarray(idx, dtype=np.int64), 0, 0`; L117 `for batch in pq.ParquetFile(path).iter_batches(batch_size=part_rows):`; L118 `a, z = np.searchsorted(want, [at, at + batch.num_rows])`; L119-121 `if z > a: pq.write_table(pa.Table.from_batches([batch.take(pa.array(want[a:z] - at))]), dest / f"{path.stem}-{k:06d}.parquet"); k += 1`; L122 `at += batch.num_rows`.
- READS: the stored rows file forward by batches (L117); `idx` (the kept row positions).
- LATER THAN ITS OWN ROW: none found. Reads forward one batch at a time; the `searchsorted` at L118 is over the batch's own span `[at, at+num_rows]`.
- KNOWN-AT WORD: L111-112 docstring: "the stored file is read forward once by batches, never whole."

### _stretch_rows
- MADE AT: L125-156; signature `_stretch_rows(rows_folder, trade_day, lo_ns, hi_ns, warm_ns, dest, part_rows=None)`; docstring first line: "Write the stored rows with lo - warm <= received < hi into `dest`, whole rows, nothing changed: one file for each stored".
- THE STATEMENTS: L133 `for path in tape.stored_row_files(rows_folder, trade_day):`; L134 `keys = pq.read_table(path, columns=[POSITION, RECEIVED, EVENT, EXCHANGE])`; L135 `rec = keys.column(RECEIVED)`; L137-138 `idx = [i for i, (r, x) in enumerate(zip(rec.to_pylist(), keys.column(EXCHANGE).to_pylist())) if r < hi_ns and tape.calculation_eligible(x) and tape.label(x)[1] == trade_day]` (warm-up None); L140-141 `mask = pc.and_(pc.greater_equal(rec, lo_ns - warm_ns), pc.less(rec, hi_ns)); idx = [i for i, v in enumerate(mask.to_pylist()) if v]`; L145 `pos, ev, rc = (keys.column(c).to_pylist() for c in (POSITION, EVENT, RECEIVED))`; L146-147 `while idx and rc[idx[0]] < lo_ns and ev[idx[0]] != pos[idx[0]]: idx.pop(0)`; L149 `table = pq.read_table(path).take(pa.array(idx))` (whole=True only); L150 `pq.write_table(table, Path(dest) / path.name)`; L153 `_write_parts(path, idx, Path(dest), part_rows)`; L154 `wrote += len(idx)`; L155-156 `if not wrote: raise ValueError(...)`.
- READS: `tape.stored_row_files`, `tape.calculation_eligible`, `tape.label` (not read here), columns POSITION, RECEIVED, EVENT, EXCHANGE.
- LATER THAN ITS OWN ROW: whole-file statements before the walk: L134-135 (keys of the whole stored file), L137-138 and L140-141 (a whole-file scan over every row for `r < hi_ns` and the trade-day label; L140 also keeps rows from `lo_ns - warm_ns`). L146-147 reads forward from the first warm-up row only while `rc < lo_ns` and not an event's first row (stops at the stretch start by its own condition). L149 reads the whole file (whole=True).
- KNOWN-AT WORD: L128 docstring: "A warm-up starts on the first tick of an exchange event so a rule's state of the event is whole."

### _place
- MADE AT: L159-172; signature `_place(layer, row, tcols, later, pcols)`; docstring first line: "The placing key of one fact row as `Walk._fact_rows` makes it, or None for a row with no such time (or place)."
- THE STATEMENTS: L161 `times = [row[c] for c in tcols]`; L162 `places = [None if row[c] is None or row[c] != row[c] else row[c] for c in pcols]`; L163-164 `if any(t is None for t in times) or (not tcols and any(x is None for x in places)): return None`; L165 `p = None if not places or any(x is None for x in places) else max(places)`; L166-169 `if p is not None: if p != int(p): raise ValueError(...); p = int(p)`; L170-171 `if not tcols: return (p, p)`; L172 `return (max(times + [row[c] for c in later if row[c] is not None]), -1 if p is None else p)`.
- READS: the columns named by `tcols` (time columns), `later` (columns that can push the time later), `pcols` (place columns); these names come from `ka.placing_columns` (L345, L407), not read here.
- LATER THAN ITS OWN ROW: none as a row. L172 takes the max of the row's own `later` columns (values in the same row, not another row).
- KNOWN-AT WORD: none said in the function. See the placing rule in the `_known` block.

### _Forward
- MADE AT: L175-207 class; docstring first line: "One per-tick layer, its stored files in part order, each opened once and read forward once by batches. The keys rise".
- THE STATEMENTS: L180 `import pyarrow.parquet as pq`; L181 `self.key, self.columns = spec["key"], spec["columns"]`; L182-183 `self._batches = (b for path in spec["paths"] for b in pq.ParquetFile(path).iter_batches(batch_size=batch_rows, columns=self.columns))`; L184 `self._held = None`; `window(lo, hi)` L186-207: L189 `got: dict = {}`; L192 `batch = next(self._batches, None)`; L195 `batch = batch.select(self.columns)`; L196-197 `if batch.column(self.key).null_count: batch = batch.filter(batch.column(self.key).is_valid())`; L198 `self._held = batch, batch.column(self.key).to_numpy(zero_copy_only=False)`; L200 `a, z = int(np.searchsorted(keys, lo, "left")), int(np.searchsorted(keys, hi, "right"))`; L201-203 `if z > a: for row in batch.slice(a, z - a).to_pylist(): got.setdefault(row[self.key], []).append(row)`; L204-206 `if z < len(keys): self._held = batch.slice(z), keys[z:]; return got`; L207 `self._held = None`.
- READS: the spec's `key` column (the tape position) and `columns`; `np.searchsorted` over the batch's keys.
- LATER THAN ITS OWN ROW: `window(lo, hi)` is called with `hi` = the last tick of a window of `WINDOW_TICKS` ticks (see `_iter_forward`, L461-462), so the rows of the ticks up to `n + width - 1` are collected at once, i.e. rows of ticks LATER than the tick being handed (L202-203 collects every row with `lo <= key <= hi`). Each row is kept in `got` until the walk reaches its tick.
- KNOWN-AT WORD: none said in the class; L175-176 docstring: "The keys rise (checked before this is made); a row with an empty key is at no tick." Key rise is checked by `_key_order` (L384-400).

### Tick
- MADE AT: L210-219 dataclass; fields as declared L212-218. No docstring.
- THE STATEMENTS (who sets each attribute):
  - `position: int` (L212): set by the constructor call at L465 `tick = Tick(position, received, row[EXCHANGE], self.from_ns <= received < self.to_ns, row)`; `position` from L459 `for n, (position, values) in enumerate(stream):`.
  - `received_ns: int` (L213): L465 (second argument `received`); `received = row[RECEIVED]` at L464.
  - `exchange_ns: int` (L214): L465 (`row[EXCHANGE]`).
  - `in_stretch: bool` (L215, "False for a warm-up tick before the stretch"): L465 `self.from_ns <= received < self.to_ns`.
  - `row: dict` (L216, "all the columns of the stored row"): L465 (`row`); L463 `row = {c: v for c, v in zip(self.columns, values) if self.row_kinds[c] in ka.IN_PACKET}`.
  - `per_tick: dict` (L217, default dict): filled at L466-468 `for layer, by_pos in per.items(): if position in by_pos: tick.per_tick[layer] = by_pos[position]`. Value: a LIST of row dicts (the rows of that layer at that tape position, in read order).
  - `facts: list` (L218, default list): filled at L473 `tick.facts.append((layer, item[1]))` (forward) and at L513 `tick.facts.append((layer, items[i][2]))` (whole). Value: a list of (layer name, row dict).
  - `carried_in: dict` (L219, default dict): set at L488 `tick.carried_in = dict(span=before_span, rows=dict(before))` and L528 (same), only on the first stretch tick (L485 / L525 `elif not self.carried_in:`).
- READS: as above.
- LATER THAN ITS OWN ROW: none in the class.
- KNOWN-AT WORD: L214-215 comments only (`in_stretch`: "False for a warm-up tick before the stretch"); L217 comment "(tick kind, kept-back columns out)"; L218 comment "first known at this tick"; L219 comment "first tick of the STRETCH only".

### Walk (class; L222-534)
- MADE AT: L222 class; docstring first line: "Built once, counted at once; iterate it for the ticks. `rows_in_stretch` is the count of rows of the stretch as the". Constructed by `walk()` (L533-534) and `main` (L971).
- THE STATEMENTS (constructor, L227-263): L229 `self.rows_folder, self.trade_day, self.from_ns, self.to_ns = Path(rows_folder), trade_day, from_ns, to_ns`; L230-232 whole-number checks on `part_rows`, `window_ticks`, `batch_rows`; L233 `self.whole, self.window_ticks, self.batch_rows = whole, window_ticks, batch_rows`; L234 `self.only_layers = ...`; L235 `self.asked_layers = tuple(asked_layers)`; L236-238 `other = [...]; if other: raise ValueError(...)`; L239 `self.read_whole: dict = {}`; L240 `self._tmp = tempfile.mkdtemp(prefix="stretch-", dir=scratch)`; L241 `_stretch_rows(self.rows_folder, trade_day, from_ns, to_ns, warm_ns, self._tmp, None if whole else part_rows)`; L242 `first = tape.stored_row_files(self._tmp, trade_day)[0]`; L243 `self.columns = [c for c in _names(first)]`; L244 `gate = tape.rows_for_calculations(self._tmp, trade_day, [RECEIVED])`; L245-246 `if whole: self._order = [(p, r) for p, (r,) in gate]`; L247-252 `else: import numpy as np; flat = array.array("q"); for p, (r,) in gate: flat.extend((p, r)); self._order = np.frombuffer(flat, dtype=np.int64).reshape(-1, 2)`; L253 `self.rows_in_stretch = int(sum(1 for _, r in self._order if from_ns <= r < to_ns))`; L254 `self.warm_ticks = len(self._order) - self.rows_in_stretch`; L255-258 `self.carried_in: dict = {}`, `self.documents = []`, `self.not_handed_columns: dict = {}`, `self.row_kinds: dict = {}`; L259-263 `try: self._plan() except BaseException: self.close(); raise`.
  - `close` L265-266 `shutil.rmtree(self._tmp, ignore_errors=True)`.
  - `_plan` L269-325 (sets `not_handed` L270, `kept_back`, `handed = ["rows"]` L270; L271 `self.left_unread = unread_afterwards(self.rows_folder)`; L272-275 the afterwards note; L276 `self._tick, self._fact = {}, {}`; L277-281 rows split and `self.kept_back["rows"]`, `self._row_columns`, `self.not_handed_columns["rows"]`; L282 `files = layer_files(self.rows_folder, self.trade_day)`; L283-285 `unknown = [...]; if unknown: raise ValueError(...)`; L286 `for layer, (kind, paths) in sorted(files.items()):`; L287-288 skip `rows`; L289-290 documents names; L291-297 the `wanted` test (ONLY_WHEN_ASKED layers handed only when asked: L292 `wanted = layer in self.asked_layers or layer in (self.only_layers or ())`; others L294 `wanted = self.only_layers is None or layer in self.only_layers`); L298-306 `not_handed` for document, picture, jsonl; L307-313 `try: names = _names(paths[0]); by_kind = ka.split(layer, names); entry = ka.placing_entry(layer) except ka.KnownAtError as e: self.not_handed[layer] = ...`; L314 `self.kept_back[layer] = {k: by_kind[k] for k in ("afterwards", "out") if by_kind[k]}`; L315-317 `if entry is None: self.not_handed[layer] = "every column is kept afterwards or out by the known-at table"; continue`; L318 `use = by_kind[entry["kind"]]`; L319 `self.not_handed_columns[layer] = [...]`; L320-322 `if entry["kind"] == "tick": key = entry["pos"]; self._tick[layer] = dict(paths=paths, key=key, columns=list(dict.fromkeys([key, *use])))`; L323-324 `else: self._fact[layer] = dict(layer=layer, paths=paths, entry=entry, columns=list(use))`; L325 `self.handed.append(layer)`).
  - `_per_tick_rows(spec, lo, hi)` L328-339 (L332 `for path in spec["paths"]:`; L333 `keys = pq.read_table(path, columns=[spec["key"]]).column(0)`; L334 `mask = pc.and_(pc.greater_equal(keys, lo), pc.less_equal(keys, hi))`; L335-336 skip if none; L337-338 `for row in pq.read_table(path, columns=spec["columns"]).filter(mask).to_pylist(): got.setdefault(row[spec["key"]], []).append(row)`; L339 `return got`).
  - `_fact_rows(spec)` L341-369 (L344 `entry = spec["entry"]`; L345 `tcols, later, pcols = ka.placing_columns(entry)`; L348 `need = ...`; L349 `for row in pq.read_table(path, columns=need).to_pylist():`; L350-365 the key build (see `_place`); L366 `out.sort(key=lambda x: x[0])`; L367-368 `if empty: self.not_handed[...] = f"no time on the row: {empty} rows"`; L369 `return out`).
  - `_known(entry, key, received, position)` L371-381 (see its block).
  - `_key_order(spec)` L384-400 (see its block).
  - `_fact_forward(spec)` L402-435 (L417 `for row in rows(keys):`; L418 `key = _place(layer, row, tcols, later, pcols)`; L422-424 `if last is not None and key < last: self.read_whole[layer] = "not in the order of its placing key"; return ((k, handed) for k, _, handed in self._fact_rows(spec))`; L425 `last = key`; L426-427 empties; L429-433 `def forward(): for row in rows(need): key = _place(...); if key is not None: yield key, {c: row[c] for c in spec["columns"]}`; L435 `return forward()`).
  - `__iter__` L438-439 `return self._iter_whole() if self.whole else self._iter_forward()`.
  - `_iter_forward` L441-490 (see its block).
  - `_iter_whole` L492-530 (L493 `ticks = [(p, r) for p, r in self._order]`; L494 `lo, hi = ticks[0][0], ticks[-1][0]`; L495 `per = {layer: self._per_tick_rows(spec, lo, hi) for layer, spec in self._tick.items()}`; L496 `facts = {layer: self._fact_rows(spec) for layer, spec in self._fact.items()}`; L497 `at = {layer: 0 for layer in facts}`; L502-530 the stream loop).
- READS: `tape.rows_for_calculations`, `tape.stored_row_files`, `_stretch_rows`, `layer_files`, `unread_afterwards`, `ka.split`, `ka.placing_entry`, `ka.placing_columns`, `_names`, the layer files named above.
- LATER THAN ITS OWN ROW: constructor L244-253: a whole pass of the gate over the whole stretch copy before the first tick is yielded (L244-252 builds `self._order` for every tick; L253 counts every stretch row). `_plan` L282-286: whole folder pass (see `layer_files`).
- KNOWN-AT WORD: docstring L222-225 "`rows_in_stretch` is the count of rows of the stretch as the gate gives them; `warm_ticks` the rows before it; `not_handed` {layer: reason} ... `kept_back` {layer: {kind: [columns]}} the columns the table keeps afterwards or out (never yielded)." L223-24 module docstring: "`Walk(..., whole=True)` is the walk as it was (everything read before the first tick), kept for the proof."

### _known
- MADE AT: L371-381; signature `_known(self, entry, key, received, position)`; no docstring.
- THE STATEMENTS: L372 `when, p = key`; L373-374 `if not entry["time"]: return p <= position          # the received time never goes back along the tape: the place alone says it`; L375-376 `if entry["kind"] in ("known", "moment"): return key <= (received, position)`; L377-378 `if entry["strict"]: return when < received`; L379-380 `if entry["pos"]: return key <= (received, position)`; L381 `return when <= received`.
- READS: `entry` fields `time`, `kind`, `strict`, `pos` (from `known_at`, the table, not read); `key`, `received`, `position`.
- LATER THAN ITS OWN ROW: none. It compares a fact's key with the tick being handed (`received`, `position`).
- KNOWN-AT WORD: L374 comment as quoted. Docstring lines 6-10 of the module (the placing rule, quoted in the Walk and in the placement section below).

### _key_order
- MADE AT: L384-400; docstring L385-386: "None when a per-tick layer's stored files, in part order, are in the order of its key; otherwise the reason it is read whole. The key column alone is read, a batch at a time."
- THE STATEMENTS: L388 `last = None`; L389 `for path in spec["paths"]:`; L390 `for batch in pq.ParquetFile(path).iter_batches(batch_size=self.batch_rows, columns=[spec["key"]]):`; L391-393 `col = batch.column(0); if col.null_count: col = col.filter(col.is_valid())`; L394 `keys = col.to_numpy(zero_copy_only=False)`; L395-396 `if not len(keys): continue`; L397-398 `if (last is not None and keys[0] < last) or (keys[1:] < keys[:-1]).any(): return f"not in the order of `{spec['key']}`"`; L399 `last = keys[-1]`; L400 `return None`.
- READS: the key column of every file of the per-tick layer, whole.
- LATER THAN ITS OWN ROW: L390-399 read the WHOLE key column of the layer (every batch, every file) before the first tick; L397 compares each key with the previous ones (earlier rows only).
- KNOWN-AT WORD: none said beyond the docstring above.

### _fact_forward
- MADE AT: L402-435; docstring L403-404: "(key, row handed) of a fact layer in key order, read a batch at a time where the file is in that order: the key columns are read through first (the order checked, the rows with no time counted and named)."
- THE STATEMENTS: L406 `layer = spec["layer"]`; L407 `tcols, later, pcols = ka.placing_columns(spec["entry"])`; L408 `keys = list(dict.fromkeys([*tcols, *later, *pcols]))`; L409 `need = list(dict.fromkeys([*keys, *spec["columns"]]))`; L411-414 `def rows(columns): for path in spec["paths"]: for batch in pq.ParquetFile(path).iter_batches(batch_size=self.batch_rows, columns=columns): yield from batch.select(columns).to_pylist()`; L416 `empty, last = 0, None`; L417-425 the key pass (see above); L426-427 empties; L429-433 the forward generator; L435 `return forward()`.
- READS: the placing columns (`ka.placing_columns`), the fact file's `spec["columns"]`.
- LATER THAN ITS OWN ROW: L417-425 is a WHOLE-FILE key pass before the first tick (the loop runs to its end before `forward()` is returned; L422-424 is the order check against the previous row). L429-433 then read the file again forward.
- KNOWN-AT WORD: L403-404 docstring as quoted above.

### __iter__ / walk
- MADE AT: L438-439 (`__iter__`); L533-534 `def walk(rows_folder, trade_day: dt.date, from_ns: int, to_ns: int, **kw) -> Walk: return Walk(rows_folder, trade_day, from_ns, to_ns, **kw)`.
- THE STATEMENTS: L439 `return self._iter_whole() if self.whole else self._iter_forward()`; L534 as above.
- READS: the Walk's state.
- LATER THAN ITS OWN ROW: see `_iter_forward` and `_iter_whole`.
- KNOWN-AT WORD: none said.

### _iter_forward (the walk, default)
- MADE AT: L441-490; `Walk._iter_forward(self)`; no docstring. (`Walk.__iter__` L438-439 calls it.)
- THE STATEMENTS that set what a consumer is handed:
  - L442 `order, width = self._order, self.window_ticks`; L443 `lo, hi = int(order[0, 0]), int(order[-1, 0])`; L444 `readers, held = {}, {}`.
  - L445-451 `for layer, spec in self._tick.items(): why = self._key_order(spec); if why is None: readers[layer] = _Forward(spec, self.batch_rows) else: self.read_whole[layer] = why; held[layer] = self._per_tick_rows(spec, lo, hi)`.
  - L452 `streams = {layer: self._fact_forward(spec) for layer, spec in self._fact.items()}`; L453 `ahead = {layer: next(items, None) for layer, items in streams.items()}`.
  - L454-456 `before: dict = {}`, `before_span = None`, `first_received = None`; L457 `per: dict = {}`; L458 `stream = tape.rows_for_calculations(self._tmp, self.trade_day, self.columns)`.
  - L459 `for n, (position, values) in enumerate(stream):`.
  - L460-462 `if not n % width: first, last = int(order[n, 0]), int(order[min(n + width, len(order)) - 1, 0]); per = {layer: readers[layer].window(first, last) if layer in readers else held[layer] for layer in self._tick}`.
  - L463 `row = {c: v for c, v in zip(self.columns, values) if self.row_kinds[c] in ka.IN_PACKET}`; L464 `received = row[RECEIVED]`; L465 `tick = Tick(position, received, row[EXCHANGE], self.from_ns <= received < self.to_ns, row)`.
  - L466-468 per-tick layers attached (position match).
  - L469-475 `for layer, items in streams.items(): entry = self._fact[layer]["entry"]; item = ahead[layer]; while item is not None and self._known(entry, item[0], received, position): tick.facts.append((layer, item[1])); item = next(items, None); ahead[layer] = item`.
  - L476-478 `handed_now` counts.
  - L479-484 `if not tick.in_stretch: ... before[layer] = ...; first_received ...; before_span = [first_received, received]`.
  - L485-489 `elif not self.carried_in: if not before: before, before_span = handed_now, [received, received]; tick.carried_in = dict(span=before_span, rows=dict(before)); self.carried_in = tick.carried_in`.
  - L490 `yield tick`.
- READS: `self._order` (the whole gate pass), `self.window_ticks` (WINDOW_TICKS 2,000 by default, L47), `self._tick` and `self._fact` (from `_plan`), `tape.rows_for_calculations` (L458), `self.row_kinds`, `ka.IN_PACKET`, `self._known`, `_Forward.window`, `_per_tick_rows` (L451), `_fact_forward` (L452).
- LATER THAN ITS OWN ROW: L461-462 read the per-tick rows of the whole window of ticks `n .. n+window_ticks-1` (`order[min(n + width, len(order)) - 1, 0]`, L461) before the tick at `n` is handed; rows of the later ticks in that window are in `per`, handed only when their tick comes (L466-468). L453 pulls the first fact row before the first tick; L472-475 the row next in key order (the first not yet known) is examined by `_known` at every tick, and it is handed only when known (it is later than the tick). L443 takes the trade-day's (stretch copy's) last tick position for the held whole reads at L451. L451 `held[layer] = self._per_tick_rows(spec, lo, hi)` reads the whole stretch for any layer whose key is out of order (L446-450).
- KNOWN-AT WORD: L462 and L466-468 have no comment. Docstring of the module L19-23: "THE WALK READS FORWARD IN PIECES ... the per-tick layers are read a window of `window_ticks` ticks at a time, and a layer of facts whose file is in the order of its key a batch of `batch_rows` rows at a time".
- FIRST TICK: L443-444 (lo/hi); L453 (first fact pulled); L456 (`first_received = None`); L479-484 (warm-up tick: `before` accumulates the facts handed before the stretch, `before_span = [first_received, received]`); L485-489 (the first in-stretch tick carries `before` (the warm-up's handed facts) or, when there is no warm-up, its own `handed_now` (L487); `span` and `rows` in `tick.carried_in`).
- LAST TICK: L443 `hi`; L461 `last` at the window's end; the walk has no separate last-tick statement; the record of the last tick is flushed with `None` in `run` (L807-808, see `run`).

### _iter_whole
- MADE AT: L492-530; `Walk._iter_whole(self)`; no docstring. Used only when `whole=True` (L439).
- THE STATEMENTS: L493-497 (see `_iter_whole` in Walk block); L501 `stream = tape.rows_for_calculations(self._tmp, self.trade_day, self.columns)`; L502 `for n, (position, values) in enumerate(stream):`; L503-505 row and `Tick(...)`; L506-508 `per_tick[layer] = by_pos[position]`; L509-515 `for layer, items in facts.items(): entry = ...; i = at[layer]; while i < len(items) and self._known(entry, items[i][0], received, position): tick.facts.append((layer, items[i][2])); i += 1; at[layer] = i`; L516-529 same as forward.
- READS: `_per_tick_rows` (L495) for all ticks; `_fact_rows` (L496) for all fact rows; the gate stream.
- LATER THAN ITS OWN ROW: L493 builds the list of all stretch ticks before the first tick; L495 reads every per-tick row of the whole stretch before the first tick; L496 `_fact_rows` reads and SORTS every fact row before the first tick (L366 `out.sort(key=lambda x: x[0])`).
- KNOWN-AT WORD: none said.

### _fact_rows (in Walk)
- MADE AT: L341-369; docstring L342 "The rows of a fact layer that can be known by the last tick, with their placing key, in key order."
- THE STATEMENTS: L344-347 (`entry`, `tcols, later, pcols = ka.placing_columns(entry)`, `out, empty = [], 0`, `for path in spec["paths"]:`); L348 `need = list(dict.fromkeys([*tcols, *later, *pcols, *spec["columns"]]))`; L349 `for row in pq.read_table(path, columns=need).to_pylist():`; L350-365 (key: `times`, `places`, `p`, `out.append(((p, p), row, {c: row[c] for c in spec["columns"]}))` at L362 when no time columns; `out.append(((when, -1 if p is None else p), row, {...}))` at L365 with `when = max(times + [row[c] for c in later if row[c] is not None])` at L364); L366 `out.sort(key=lambda x: x[0])`; L367-368 empties; L369 `return out`.
- READS: `tcols`, `later`, `pcols`, `spec["columns"]`; WHOLE fact file.
- LATER THAN ITS OWN ROW: L349 reads the whole file; L366 sorts every row of the file (a sort over the whole table) before any tick.
- KNOWN-AT WORD: L361 comment "# placed by its places on the tape alone: known at the tick of its later place".

### _per_tick_rows (in Walk)
- MADE AT: L328-339; no docstring. Called by L451 (layers whose key is out of order: whole read over lo..hi) and L495 (whole walk).
- THE STATEMENTS: see Walk block (L333-339).
- READS: key column whole (L333), the rows whose key lies in `[lo, hi]` (L334-337), columns `spec["columns"]`.
- LATER THAN ITS OWN ROW: L333-337 read the whole layer file for the stretch before the first tick.
- KNOWN-AT WORD: none said.

### walk's per-tick rows at one tick: order
- The per-tick rows at one tick are appended in file order and part order (L202-203 in `_Forward.window`; L337-338 in `_per_tick_rows`).
- Fact rows at one tick are handed in key order (L366 sort for `_fact_rows`; L422-425 order check and the forward stream of `_fact_forward`). Equal keys keep file order (sort stability; the forward stream does not reorder). Several fact layers at one tick are appended in the dict order of `self._fact` (L469 `for layer, items in streams.items()`), which follows `sorted(files.items())` at L286.

### _plan / layer placement, general rule (by layer)
- GENERAL RULE: L318-325: a layer is a per-tick layer when the table's entry kind is `tick` (L320-322: key = `entry["pos"]`; the layer's rows are handed at the tick whose tape position equals the row's key column value, L467). Any other entry kind is a fact layer (L323-324), handed by `_known` at the tick its placing key is known. Module docstring L6-10 names the kinds `tick`, `known`, `moment`, `end`. The column names of the placing rule are not in these lines: they come from `tools.kgraph.known_at` (`placing_entry` L310, `placing_columns` L345/L407, `split` L277/L309). THE TABLE IS NOT READ (see (F)).
- `rows` layer: L277 `by_kind = ka.split("rows", self.columns)`; L278 `self.row_kinds = {c: k for k, cols in by_kind.items() for c in cols}`; L280 `self._row_columns = [c for c in self.columns if self.row_kinds[c] in ka.IN_PACKET]`; L463 the row dict of every tick holds the columns whose kind is in `ka.IN_PACKET`. The rows layer's own tick is the tick (it is the stream). The known-at kind of each row column is not stated in lines 1-985 (in the other document, WHAT_THE_42 table, `best_bid`/`best_ask` are "known at received_time_ns", a pointer only, not a statement of this file).
- `stack-lines`, `stack-calls`, `stack-closes`: the names appear only at L44 `ONLY_WHEN_ASKED = ("stack-lines", "stack-calls", "stack-closes")`; L43 comment: "# the layers of the stacks: handed only to a run that asks for them, so a run that does not is what it was without them". Column for the tick is NOT named in lines 1-985; it is whatever `ka.placing_entry("stack-lines")` (etc.) returns (L310). Not read.
- Rows of a per-tick layer are handed where `position == row[key]`; rows of a fact layer where `_known` holds.

### _Forward/_iter placement of a fact row with no time or no place
- L354 comment: "# a row with no such time (or place) is never placed: counted and named, not silently skipped"; L367-368 and L426-427 `not_handed[f"{layer} (rows)"] = f"no time on the row: {n} rows"`.

### _place / placing constants
- L41 `POSITION, RECEIVED, EXCHANGE, EVENT = "position_on_tape", "received_time_ns", "exchange_time_ns", "exchange_event"`.
- L44-48: ONLY_WHEN_ASKED, NOT_ASKED = "not asked for by this run" (L45), PART_ROWS = 20_000 (L46, comment "rows of one part of the walk's own copy of the rows (what the gate holds at once)"), WINDOW_TICKS = 2_000 (L47, "ticks whose per-tick layer rows are held as Python rows at once"), BATCH_ROWS = 20_000 (L48, "rows of one batch read forward from a stored layer file").
- L66 AFTERWARDS = "afterwards".

### _iter / `run` (the consumer)
- MADE AT: L771-821 `run(walk, feeder, out_dir, *, pace=None, sleep=time.sleep, clock=time.monotonic_ns, first=None) -> dict`; docstring first line: "Walk the stretch, one tick at a time; write ticks.jsonl (one line per tick) and summary.json into `out_dir`."
- THE STATEMENTS: L776 `waits, pending, started, origin, n = [], None, None, None, 0`; L777 `began = time.monotonic_ns()`; L778 `with open(out_dir / "ticks.jsonl", "w") as sink:`; L779-784 `def flush(record, next_received): if next_received is not None: record["gap_ns"] = next_received - record["received"]; record["kept_up"] = "yes" if record["wall_ns"] < record["gap_ns"] else "no" else: record["kept_up"] = "no next tick"; sink.write(json.dumps(record, default=str) + "\n")`; L787 `steps = iter(walk)`; L788-806 loop: L790 `tick = next(steps, None)`; L791-792 `if tick is None or (tick.in_stretch and first is not None and n >= first): break`; L794-802 pace; L803 `n += tick.in_stretch`; L804-805 `if pending is not None: flush(pending, tick.received_ns)`; L806 `pending = feeder.tick(tick, started=fetched, excluded_ns=int(due))`; L807-808 `if pending is not None: flush(pending, None)`; L809-818 summary dict (includes L815 `entered_levels_missing_at_ticks_where_a_best_moved`, L816-817 fill counts, L817 `max_rss_kb`, L814 `line_differences_first=feeder.line_differences[:20]`); L819-820 writes summary.json and header.json; L821 `return summary`.
- READS: the walk's ticks, `feeder.tick`.
- LATER THAN ITS OWN ROW: L804-805 and L781-782: the record of tick n is written after tick n+1 is fetched; its `gap_ns` and `kept_up` use tick n+1's `received_time_ns` (a row LATER than the tick being filled). L790 fetches the next tick before the stop test at L791: when the stop happens, that tick is produced by the walk (its rows and facts are joined) but not handed to the feeder. L814 `line_differences_first=feeder.line_differences[:20]` is a cut of a list (first 20).
- FIRST AND LAST TICK: L804 (first tick has no pending record; `pending` is None); L807-808 and L784 (the last tick's record is written with `kept_up = "no next tick"`, no `gap_ns`).
- KNOWN-AT WORD: L771-773 docstring: "pace='tape': each stretch tick is released at its own received time measured from the first stretch tick's."

### Feeder (class; L723-768) and Feeder.tick (L734-768)
- MADE AT: `Feeder` L723; `__init__` L727-732 (`self.engine = load_engine(platform_dir)(trade_day, run_id)` L728; `self.maker = MessageMaker()` L729; `self.lines_compared = self.lines_differ = 0` L730; `self.line_differences = []` L731; `self.ticks = 0` L732). Docstring first line L724: "The platform's own Engine, fed one message per tick; one record per tick. No fill model, no fee, no slippage: an opened".
- `tick(self, tick: Tick, started=None, excluded_ns=0) -> dict` (L734-768), docstring L735-738 "Hand the engine the tick; return the record (its gap and `kept_up` are filled when the next tick arrives)."
- THE STATEMENTS: L739 `started = time.perf_counter_ns() if started is None else started`; L740 `engine_started = ...`; L741 `message = self.maker.make(tick.row)`; L742 `events = self.engine.tick(message)`; L743 `engine_ns = ...`; L744 `stored = (tick.per_tick.get("calc-research_columns") or [{}])[0]`; L745 `t = self.engine.last`; L746-751 `for name, column in LINES: if t is not None and column in stored: ... if differs(stored[column], t[name]): ... self.line_differences.append((tick.position, name, stored[column], t[name]))`; L752 `self.ticks += 1`; L753-765 `record = dict(n=self.ticks, position=tick.position, received=tick.received_ns, exchange=tick.exchange_ns, in_stretch=..., warm_up=..., handed=dict(row_columns=len(tick.row), per_tick={...}, fact_rows={...}, carried_in=tick.carried_in, question_bytes=question_bytes(tick)), said=..., events=[journal_event(e) for e in events], position_now=paper_position(self.engine), best_bid=tick.row["best_bid"], best_ask=tick.row["best_ask"], wall_ns=None, engine_ns=engine_ns, gap_ns=None, kept_up=None)`; L766 `json.dumps(record, default=str)`; L767 `record["wall_ns"] = max(...)`; L768 `return record`.
- READS: `tick.row`, `tick.per_tick["calc-research_columns"]` (the same tick), the engine's `last` (the engine's line for this tick: `exhaustion_20s` and `dipole_60s` compared at L746-749, `differs` L717-720 with TOLERANCE L670 = 1e-9).
- LATER THAN ITS OWN ROW: none found in `Feeder.tick` (all reads are the tick's own row, its per-tick rows at its position, and the engine's state after this tick). `gap_ns` and `kept_up` are written later by `run` (L781-784, L804-805).
- KNOWN-AT WORD: L735-738 docstring as quoted; L736-738 "`started` (perf_counter_ns) is when the walk began to read and join this tick's rows". L724-725: "No fill model, no fee, no slippage: an opened or closed idea is the engine's event with the row's best bid and best offer beside it, each on its own."

### MessageMaker (class; L586-643) and MessageMaker.make (L597-643)
- MADE AT: L586 class; docstring L587-588 "One stored row (the dict of its 408 columns) to the message dict of the platform. Keeps the one thing a row cannot say alone: the size filled so far in the exchange event for each order (the platform's `filled_in_event`)."; `__init__` L590-595; `make(self, row: dict) -> dict` L597-643 (no docstring).
- THE STATEMENTS of make (the message): L598 `action, oid, flags = row["action"], row["order_number"], row["flags"]`; L599 `side = row["side"]`; L600 `before, after = row["order_size_before"], row["order_size_after"]`; L601 `entry = row["first_entered_position"]`; L602-609 old/new order_change; L610-611 `if action == "A": new = (row["price"], after, side, entry)`; L612-613 `if row["what_happened"] == "not applied" and old and new is None: new = old`; L614-618 `order_side` and fill-side check; L619 `filled = self.filled.get(oid, 0)`; L620-621 `if action == "F": self.filled[oid] = filled + row["size"]`; L622-623 `if flags & F_LAST_BIT: self.filled = {}`; L624-625 `if row["best_bid_moved_to"] is not None or row["best_ask_moved_to"] is not None: self.entered_levels_missing += 1`; L626-641 `message = dict(cursor=self.cursor, source_sha256=row["raw_file_fingerprint"], record_index=None, raw=dict(ts_recv=row["received_time_ns"], ts_event=row["exchange_time_ns"], action=action, price=row["price"], side=side, size=row["size"], order_id=oid, flags=flags, sequence=row["sequence_number"]), period=row["row_label"], trade_day=row["trade_day"], in_session=True, position_on_tape=row["position_on_tape"], event_start_position=row["exchange_event"], order_change=dict(old=old, new=new, filled_in_event=filled), entered_levels={}, best_bid=row["best_bid"], best_ask=row["best_ask"])`; L642 `self.cursor += 1`; L643 `return message`.
- READS: the row's own columns only (listed); the state `self.filled`, `self.order_side`, `self.cursor` carried from EARLIER rows.
- LATER THAN ITS OWN ROW: none found. `self.filled` (L619-623) holds fills of the earlier rows of the exchange event; L622-623 clears it at the row whose flags carry F_LAST.
- KNOWN-AT WORD: FIELD_TABLE (L547-583) gives per message field the stored column and the platform reader; e.g. L549 `("raw.ts_recv", "received_time_ns", "inputs.at, engine.tick")`, L558 `("position_on_tape", "position_on_tape", "inputs.at")`, L564 `("in_session", "no stored column: every row the gate hands is a trade-day tick, so True", ...)`, L579-581 `entered_levels` "NO STORED COLUMN ... Handed as {} and counted per tick: CL01 and CL02 (claude_rules.py:209-226) need it".

### FIELD_TABLE, F_LAST_BIT, EVENT_KEYS, LINES, TOLERANCE, HEADER, MAX_WARM_NS_WITHOUT_GO (constants)
- L545 `F_LAST_BIT = 128          # databento F_LAST: the end of an exchange event (the row's `ends_exchange_event`)`; L547-583 FIELD_TABLE (tuple of (message field, where it comes from, who reads it)); L667-668 EVENT_KEYS; L669 `LINES = (("exhaustion", "exhaustion_20s"), ("dipole", "dipole_60s"))   # the two natural gas lines: inputs.py, stored columns`; L670 `TOLERANCE = 1e-9`; L673-685 HEADER (dict: rules, in_session, record_index, warm_up; L683-684 warm_up: "ticks marked warm_up are rows before the stretch that seat the rules' own state; they are in ticks.jsonl with what each rule said and are never counted as the stretch's."); L686 `MAX_WARM_NS_WITHOUT_GO = 60_000_000_000`.
- LATER THAN ITS OWN ROW: none (constants).

### load_engine
- MADE AT: L646-656; `load_engine(platform_dir)`; docstring first line: "The platform's own Engine class, imported by path from `platform_dir` (the folder that holds paper_platform/). The".
- THE STATEMENTS: L650 `path = str(Path(platform_dir).resolve())`; L651-652 `if not (Path(path) / "paper_platform" / "engine.py").exists(): raise FileNotFoundError(...)`; L653-654 `if path not in sys.path: sys.path.insert(0, path)`; L655 `from paper_platform.engine import Engine`; L656 `return Engine`.
- READS: `paper_platform/engine.py` (existence); the module import.
- LATER THAN ITS OWN ROW: none.
- KNOWN-AT WORD: none said.

### question_bytes
- MADE AT: L689-692; `question_bytes(tick: Tick) -> int`; docstring: "The bytes of what the tick hands over: the row whole, the per-tick column rows, the fact rows. Nothing is cut."
- THE STATEMENT: L691-692 `return len(json.dumps(dict(row=tick.row, per_tick=tick.per_tick, facts=tick.facts), default=str, separators=(",", ":")).encode())`.
- READS: tick.row, tick.per_tick, tick.facts.
- LATER THAN ITS OWN ROW: none.
- KNOWN-AT WORD: the docstring as quoted.

### journal_event
- MADE AT: L695-702; `journal_event(e: dict) -> dict`; docstring: "An engine event in the keys of the journal's signal row; whatever else the event carries goes under `details`."
- THE STATEMENTS: L697 `out = {k: e.get(k) for k in EVENT_KEYS if k != "kind"}`; L698 `out = {"kind": "signal", **out}`; L699-700 `if isinstance(out["reference"], tuple): out["reference"] = list(out["reference"])`; L701 `out["details"] = {k: v for k, v in e.items() if k not in EVENT_KEYS}`; L702 `return out`.
- READS: the engine's event dict.
- LATER THAN ITS OWN ROW: none.
- KNOWN-AT WORD: none said.

### paper_position
- MADE AT: L705-714; `paper_position(engine) -> list`; docstring: "The paper position as it stands: every idea the engine holds, with the tick and the bid and offer it was opened at."
- THE STATEMENTS: L707 `out = []`; L708 `for where, book in (("open", engine.open), ("unmonitored", engine.unmonitored)):`; L709 `for key, idea in book.items():`; L710 `q = idea.get("q") or {}`; L711-713 `out.append(dict(trade_id=key, rule=idea.get("rule"), side=idea.get("side"), held=where, opened_position=idea.get("opened_at"), opened_received=q.get("received"), opened_bid=q.get("bid"), opened_ask=q.get("ask")))`; L714 `return out`.
- READS: the engine's `open` and `unmonitored` books.
- LATER THAN ITS OWN ROW: none.
- KNOWN-AT WORD: none said.

### differs
- MADE AT: L717-720; `differs(stored, made) -> bool`; no docstring.
- THE STATEMENTS: L718-719 `if stored is None or made is None: return (stored is None) != (made is None)`; L720 `return abs(float(stored) - float(made)) > TOLERANCE`.
- READS: two numbers.
- LATER THAN ITS OWN ROW: none.
- KNOWN-AT WORD: none said.

### run
- See the block above (`run`).

### count_rows
- MADE AT: L827-829; `count_rows(rows_folder, trade_day: dt.date, from_ns: int, to_ns: int) -> int`; docstring: "The rows of the stretch as the gate gives them (received time in [from, to)); reads one column, no row is handed."
- THE STATEMENT: L829 `return sum(1 for _, (r,) in tape.rows_for_calculations(rows_folder, trade_day, [RECEIVED]) if from_ns <= r < to_ns)`.
- READS: the received column of the REAL rows folder (through the gate).
- LATER THAN ITS OWN ROW: a whole-stretch count (L829), before any tick; it is called by `main` at L966 only with `--expect-rows`.
- KNOWN-AT WORD: none said.

### end_of_first
- MADE AT: L832-835; `end_of_first(rows_folder, trade_day, from_ns, to_ns, n) -> int`; docstring: "The `to` that holds at most the first n rows of the stretch: the received time of the (n+1)th, or `to`."
- THE STATEMENTS: L834 `received = sorted(r for _, (r,) in tape.rows_for_calculations(rows_folder, trade_day, [RECEIVED]) if from_ns <= r < to_ns)`; L835 `return received[n] if len(received) > n else to_ns`.
- READS: the received column of the REAL rows folder, whole stretch.
- LATER THAN ITS OWN ROW: L834 SORTS the received times of the whole stretch before the walk (a sort over the whole table); L835 picks the (n+1)th, which is a row later than the first n (its received time becomes the `to` bound, L970 in `main`).
- KNOWN-AT WORD: docstring as quoted.

### resolve_warm
- MADE AT: L838-841; docstring: "The warm-up in nanoseconds: with the main session's go (`has_go`) the default is from the trade day's first row (None); without it (a check's go) 60 s."
- THE STATEMENT: L841 `return warm_ns if warm_ns is not None else (None if has_go else MAX_WARM_NS_WITHOUT_GO)`.
- READS: arguments.
- LATER THAN ITS OWN ROW: none. (None means the copy starts at the trade day's first row, see `_stretch_rows` L136.)
- KNOWN-AT WORD: docstring as quoted.

### GoRefused
- MADE AT: L844-845 `class GoRefused(Exception): pass`. Raised at L883, L888, L890, L912.
- LATER THAN ITS OWN ROW: none. KNOWN-AT WORD: none said.

### TEST_DAY
- MADE AT: L848 `TEST_DAY = dt.date(2023, 10, 18)          # the test's trade day: unseen until Greg says`.
- LATER THAN ITS OWN ROW: none.

### refuse_the_test_day
- MADE AT: L851-869; `refuse_the_test_day(trade_day) -> None`; docstring first line: "Trade day 2023-10-18 is refused by its PARSED date (WIRING_BUILD_PLAN C2), before the engine is loaded, a row is read,".
- THE STATEMENTS: L854-855 `day = None`; L856-865 parse by type (`dt.datetime` -> `.date()`, `dt.date`, `str` -> `dt.date.fromisoformat(trade_day.strip())`, `except ValueError: pass`); L866-867 `if day is None: raise SystemExit(...)`; L868-869 `if day == TEST_DAY: raise SystemExit(f"refused: trade day {TEST_DAY.isoformat()} is the test and unseen until Greg says: nothing is read, loaded or made for it")`.
- READS: the argument only.
- LATER THAN ITS OWN ROW: none.
- KNOWN-AT WORD: docstring as quoted.

### CHECK_ROWS, NEEDS_GO
- L872 `CHECK_ROWS = 50            # the most rows a check's go file is honoured for (WIRING_BUILD_PLAN C1)`; L873 `NEEDS_GO = ("without a go file every row is refused: a go file of the main session, on Greg's word, is needed (--go)")`.

### go_limits
- MADE AT: L876-892; `go_limits(path, go: dict) -> dict`; docstring: "What a go file the platform's `read_go` took (`go`: go_id, sha256, file) holds the run to, read by this program:".
- THE STATEMENTS: L881 `raw = Path(path).read_bytes()`; L882-883 `if hashlib.sha256(raw).hexdigest() != go["sha256"]: raise GoRefused(...)`; L884 `doc = json.loads(raw)`; L885 `a_check = " ".join(doc["given_by"].split()).casefold().startswith("a check")`; L886 `rows = doc.get("rows_at_most")`; L887-888 `if "rows_at_most" in doc and (type(rows) is not int or rows < 1): raise GoRefused(...)`; L889-891 `if a_check and (rows is None or rows > CHECK_ROWS): raise GoRefused(...)`; L892 `return dict(rows_at_most=rows, a_check=a_check)`.
- READS: the go file bytes and JSON keys `given_by`, `rows_at_most`.
- LATER THAN ITS OWN ROW: none.
- KNOWN-AT WORD: none said.

### rows_to_run
- MADE AT: L895-898; docstring: "The rows of the stretch a run stops at: the smaller of `--first` and the go's `rows_at_most`; None = the whole stretch."
- THE STATEMENTS: L897 `given = [n for n in (first, go["rows_at_most"]) if n is not None]`; L898 `return min(given) if given else None`.
- LATER THAN ITS OWN ROW: none.

### read_go_for
- MADE AT: L901-913; docstring: "The go file read by the platform's own `read_go` (paper_platform/answers.py:328) ...".
- THE STATEMENTS: L906 `load_engine(platform_dir)`; L907 `from paper_platform.answers import GoRefused as PlatformRefused, read_go`; L908-912 `try: go = read_go(path, "tools.decider.feed_rows", dict(trade_day=trade_day.isoformat(), stretch=dict(from_ns=from_ns, to_ns=to_ns), answers=False)) except PlatformRefused as e: raise GoRefused(str(e)) from None`; L913 `return dict(go, **go_limits(path, go))`.
- READS: the go file (`path`).
- LATER THAN ITS OWN ROW: none.
- KNOWN-AT WORD: docstring L903-905 "The keys it must hold: go_id, given_by, his_words, given_at, allows = {program: "tools.decider.feed_rows", trade_day: "YYYY-MM-DD", stretch: {from_ns: int, to_ns: int}, answers: true or false}."

### inside_git
- MADE AT: L916-921; `inside_git(path: Path) -> bool`; no docstring.
- THE STATEMENTS: L917 `p = Path(path)`; L918-919 `while not p.exists(): p = p.parent`; L920 `r = subprocess.run(["git", "-C", str(p), "rev-parse", "--is-inside-work-tree"], capture_output=True, text=True)`; L921 `return r.returncode == 0 and r.stdout.strip() == "true"`.
- LATER THAN ITS OWN ROW: none.

### main
- MADE AT: L924-981; `main(argv=None) -> int`; no docstring; the argparse `description` L928-930: "Hand the stored rows of one trade day to the platform's 32 rules one tick at a time and write one line of ticks.jsonl for every tick. WITHOUT --go it refuses every row: a go file of the main session, on Greg's word, is needed. Stored rows only: no tape file, no engine run of the platform's own, no model."
- THE STATEMENTS (in order): L949 `day = dt.date.fromisoformat(args.trade_day)`; L950 `refuse_the_test_day(day)`; L951-952 `if not args.go: a.error(NEEDS_GO)`; L953-956 `try: go = read_go_for(args.platform, args.go, day, args.from_ns, args.to_ns) except (GoRefused, FileNotFoundError) as e: a.error(str(e))`; L957-958 `--first` check; L959-960 warm-up check for a check's go; L961 `warm = resolve_warm(args.warm_ns, not go["a_check"])`; L962 `first = rows_to_run(args.first, go)`; L963-964 `if inside_git(Path(args.out)): a.error(...)`; L965-969 `if args.expect_rows is not None: counted = count_rows(args.rows, day, args.from_ns, args.to_ns); if counted != args.expect_rows: a.error(...); print(f"count proved before the start: {counted} rows in the stretch")`; L970 `to_ns = args.to_ns if first is None else end_of_first(args.rows, day, args.from_ns, args.to_ns, first)`; L971 `walk_ = Walk(args.rows, day, args.from_ns, to_ns, warm_ns=warm, scratch=args.scratch)`; L972-975 `try: summary = run(walk_, Feeder(args.platform, day), Path(args.out), pace=args.pace, first=first) finally: walk_.close()`; L976-978 summary.json rewrite with `go_id`, `go_file_sha256`, `go_rows_at_most`; L979-980 print; L981 `return 0`.
- READS: argv; the rows folder (`args.rows`), the go file, the platform folder, the out folder path.
- LATER THAN ITS OWN ROW: L966 counts the whole stretch before the start (when `--expect-rows`); L970 sorts the whole stretch's received times (through `end_of_first`) when `--first` is given.
- KNOWN-AT WORD: L944-946 help text: "rows before the stretch that seat the rules' own state. With the main session's go file the default is FROM THE TRADE DAY'S FIRST ROW; with a check's go file the default is 60 seconds and nothing above 60 seconds is accepted".

### Module-level and constants (`import hashlib`, `json`, `subprocess`, `time` at L662-665; `_NAME` L42; `POSITION` etc. L41; `PART_ROWS` L46; `WINDOW_TICKS` L47; `BATCH_ROWS` L48; `NOT_ASKED` L45; `AFTERWARDS` L66; `F_LAST_BIT` L545; `TEST_DAY` L848; `CHECK_ROWS` L872; `NEEDS_GO` L873)
- LATER THAN ITS OWN ROW: none.

### The walk's known-at placing rule as read here (by layer): where the rule is written
- The rule text is in this file's module docstring L3-13 (quoted in (C) Walk and below): "every layer of facts the known-at table places at a tick (kinds `known`, `moment`, `end`), each row ONCE, at the first tick it is known at: `known` and `moment` by (time, position) at or before the tick's (received time, position); `end` by its named end time (the later of two names when the entry names two), strictly before the tick's received nanosecond where the entry says `strict`, otherwise at or before (with the position breaking a tie when the entry has one)."
- The table itself is `tools.kgraph.known_at` (not read). None of lines 1-985 states the column names of the placing rule.

### Placing of the stack layers (the brief's four named layers)
- `rows`: see the general rule block above (L277-281, L463).
- `stack-lines`, `stack-calls`, `stack-closes`: see the block above (L43-44, L310, L318-325). Column that says the tick: not stated in lines 1-985.

(D) NAMED THINGS NOT FOUND in lines 1-985
- `stack-lines`, `stack-calls`, `stack-closes` as layer names: found only at L44 (tuple) and in the L43 comment; no column of any stack layer is named.
- `call_line`, `trade_line`, `origin_received_ns`, `tick_received_ns`, `close_received_ns`, `origin_position_on_tape`, `kind` (as a stack column), `way`, `line`, `is_a_flip`, `apart`, `apart_free`: not found.
- `Trader`, `_offer`, `read` (as a method of a trader), `stack_trader`, `stack_layers`, `fitting_walk`, `known_at` (module body), `placing_entry`/`placing_columns`/`split`/`IN_PACKET` bodies: not in lines 1-985 (called only; see (E)).
- `ends_exchange_event`: in a comment only (L545).
- `the table's kind 'end'`, `strict`, `pos`, `time`: named only in docstrings (L6-10) and in `_known` via `entry[...]` (L373-381).
- A statement that reads a stack-layer column: none found (no stack column is named in lines 1-985).
- Calls to `calc-research_columns` (L744) and `exhaustion_20s`/`dipole_60s` (L669): found; they are the per-tick layer and the engine comparison.

(E) OTHER PROGRAMS CALLED in the making of a named thing (module.function, calling line)
- `root.checks.need` : L90, L94 (`checks.need(...)`, `from root import checks`, L38).
- `root.tape.stored_row_files` : L133, L242.
- `root.tape.calculation_eligible` : L138.
- `root.tape.label` : L138 (`tape.label(x)[1]`).
- `root.tape.rows_for_calculations` : L244, L458, L459 (the stream call is at L459 in `_iter_forward`), L501, L829, L834 (the last two on the REAL rows folder).
- `tools.kgraph.known_at.split` : L277 (`ka.split("rows", ...)`), L309 (`ka.split(layer, names)`).
- `tools.kgraph.known_at.placing_entry` : L310.
- `tools.kgraph.known_at.placing_columns` : L345, L407.
- `tools.kgraph.known_at.IN_PACKET` (a name): L280, L281, L319, L463, L503.
- `tools.kgraph.known_at.KnownAtError` : L311.
- `paper_platform.engine.Engine` (imported) : L655 via `load_engine` (L646-656); constructed at L728; `Engine.tick` called at L742 (`self.engine.tick(message)`); `Engine.last` read at L745; `engine.open` and `engine.unmonitored` read at L708.
- `paper_platform.answers.read_go` and `paper_platform.answers.GoRefused` : L907 (import), L909 (`read_go(...)`).
- `tools.decider.feed_rows.MessageMaker.make` : L741 (`self.maker.make(tick.row)`).
- `question_bytes` : L759; `journal_event` : L761; `paper_position` : L762; `differs` : L749; `_stretch_rows` : L241; `_write_parts` : L153; `_place` : L418, L431; `_known` : L472, L512; `_key_order` : L446; `_Forward` : L448; `_fact_rows` : L424, L496; `_per_tick_rows` : L451, L495; `refuse_the_test_day` : L950; `resolve_warm` : L961; `rows_to_run` : L962; `read_go_for` : L954; `go_limits` : L913; `inside_git` : L963; `count_rows` : L966; `end_of_first` : L970; `Walk` : L971; `run` : L973; `Feeder` : L973; `Tick` : L465.
- External modules: `pyarrow` and `pyarrow.parquet` (`pq.ParquetFile`, `pq.read_table`, `pq.write_table`), `pyarrow.compute` (`pc`, L140, L334), `numpy` (L118, L200, L252), `tempfile`, `shutil`, `hashlib` (L882), `json`, `subprocess` (L920), `time` (L739, L777, L796), `resource` (L817), `array` (L247), `re` (L42).
- `checks`, `tape`, `ka` are the three imports at L38-39.

(F) GAPS
- `tools/kgraph/known_at.py` (the table, its `split`, `placing_entry`, `placing_columns`, `IN_PACKET`, `KnownAtError`): NOT opened (not in the byte copies folders the brief lists; not in lines 1-985). The column that says the tick for each layer (`rows`, `stack-lines`, `stack-calls`, `stack-closes`) is therefore NOT named. The kinds and their meaning are taken only from the docstring L6-10.
- `root/tape.py` (`stored_row_files`, `calculation_eligible`, `label`, `rows_for_calculations`): NOT read; the gate's own order and trade-day tests are not checked here.
- `root/checks.py` (`checks.need`): NOT read.
- `paper_platform/engine.py` (the `Engine` class, its `tick`, `last`, `open`, `unmonitored`) and `paper_platform/answers.py` (`read_go`, `GoRefused`): NOT read (outside the assigned lines).
- `paper_platform/feed.py` (the platform's own message builder, cited at L543 as `MboTape.apply (:61-:134)`): NOT read.
- No file was opened or read under `/home/user/Markets` or `/home/user/paper-trading-platform`.
- Nothing of trade day 2023-10-16 or 2023-10-18 was opened; the program's own refusal of 2023-10-18 is at L848-869.
- No program was run.
