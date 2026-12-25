# Builder run 1014 (Sonnet), ticket 50, job B of the wiring build plan: the tape trades counted in the last 20 seconds at every tick

Its brief: `run-plans/briefs-s41-20261225/run-1014.md`; its plan `run-plans/run-1014.json` was written late and says so. Working copy `/home/user/wt/b1014`, branch `b1014counts`. Its hand-backs, word for word.

## Hand-back 1: the proposal, nothing built

# Builder run 1014 (Sonnet): ticket 50, job B, the PROPOSAL; nothing built

Working copy `/home/user/wt/b1014` is on `b1014counts` at `a46a1c1`, with `git status` clean. The only file I made is my measuring script and its output, in `/home/user/out/b1014/` (`measure.py`, `measure-1.txt`). The proposed module is a new calculation, `trade_counts`, giving a new layer `calc-trade_counts`.

## To decide before I build
1. **Where the refusal of trade day 2023-10-18 goes.** I recommend it goes in my checks only, which name just the three research trade days. The module has no run of its own, and the four trade days are its standing scope. If "the module's own runs by the builder refuse" means in the code, I add a guard in `calculate()` that raises on a tick labelled 2023-10-18. That guard would refuse your runs and any later test run too.
2. **The recount goes in `root/checks.py`.** `part2.run` calls `checks.CALC_CHECKS[name]`, so a new calculation cannot run without a recount function there. I read this as "what a new calculation needs".
3. **`tests/root/test_tape.py` must not be run whole.** Its raw-tape tests loop over all four trade days, 2023-10-18 included. I would run only `-k test_calculation_code_cannot_read_the_tape_itself`.
4. **The raw file `NG_v0_mbo_20231017` holds the first hours of trade day 2023-10-18.** Loading the week of 2023-10-17 reads them into memory, although the gate never passes them. My checks therefore use stored rows for 2023-10-03 and 2023-10-17, and raw tape only for 2023-10-02.
5. **Commit attribution.** `head.md` says "Claude Fable 5.2", while the session's attribution reminder says "Claude Sonnet 5.6". I will use Sonnet 5.6 unless you say otherwise.
6. **The limits file `run-plans/run-1014.json` does not exist.** `run-plans/` did not show it at either look. I report against the figures in your message.

## 1. How `flow_peak` makes its three sizes (`root/calcs/flow_peak.py`)
- **Lines 58-59.** A deque of `(received, side, size)` and three running sums: `bought`, `sold`, `no_side`.
- **Lines 96-99.** A received time that goes backwards is refused.
- **Lines 102-107.** While the oldest trade has `received_old + 20 s <= received`, it leaves. So a trade is inside exactly when `now - 20 s < t <= now`, and one exactly 20 s old is out.
- **Lines 87-93.** `_drop` takes the size off its side. Any side that is not `B` or `A` counts as no side.
- **Lines 110-119.** If this tick is a trade, it is appended and added to its side.
- **Line 140.** The row's three sizes are the running sums after those steps.
- **Lines 162-164.** It reads `ts_recv`, `action`, `side` and `size` from raw records; it has no `READS`, so it uses the tape gate.
- **"This tick included", for two ticks of one nanosecond.** The ticks are fed one at a time in tape order. The first one's row holds itself and not the second; the second's row holds both. Strictness is by place on the tape.

## 2. How it is added to the runner
| File | Lines | Change |
|---|---|---|
| `root/part2.py` | 29-31 | import `trade_counts` |
| `root/part2.py` | 34-37 | add to `CALCS` |
| `root/part2.py` | 38-57 | add to `LAID_OUT`: "WIRING_BUILD_PLAN_20261225.md, job B; Greg's go to build" |
| `root/checks.py` | before 1952, and 1953-1957 | a recount function and its `CALC_CHECKS` entry |
| `root/checks.py` | in `playback_cuts` (from 1960) | one extra cut between two trades of one nanosecond |

