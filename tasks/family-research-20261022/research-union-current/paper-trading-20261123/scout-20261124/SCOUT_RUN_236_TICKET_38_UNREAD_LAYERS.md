# Scout run 236 (Haiku): ticket 38, when the unread layers' columns become known

Everything below this line is the agent's own report, word for word; nothing below it is the main session's.

## Hand-back 1 of 1

# Scout run 236 (Haiku): ticket 38, when the unread layers' columns become known

Not read: the content of BRIEF_STANDING_20261124.md (Grep found only its headings, lines 7 and 38). Labels: OWN = set at the row's own tick; LATER = set at a later tick; EARLIER = at or before. NF = not found.

1. crypto-ng-tick-humps: root/crypto_ng_tick.py:286 `ended = int(moment[j + 1]) if j + 1 < len(side) else None`. Label OWN. The read at j+1 is the first read on the other side (loop at :283). Other columns: began :285 `moment[k]`; furthest :293 argmax over flow[k:j+1], time at :299; after :292 `state(j + 1)`; trade count and positions use `searchsorted(..., 'left')` at :287-288, so trades received strictly before ended. No column later than the end read. The row has no end tape position. The position columns are `t_position[hi - 1]` (:300), the last trade received before ended.

2. research-humps: root/research_threads.py.
- ended_on, :318-321: `last` is the first read at the ended nanosecond on the other side; `got['ended_on'] = line['what'][last]`. OWN (same nanosecond).
- furthest_*: stored values read at :323 `got['furthest_received_ns']`; far read chosen at :324 within moments up to the furthest. EARLIER (furthest is at or before ended).
- _at_ended, :327-331: MARKS at :84 `ended='ended_received_ns'`; `quote_at` :330 and `line_at` :331 use place `own['ended']` if a trade read (:329). Otherwise by time: quote_at :215 `searchsorted(...,'left') - 1`, i.e. ticks strictly before ended. OWN.
- next_ columns, :337-359: p0 at :333-334 is began_position or the last tick before began. `nearest(..., after=True)` at :289 `searchsorted(positions, p0, 'right')` returns the first tick after p0 with no upper bound, and :345-347 write next_*_position and next_*_received_ns from it. YES, a next_ value can come from after the hump's end. The last_ columns (after=False, :291) come from before p0.

3. research-moves: root/research_threads.py:262-264: `if z is not None: line.update(steps_in_all=f['steps_in_all'][z], end_position=f['known_position'][z], end_received_ns=f['known_received_time_ns'][z], ...`. z is set at :229-230 (`ended[key] = k` for the ENDED fact). Label LATER: the known tick of the ENDED fact, not the move's last step. Writer of calc-move_steps-facts not read.

4. crypto-ng-tick-turns: crypto_ng/tick.py:146-155 `if x > furthest: furthest, furthest_read = x, k` and `out.append((k, furthest_read, -1))`. furthest_read is set only on an earlier iteration (initial NONE), so it is strictly EARLIER than the mark read k. Writer of the furthest_received_ns and lean_at_furthest columns: NF. Grep for lean_at_furthest in /home/user/Markets *.py found only root/crypto_ng_tick.py:118 (a description).

5. dipoles-pinned: root/dipole_renders.py:112-136 pin(). Row built :125-135. Window :119 `bisect_left(r, birth + NS_PER_SECOND)`. Trades after :122/:129 read at hi-1: LATER (birth+1 s). before :123 read at lo-1: EARLIER. :134 `(inside[k+1]['birth'] - d['birth'])` depends on the next dipole: LATER. d['known'] (Native recognized_recv_ns, dipole_renders.py:89): instant vs birth+1 s NOT determined. writer :336-339 `pq.write_table(...dipoles-pinned...)`. PIN_NAMES at :78 (PIN_COLUMNS definition not read). Column that is at or after all others: NOT determined from my reads.

