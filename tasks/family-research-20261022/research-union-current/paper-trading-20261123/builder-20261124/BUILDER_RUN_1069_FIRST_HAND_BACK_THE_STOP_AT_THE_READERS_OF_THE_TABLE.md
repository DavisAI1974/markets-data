# Builder run 1069 (2026-12-27 UTC, forty-ninth session): its FIRST hand-back, word for word: the stop at the brief's point (2), before anything was written (the main session's answer is the dated addition at the end of its brief; the run then went on)

BUILDER RUN 1069, HAND-BACK. STOPPED AT THE BRIEF'S SECOND STOP. Nothing is written in either repository, nothing is committed, and the known-at check was not run. (1) passes. (2) does not: once the 25 layers have entries, the decider door's planes path would open them and list them in its after-the-fact file, which it could not do before. It would hand none of them to a decider.

COMMITS: none.
- `/home/user/Markets` is still at `77f5e03`. Run 1066's uncommitted edits to `tools/kgraph/known_at.py` and `tests/agent_program/test_known_at.py` are untouched. Run 1067's files are untouched.
- markets-data: the known-at source JSON is untouched.

(1) PATHS: PASSES
Read by `plane_catalog` from `/home/user/planes.git` at `2b98c858` (2023-10-02), `38bc3d57` (2023-10-03) and `e8f92c18` (2023-10-17).
- The union holds 763 layers. Exactly the 25 have no entry. The only entries with no layer are stack-calls, stack-closes and stack-lines.
- Every file of the 25 layers on all three branches lies under `afterwards/`. None lies beside the rows.

The paths are below. `<d>` is 20231002, 20231003 or 20231017. The full list, path by path, is in `/home/user/out/r1069/paths.out`.
- Under `afterwards/swing-fitting/`:
  - `research-fitting-{calls,starts,groups-calls,groups-starts,sets-calls,sets-starts}-<d>.parquet`
  - `research-fitting-counts-calls-<d>-part01..03.parquet` (10-17 has part01..02)
  - `research-fitting-counts-starts-<d>-part01..04.parquet`
  - `research-fitting-walk-stacks-{first-lays,second-lay,third-lay}-<d>.parquet`
  - `research-fitting-walk-trades-{first-lays,second-lay,third-lay}-<d>-part00.parquet`
- `afterwards/swing-turns/research-{swing-turns,line-humps-and-price}-<d>.parquet`
- `afterwards/look-ahead/research-look-ahead-{moves,readings}-<d>.parquet`
- `afterwards/price-swings/research-price-swings-<d>.parquet`
- `afterwards/swing-bails/research-swing-bails-<d>.parquet`
- `afterwards/swing-candidates/research-swing-candidates-<d>.parquet`
- `afterwards/swing-lows/research-{swing-lows,swing-lows-candidates}-<d>.parquet`
- `afterwards/swing-rides/research-swing-rides-<d>.parquet`
- `afterwards/swing-trades/research-swing-trades-<d>.parquet`

Receipts beside them, from the branch listing (matched by name, not opened):
- swing-fitting holds `FITTING-<d>.json`, `FITTING-COUNTS-<d>.json` and `FITTING-WALK-{first-lays,second-lay,third-lay}-<d>.json`. The obvious matches are calls and starts to FITTING, the counts layers to FITTING-COUNTS, and each walk layer to its lay. Which receipt covers groups and sets cannot be told from the names, so I would leave it out for those four.
- The other folders hold one receipt each: SWING-TURNS (for swing-turns and line-humps-and-price), LOOK-AHEAD, PRICE-SWINGS, SWING-BAILS, SWING-CANDIDATES, SWING-LOWS (for both lows layers), SWING-RIDES and SWING-TRADES.

(2) READERS OF THE TABLE