- `root/run.py` takes its choices from `CALCS` (line 48), so it needs no change. `root/pod.py` is not touched. There is no new constant for `DECLARED_CONSTANTS.md`.
- **Writing beside the rows.** `part2.run` (lines 126-180) writes `calc-trade_counts-<day>-partNNN.parquet` (`position_on_tape` and three int64 columns, one file per rows file) and `CALC-trade_counts-<day>.json`. Rows of no trade day stay empty.
- **It has to be its own layer.** The runner writes one layer per module. Putting the counts in `calc-flow_peak` would mean changing `flow_peak.py` and rewriting stored files.
- **The recount.** A whole-column method from the stored rows: running counts minus those at `searchsorted(r, r - span, 'right')`. It also compares with the stored `calc-flow_peak` on every tick (count 0 exactly where size 0, else 1 <= count <= size). Your full run would then prove that on all ticks.

**Placing the layer in the daily files is one step with these, all yours:**
- the known-at entry in `known_at.py`, and in its markets-data source JSON with a new `SOURCE_COMMIT`;
- `test_known_at.py`: `SPLIT` gains `'calc-trade_counts': (4, 0, 0)`, `TOTALS` becomes `(1187, 439, 37)`, and 63 layers become 64;
- the layer lists in `test_decider.py` (near lines 423 and 638).

`test_known_at.py` fails both on a stored layer with no entry and on an entry with no stored layer. I did not read the `calc-` handling in `tools/kgraph/signal_packet.py` (lines 488, 823) or in the `tools/decider` research programs.

## 3. The module, `root/calcs/trade_counts.py`
```python
from root.calcs import flow_peak          # its span and codes, imported so they cannot drift

COLUMNS = [
    ('trades_bought_20s', 'Tape trades bought by aggressors in the last 20 seconds, this tick included. A count, not a size.'),
    ('trades_sold_20s', 'Tape trades sold by aggressors in the last 20 seconds, this tick included. A count, not a size.'),
    ('trades_no_side_20s', 'Tape trades of the last 20 seconds that the tape gives no side for. In neither count above.'),
]
NAMES = [n for n, _ in COLUMNS]
TEXT, YES_NO, DECIMALS, TABLES = set(), set(), set(), {}

class TradeCounts:
    """One trade day, forward only."""
    def __init__(self):
        self.window = collections.deque()          # (received, which of the three)
        self.held = [0, 0, 0]
        self.last_received = None
        self.counts = collections.Counter()

    def tick(self, position, received, action, side) -> tuple:
        if self.last_received is not None and received < self.last_received:
            raise ValueError(f'the received time goes backwards at position {position}')
        self.last_received = received
        while self.window and self.window[0][0] + flow_peak.FLOW_SPAN_NS <= received:
            self.held[self.window.popleft()[1]] -= 1
        if action == flow_peak.TRADE:
            which = 0 if side == flow_peak.BUY else 1 if side == flow_peak.SELL else 2
            self.window.append((received, which))
            self.held[which] += 1
            self.counts['trades'] += 1
        self.counts['ticks'] += 1
        return tuple(self.held)

    def result(self):
        return dict(self.counts)
```
`calculate(ticks, counts=None, tables=None)` has the same shape as `flow_peak`'s (lines 157-166) and is fed by `tape.for_calculations()`. There is no `READS`, no file access, no rounding and no cut-off.

## 4. The checks, `tests/root/test_trade_counts.py`
**What `test_flow_peak.py` reads:** `$MARKETS_DATA/data/nymex_mbo/ng_v0_oct2023`, the week of 2023-10-02 (files `20231001` and `20231002`), through `part2.gated`, first 60,000 ticks. It recounts only every 997th row and peak rows. Mine checks every tick.

**What that stretch holds (measured):**
- 60,000 ticks, 2,249 trades.
- 293 ticks have a later trade in their own nanosecond.
- Ticks at zero and above zero: bought 14,013 and 45,987; sold 20,020 and 39,980; no side 53,147 and 6,853.

