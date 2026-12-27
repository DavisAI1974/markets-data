# What the 42 pieces of the 86 stacks read, column by column (2026-12-27 UTC, fiftieth session)

Made by `scratch-kept-s50-20261227/main-session/write_new_list_and_wave1.py` from the first paper run's own file `paper-trading/first-paper-run-the-stacks-by-the-feed-alone-20261227/run-1/stack-pieces.json` (written by `tools/decider/stack_trader.py`, Markets `697d49e`). No program of ours was run and no daily file opened. Nothing here is ranked; the counts say how many pieces and stacks read a column, nothing more.

**42 pieces** (32 entry, 10 exit) of **86 stacks** read **37 columns**: 20 of `stack-lines`, 2 of `rows`, 11 of `stack-calls`, 4 of `stack-closes`.

## `stack-lines`

| column | pieces that read it | stacks | known at |
|---|---|---|---|
| `kind` | 6 | 86 | origin_received_ns |
| `side` | 6 | 86 | origin_received_ns |
| `apart` | 6 | 86 | origin_received_ns |
| `apart_free` | 6 | 86 | origin_received_ns |
| `at_the_origin__b3` | 1 | 16 | origin_received_ns |
| `at_the_origin__b2` | 1 | 2 | origin_received_ns |
| `m__line60_last_call_low_steps_from_the_bail_level` | 1 | 1 | origin_received_ns |
| `m__origin_line20_flips_with_less_against_the_mean_of_the_four_weighted` | 1 | 2 | origin_received_ns |
| `m__origin_size_of_the_best_3_levels` | 1 | 1 | origin_received_ns |
| `at_the_origin__x2` | 1 | 18 | origin_received_ns |
| `m__origin_size_at_the_best_quote` | 2 | 6 | origin_received_ns |
| `dipole_at_the_origin` | 1 | 2 | origin_received_ns |
| `m__dipole_with_at_the_origin` | 1 | 2 | origin_received_ns |
| `m__origin_line20` | 1 | 4 | origin_received_ns |
| `m__origin_line20_flips_with_less_against_print_steps_weighted` | 1 | 12 | origin_received_ns |
| `at_the_origin__x3p` | 1 | 8 | origin_received_ns |
| `at_the_origin__x1` | 1 | 8 | origin_received_ns |
| `m__origin_line20_flips_with_less_against_print_steps_at_0_3` | 1 | 2 | origin_received_ns |
| `m__count_at_the_origin_with_less_against_the_mean_of_the_four_at_0_9` | 3 | 3 | origin_received_ns |
| `m__origin_line60_flips_with_less_against_the_mean_of_the_four_at_0_9` | 3 | 6 | origin_received_ns |

## `rows`

| column | pieces that read it | stacks | known at |
|---|---|---|---|
| `best_bid` | 7 | 86 | received_time_ns |
| `best_ask` | 7 | 86 | received_time_ns |

## `stack-calls`

| column | pieces that read it | stacks | known at |
|---|---|---|---|
| `line` | 14 | 86 | tick_received_ns |
| `way` | 14 | 86 | tick_received_ns |
| `flips_buying_less_selling_the_mean_of_the_four_at_0_9` | 3 | 33 | tick_received_ns |
| `tick_position_on_tape` | 4 | 86 | tick_received_ns |
| `is_a_flip` | 9 | 33 | tick_received_ns |
| `standing__the_mean_of_the_four` | 5 | 32 | tick_received_ns |
| `call_line` | 1 | 2 | tick_received_ns |
| `flips_buying_less_selling_fall_into_the_low_at_0_8` | 2 | 54 | tick_received_ns |
| `standing__fall_into_the_low` | 1 | 1 | tick_received_ns |
| `standing__print_steps` | 2 | 2 | tick_received_ns |
| `standing__prints` | 1 | 2 | tick_received_ns |

## `stack-closes`

| column | pieces that read it | stacks | known at |
|---|---|---|---|
| `table` | 5 | 52 | close_received_ns |
| `key` | 5 | 52 | close_received_ns |
| `way` | 6 | 52 | close_received_ns |
| `close_position_on_tape` | 5 | 52 | close_received_ns |

## The 42 pieces, each with the columns it reads

