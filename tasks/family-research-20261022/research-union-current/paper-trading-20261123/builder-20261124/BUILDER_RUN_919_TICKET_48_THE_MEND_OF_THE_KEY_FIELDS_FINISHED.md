# Builder run 919 (Sonnet), ticket 48: the mend of the key fields finished

Everything below this line is the agent's own report, word for word; nothing below it is the main session's.

## Hand-back 1 of 2

# Builder run 919 (Sonnet), ticket 48: the mend of the key fields is finished and committed locally, NOT pushed

**Answer**
- **Commit:** `37656c1319720c40e07cf9979c210c49213e2d29`, on branch `b919mend` in `/home/user/wt/b919`.
- **Checks:** the five layers files ran 132 passed, 0 failed, and no skips were reported. A collect-only run gives 132 tests in those files.
- **Over 4 GB:** the stack check's process peaked at 4,578 MB and I ran it under the research lock only, against the two-locks rule. Any rerun of it should take both locks.
- **Waiting on you:** reviewer 920's read, then your message to push.

## Check results

| File | Result | Wall | Peak of the largest process | Lock |
|---|---|---|---|---|
| test_research_layers.py | 55 passed in 9.80s | 10 s | 1,538 MB | both |
| test_research_layers_laid.py | 16 passed in 43.38s | 44 s | 1,575 MB | research |
| test_research_layers_guards.py | 7 passed in 63.15s | 64 s | 1,541 MB | both |
| test_research_layers_moves.py | 41 passed in 218.56s | 219 s | 3,677 MB | both |
| test_research_layers_stack.py | 13 passed in 420.45s | 421 s | 4,578 MB | research |

The outputs are in `/home/user/out/checks39/b919-{layers,laid,guards,moves,stack}.out`.

The new exact laid check was run before the code change and failed as expected: 1 key line listed against 15 in the schemas. The new stack check was not run before the change.

## What changed on top of builder 916's patch
- **Each key field has its own line.** This now holds for wide, book and MBO lines. The listing's `group` column says `wide`, `book` or `mbo`, and the names are `trade_side`, `book | trade_side` and `mbo | trade_side`.
- **One line per field per kind of line.** It is not one per book side, because a key field does not differ by side. `front_order_number` stays as it was, one line per side under group `book`.
- **The stacking lists them too.** Each `stack-readings-*.json` has a new list, `set_aside_keys_of_the_lines`, and the merge writes it into `stack-set-aside-<kind>-<job>.csv` under the rule "the key of the line". From reading the code, the patch as received would have dropped from that file the wide key columns that 1a96302 listed there.
- **Both checks are now exact.** The set of key-reason lines must equal the set read from the parquet schemas, with no duplicates. In the stack check this covers the JSON list, the merged CSV and the count.
- **The three direction readings** are exactly as the patch had them.

## For reviewer 920 to decide (I changed none of these)
1. **The START laying writes no listing of set-aside readings** (`--lay-group` and `--lay-merge`). Its key fields are not laid, but nothing in LAY lists them. That was already so at 1a96302. Point (a) may or may not cover it.
2. **`front_order_number` has no line in the stack's set-aside CSV.** It is left out before the names are made, as at 1a96302.
3. **The three direction readings have no check of their own.** Nothing asserts that each has its line in the DIRECTION set-aside list. The real-file check covers trade legs only, so the best-bid and best-ask names are not exercised.
4. **`SET_ASIDE_RULES` still names `move_number`, `move_kind` and the other keys.** No wide column reaches those patterns now; I left the rule in place.

## Command lines for the main session
None of these has been run. I did not measure their peak memory, so all take both locks. Run `df -h /home/user` first; ST-06 records the earlier STACK output as 3.8 GB.