**The checks:**
1. **Against `flow_peak`'s sizes, every tick, each side.** Count 0 exactly where size is 0, else 1 <= count <= size. It runs against `flow_peak` on the same ticks and against the stored `calc-flow_peak` columns. A missing stored file fails the check; it does not skip.
2. **Against a straight count, every tick.** The stretch's own trades at places at or before the tick with `received > now - 20 s`.
3. **Strictness, all 293 ticks.** The count equals the by-place count. The count of the whole nanosecond is larger by exactly the later trades.
4. **Program starts with later trades in their nanosecond.** I reproduced 26 | 28 | 33 (of 1,794 | 1,895 | 1,672).
   - Their indexes run up to 817,278, so a forward run reaching all of them is nearly a whole day.
   - Instead, for each start a fresh `TradeCounts` is fed only the stored rows (through `rows_for_calculations`) received within the 20 s up to the start's place.
   - At the 8 such starts inside the first 60,000 ticks of 2023-10-02, the check also asserts this equals the forward run.
   - The start positions come from `crypto-ng-tick-program-trades` (`onset_position_on_tape`), read by the check only.
5. **Playback.** A cut between two trades of one nanosecond gives the same values as the longer run.
6. **The recount function.** Run on a real head slice of the stored rows and `calc-flow_peak`, written under the check's `--basetemp`.

**Not checkable on real tape:** a tick received exactly 20 s after a trade occurs 0 times on all three research trade days. The `<=` at that edge is the same expression as `flow_peak` line 102, but no real case exercises it.

The zero-exactly-where-zero rule needs no trade of size 0. There are 0 of them on all three days.

At build time I will `grep` for every check file naming `part2` or `checks`. Any that would open 2023-10-18 I will list for you instead of running.

## 5. Cost of a full run
| Trade day | `flow_peak` seconds (receipt) | Ticks | Its output, bytes |
|---|---|---|---|
| 2023-10-02 | 36.6 | 819,783 | 2,689,917 |
| 2023-10-03 | 26.6 | 878,671 | 2,957,496 |
| 2023-10-17 | 30.9 | 845,246 | 2,646,576 |

The seconds cover calculation, writing, recount and playback. The receipts hold no memory figure, so full-run memory is unmeasured; take the heavy lock the first time.

My measuring script peaked at 615 MB with 4.9 s wall. It read three days' stored rows, loaded the week of 2023-10-02 and ran `flow_peak` over 60,000 ticks (0.32 s). That is not a full-run figure.

## 6. Known-at entry (proposed, not written)
```python
dict(layer='calc-trade_counts', columns='ALL', kind='tick', time=None, pos='position_on_tape', strict=False, via_rows=True, note='',
     shown_by='root/calcs/trade_counts.py, TradeCounts.tick: a row counts only trades already given to it, at or before its own place on the tape; no column is filled at a later tick; tests/root/test_trade_counts.py (ticks that share a nanosecond)'),
```

## What I read, and my counts
- **Read in part:**
  - `root/checks.py`: lines 265-380, 1952-2009 and the list of definitions.
  - `known_at.py`: lines 1-70 and 186-232.
  - `test_known_at.py`: lines 75-240. `test_decider.py`: two short stretches.
  - `DECLARED_CONSTANTS.md`: lines 18-30.
  - Standing brief: lines 1-48 and 324 to the end.
- **Read whole:** the brief, the common head, the build plan and entry H-17. `flow_peak.py`, its check, `tape.py`, `test_tape.py`, `part2.py` and `run.py`.
- **Tool calls:** 32, hand-back apart: Read 18 (one was the missing limits file), Bash 9, Grep 5. Planned limit 200.
- **Time:** the measuring command went to the background after 600 s. By its own peak line it ran 4.9 s, so I take the rest to be the wait for the heavy lock.

