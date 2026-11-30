# Scout run 453 (Haiku): ticket 50, what each laid column is in its own code's words

Everything below this line is the agent's own report, word for word; nothing below it is the main session's.

## Hand-back 1 of 1

# Scout run 453 (Haiku): ticket 50, what each laid column is in its own code's words

Tool calls: 38 by name: Read 25, Grep 13. Limit 45 not passed. Scope: trade day 2023-10-02 half hour only; no stored row file or table opened.

Count check: 73 columns laid "a sign" or "a side" (52 sign, 21 side), matching the brief.

**B. The four columns (decided by code)**
- research-moves.given_back: research_threads.py:265 takes `f['given_back'][z]`, where z is the ENDED line of the move (key = move, move_start_position; research_threads.py:219-230, :262-268). Its value is the move's own ending.
- research-moves.dipole_60s_at_end, exhaustion_20s_at_end: research_threads.py:267-268 `line_at(stored_line, f['known_received_time_ns'][z], f['known_position'][z])`, read at M's own ENDED tick. Fact of M, read at M's end.
- calc-move_steps-facts.given_back: move_steps.py:44 `'On ended: the price once this tick is done minus the price the move ended at.'`; known_at.py:79 kind=known, time=known_received_time_ns, pos=known_position.
- Placement rules: known_at.py:131 (research-moves: kind=end, time=end_received_ns, pos=end_position, strict=False). research_steps.py:159-171 `placing_tick`: end with pos places at (when,p) <= (received,position); known/moment the same. research_steps.py:174-181 `key_is_not_later`. research_steps.py:194 `Layer.in_play` takes tick+known+moment+end; the join is research_steps.py:591-594 (`L.values`, `per_step` at ticks_of_steps).
- Conclusion (from the code, not judged): a research-moves row of move M is laid on a step line of a different move M' at tick t only when M's end key is at or before t, so the value is M's own fact, known by t. At M's own step lines, M's row is not yet known. calc-move_steps-facts.given_back on a step line is the list of ENDED lines known by t (other moves). step_line.given_back is empty: move_steps.py:44 says "On ended".
- Inference: research_threads.py rows are in the join only if layer_files (feed_rows.py:52-64, rglob over the folder) finds them; research_columns.py:69 reads them from the rows folder.