6. leg-renders-index: root/leg_renders.py.
- Columns :88-107 (INDEX_COLUMNS).
- Whole at known_received_ns: STARTED fact :145-148 `known=fact['known_position'], known_at=fact['known_received_time_ns']`, with direction, first, first_at, start_price. Written :313 `leg['known'], leg['known_at']`.
- Only at ended_known_received_ns: ENDED fact :149-151 `ended_known_at=fact['known_received_time_ns']`, with steps, last, end_price. Written :314.
- Render: frame at :165-169 `right = after['last_at'] ...`; `return min(...), max([int(right)] + [last for _, last in reach])`. Last instant covered: LATER (the next leg's last trade, or the day's last stored time, widened by the humps). Job text :305-306 uses `clock_text(last)`, `clock_text(leg_to)`.

7. vendor-restatements: root/store.py:149-154 `for f, same in walk.restatements:` / `c = tape.columns(f.records[:f.vendor_snapshot])` / `(f.name, k, c['ts_event'][k], c['ts_recv'][k], ...)`. received_time_ns = the record's own ts_recv: OWN. `our_book_has_this_order_the_same` (:154) from `same`. Set at root/rows.py:228 `walk.restatements.append((f, same))`; body not read. `def restatements`: NF (it is an attribute, initialised root/rows.py:191).

8. book-pictures: root/store.py:84-100 `def picture`. Row written :95-96 `out.add((position, why, letter, price, place, o.id, o.size, o.entered_event, o.entered_recv, o.placed_event, o.placed_recv, ...))`. Mapping to PICTURE_COLUMNS: took_place_received_time_ns = `o.placed_recv`, the order's own placement receive time. It is not the receive time of the picture's tick. picture_position = the tick (`position` :129/:134). Label EARLIER (order's own placement, inference that it is at or before the picture tick). No column later than the picture tick is visible in these lines.

9. research-trace-first-steps: root/research_trace.py.
- :14-17 (what it writes), :176-177 (one row per first step whose stored and step figures differ, `listed.append`).
- Columns: the append order at :176-177 is move, move_start_position, position, at, bought, sold, own, value by time, t, value by place, p, several, equal. NAMES not read.
- Latest instant on a row: `at` = first_step_received_ns (:160), label OWN. The by-place read is at or before that tick (docstring :9-11).
- `read_by_time`: NF. The function used is `by_time` (:161, body not read). Docstring :8 says it is "the last read made at or before the nanosecond".

10. trade-renders-index: root/trade_renders.py:359-362 writes `trade-renders-index-{day}.parquet` from `zip(*lines)` with INDEX_NAMES. Row definition not read. Receipt :366 says "One picture for every trade of the crypto and ng program". Row = one trade's picture (inference).

11. peak-lives: no writer under root/. Writer is /home/user/markets-data/tasks/family-research-20261022/research-union-current/desktop-peak-lives-on-clock-20261117/lives.py, written from the Desktop session of 2026-11-17 (README lines 1-3). Output at lives.py:66 `t.to_parquet(OUT + "peak-lives-" + day + ".parquet")`.
- known_received_time_ns: `time_of(known_position)` (:54). The receive time of the tick at known_position: for 20-second peaks the build-up fact's known_position (:30); for no-window peaks the peak-known fact's known_position (:50).
- end_received_time_ns: `time_of(end_position)` (:54). For 20-second peaks end_position = chain_peaks known_position (:33). For no-window peaks end_position = high_position (:50), the last trade of the run.
- README :29-30 "It becomes known at the first tick after."

12. native-episodes: root/dipole_peaks.py:169-178 read candidate_id (:170), birth_recv_ns (:171), recognized_recv_ns (:172), detection_lag_seconds, orientation, recognition_outcome (:173-174), terminal_phase, stage_count (:177), emitted_at_recv_ns (:175, :178), candidate polarity and magnitude (:179-181). Only emitted_at_recv_ns is treated as the write instant: `out.append((row['emitted_at_recv_ns'], RECOGNIZED, d))` (:175), `(row['emitted_at_recv_ns'], CLOSED, d)` (:178), and the sort at :185. root/dipole_renders.py:86-93 reads candidate_id, birth_recv_ns (:88), recognized_recv_ns as known (:89), and candidate fields (:90-93); it never reads emitted_at_recv_ns.

Tool calls by name (30 before this hand-back): Read 24, Grep 5, Glob 1. This SubagentHandback call is a 31st tool call; it is needed to deliver the report.