| kind | piece | stacks | read by | columns |
|---|---|---|---|---|
| entry | start: the flips of line60 | 14 | `Trader._offer` | `apart`, `apart_free`, `best_ask`, `best_bid`, `kind`, `side` |
| entry | count: line60, the_mean_of_the_four_at_0_9, its last side, kept through zero | 32 | `Trader.read` | `flips_buying_less_selling_the_mean_of_the_four_at_0_9`, `line`, `tick_position_on_tape`, `way` |
| entry | layer: ["push", "line60", "the_mean_of_the_four", 9] | 12 | `Trader.read` | `is_a_flip`, `line`, `standing__the_mean_of_the_four`, `way` |
| exit | way out: b3 | 16 | `Trader._close` | `at_the_origin__b3`, `close_position_on_tape`, `key`, `table`, `way` |
| exit | way out: the count turning (line60, the_mean_of_the_four_at_0_9, its last side, kept through zero) | 32 | `Trader.tick` | `flips_buying_less_selling_the_mean_of_the_four_at_0_9`, `line`, `tick_position_on_tape`, `way` |
| entry | start: higher, under the low | 72 | `Trader._offer` | `apart`, `apart_free`, `best_ask`, `best_bid`, `kind`, `side` |
| exit | way out: b2 | 2 | `Trader._close` | `at_the_origin__b2`, `close_position_on_tape`, `key`, `table`, `way` |
| entry | start: at the low | 25 | `Trader._offer` | `apart`, `apart_free`, `best_ask`, `best_bid`, `kind`, `side` |
| entry | start: above | 25 | `Trader._offer` | `apart`, `apart_free`, `best_ask`, `best_bid`, `kind`, `side` |
| entry | start: higher, under the higher low | 25 | `Trader._offer` | `apart`, `apart_free`, `best_ask`, `best_bid`, `kind`, `side` |
| entry | start: back | 25 | `Trader._offer` | `apart`, `apart_free`, `best_ask`, `best_bid`, `kind`, `side` |
| entry | layer: ["came over"] | 2 | `Trader.read` | `call_line`, `flips_buying_less_selling_the_mean_of_the_four_at_0_9`, `line`, `way` |
| entry | count: line60, fall_into_the_low_at_0_8, its last side, kept through zero | 54 | `Trader.read` | `flips_buying_less_selling_fall_into_the_low_at_0_8`, `line`, `tick_position_on_tape`, `way` |
| exit | way out: the count turning (line60, fall_into_the_low_at_0_8, its last side, kept through zero) | 54 | `Trader.tick` | `flips_buying_less_selling_fall_into_the_low_at_0_8`, `line`, `tick_position_on_tape`, `way` |
| exit | way out: ["flip against", "line60", "the_mean_of_the_four", 9] | 24 | `Trader.tick` | `is_a_flip`, `line`, `standing__the_mean_of_the_four`, `way` |
| exit | way out: ["flip against", "line60", "fall_into_the_low", 9] | 1 | `Trader.tick` | `is_a_flip`, `line`, `standing__fall_into_the_low`, `way` |
| exit | way out: ["flip against", "line20", "print_steps", 7] | 1 | `Trader.tick` | `is_a_flip`, `line`, `standing__print_steps`, `way` |
| entry | layer: ["member", "line60_last_call_low_steps_from_the_bail_level", "zero"] | 1 | `Trader.read` | `m__line60_last_call_low_steps_from_the_bail_level` |
| entry | layer: ["member", "origin_line20_flips_with_less_against_the_mean_of_the_four_weighted", "above zero"] | 2 | `Trader.read` | `m__origin_line20_flips_with_less_against_the_mean_of_the_four_weighted` |
| entry | layer: ["member", "origin_size_of_the_best_3_levels", "with the trade"] | 1 | `Trader.read` | `m__origin_size_of_the_best_3_levels` |
| entry | layer: ["push", "line20", "the_mean_of_the_four", 9] | 1 | `Trader.read` | `is_a_flip`, `line`, `standing__the_mean_of_the_four`, `way` |
| entry | layer: ["push", "line60", "the_mean_of_the_four", 6] | 2 | `Trader.read` | `is_a_flip`, `line`, `standing__the_mean_of_the_four`, `way` |
| entry | layer: ["last flip at or above", "line60", "the_mean_of_the_four", 6, "with the trade"] | 3 | `Trader.read` | `is_a_flip`, `line`, `standing__the_mean_of_the_four`, `way` |
| entry | layer: ["push", "line20", "print_steps", 8] | 1 | `Trader.read` | `is_a_flip`, `line`, `standing__print_steps`, `way` |
| exit | way out: x2 | 18 | `Trader._close` | `at_the_origin__x2`, `close_position_on_tape`, `key`, `table`, `way` |
| entry | layer: ["member", "origin_size_at_the_best_quote", "with the trade"] | 4 | `Trader.read` | `m__origin_size_at_the_best_quote` |
| entry | layer: ["member", "origin_size_at_the_best_quote", "against the trade"] | 2 | `Trader.read` | `m__origin_size_at_the_best_quote` |
| entry | layer: ["dipole"] | 2 | `Trader.read` | `dipole_at_the_origin` |
| entry | layer: ["member", "dipole_with_at_the_origin", "false"] | 2 | `Trader.read` | `m__dipole_with_at_the_origin` |
| entry | layer: ["member", "origin_line20", "with the trade"] | 4 | `Trader.read` | `m__origin_line20` |
| entry | layer: ["member", "origin_line20_flips_with_less_against_print_steps_weighted", "above zero"] | 12 | `Trader.read` | `m__origin_line20_flips_with_less_against_print_steps_weighted` |
| exit | way out: x3p | 8 | `Trader._close` | `at_the_origin__x3p`, `close_position_on_tape`, `key`, `table`, `way` |
| exit | way out: x1 | 8 | `Trader._close` | `at_the_origin__x1`, `close_position_on_tape`, `key`, `table`, `way` |
| entry | rule of the run: prove | 4 | `Trader._close` | `best_ask`, `best_bid`, `way` |
| entry | layer: ["push", "line20", "prints", 7] | 2 | `Trader.read` | `is_a_flip`, `line`, `standing__prints`, `way` |
| entry | layer: ["member", "origin_line20_flips_with_less_against_print_steps_at_0_3", "above zero"] | 2 | `Trader.read` | `m__origin_line20_flips_with_less_against_print_steps_at_0_3` |
| entry | layer: ["member", "count_at_the_origin_with_less_against_the_mean_of_the_four_at_0_9", "above zero"] | 1 | `Trader.read` | `m__count_at_the_origin_with_less_against_the_mean_of_the_four_at_0_9` |
| entry | layer: ["member", "count_at_the_origin_with_less_against_the_mean_of_the_four_at_0_9", "below zero"] | 1 | `Trader.read` | `m__count_at_the_origin_with_less_against_the_mean_of_the_four_at_0_9` |
| entry | layer: ["member", "count_at_the_origin_with_less_against_the_mean_of_the_four_at_0_9", "zero"] | 1 | `Trader.read` | `m__count_at_the_origin_with_less_against_the_mean_of_the_four_at_0_9` |
| entry | layer: ["member", "origin_line60_flips_with_less_against_the_mean_of_the_four_at_0_9", "above zero"] | 2 | `Trader.read` | `m__origin_line60_flips_with_less_against_the_mean_of_the_four_at_0_9` |
| entry | layer: ["member", "origin_line60_flips_with_less_against_the_mean_of_the_four_at_0_9", "below zero"] | 2 | `Trader.read` | `m__origin_line60_flips_with_less_against_the_mean_of_the_four_at_0_9` |
| entry | layer: ["member", "origin_line60_flips_with_less_against_the_mean_of_the_four_at_0_9", "zero"] | 2 | `Trader.read` | `m__origin_line60_flips_with_less_against_the_mean_of_the_four_at_0_9` |