The laying, nine group steps and then the merge:
```bash
cd /home/user/wt/b919
L="flock /home/user/tmp-pytest/heavy.lock flock /home/user/tmp-pytest/research.lock"
for d in 20231002 20231003 20231017; do
  for k in "run of the best bid" "run of the best ask" "trade leg"; do
    $L python3 -m tools.decider.research_layers_moves --lay-group --t1 /home/user/out/start/T1 --out /home/user/out/start/LAY --days $d --kinds "$k" || echo "FAILED lay $d $k"
  done
done
$L python3 -m tools.decider.research_layers_moves --lay-merge --groups /home/user/out/start/LAY --out /home/user/out/start/LAY
```

The stacking, 18 heavy steps and then 6 merges:
```bash
cd /home/user/wt/b919
L="flock /home/user/tmp-pytest/heavy.lock flock /home/user/tmp-pytest/research.lock"
for j in start direction; do
  for d in 20231002 20231003 20231017; do
    for k in "run of the best bid" "run of the best ask" "trade leg"; do
      $L python3 -m tools.decider.research_layers_stack --stack-heavy --t1 /home/user/out/start/T1 --out /home/user/out/start/STACK --days $d --kinds "$k" --job $j || echo "FAILED stack $j $d $k"
    done
  done
done
for j in start direction; do
  for k in "run of the best bid" "run of the best ask" "trade leg"; do
    $L python3 -m tools.decider.research_layers_stack --stack-merge --out /home/user/out/start/STACK --kinds "$k" --job $j || echo "FAILED merge $j $k"
  done
done
```

## git show --stat
```
commit 37656c1319720c40e07cf9979c210c49213e2d29
Author: Claude <noreply@anthropic.com>
Date:   Fri Dec 25 09:59:56 2026 +0000

    T6 stacking and laying: the key fields of every kind of line are never readings and each has its own line; the move's direction by another name set aside for DIRECTION; checks exact against the parquet schemas, five layers files 132 passed [skip ci]
    
    Co-Authored-By: Claude Fable 5.2 <noreply@anthropic.com>
    Claude-Session: https://claude.ai/code/session_017eY1WPiqPBmup6pbXd6qfx

 tests/agent_program/test_research_layers_laid.py  | 12 ++++++-
 tests/agent_program/test_research_layers_stack.py | 43 +++++++++++++++++++++++
 tools/decider/research_layers_laid.py             | 16 ++++++---
 tools/decider/research_layers_stack.py            | 15 ++++++--
 4 files changed, 79 insertions(+), 7 deletions(-)
```

## Full diff against 1a96302
The same diff is saved at `/home/user/out/checks39/b919-diff-against-1a96302.patch`.

