# Scout run 394 (Haiku): ticket 48 written again, what the stored step lines hold

Everything below this line is the agent's own report, word for word; nothing below it is the main session's.

## Hand-back 1 of 1

# Scout run 394 (Haiku): ticket 48 written again, what the stored step lines hold

Tool calls: 24 (13 Read, 11 Grep, 0 Glob), all under the 35 figure. Nothing written, run or calculated; no .parquet opened.

Context read: run plan `run-0394.json` (max_tool_calls 35); ticket `48.md` (its WRITTEN AGAIN section, lines 15-38).

## 1. What a step line holds (`/home/user/Markets/root/calcs/move_steps.py`)

Docstring lines 1-18. Facts table: OWN_COLUMNS lines 34-58, FACT_COLUMNS = OWN + in_play.PEAK_COLUMNS (line 59), 32 columns (matches the footer `ncols=32`). Tuples: lines 62-63 (Q_* indices into quote_runs) and 64-65 (L_* indices into leg_peaks). Writer: `calculate`, lines 68-98; both line kinds appended at 93-95, with the same `here` tuple (89-90) on both. Placement below is by the code's `None if ended else ...` pattern.

- known_position (:35): tick of the step or of the move's end (label); both lines
- known_received_time_ns (:36): when that tick was received; both
- move (:37): trade leg, run of the best bid, run of the best ask; both
- fact (:38): step or ended; both
- move_start_position (:39): the leg's first trade or the run's start tick (label); both
- direction (:40): up or down; both
- step (:41): which step of the move (1 for its first); step line only (None on the closing line, :94)
- price (:42): price reached on a step, price ended at on the closing line; both
- steps_in_all (:43): steps made in all; closing line only
- given_back (:44): price after the tick minus the ended price; closing line only
- flow_bought_20s (:45): size bought by aggressors in the last 20 s; both. The only 20-second flow.
- flow_sold_20s (:46): size sold in the last 20 s; both
- run_side (:47): the run of trades on one side, buy or sell; both
- run_size (:48): size in that run; both
- run_trades (:49): trades in that run; both
- best_bid (:50): best bid after the tick; both
- best_ask (:51): best ask after the tick; both
- best_bid_size (:52): size at the best bid; both
- best_ask_size (:53): size at the best ask; both
- best_bid_orders (:54): orders at the best bid; both
- best_ask_orders (:55): orders at the best ask; both
- bid_total_size (:56): total size resting on the bid side; both
- ask_total_size (:57): total size resting on the ask side; both
- Peaks in play, appended from in_play.PEAK_COLUMNS (:59), both lines: buy_peak_high_position, buy_peak_since_high_ns, buy_peak_story, sell_peak_high_position, sell_peak_since_high_ns, sell_peak_story, rise_side, rise_high_position, rise_since_high_ns
- Separate one-column table `COLUMNS` (:30-31, not in the facts table): move_step_facts_known

Searches: grep `60|dipole|lean|exhaust|20s|20-second|flow_bought|sold` on move_steps.py. Hits only at :8, :45, :46, :89. No 60-second, dipole, lean or exhaustion column on the step line. The "run of trades on one side" is computed inline (:78-82), not read from turn_peaks, although the docstring (:15-16) says turn_peaks writes it.

## 2. What "in play" brings (`/home/user/Markets/root/calcs/in_play.py`)

- READS (:19): received_time_ns, action, side, size, price, best_bid, best_ask
- tick() (:47-53): returns the quote-run facts that became known at this tick
- peaks_now(received) (:55-67): 9 values, buy then sell each (high_position, since_high_ns, story), then rise_side, rise_high_position, rise_since_high_ns
- runs_now() (:69-70): run values, the 12 names of quote_runs `Q.COLUMNS[:-1]` (bid_ and ask_ prefixed: run_start_position, run_direction, run_price_before, run_moves, run_distance, run_since_start_ns). move_steps does not call runs_now.
- move_steps.py:25 BOOK: best_bid_size, best_ask_size, best_bid_orders, best_ask_orders, bid_total_size, ask_total_size
- move_steps.py:26 READS = in_play.READS + BOOK (13 names)

## 3. What is not on a step line

`/home/user/rec/markets-data/tasks/family-research-20261022/research-union-current/paper-trading-20261123/tickets-44-20261124/KNOWN_AT_TABLE_38_20261129.json`. Top-level keys: "what", "rules", "layers_counted": 63, "entries". Each entry has "layer", "columns", "placed", "shown_by" (entries from line 11). `"layer":` grep: 92 entries (lines 12 to 595), 62 distinct names by my count, against the file's 63. I did not find the 63rd.

Covered by question 1's columns (by the code's imports and reads): rows (the book and the row values, move_steps.py:75 and :90; "all 408" at entry line 13); calc-flow_peak; calc-peak_links; calc-quote_runs; calc-leg_peaks; calc-move_steps and calc-move_steps-facts (the step line itself).

