# Reviewer run 286 (Opus): ticket 38, the one read

Everything below this line is the agent's own report, word for word; nothing below it is the main session's.

## Hand-back 1 of 1

# Reviewer run 286 (Opus): ticket 38, the one read

Read at Markets `64b07f5` in /home/user/wt/mk-check. Put-backs were made in /home/user/wt/r286.

## The two failing checks
1. **`test_the_two_lines_at_earlier_signals...` (the 6001 tokens). The code is wrong.** `signal_packet.py:1359` sizes the fixed part with `foot(full)`. The foot line at `:1241-1248` ("layers held whole ... X of N") prints the shown count, which is 0 at sizing time and 39, 10, 10, 19 at the end. I measured it with a debug print: foot 3735 characters as sized, 3738 as written, text 24001 characters against 24000. The 2-character margin at `:1360` does not cover the 3. The line comes from `547e59b2` (2026-11-24), not from run 222. Fix: reserve the width of the shown figures (`_digits`, `:1105`). The check at `test_decider.py:390` already holds it.
2. **`test_the_door_writes...` (182 against 1478). The check is wrong.** `test_decider.py:988` (added in `9c5f88e`) compares one question's new rows (the "delta") with the running total. Measured: pick 0 gave 1296 = 1296; pick 1 gave 182 = 1478 − 1296; pick 2 gave 212 = 1690 − 1478. With that half of the line removed, the whole check passed (80.6 s), including the sum over all questions at `:996-998`. Fix: compare with the count minus the previous pick's count.

## Findings
- **F1, a row can reach a decider before it is known.** `known_at.py:157` places `research-trace-first-steps` by `first_step_received_ns`, with the position breaking a tie, and `strict=False`. `root/research_trace.py:8-11` and `:162-177` show that the by-time read `value(line,t)`, `t` and `several` is the last read at that nanosecond. Concrete case: the signal is at nanosecond X, position P, and the first step at X, P−1. The row is handed over, but its read can stand on a trade at X, P+1. Needed: `strict=True`, or those columns go to the afterwards layer. Not measured on the data.
- **F2, entries still marked "until its code is read":**
  - `vendor-restatements.our_book_has_this_order_the_same`: set at `rows.py:225-228` and `book.py:198-209`. It compares the book carried to the previous file's last tick, before any tick of the new file, and is written at `store.py:149-154`. It belongs with `known_at.py:151` (strict, by `received_time_ns`). Speculation: this assumes the earlier file's ticks all have a receive time before the restatement records; not measured.
  - `trade-legs-*-trades` (`trade_legs.py:173-175`): position through `available_ns` and `event_end_position` are known at the end of the trade's exchange event (`:101-103`). That is a packet entry of kind `known`. `stretch_ordinal_from_6pm` and `overlapping_leg_ordinals_from_6pm` come from rule functions run over the whole trade day (`:119-120`). That rule file (Markets `0408df44`) could not be read here, so those two stay afterwards.
  - `-stretches` (`:167-172`) and `-legs` (`:158-166`) hold the outgoing step, `right_boundary` (computed from the whole trade day) and `crosses_8pm`. No column says when the row became known, so afterwards is right, for that reason.
  - `dipoles-pinned` now stays afterwards with a reason it states. It is no longer marked "until read".
- **F3, after-the-fact data and the decider.** `serve.py:385-387` writes `afterwards-q-N` in the same mailbox as `q-N`. `planes_since.json`'s `earlier_files` (`serve.py:338`) send a decider into `../q-M`. Earlier `afterwards-q-M` files hold copied cells later than the current moment (`signal_packet.py:980-982`). Plan D is met to the letter; whether a decider can read `../afterwards-*` is not held by code.
- **F4, rows in neither file.** In `signal_packet.py:934`, when an earlier header has no `moment_position`, the rule `known > prev_moment` puts a row exactly at `prev_moment` of a strict or no-position layer in neither delta file.
- **Read in part:** the research-moves `level_` columns (`research_threads.py:270-276`, step b against end z: their order was not read), and rows sections D and E (docstring `rows.py:5` only).

## Put-back
I removed the same-nanosecond tie-break at `signal_packet.py:735` (`t <= m`). `test_a_tick_of_the_signals_own_nanosecond...` failed. Reverted with `git checkout -- .`. `git status --short` of /home/user/wt/r286 is empty.

## Counts
- `test_live_platform.py`: 9 passed (109.9 s).
- `test_known_at.py`: 8 passed.
- `test_decider.py`: 40 ran clean, 2 failing (above).

## Beyond the ticket
- The 4-day columns check (`test_live_platform.py:227`) names only the first difference it finds.
- The crypto-and-ng sheet columns `onset_read_20s` and `exhaustion_20s_at_start` are values of the 20-second line but are placed as the program's own (`:269-270`). That is Greg's call.

## Open after this read
- **Builder:**
  - Fix `signal_packet.py:1359` (held by `test_decider.py:390`).
  - Fix `test_decider.py:988`.
  - Set `known_at.py:157` strict (held by a real row of that layer at a signal sharing its nanosecond, the same shape as the check at `test_decider.py:1049`).
  - Add `known_at.py:153` to the strict entry at `:151`, and the trade-legs trades table to the packet by `available_ns` / `event_end_position` (both held by `test_known_at.py`).
  - Fix `signal_packet.py:934`.
- **Main session:** F3 (the decider's read scope); the 4-day table differences (Greg); the crypto-and-ng columns (Greg); a read of rows sections D and E and of `research_threads.py` b against z.
- **What code cannot hold:** what a live decider opens outside its folder.

Tool calls: Bash 29, Read 5 (hand-back apart).
