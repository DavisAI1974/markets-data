# Scout run 388 (Haiku): ticket 48, what a natural gas figure would be measured from

Everything below this line is the agent's own report, word for word; nothing below it is the main session's.

## Hand-back 1 of 1

# Scout run 388 (Haiku): ticket 48, what a natural gas figure would be measured from

Tool calls: 26 (Read 11, Grep 14, Glob 1). Limit 35, not reached. No .parquet opened, nothing written or run.

1. STORED LINES. No MANIFEST.json entry names crypto-ng-tick in /home/user/markets-data or /home/user/rec/markets-data (Grep "crypto-ng-tick" glob MANIFEST.json, and the 2023 day-name pattern: no matches). The stored-line receipts are per daily branch: `crypto-ng-tick/CRYPTO-NG-TICK-<day>.json` on `root-rows-<day>` (strategy-20261123-claude/EVIDENCE.md:12; ACCESS_RECORD.md:25). Filenames use 20231002 style, not 2023-10-02. Writer: /home/user/Markets/root/crypto_ng_tick.py:431-432 (`save(out, f'crypto-ng-tick-line-20s-{day}.parquet', ...)`, `...lean-60s-{day}...`), `save` at :221, `LINE_COLUMNS` at :94 (column names NOT read). Reads: /home/user/Markets/crypto_ng/tick.py `reads(received, is_buy, size, span_ns, until_ns)` (:77) returns dict keys moment, trade, left, bought, sold (int64 arrays; time = `moment`, nanoseconds; `trade` = place among sided trades, NONE=-1). `line(bought, sold)` (:115) returns (array, empty-mask). `recount` (:125). `turns` (:136), `trades` (:160). Also root/leg_renders.py:73 and root/info_measure.py:63 name the same two files.

2. TAPE GATES, /home/user/Markets/root/tape.py. `for_calculations(week, built=BUILT_TRADE_DAYS)` (:209) yields (file index, record index, record) for eligible ticks; uses record['ts_event'] (:213). `rows_for_calculations(rows_folder, trade_day, columns, built=...)` (:229) yields (position, tuple of `columns`), positions from `position_on_tape`, time from `exchange_time_ns` (ROW_POSITION/ROW_EXCHANGE_TIME, :218). `calculation_eligible(exchange_ns, built)` (:201): tag == TRADE_DAY and day in the four days. Record field list is vendor-defined (`record_fields()` :43). Received-nanosecond, price, aggressor side, best bid/offer field names are NOT named in tape.py; they are passed in by the calling module.

3. CALCULATION MODULES, /home/user/Markets/root/calcs/ (17 .py + __init__.py); first docstring line:
- __init__.py:1 "ROOT part 2: the calculations added on top of the foundation, one file each."
- book_totals.py:1 running totals of resting orders (Step 2, piece C)
- chain_peaks.py:1 what each peak did, on one line
- flow_peak.py:1 the signed trade flow at every tick, and every exhaustion peak (Step 1)
- in_play.py:1 what is in play at a tick
- leg_peaks.py:1 the trade legs beside the peaks
- move_steps.py:1 "every step of every move in price, with what was in play at that tick."
- open_stories.py:1 the state at each tick (piece B)
- outside_changes.py:1 what was in play when an outside figure changed (addition O)
- peak_links.py:1 how each peak stands to the peaks around it
- peak_story.py:1 what each peak did before and after
- quote_peaks.py:1 the peaks in play at every turn of a run of the quote
- quote_runs.py:1 "the runs of the best bid and of the best ask"
- refills.py:1 orders traded against with size put back
- resting.py:1 resting orders through a peak, a run of the quote and a trade leg
- sweeps.py:1 every trade event, and moments the quote touches or crosses
- together.py:1 orders that act together
- turn_peaks.py:1 the peak with no window, and peaks against the turns
Reads a stored line at a tick: NONE (grep of calcs for crypto-ng-tick/line-20s/lean-60s/.parquet: no match). Price-step or run-of-steps modules: move_steps.py, quote_runs.py (and turn_peaks.py via Q). Registration: part2.py:29-37 (imports; `CALCS` dict), `LAID_OUT` :38-57; `run()` part2.py:126-180; `stream()` :69 (READS → rows gate, else tape gate). Output: `calc-{name}-{day}-part###.parquet` (part2.py:152, write() :115-123); tables :161; receipt `CALC-{name}-{day}.json` at part2.py:179 with per-file sha256. No MANIFEST entry is written by part2.py. CLI: /home/user/Markets/root/run.py:48 (choices = part2.CALCS).