**A. Sign and side columns (file:line of making, docstring sentence)**
Sign (52):
- rows.x01_nymex_funds_net: pin.py:42 `'Long minus short.'`; pin.py:74 `_positioning('x01','nymex',...)`; C.
- rows.x03_nymex_net_change_on_week: pin.py:46 `"This report's net minus the report before."`; C.
- rows.x13_curve_settled_curvature, _front_minus_next: pin.py:64, :66 (`'Front month minus next month.'`), via _shape('settled') pin.py:115; C.
- rows.x13_curve_traded_curvature, _front_minus_next: same lines, _shape('traded') pin.py:116; C.
- rows.x09_hour_21_gfs_minus_nam_f: pin.py:140 `'GFS minus NAM at that hour, weighted on the cities both have, Fahrenheit.'`; block pin.py:136-142; C.
- calc-chain_peaks-facts.lowest_share: chain_peaks.py:68 doc; writer :184, :203. Layer doc chain_peaks.py:1. known_at:72.
- calc-chain_peaks-facts.price_move_with_side: chain_peaks.py:76 `'The price at the end less the price at the high...'`; writer :204.
- calc-chain_peaks-facts.step_back: n/a in the 73 (see flow_peak below).
- calc-flow_peak.flow_20s: flow_peak.py:36 `'The flow: bought minus sold, over bought plus sold.'`; recount checks.py:315. Layer doc flow_peak.py:1. known_at:32 (tick, via rows).
- calc-leg_peaks-facts.price_change: leg_peaks.py:67, writer :108. known_at:76.
- calc-leg_peaks-facts.step_back: leg_peaks.py:72, writer :127.
- calc-move_steps-facts.given_back: see B.
- calc-outside_changes-facts.bid_run_distance, ask_run_distance: outside_changes.py:10 says the quote-run figures are "as quote_runs writes it"; no name built in outside_changes.py. Inference: copies of calc-quote_runs columns (quote_runs.py:47 `COLUMNS`, prefix from QUOTES, not read). known_at:80.
- calc-peak_story-facts.share_of_peak_left: peak_story.py:45, writer :203. known_at:84.
- calc-peak_story-facts.low_flow: peak_story.py:54 `'On build-up: the flow at that low...'`, writer :133.
- calc-quote_runs.bid_run_distance, ask_run_distance: quote_runs.py:43 `run_distance` template, COLUMNS quote_runs.py:47. Layer doc quote_runs.py:1.
- calc-quote_runs-facts.distance: quote_runs.py:68, writer :113. known_at:88.
- calc-quote_runs-facts.step_back: quote_runs.py:72, writer :117.
- calc-research_columns.exhaustion_20s: research_columns.py:13 doc, :49 AT_TICK, writer :110. known_at:60-61.
- calc-research_columns.dipole_60s: research_columns.py:13, :51, writer :108.
- calc-research_columns.info_ratio, info_ratio_log, info_entropy_lean, info_flow, info_lean_change: names from MEASURE research_excel.py:49-59 (C_signed, log_signed_C, ent_dipole, mi_flow, imb_flow); research_columns.py:52-53.
- crypto-ng-tick-humps.furthest_flow: crypto_ng_tick.py:173 `'The furthest the line stood from zero during it...'`; known_at:125.
- crypto-ng-tick-lean-60s.flow, crypto-ng-tick-line-20s.flow: crypto_ng_tick.py:103-104 `'THE LINE: bought minus sold over bought plus sold.'` (writer not located). known_at:118, :120 (moment).
- crypto-ng-tick-tape-trades.flow_20s_before: crypto_ng_tick.py:155. flow_20s_at: :157. known_at:141 (tick).
- crypto-ng-tick-turns.lean_at_mark: crypto_ng_tick.py:114; lean_at_furthest: :118. known_at:133 (end, strict).
- info-measure.imb_level: info_measure.py:14 `"This is the exhaustion line's figure."`, :76, :177-178; known_at:123 (moment).
- info-measure.ent_dipole: info_measure.py:15, :78. C_signed: :16, :80 (`THE INFORMATION RATIO`). mi_flow: :19, :82. imb_flow: :20, :84. log_signed_C: :21, :95, :183.
- research-humps.furthest_flow: copied from crypto-ng-tick-humps (research_threads.py:297); research_excel.py:95. known_at:126.
- research-humps.dipole_60s_at_began, _at_furthest, _at_ended: research_threads.py:121-127 (HUMP_ADDED), writer :331.
- research-moves.given_back: research_threads.py:97, writer :265.
- research-moves.exhaustion_20s_at_first_step: research_threads.py:100-103, writer :252-254. dipole_60s_at_first_step: :104, same writer.
- research-moves.exhaustion_20s_at_end: :107, writer :268. dipole_60s_at_end: :108, writer :268.
- standing.calc-leg_peaks-facts.price_change; standing.calc-quote_runs-facts.distance: research_steps.py:300-305 (STANDING), :611 writer; same columns as above.
- Other sign columns in the 73 (crypto/info/research) with a side or no sign: see the list above; the rest are side columns.