I wait for your message, after the reviewer's read, before building.


## Hand-back 2: job B is built (two local commits, `b2726b1` and `0791df8`, on `b1014counts`)

# Builder run 1014 (Sonnet): ticket 50, job B is built

**Built.** My new check file passes (14 passed), as do `test_flow_peak.py` and the one `test_tape.py` check. **Not everything else is green:** four other check files or checks fail. I see no path from my change to any of them, but I did not run them at `a46a1c1` to prove it.

**Commits** (Markets, `/home/user/wt/b1014`, branch `b1014counts`, tree clean, nothing pushed):
- `b2726b1`: `root/calcs/trade_counts.py` and `tests/root/test_trade_counts.py`.
- `0791df8`: `root/part2.py`, the recount in `root/checks.py`, `root/run.py`'s docstring, `root/DECLARED_CONSTANTS.md`, the recount checks, and one mend to the module. I had written a bare `2` for the third column, which `test_no_hidden_numbers` forbids; the three columns are now named from `range(len(NAMES))`.

All six of reviewer 1017's points are in. `playback_cuts` is unchanged.

## My checks, on tip `0791df8`
| Check | Last line | Peak |
|---|---|---|
| `tests/root/test_trade_counts.py`, whole (run on the content committed as `0791df8`) | 14 passed in 11.82s | 869 MB |
| `test_tape.py -k test_calculation_code_cannot_read_the_tape_itself` (same content) | 1 passed, 9 deselected | 36 MB |

## The other files naming `part2` or `checks`, each once on `0791df8`
| File | Last line | Peak |
|---|---|---|
| `root/test_flow_peak` | 2 passed | 296 MB |
| `root/test_peak_story` | 1 passed | 286 MB |
| `root/test_exhaustion_shapes` | 11 passed | 447 MB |
| `root/test_research_after` | 9 passed | 383 MB |
| `root/test_store` | 4 passed in 272 s | **9,815 MB** |
| `root/test_outside -k test_no_hidden_numbers` | **1 failed** | 38 MB |
| `agent_program/test_research_cases` | 23 passed, 7 skipped (L1 layers not on this machine) | 1,230 MB |
| `agent_program/test_feed_rows` | 19 passed, 11 skipped (platform at `43bd591`, checks on `de2d342`) | 3,945 MB |
| `agent_program/test_research_exhaustion_hold` | 6 passed | 3,613 MB |
| `agent_program/test_research_prebirth_combine` | **1 passed, 7 errors** in 2,944 s | 4,107 MB |
| `agent_program/test_research_sheet` | 17 passed | 591 MB |
| `agent_program/test_research_combine` | **2 failed, 27 passed** | 2,559 MB |
| `agent_program/test_research_uncovered_fires` | 7 passed | 1,083 MB |
| `agent_program/test_research_rules_pieces` | 5 passed | 3,832 MB |
| `agent_program/test_research_tail_reads` | 10 passed | 218 MB |
| `agent_program/test_research_read32` | 6 skipped (stored combine or scratch outputs absent) | 83 MB |
| `agent_program/test_research_rules_coverage` | 5 passed | 602 MB |
| `agent_program/test_research_prebirth` | **1 failed, 10 passed** | 3,852 MB |

**The failures:**
- **`test_no_hidden_numbers`:** it stops at `root/calcs/in_play.py:36`, a file I did not touch. I listed every offender separately (`/home/user/out/b1014/numbers.py`, output `numbers-tip.txt`): none is in `trade_counts.py` or in my recount. Because it stops at the first offender, this check cannot currently guard either of them.
- **`test_research_prebirth_combine`:** `KeyError: 'stretch | CX01 (entry) | against it'` at `tools/decider/research_combine.py:400`.
- **`test_research_combine`:** one failure is in the ledger already at `a46a1c1`, with the same figures (middle [111, 104, 81]). The other (line 381, 689 against 691) is not in the ledger line. That line says 5 checks were skipped there for want of `after/20231002`.
- **`test_research_prebirth`:** line 103, the file set has two extra `...known-only-afterwards.csv` names.