```diff
diff --git a/tools/decider/research_layers_laid.py b/tools/decider/research_layers_laid.py
index db861aa..41f7ba1 100644
--- a/tools/decider/research_layers_laid.py
+++ b/tools/decider/research_layers_laid.py
@@ -28,7 +28,8 @@ the hour in Eastern, the settlement window) the cell's trades fall by their thir
 NOTHING IS DROPPED OR CALLED FAILED: a reading that shows no difference has its rows and the code 0; a reading constant on a whole trade day is listed in `research-layers-constants.csv` and
 counts as moving nothing there (its rows are still written, with `constant_on_days` in `research-layers-readings.csv`).
 A reading the same fact as another reading again (identical on every trade of every trade day) is named as that in `research-layers-readings.csv` (`same_fact_as`) and is not counted twice
-in the guards' counts (L3). A column that is an identifier and not a figure (`front_order_number`) is listed there with `not_laid`.
+in the guards' counts (L3). A column that is an identifier and not a figure (`front_order_number`) is listed there with `not_laid`, and so is every key field (`LINE_KEY_FIELDS`) of each of the three kinds of line, one line each,
+with the kind of line it stands in (`group`: wide, book or mbo).
 
     python3 -m tools.decider.research_layers_laid --rows-root /home/user/out/rows --layers <L1 folder> --out <a folder>
 """
@@ -59,6 +60,10 @@ LAID_MIN_TRADES = 15
 MEASURE_KEY = {"ticks": "third_by_ticks", "trades": "third_by_tape_trades", "seconds": "third"}
 KEYS = ("trade_day", "trade", "onset_position_on_tape", "tick_position_on_tape")
 NOT_FIGURES = ("front_order_number",)
+# THE KEY OF A LINE (what the lines of the moves file carry beside their figures to say WHICH move they belong to: `_key_extra` in research_layers_moves and the key of research_layers.lines_for): it names the move, it is NOT a reading of the
+# book, the MBO messages or the move's own columns. A key field laid as a reading would hand the move's own direction or kind in as a reading (for the job DIRECTION, the answer).
+LINE_KEY_FIELDS = KEYS + ("trade_side", "move", "move_kind", "move_direction", "move_number", "line_is_keyed_at")
+KEY_REASON = "the key of the line: it names the move, it is not a reading of the book, the messages or the move"
 AMOUNT_LABELS = ("low", "middle", "high", "none")
 MOVES = ("toward the shortest", "toward the longest")
 PAIRS = [(a, b) for a in DAYS for b in DAYS if a != b]
@@ -184,7 +189,8 @@ class Day:
         """{name: (kind, values)} with values over ALL trades (NaN / None where a trade has no line): amounts as float arrays, words as object arrays; and the names not laid."""
         out, aside = {}, {}
         for c in self.wide.columns:
-            if c in KEYS:
+            if c in LINE_KEY_FIELDS:
+                aside[c] = KEY_REASON
                 continue
             col = self.wide[c]
             if not _is_amount(col):
@@ -196,13 +202,15 @@ class Day:
                 v[self.row_of] = col.to_numpy(float)
                 out[c] = ("amount", _exact32(v))
         b = self.book
+        for kind_of_line, frame in (("book", b), ("mbo", self.mbo)):          # the key fields of the book and MBO lines: each its own line (the wide line's are named above, by their column)
+            aside.update({f"{kind_of_line} | {c}": KEY_REASON for c in frame.columns if c in LINE_KEY_FIELDS})
         rows = np.array([self.pos[int(t)] for t in b["trade"]])
         lv_all = b["level"].to_numpy()
         for side in ("B", "A"):
             sel = (b["side"] == side).to_numpy()
             r, lv = rows[sel], lv_all[sel]
             nl = int(lv.max()) + 1
-            for field in [c for c in b.columns if c not in KEYS + ("side", "level", "trade_side")]:
+            for field in [c for c in b.columns if c not in LINE_KEY_FIELDS + ("side", "level")]:
                 if field in NOT_FIGURES:
                     aside[f"book | {side} | level n | {field}"] = "an identifier, not a figure"
                     continue
@@ -651,7 +659,7 @@ def readings_listing(R, days, out):
                          what_it_is_kind="stands once for the trade day" if stands_once else "changes inside the trade day or is the clock and the calendar",
                          constant_on_days=" ".join(R.constant[n]), same_fact_as=R.same_fact_as.get(n, ""), not_laid=""))
     for n, why in sorted(R.aside.items()):
-        rows.append(dict(reading_number=-1, reading=n, kind="", group="book", what_it_is_kind="", constant_on_days="", same_fact_as="", not_laid=why))
+        rows.append(dict(reading_number=-1, reading=n, kind="", group="book" if n.startswith("book |") else "mbo" if n.startswith("mbo |") else "wide", what_it_is_kind="", constant_on_days="", same_fact_as="", not_laid=why))
     with open(out / "research-layers-readings.csv", "w", newline="") as fh:
         w = csv.DictWriter(fh, list(rows[0]), lineterminator="\n")
         w.writeheader()
diff --git a/tools/decider/research_layers_stack.py b/tools/decider/research_layers_stack.py
index b9ca498..5b46e42 100644
--- a/tools/decider/research_layers_stack.py
+++ b/tools/decider/research_layers_stack.py
@@ -86,6 +86,13 @@ SET_ASIDE_RULES = (
      ("move_number", "move_kind", "move_direction", "move |", "line_is_keyed_at", "trade_day"), ("__first_trade_leg", "__last_trade_leg"), None),
 )
 DIRECTION_RULE = "the direction job leaves out a reading said own or other against the move's direction"
+KEY_LINE_RULE = "the key of the line"
+# FOUND BY A CHECK ON THE REAL FILES (trade legs, runs of the best bid and of the best ask, the three trade days): a laid reading every value of which holds moves of ONE direction only, on every trade day, is the move's direction by another
+# name. For the job DIRECTION it is the answer handed in as a reading: set aside by this rule. (The key fields of the lines are not readings at all: research_layers_laid.LINE_KEY_FIELDS.) No word reading is the move's KIND by another name (checked
+# across the three kinds on a trade day).
+DIRECTION_BY_ANOTHER_NAME_RULE = "the move's own direction by another name: every value of the reading holds moves of one direction only, on every trade day (the answer of the DIRECTION job handed in as a reading)"
+DIRECTION_BY_ANOTHER_NAME = {"run of the best bid": ("calc-quote_runs.bid_run_direction | at the tick",), "run of the best ask": ("calc-quote_runs.ask_run_direction | at the tick",),
+                             "trade leg": ("prebirth | the trade leg under way at the tick before | direction in the tape's words",)}
 BASE_SPECS = (("the larger size at the best quote at the tick before the first step", "@size_state"),
               ("the 20-second line's side at the tick before the first step", f"prebirth | exhaustion 20s | {lm.TICK_LABEL} | side"),
               ("the 60-second dipole's side at the tick before the first step", f"prebirth | dipole 60s | {lm.TICK_LABEL} | side"),
@@ -279,6 +286,9 @@ def stack_heavy(layers, out, day, kind, job="start", bases="named", slides=3, pa
         if aside[n] is None and job == "direction" and raw_cls[n][0].startswith("needs the move's direction"):
             aside[n] = "said own or other against the move's direction: the result of the DIRECTION job is that direction (its tape-words column is read instead)"
             rule_of[n] = DIRECTION_RULE
+        if aside[n] is None and job == "direction" and n in DIRECTION_BY_ANOTHER_NAME.get(kind, ()):
+            aside[n] = DIRECTION_BY_ANOTHER_NAME_RULE
+            rule_of[n] = "the move's own direction by another name"
     kept = [i for i, n in enumerate(names) if aside[n] is None]
     Ck = C[:, kept]
     del C
@@ -373,10 +383,11 @@ def stack_heavy(layers, out, day, kind, job="start", bases="named", slides=3, pa
                 base_class=bclass, slides=slides,
                 readings=[dict(number=i, reading=n, kind="word" if n in word_set else "amount", reading_class=cls[n][0], raw_class=raw_cls[n][0], class_note=cls[n][1], constant_on_this_day=day in R.constant.get(n, [])) for i, n in enumerate(nk)],
                 set_aside=[dict(reading=n, rule=rule_of[n], why=aside[n]) for n in names if aside[n]],
+                set_aside_keys_of_the_lines=[dict(reading=n, rule=KEY_LINE_RULE, why=why) for n, why in sorted(R.aside.items()) if why == lay.KEY_REASON],          # never a reading: listed, not among `names`
                 classes_of_readings_not_known_at_the_tick=sorted({c[0] for c in cls.values() if c[0] != "known at the tick before the first step"}))
     (out / f"stack-readings-{tag}.json").write_text(json.dumps(meta))
     by_rule = collections.Counter(rule_of[n] for n in names if aside[n])
-    lines = dict(cells=n_cells, exceptions=len(exc_rows), slid_counts=len(slid_rows), readings_laid=len(nk), readings_set_aside=sum(by_rule.values()), set_aside_by_rule=dict(by_rule), moves=int(D.N))
+    lines = dict(cells=n_cells, exceptions=len(exc_rows), slid_counts=len(slid_rows), readings_laid=len(nk), readings_set_aside=sum(by_rule.values()), set_aside_by_rule=dict(by_rule), moves=int(D.N), key_fields_of_the_lines_set_aside=sum(1 for v in R.aside.values() if v == lay.KEY_REASON))
     peak = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1024
     del D, R, Ck
     gc.collect()
@@ -570,7 +581,7 @@ def merge(out, kind, job="start", days=DAYS, laid=None):
                     w_exc.write_table(pa.table(cols_, schema=sch))
     w_exc.close()
     _w_csv(folder / f"stack-still-unexplained-{k_}-{job}.csv", csv_fields, unexplained)
-    set_aside = sorted({(d, s["reading"], s.get("rule", ""), s["why"]) for d in days for m in meta[d] for s in m["set_aside"]})
+    set_aside = sorted({(d, s["reading"], s.get("rule", ""), s["why"]) for d in days for m in meta[d] for s in m["set_aside"] + m["set_aside_keys_of_the_lines"]})
     _w_csv(folder / f"stack-set-aside-{k_}-{job}.csv", ("trade_day", "reading", "rule", "why"), set_aside)
     by_rule = {d: dict(collections.Counter(x[2] for x in set_aside if x[0] == d)) for d in days}
     return dict(cells=n_cells, readings=len(qual_rows), qualifying=sum(1 for r in qual_rows if r[6]), own_fact=own_n, constant=const_n, exceptions=n_exc_all, unexplained=len(unexplained),
diff --git a/tests/agent_program/test_research_layers_laid.py b/tests/agent_program/test_research_layers_laid.py
index 4f4ba56..3e455e6 100644
--- a/tests/agent_program/test_research_layers_laid.py
+++ b/tests/agent_program/test_research_layers_laid.py
@@ -88,7 +88,17 @@ def test_run_writes_every_table_and_the_lines_follow_from_the_readings(laid):
     assert (out / "research-layers-laid-READ-FIRST.txt").exists() and Rw > 50 and Ra > 10000
     listing = pd.read_csv(out / "research-layers-readings.csv")
     assert (listing.reading_number >= 0).sum() == Ra + Rw
-    assert listing[listing.reading_number < 0].not_laid.eq("an identifier, not a figure").all()
+    not_laid = listing[listing.reading_number < 0].not_laid
+    assert not_laid.isin(["an identifier, not a figure", lay.KEY_REASON]).all()          # each set aside by a named reason
+    assert (not_laid == "an identifier, not a figure").sum() >= 1          # the order number
+    # EVERY key field of every one of the three kinds of line has its own line, with the kind of line it stands in: exactly what a plain read of the fixture's parquet schemas gives
+    want = set()
+    for d in DAYS:
+        for kind, prefix, tail in (("wide", "", ""), ("book", "book | ", "-book"), ("mbo", "mbo | ", "-mbo")):
+            want |= {(kind, prefix + c) for c in pq.read_schema(folder / f"research-layers-{d}{tail}.parquet").names if c in lay.LINE_KEY_FIELDS}
+    keyed = listing[(listing.reading_number < 0) & (listing.not_laid == lay.KEY_REASON)]
+    assert len(keyed) == len(want) and set(zip(keyed.group, keyed.reading)) == want
+    assert {k for k, _n in want} == {"wide", "book", "mbo"}
 
 
 def test_each_cell_and_reading_counts_the_trades_with_a_line_and_none_is_left_out(laid):
diff --git a/tests/agent_program/test_research_layers_stack.py b/tests/agent_program/test_research_layers_stack.py
index cf85092..f9ace14 100644
--- a/tests/agent_program/test_research_layers_stack.py
+++ b/tests/agent_program/test_research_layers_stack.py
@@ -320,3 +320,46 @@ def test_a_place_or_an_identifier_is_set_aside_and_an_age_a_duration_a_size_a_co
         if PLACE_OR_IDENTIFIER.search(f) and f not in lay.KEYS + ("tick_position_on_tape", "onset_position_on_tape"):
             assert f in lay.NOT_FIGURES, f                                   # the laying's own list of identifiers: front_order_number
     assert st.set_aside_rule("tick_is_trade_day_row") is None and "tick_is_trade_day_row" in wide     # a flag: laid (constant on the trade days, so the constant-reading guard names it)
+
+
+def test_no_key_field_of_a_line_is_a_reading_and_no_laid_reading_is_the_moves_direction_by_another_name(stacked):
+    layers, out, ran = stacked
+    for job in ("start", "direction"):
+        for d in DAYS:
+            meta = _readings_json(out, job, d)
+            assert not [r["reading"] for r in meta["readings"] if re.search(r"\| (move|move_direction|move_kind|move_number|trade_side|trade)$|^(move|move_kind|move_direction|move_number|trade_side)$", r["reading"])]
+            # EVERY key field of the START run's three kinds of line has its own line: exactly what a plain read of the parquet schemas gives
+            want = set()
+            for kind_of_line, prefix, tail in (("wide", "", ""), ("book", "book | ", "-book"), ("mbo", "mbo | ", "-mbo")):
+                files = sorted(layers.glob(f"research-layers-moves-{d}{tail}-part*.parquet"))
+                assert files
+                want |= {prefix + c for f in files for c in pq.read_schema(f).names if c in lay.LINE_KEY_FIELDS}
+                assert any(n.startswith(prefix) for n in want)
+            keyed = meta["set_aside_keys_of_the_lines"]
+            assert len(keyed) == len(want) and {s["reading"] for s in keyed} == want and {s["why"] for s in keyed} == {lay.KEY_REASON}
+            assert ran[(job, d)]["lines"]["key_fields_of_the_lines_set_aside"] == len(want)
+            with open(out / "afterwards" / "stack" / f"stack-set-aside-trade_leg-{job}.csv") as fh:
+                listed = [r for r in csv.DictReader(fh) if r["trade_day"] == d and r["why"] == lay.KEY_REASON]
+            assert len(listed) == len(want) and {r["reading"] for r in listed} == want
+    t1 = Path("/home/user/out/start/T1")
+    if not (t1 / "research-layers-moves-20231002-part000.parquet").exists():
+        pytest.skip("the real T1 files are not on this machine")
+    # on the real files (all the moves of the kind on each of the three trade days): a reading whose every value holds moves of one direction only, on every trade day
+    per = {}
+    for d in DAYS:
+        D, R = st.load(t1, d, KIND)
+        C, names, ks = st.code_matrix(R, D, "direction")
+        up = np.asarray(D.direction).astype(str) == "up"
+        found = set()
+        for j, n in enumerate(names):
+            if st.set_aside_rule(n):
+                continue
+            col = C[:, j].astype(np.int64)
+            cu, cd = np.bincount(col[up], minlength=int(ks[j])), np.bincount(col[~up], minlength=int(ks[j]))
+            if (cu + cd > 0).sum() > 1 and not ((cu > 0) & (cd > 0)).any():
+                found.add(n)
+        per[d] = found
+        del D, R, C
+    every_day = set.intersection(*per.values())
+    assert every_day <= set(st.DIRECTION_BY_ANOTHER_NAME[KIND]), sorted(every_day)        # any found is named by the rule: the check lists it
+    assert not any(st.set_aside_rule(n) is None and n not in st.DIRECTION_BY_ANOTHER_NAME[KIND] for n in every_day)
```