Side (21):
- rows.ends_exchange_event: rows.py:56. rows.in_settlement_window: rows.py:74 `'Yes on rows inside the 2:28 to 2:30 pm Eastern settlement window.'`
- rows.entered_before_written_record: rows.py:88. rows.rested_is_at_least: rows.py:98.
- rows.best_bid_front_is_at_least, best_ask_front_is_at_least: writer NOT LOCATED (searched root/*.py for the names; only store.py:32 YES_NO).
- rows.level_appeared, level_emptied, front_of_line_changed: rows.py:150-152.
- book-pictures.carried_over_weekend: store.py:36, :39; rows.py:98. book-pictures.entered_before_written_record: store.py:37, rows.py:88. known_at:153 (tick, via rows).
- calc-chain_peaks-facts.same_side_as_peak_before: chain_peaks.py:84; writer :206.
- calc-flow_peak.peak_highest_since_open: flow_peak.py:43 `'Yes when the flow was never larger than this earlier in the trade day.'`
- calc-peak_links-facts.same_side_story_open: peak_links.py:54; other_side_story_open: :58; before_same_side: :60, writer :154. known_at:82-83.
- calc-research_columns.info_ratio_made_by_division: research_columns.py:16; research_excel.py:64.
- calc-sweeps-facts.standing_at_first_tick: sweeps.py:76, writer :159. known_at:96.
- calc-together-facts.entered_in_this_trade_day: together.py:52, writer :91. known_at:98.
- crypto-ng-tick-lean-60s.nothing_traded, crypto-ng-tick-line-20s.nothing_traded: crypto_ng_tick.py:105 `'Yes where nothing with a side traded inside the span.'`
- calc-refills-facts.entered_before_written_record: refills.py:62 (not in the 73 list as written; listed for completeness).

**Word layers (layer, making file:line, docstring first line, known_at line)**
- step_line: research_steps.py:12-21 (stored columns of the step line, `calc-move_steps-facts`); known_at:79.
- rows: rows.py:1 `"ROOT rows: the one pass. One row per tick..."`; known_at:27 (tick).
- book-pictures: store.py:6-7; known_at:153.
- calc-book_totals: book_totals.py:1; known_at:28. calc-chain_peaks: chain_peaks.py:1; ka:30. calc-flow_peak: flow_peak.py:1 `the signed trade flow at every tick, and every exhaustion peak`; ka:32. calc-leg_peaks: leg_peaks.py:1 `the trade legs beside the peaks`; ka:34. calc-move_steps: move_steps.py:1 `every step of every move in price, with what was in play at that tick`; ka:36. calc-outside_changes: outside_changes.py:1 `what was in play when an outside figure changed`; ka:40. calc-peak_links: peak_links.py:1; ka:42. calc-peak_story: peak_story.py:1 `what each peak did before and after`; ka:44. calc-quote_peaks: quote_peaks.py:1; ka:46. calc-quote_runs: quote_runs.py:1 `the runs of the best bid and of the best ask`; ka:48. calc-resting: resting.py:1; ka:52. calc-sweeps: sweeps.py:1 `every trade event, and the moments the quote touches or crosses`; ka:54. calc-together: together.py:1 `orders that act together`; ka:56. calc-turn_peaks: turn_peaks.py:1; ka:58.
- calc-chain_peaks-facts (chain_peaks.py:1; ka:72). calc-leg_peaks-facts (leg_peaks.py:1; ka:76). calc-move_steps-facts (move_steps.py:1; ka:78). calc-outside_changes-facts (outside_changes.py:1; ka:80). calc-peak_links-facts (ka:82). calc-peak_story-facts (ka:84). calc-quote_peaks-facts (ka:86). calc-quote_runs-facts (ka:88). calc-resting-facts (ka:94). calc-sweeps-facts (ka:96). calc-together-facts (ka:98). calc-turn_peaks-facts (ka:100).
- calc-research_columns: research_columns.py:1 `the research columns put ONTO THE EVERY-TICK TABLES`; ka:60-63.
- crypto-ng-tick-humps: crypto_ng_tick.py:35; ka:125 (end, strict). crypto-ng-tick-lean-60s: crypto_ng_tick.py:31; ka:118. crypto-ng-tick-line-20s: :31; ka:120. crypto-ng-tick-tape-trades: :34; ka:141. crypto-ng-tick-turns: :32; ka:133.
- dipole-peaks-facts: dipole_peaks.py:1-7 (Native's record, placed as stored); ka:68-71.
- info-measure: info_measure.py:1-5 (`the information measure, made from our ticks`); ka:123 (moment).
- leg-renders-index: leg_renders.py:40; ka:147.
- peak-lives: NO root writer (searched root/*.py); markets-data `desktop-peak-lives-on-clock-20261117/lives.py` per ka:158; ka:157 (end).
- research-humps: research_threads.py:1-30; ka:126-129. research-moves: research_threads.py:12-23 (`one line per move in price that the stored move_steps follows`); ka:131.
- standing.*: research_steps.py:290-295, :296-315 (STANDING); no ka entry (lays the layer's opening lines).

**C.** The seven rows.x sign columns: see A (pin.py:42, :46, :64, :66, :116, :140). Source tables: positioning.csv (pin.py:49), curve_settled_shape.csv / curve_traded_shape.csv.gz (pin.py:115-116; outside.py:816-817), forecast_gap_gfs_nam.csv (pin.py:136). Outside figures are pinned by root.pin (rows.py:6). Row placement uses the latest known figure, per ka:27 (cites outside.py:111, not read).

**Open (not located or not read)**
- Writers of rows.best_bid_front_is_at_least and best_ask_front_is_at_least.
- QUOTES in quote_runs.py (prefix of bid_/ask_ columns); bid/ask_run in outside_changes.
- Writer of the flow value in calc-flow_peak and in crypto-ng-tick line tables (only docs found).
- Writer of given_back values in move_steps.py (only the column spec at :44 found).
- The table name for crypto_ng_tick.py:96-104 (line 103 lies in the LINE table).
- Whether research_steps.py excludes calc-move_steps-facts from the layer plan (lines 540-558 read; no exclusion seen).
- Full verbatim sentence per word column was not quoted for every layer (docstring first lines only).