4. LEAKAGE GATE, /home/user/Markets/odcore/leakage.py:23: `assert_no_leakage(signal_at, ts, p, bv, sv, idxs, reps=3, seed=0)`. Caller gives signal_at(i, ts, p, bv, sv) (value as of i), the arrays ts, p, bv, sv and indices idxs. Returns (passed: bool, fails: list of (i, v_clean, v_corrupt)); it permutes data after i and requires the value unchanged. Real call sites outside odcore/: /home/user/Markets/research/kalshi/lag_join.py:354; research/kalshi/release_book_signal.py:371; also event_move_baseline.py:716, level_hit_dataset.py:300, release_signal_history.py:237. None in root/ or root/calcs/.

5. THE RULES' WORDS, /home/user/rec/markets-data/tasks/family-research-20261022/research-union-current/strategy-20261123-claude/VERSIONS.md (defs repeat at 379+):
- Lines 28-60 ("What holds for all fifteen"): :30 "A rule decides at the tick that carries the exchange's own end-of-event mark"; :50-51 "THE TWO LINES ... Only: above zero, below zero, at zero, empty."; :58 "its 'first step back' is the tick it ends"; :59 "BUY and SELL are the side of the paper trade." No line defines "a step" itself; :57 says "A 'run' is a run of the best bid or the best offer as `quote_runs` follows it".
- CL01 heading :61 (v2): :63 "WHEN: a move is deciding whether to take another step."; :64 "TRIGGER: a run of the best offer UP takes its second step..."; :68 "SIDE: BUY for the best offer up. SELL for the best bid down."; second-step frequency: :396-401 "NOT YET COUNTED: how many of the third steps..."; :383 "the second step is the fact `new furthest price` with `moves` 2".
- CL03 heading :89: :91 "WHEN: the first step of a move."; :92 "TRIGGER: the best offer steps UP (a run starts) because the order whose leaving moved it was FILLED..."; :95 "SIDE: BUY for the best offer up. SELL for the best bid down."; frequency :455 "most runs end at one step (the paper's finding 1)"; :461 "first steps made by a fill take a second step ... no more often than ... a cancel."
- CL06 heading :132: :134 "...has stepped up. It begins at the tick the second of the two steps."; :140 "SIDE: BUY when both stepped up. SELL when both stepped down."
- CL10 heading :188: :191 "TRIGGER: a run of the quote (either quote, either way) takes its second step while the dipole line stands..."; :195 "SIDE: BUY for a run up. SELL for a run down. (With the price.)"
- CL11 heading :202: :207 "SIDE: SELL for a run up. BUY for a run down. (Against the price...)"; :212 "BEHIND IT: ... runs with the dipole against them took a second step" (partial).
- CL13 heading :229: :234 "SIDE: BUY when a buyer paid up. SELL when a seller did."; step count not in the 160-char lines read.
- CL15 heading :255: :258 "TRIGGER: a run of the quote ... made two steps or more and ended; the run back made ONE step"; :262 "SIDE: the ORIGINAL direction"; frequency :267 "The first step back of a run is one tick nearly every time".
- CL16 heading :270 (v1): :279 "TRIGGER: a print with no side whose own quote shows a step..."; :282 "SIDE: with the step."; :287 "what followed such a step has not been counted anywhere."
(CL01/03/06/10/11/13/15/16 also have full sections at :379, :436, :527, :633, :657, :705, :762.)

6. COUNTS ALREADY WRITTEN.
- strategy-20261123-claude/EVIDENCE_COUNTS.md:1-14: "Copied by script from the receipt `research-threads/RESEARCH-THREADS-<trade day>.json`"; four columns Oct 2 | Oct 3 | Oct 17 | Oct 18 (rows 8-13 hashes). Lines 19-21 and 27-29: hump trade counts; 35-127: steps-in-all counts per run/leg; 335-372 and 378-412: step counts by gave-back. No "prints" or "tape rows" count in this file.
- ROOT_GAMEPLAN_DECISIONS.md:4898 and :4994 (root-redesign-20261116/): reads 71,220; 78,454; 61,425; 56,021 and trades with a side 35,897; 39,540; 31,056; 28,331. Day order NOT stated on those lines; not labelled.
- paper-trading-20261123/reviews-20261124/REVIEW_RUN_203_TICKET_38_PLAN.md:61: crypto-ng-tick-lean-60s (71,204 rows), crypto-ng-tick-line-20s (71,220). No trade day named.
- BLIND_FORMATION.md:23 (strategy dir): trade numbers, no per-day row count.
- RESEARCH_PAPER_20261123.md: pattern "[number] prints|trade rows|trades|signals|steps|rows": no matches.
- No "prints" or "trade rows" per-day count found anywhere searched.

Open: column names in LINE_COLUMNS (crypto_ng_tick.py:94) and the field names of the tape record used for side/price were not read.