Not covered (named by layer): calc-book_totals, calc-chain_peaks, calc-chain_peaks-facts, calc-chain_peaks-before, calc-chain_peaks-open-at-the-end, calc-open_stories, calc-outside_changes, calc-outside_changes-facts, calc-peak_story, calc-peak_story-facts, calc-peak_story-open-at-the-end, calc-peak_links-facts, calc-peak_links-open-at-the-end, calc-quote_peaks, calc-quote_peaks-facts, calc-quote_runs-facts, calc-quote_runs-open-at-the-end, calc-leg_peaks-facts, calc-leg_peaks-open-at-the-end, calc-refills, calc-refills-facts, calc-resting, calc-resting-facts, calc-resting-ahead, calc-sweeps, calc-sweeps-facts, calc-sweeps-open-at-the-end, calc-together, calc-together-facts, calc-together-open-at-the-end, calc-turn_peaks, calc-turn_peaks-facts, calc-turn_peaks-open-at-the-end, calc-research_columns, dipole-peaks, dipole-peaks-facts, crypto-ng-tick-lean-60s, crypto-ng-tick-line-20s, crypto-ng-tick-humps, crypto-ng-tick-turns, crypto-ng-tick-program-trades, crypto-ng-tick-tape-trades, info-measure, research-humps, research-moves, research-trace-first-steps, trade-renders-index, dipoles-pinned, leg-renders-index, peak-lives, vendor-restatements, book-pictures, trade-legs-6pm-to-8pm-legs, trade-legs-6pm-to-8pm-stretches, trade-legs-6pm-to-8pm-trades, native-episodes.

## 4. The program that made the counts

File: `/home/user/Markets/root/research_threads.py`. Outside `root/calcs/`.
- Command (docstring :50): `python3 -m root.research_threads <yyyymmdd> --rows <folder of the trade day's stored files> --out <folder>`. main() at :484-496; argparse at :485-489.
- "the exhaustion_20s line at the first step" and "the dipole_60s line at the first step": tally label at :401, `f'the {name} line at the first step | {who}'`. Values set at :253-254 (line_at on the stored lines by place). Column definitions at :98-104 (exhaustion_20s_at_first_step :100, dipole_60s_at_first_step :104). LINES at :75.
- "how much of a move was left at its first step": tally label at :395, in `the_counts` (:385-421).
- Writer of the counts: `the_moves` (:219-283), `the_counts` (:385), `run` (:424-481). Receipts: RESEARCH-THREADS-COUNT-<day>.json (:435), RESEARCH-THREADS-<day>.json (:480).
- Reads (by name): calc-move_steps-facts-<day>-part*.parquet (:220); calc-resting-facts-<day>-part*.parquet (:233); rows-<day>-part*.parquet through the rows gate (the_quote, :190; read_from :464-465); crypto-ng-tick/crypto-ng-tick-line-20s-<day>.parquet and crypto-ng-tick/crypto-ng-tick-lean-60s-<day>.parquet (the_lines :172-180, LINES :75); crypto-ng-tick/crypto-ng-tick-humps-<day>.parquet and crypto-ng-tick/crypto-ng-tick-tape-trades-<day>.parquet (read_from :465-466, listed only).
- Writes: research-moves-<day>.parquet and research-humps-<day>.parquet (:437-445).

Not opened: `strategy-20261123-claude/EVIDENCE_COUNTS.md` (the brief's path). I did not search for it.

## 5. Where the stored files of the four trade days are

- Branches `root-rows-20231002`, `root-rows-20231003`, `root-rows-20231017`, `root-rows-20231018`. Current tips per `NEXT_SESSION_START_20261129AG.md:100`: `360fdaa`, `c8a0b75`, `733442a`, `1bd670e`.
- `ROOT_GAMEPLAN_DECISIONS.md:2506-2514`: move_steps launched 2026-11-17 on four pods (Oct 2 `p0e9ilzia7toob`, Oct 3 `qafiwmmhso5v7b`, Oct 17 `w4qvmvakp9eg5b`, Oct 18 `8a24482rpz8vmw`). Stored commits: `6037f23` (20231002), `33b3652` (20231003), `a76923a` (20231017), `8a6175f` (20231018). Lines: 78,468; 84,596; 82,827; 78,277. The order is the day order, inferred, since the text does not name a day beside each count.
- `ROOT_GAMEPLAN_DECISIONS.md:9227-9230`: 20231002 is on this machine (`root-rows-20231002`: `calc-move_steps-facts-20231002-part000.parquet`); the other three are on the remote and fetched by name.
- `paper-trading-20261123/scout-20261124/LAYERS_OF_ROOT_ROWS_20231002_FOOTERS.txt:12`: calc-move_steps-facts, files=1, rows=78468, ncols=32 (20231002 only).
- `paper-trading-20261123/reviews-20261124/REVIEW_RUN_203_TICKET_38_PLAN.md:46`: move_steps-facts (78,468). Line 12 of that review reads `root-rows-20231002`, so the count is 20231002's.
- Receipts `CALC-move_steps-<day>.json` on each branch: `graph/edges/DERIVED_FROM.jsonl:22, :40, :58, :76` (dst `root-rows-<day>:CALC-move_steps-<day>.json` for all four days); `ROOT_GAMEPLAN_DECISIONS.md:4722` (name pattern); `strategy-20261123-claude/ACCESS_RECORD.md:25` (names CALC-move_steps; the rest of the line not read).
- `/home/user/rec/markets-data/MARKET_DATA_INDEX.md`: no match for `root-rows|move_steps|move-steps|research-threads`.

Searches run: `move_steps|CALC-move|calc-move` over research-union-current `*.md`; `CALC-move_steps|calc-move_steps-facts` over markets-data; `root-rows-|CALC-move_steps|calc-move_steps-facts` over research-union-current `*.md`. The first of these was truncated at 80 hits, so the list may not be complete.