## Tool calls and limits
- **By name:** Read 7, Bash 19, Grep 1, for 27 before this hand-back. One Bash call's two check runs did not start, because `/usr/bin/time` is not on the machine; I ran them again with a small wrapper.
- **Limits:** tool calls are under 130. I cannot measure my own token total. I did not open the limits file again after your message.
- **Working copy:** `/home/user/wt/b919` is kept for the push. I wrote nothing into `/home/user/markets-data`, `/home/user/Markets` or the platform, and I started no sub-agents.

I stay on ticket 48.

## Hand-back 2 of 2

# Builder run 919, ticket 48: reviewer 920's four points are mended and committed locally, NOT pushed

**Answer**
- **Commit:** `e35d36bbdf4eb43183ef616121ff8b04068e07e4`. It sits on merge commit `adb5c57`, which joins your `08f0ecf` (CLAUDE.md only) to `37656c1`. Your later push will be a fast-forward.
- **Checks:** the three touched files all pass.

| File | Result | Wall | Peak of the largest process | Lock |
|---|---|---|---|---|
| test_research_layers_laid.py | 16 passed in 43.22s | 44 s | 1,575 MB | research |
| test_research_layers_moves.py | 41 passed in 168.45s | 169 s | 3,692 MB | research |
| test_research_layers_stack.py | 15 passed in 548.70s | 549 s | 4,711 MB | both |