No change for these:
- `tools/decider/feed_rows.py`: split and placing_entry at 309-310, IN_PACKET at 280-281, 319, 463 and 503. `layer_files` skips the top folder `afterwards/` (about lines 86-89), so the feed never sees the 25.
- `tools/decider/feed_counts.py` 119-127: only the layers the walk handed.
- `tools/decider/row_deciders.py` 621-626: resolves only columns its own build names. Line 72 is text only.
- `root/research_steps.py` 198-201, 350-351, 516-519, 555-575: works over `layer_files`, so top folder only.
- `root/swing_candidates.py` 179-188: loops `ka.layers()` but globs the top of the rows folder and takes only kind `tick`.
- `tools/decider/closing_pieces.py` 78 and `closing_options.py` 432, 435: text references only.
- The programs that read `afterwards/...` files by their own path (`tools/decider/research_*.py`, `root/swing_*.py`, `root/stack_layers.py`, `root/fitting_walk.py`) do not go through the table.

THIS ONE CHANGES: `tools/kgraph/signal_packet.py`, reached from `tools/decider/serve.py` when a planes source is given (build and leakage check at 336-338, `plane_state` and `plane_afterwards` at 412 and 415).
- `plane_catalog` (864-875) lists every path on the branch, `afterwards/` included.
- `plane_state` (899-937) builds a `PlaneLayer` for every key. That reads every part's blob and calls `ka.split` (702), which raises for a layer with no entry. Neither file catches `KnownAtError`. So on today's branch tips the planes path raises at the first research layer without an entry, and builds no packet.
- With entries of kind `afterwards` it would do three things:
  - Open and read all 25.
  - Put them in `not_placed` with `PLANE_AFTERWARDS_WHY`.
  - List each in `afterwards_layers.json` by path, sha256 and row positions (1081-1099). All 25 are over `AFTERWARDS_COPY_ROWS` = 5000 on all three trade days, so no cell of them is copied (`/home/user/out/r1069/copy.out`).
- A decider is handed none of this. `build` removes unplaced layers stored under `afterwards/` from the names it gives (1295-1297), and `afterwards_layers.json` is written outside the mailbox.

So the answer is: it would newly OPEN and JOIN them (by reference, in the after-the-fact file). It would not HAND them. The brief's stop says "open, join or hand", so I stopped. This is from reading the code; I did not run serve or build a packet. It also means the door with a planes source appears broken on the current tips until these entries exist. I did not run any test that uses the real branches that way.

WHAT THE MAIN SESSION HAS TO DECIDE
Is this opening accepted? It is what the planes path already does by its code for any layer whose columns are all `afterwards`. I see no way to make the known-at check green without entries, so my recommendation is to accept it, with a reviewer's read of `signal_packet.py` 899-937, 1044-1103 and 1283-1297 if wanted.

If accepted, the brief's note needs one more phrase, because "which the feed never opens" is not the whole story. Suggested addition: "the planes path of tools/kgraph/signal_packet.py reads them only to list them by reference in the after-the-fact file, never in a packet".

A new run would then do (a), (b), (c), the check and the commit as briefed. The counts to bring up in the check follow from (1): the union goes from 738 to 763. `63 + 675` and `len(added) == 675` should go to `63 + 700` and `700`. I expect 622 (10-02 footers) to move to 647, the figure run 1066 saw fail; that also means `SPLIT`, `TOTALS` and `DAY_TOTALS` need the new layers.

ASSERTIONS CHANGED: none. CHECK: not run, so there is no last line and no `EXIT=` line.

LEFT ON DISK: `/home/user/out/r1069/paths.out` and `/home/user/out/r1069/copy.out`. I deleted my two scripts there. No pytest scratch folder was made.

SLIPS
- One command wrote `copy.py`, ran it, and also did some reads, where the head asks that an edit and a run be kept apart.
- I read line ranges of `signal_packet.py`, `serve.py`, `feed_rows.py`, `research_steps.py` and others that the brief did not list, to answer (2).

I printed no result of any table, opened nothing of 2023-10-18 or 10-16, and did no push, fetch or pull, paper run or cloud tool. No command was retried.

TOOL CALLS: 19 including this one (limit 70).