The last three, and the tools they test, use only `checks.need` and `checks.CheckFailed`, which I did not change, and nothing from `part2`.

**One stop:** the first background run of these files hit its 7,200 s limit, mostly taken by the lock and the 49-minute file. I ran the four files not yet finished in a second command. `test_research_tail_reads` had only just begun at the stop.

## Not run, and why
- **`tests/root/test_rows.py`:** it reads all four trade days, 2023-10-18 included.
- **`tests/root/test_research_steps.py` and `test_decider.py`:** you forbade them.
- **`test_pin.py`, `test_book_totals.py`, `test_quote_runs.py`:** they only mention `root.run` or `root.checks` in a docstring. `test_pin.py` also holds figures for the 18th.
- **The rest of `test_tape.py` and of `test_outside.py`:** the other tape checks open the 18th's week.
- **Files that import a `tools/decider` program which in turn imports `checks`, without naming it themselves** (`test_research_ends.py`, for example): not searched for and not run.

## For the full run
`part2.run` has never been run end to end with `trade_counts`, since that needs a whole trade day. Its stream, compute, write, recount and playback pieces were run on the real 60,000-tick stretch.

From a Markets checkout holding the two commits, once per trade day (20231002, 20231003, 20231017):
```
MARKETS_DATA=/home/user/markets-data flock /home/user/tmp-pytest/heavy.lock /home/user/out/bin/peak \
  python3 -m root.run calc trade_counts 20231002 \
  --tape /home/user/markets-data/data/nymex_mbo/ng_v0_oct2023 \
  --rows /home/user/out/rows/20231002 --out <output folder>
```
- **Needs in `--rows`:** `rows-<day>-part*.parquet` and `calc-flow_peak-<day>-part*.parquet`.
- **Writes:** `calc-trade_counts-<day>-part000..NNN.parquet`, one per rows file, and `CALC-trade_counts-<day>.json`.
- **2023-10-17:** the run loads raw file 20231017, which holds the first hours of trade day 2023-10-18. The label test in `part2.gated` keeps them out of the calculation, but they are in memory. Decide this before starting it.
- **Memory:** unmeasured for a whole day.

## For the placing
- **Order:** the known-at entry goes in before or with the files. Without it `PlaneLayer` raises and the whole packet fails.
- **Source JSON:** the entry also goes into the markets-data known-at JSON, with a new `SOURCE_COMMIT` and `layers_counted` 64.
- **`test_known_at.py`:** `SPLIT` gains `'calc-trade_counts': (4, 0, 0)`, `TOTALS` gains 4, and 63 layers become 64. Count again if builder 1010's entries go in first.
- **`test_decider.py`:** `len(by_entry) == 50` becomes 51, and the layer lists gain the new layer.

The entry:
```python
dict(layer='calc-trade_counts', columns='ALL', kind='tick', time=None, pos='position_on_tape', strict=False, via_rows=True, note='',
     shown_by='root/calcs/trade_counts.py, TradeCounts.tick: a row counts only trades already given to it, at or before its own place on the tape; no column is filled at a later tick; tests/root/test_trade_counts.py (ticks that share a nanosecond)'),
```

## My figures against `run-plans/run-1014.json`
- **Tool calls:** 57, hand-backs apart: Bash 29, Read 21, Grep 5, Write 2. The limit is 200.
- **Wall time:** over the 10,800 s limit. From my first measurement file (19:11 UTC) to 23:04 UTC is about 13,900 s, mostly check runs and waiting for the heavy lock.
- **Tokens:** I cannot see my total.
- **Commit attribution:** Claude Sonnet 5.6, as you said.

My scripts and every check's output are in `/home/user/out/b1014/`; my temp folders are removed.