- **Not run, as you said:** the layers and guards files. The guards program imports `research_layers_laid`, which changed, so tell me if you want that one run.
- **Outputs:** `/home/user/out/checks39/b919b-{laid,moves,stack}.out`.

## The four points
- **A, the two run distances.** Both are now set aside for DIRECTION only and stay laid for START. The rule's text says "every value, or the sign of every amount". It also says the value is the run before, so the other way: known at the tick and true by construction.
- **B, the hump sentence.** Both `hump under way ... how it was decided` columns are set aside under the rule "an identifier inside a sentence". I did this in `research_layers_laid`, not only in the stacking, so **the START laying no longer lays them either**. `yes or no`, `side` and `hump before ... how it was decided` stay readings.
- **C, the laying's listing.** `--lay-group` writes `<kind>-<day>-set-aside.json`, and `--lay-merge` writes `research-layers-start-set-aside.csv`. The one-call `--lay-start` writes the same csv, so the two ways stay equal.
- **D, the stack's listing.** A new list, `set_aside_not_readings`, holds everything in `R.aside` that is not a key field, so `front_order_number` now has its line in the set-aside csv. The key-field list and its count are unchanged.

## What the new checks assert
- **DIRECTION names:** for all three kinds on 2023-10-02, each name is set aside for DIRECTION and laid for START. The other quote's run distance stays laid.
- **Real files:** on all three kinds, the columns that sort up from down on all three trade days are **exactly** the named ones. It reads values, thirds and the sign of amounts, and passes in 124 s with a 455 MB peak.
- **Its limit:** this real-file check reads the wide and hump-whole-life columns only, not the book or MBO lines. Reviewer 920's own scan covered those.
- **Listings:** the set-aside lines equal the key fields from the schemas, plus `front_order_number` on both sides, plus the two sentences.