## One level down: what those columns are made from, as `root/stack_layers.py` and `root/fitting_walk.py` say it (read by the main session, Markets `697d49e`)

The three layers are written from THREE STORED TABLES and the stored rows (`fitting_walk.read`, lines 100-111): the join table of `root/swing_trades.py`, and the fitting's two tables `research-fitting-starts-<day>.parquet` and `research-fitting-calls-<day>.parquet` of `root/swing_fitting.py`, taken through `fitting_counts.starts_table` and `fitting_counts.calls_table`.

| layer column | made from | where |
|---|---|---|
| `stack-lines.kind` | starts table: `kind` (the join table's five kinds of start: at the low; above; higher, under the low; higher, under the higher low; back). Calls table: `line` and `is_a_flip` (the flips of a line; the calls of a line that are not flips) | `fitting_walk.py` 68-72, 131-133; `stack_layers.py` 114-115 |
| `stack-lines.side` | `direction` of either table | `fitting_walk.py` 129 |
| `stack-lines.apart` | the table's own `apart` (starts: `no_start`; calls: `no_way_out_read`), made in `fitting_counts` | `stack_layers.py` 117 |
| `stack-lines.apart_free` | starts: the same; calls: not (seen at its tick, and `no_way_out_read` empty or one of the two bail reasons, and it has a tick) | `fitting_walk.py` 131-135 |
| `stack-lines.dipole_at_the_origin` | `origin_line60` of either table | `fitting_walk.py` 139 |
| `stack-lines.at_the_origin__b3`, `__b2`, `__x2`, `__x3p`, `__x1` | ALWAYS EMPTY: the program refuses a filled cell for any way out but `bq` and `x3q` | `stack_layers.py` 49, 127-141 |
| `stack-lines.m__<member>` (ten of them) | the table's own column of that name, laid by its words or its sign | `fitting_walk.py` 584-601 |
| the origin of a line | `origin_position_on_tape`; it must be the last row of its exchange event, and its quotes must be the stored row's | `fitting_walk.py` 136-150 |
| `stack-calls.*` (11 read) | the calls table's own columns: `call_line`, `line`, `direction`, `is_a_flip`, `tick_position_on_tape`, four standing columns of the five (`old_stretch_prints_standing`, `old_stretch_print_steps_its_way_standing`, `old_stretch_fall_into_the_low_steps_standing`, `old_stretch_standing_mean_of_the_four`), two of the count's 51 forms (`flips_buying_less_selling_the_mean_of_the_four_at_0_9`, `..._fall_into_the_low_at_0_8`) | `stack_layers.py` 157-188; `swing_fitting.py` 74-81 |
| `stack-closes.*` | for a way out `x`: the two tables' columns `<x>`, `<x>_position_on_tape` (and `<x>_result`) through `fitting_counts.base_way`; the pieces read five of the ten: `b2`, `b3`, `x1`, `x2`, `x3p` | `fitting_walk.py` 312-320; `stack_layers.py` 191-224 |
| `rows.best_bid`, `rows.best_ask` | the stored rows (already made one tick at a time) | |

WHAT NO PIECE READS, of what the layers and the tables hold: 307 of the 317 members; the ways out `b1`, `bq`, `x3q`, `j1`, `j2` as a close (b3 is defined after b1: the trace says whether b1 is still needed under it); the standing of `contracts`; 49 of the count's 51 forms; `began_by`, `hump`, `seen_at_its_tick` as a stack-calls column (the last is read under `apart_free`); the origin's two quote columns of the lines; a third, a tenth; the trade day's net way.

NOT YET KNOWN (the trace of scout runs 1077 to 1080 and the runs after them): which statements of `fitting_counts.py`, `swing_fitting.py`, `swing_trades.py` and the programs under them (the lows, the candidates, the bails, the rides, the turns, price's swings, the look-ahead readings) the columns above stand on, and which of those read a row later than the one they fill.

ADDED 2026-12-27 UTC, after reviewer run 1095 (its S13): WHAT THE TRADER READS THAT IS NOT A PIECE'S OWN COLUMN, and so is not among the 37. From a handed row of `stack-lines`: `table`, `key`, `origin_position_on_tape`, `origin_own_quote_steps`, `origin_other_quote_steps` (`tools/decider/stack_trader.py` 186, 248 to 252, 292). From the stored row of the tick: `position_on_tape`, `received_time_ns`, `action`, `price`, `exchange_event`, `ends_exchange_event` (197 to 201, 242). THE LINE ABOVE THAT BEGINS "NOT YET KNOWN" IS ANSWERED: the trace is done and audited; what stands on what is in `THE_NEW_LIST_FROM_SCRATCH_WHAT_THE_REAL_TIME_ROOT_MAKES_20261227.md` beside this page.