The new checks for this round were not run failing before the code change.

## Two things that went wrong on my side
- **The new real-file check was too slow twice.** My first run ran past the 540-second timeout I gave it. I stopped the second by its process id once I saw that it re-read each file's schema for every column. Both faults were in the check, not in the program.
- **Co-author line:** this commit says `Claude Sonnet 5.6`, the model that wrote it, following the harness's attribution rule. `37656c1` says `Claude Fable 5.2`, as the brief asked; I did not rewrite it because reviewer 920 has read that commit.

## For the run
- **Command lines:** unchanged from my first hand-back.
- **Stacking folder:** make it in an empty one, as reviewer 920 says. The merge needs the new JSON lists and stops on older files.
- **Bases file:** use only one written by the new merge for a third piece.
- **Not done, listed by reviewer 920 as "may follow":** the laying's DIRECTION table still lays the direction-by-another-name readings with no mark. `messages_with_no_size` and the dropped hump-whole-life key columns still have no line.

## Diff
The full diff of this commit (5 files, 141 insertions, 11 deletions) is at `/home/user/out/checks39/b919b-diff-against-37656c1.patch`. It leaves out only the merged CLAUDE.md change.

**Tool calls since your message:** Bash 16 and Read 1, so 44 in all before this hand-back. I wrote nothing outside `/home/user/wt/b919`, `/home/user/out/checks39` and my scratch and test folders.
