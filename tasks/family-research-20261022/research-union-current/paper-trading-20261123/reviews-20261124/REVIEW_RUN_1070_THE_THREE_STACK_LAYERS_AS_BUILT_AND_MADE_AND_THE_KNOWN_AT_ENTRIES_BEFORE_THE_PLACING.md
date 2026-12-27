# Reviewer run 1070 (2026-12-27 UTC, forty-ninth session): its hand-back, word for word (the three stack layers as built and made, on the real stored rows of the three research trade days, and the known-at entries, read before the layers are placed on the daily files)

REVIEWER RUN 1070 (forty-ninth session, 2026-12-27 UTC): THE THREE STACK LAYERS AS BUILT AND MADE, AND THE KNOWN-AT ENTRIES, READ BEFORE THE PLACING

Read at Markets `77f5e03` and `a992914`, and markets-data `1705ce11` and `5dda8274`. Branch tips in /home/user/planes.git: `2b98c858` (2023-10-02), `38bc3d57` (2023-10-03), `e8f92c18` (2023-10-17). Read only. No sum, no count of above or below and no trade's result was printed.

IN SHORT
- I found no row, column or emptiness of the three layers that is knowable later than the time the layer places it at.
- Every made row lies on its gated stored row at that row's received time, on all three trade days.
- I remade the closing ticks from the tape by the ways' own definitions: b1, bq, b2, b3, x1, x2, j1 and j2 on every line, x3p and x3q on every 25th line. None differs.
- The three stack entries are true. The feed's own code hands each row at its own tick and never before.
- ONE MUST, in words only: a sentence in the 25 afterwards entries is untrue for at least 12 of them. It touches neither the three layers nor their entries nor the feed. THE LAYERS NEED NOT BE MADE AGAIN.
- `tests/agent_program/test_decider.py:675-679` holds figures that are already behind the branch, and the placing moves them again. No hand-back names it (point 4c).

## 1. THE PROGRAM AGAINST THE PLAN

**`stack-lines` (placed at the origin): no column or row is later than the origin.**
- `table`, `key`: keys (`root/stack_layers.py:112-113`).
- `kind`, `side`: start print's own tick, or the call's own place (:114-116).
- `apart` (:117): `no_start`, `no_way_out_read`. Both look only at prints of the origin's own event (`root/swing_fitting.py:869-873`).
- `apart_free` (:118-119): made from `seen_at_its_tick`, `no_way_out_read` and the tick (`root/fitting_walk.py:134`).
- `dipole_at_the_origin` (:120): `origin_line60`.
- The two origin quote columns (:121-123): `origin_best_bid`, `origin_best_ask` and the side.
- `at_the_origin__<x>` (:127-141):
  - It writes only the codes AT_ORIGIN and NO_LIFE. Any other code of `cat`, `<x>_result` included, leaves the cell empty.
  - An empty cell joins "closed later", "never closed" and "no start", so it tells nothing of a later close.
  - Only bq and x3q are filled on any of the three trade days.
- `m__<member>`, 317 of them (:143-149): the group is written as the walk holds it. I followed the four whose source columns are later than the origin (next paragraph).
- THE ROW'S EXISTENCE: every line of both tables has an origin on all three trade days, so no line is left out for a later reason.

**The comment at :48 is not exact.** It calls `at_the_origin__<x>` "the one derived column whose source column's word is later than the origin". Four members are of that kind too:
- `life_at_the_quote`, from bq's word (`root/fitting_counts.py:210-212`);
- `back_of_own_quote_steps_from_bail_2` and `back_of_other_quote_steps_from_bail_2` (:226-229);
- `back_of_is_at_the_origin` (:230-233).

Their values are known at the origin:
- "no life" is the origin's own quote against the level.
- The two quote members are filled only where the back start's origin is after bail 2's tick (`root/swing_fitting.py:1014-1020`).
- The last joins "had not closed" and "never closed" in one word.

The receipt gives these four only the maker's word (`fitting_counts.py:239`), without the reason it gives for `at_the_origin__<x>`. This is a note.

**`stack-calls` (placed at the call's tick): no column is later.** Every column's word is the call's place, the call's tick or a key. The standings and the 51 counts are made over the calls up to and with this one (`swing_fitting.py:670-701`).

**`stack-closes` (placed at the closing tick): THE CHOICE OF ROWS IS FREE OF ANYTHING LATER THAN THE CLOSING TICK.**
- The walk's `closed` reads `<x>_result`, known at the event's end. The program asserts at :198 that it equals (`<x>` == "closed") and not `apart`. The first is known at the closing tick, the second at the origin.
- A close with no own-side quote at the event's end is kept (it is in `CLOSED_LATER`), so a row's presence does not tell of that quote either.
- I read `<x>` and `<x>_position_on_tape` straight from the placed tables. The set of rows is the same for all ten ways on all three trade days.
- bq and x3q always close on an event's last row (0 exceptions).

**The refusals do what M1 says.** They are checks of DECLARED words, not of values. These faults would pass them:
- values from one column with another column's name given as the source (`put` never links the two);
- a wrong word given by the maker of a named reading (`fitting_counts.py:239`);
- a wrong cell of `at_the_origin__bq` or `__x3q`;
- a close at a wrong later stored row;
- a dropped close.

The check catches the first and the last three against the walk's arrays. A wrong maker's word is caught by neither.

**The order is N2's.** Each file's full key is strictly increasing, so rows sharing a placing key stand in a said order.

## 2. THE MADE FILES ON THE REAL ROWS (all three trade days, every row unless said)

| measured | 2023-10-02 | 2023-10-03 | 2023-10-17 |
|---|---|---|---|
| gated stored rows | 819,783 | 878,671 | 845,246 |
| lines / calls / closes | 28,954 / 7,005 / 258,286 | 30,659 / 7,158 / 273,065 | 28,593 / 6,413 / 253,846 |
| (a) a place not gated, or another received time (each file) | 0 / 0 / 0 | 0 / 0 / 0 | 0 / 0 / 0 |
| (b) origins not their event's last row | 0 | 0 | 0 |
| (c) closes at or before the origin; closes with no line | 0; 0 | 0; 0 | 0; 0 |
| (c) one line and way twice; closes on an `apart` line | 0; 0 | 0; 0 | 0; 0 |
| (d) origin quotes that differ, own and other (mirrored for a sell) | 0 and 0 | 0 and 0 | 0 and 0 |
| (d) origin quotes empty | 0 | 0 | 0 |
| (e) columns beginning `after.` | 0 | 0 | 0 |
| (e) full keys strictly in order | all three | all three | all three |
| (f) sha256, bytes, rows equal the receipt's | yes | yes | yes |
| `at_the_origin__bq` filled / `__x3q` filled | 7,133 / 7,133 | 7,559 / 7,559 | 7,911 / 7,911 |

- The tables and the stored rows on this machine have the sha256 the receipts name.
- Columns: 338, 65 and 5. Row groups hold at most 2,000 rows.

**Beyond what was asked:**
- EVERY `m__` COLUMN READ A SECOND WAY with pyarrow: 207 straight from the stored columns, 110 remade by my own code. `life_at_the_quote` came from the stored quote and the level, not from bq's word; `back_of_is_at_the_origin` from the places.
  - 316 of 317 have no cell that differs.
  - The 317th, `m__start_steps_from_the_bail_level`, holds the walk's own word on the starts' lines (point 6), so it is no fault.
- `apart`, `apart_free`, `dipole_at_the_origin` and the origin times: 0 differ.
- THE CLOSING TICKS REMADE FROM THE TAPE (prints, settled quotes, the two line columns):
  - b1, bq, b2, b3, x1, x2, j1, j2 on every line whose ways are read: 27,716 / 29,434 / 27,388 lines.
  - x3p and x3q on every 25th line: 1,108 / 1,177 / 1,095 lines.
  - 0 differ, in the tick or in there being none.
- KNOWN WORDS: 446 of the receipt's words a trade day held against the tables' own receipts: 0 differ. The remaining 111 source names are named readings and the word "the line's table", which those receipts do not hold.

## 3. THE CHECK `tests/root/test_stack_layers.py`

**A real second reading (pyarrow on the placed tables):**
- `kind`, `side`, the origin's place and ten members (:134-162);
- the whole of `stack-calls` (:166-190);
- every placing time and place through the rows gate (:211-225).

**Held only against the walk's own arrays (:108-130, :194-207):**
- `apart`, `apart_free`, `dipole_at_the_origin`, both quote columns, `at_the_origin__<x>`;
- 307 of the 317 members;
- THE WHOLE CHOICE OF `stack-closes` (which line, which way, which tick).

A wrong build by `root/stack_layers.py` is caught for every column. A fault inside `Day` would be written and pass. My reading in point 2 covers that gap for these three trade days.

**Not held at all:** the receipt's `columns` words. Only the names are compared (:233), so a wrong word in a receipt passes.

**Faults not among the four deliberate ones (:256-263):**
- a place that is not a gated row;
- a member laid by a third or a tenth;
- a later word in `stack-lines` or `stack-closes` (only `stack-calls` is tried);
- an `after.` name;
- a column whose declared source is not its real one;
- a dropped or doubled close, and a wrong order. Test arms hold these two; no fault tries them.

NOTE: I would add a pyarrow reading of the closes and the made members when the file is next touched.

## 4. THE KNOWN-AT ENTRIES

**(a) The three stack entries are true.**
- I ran the committed text's own `_fact_rows` and `_known` (`feed_rows.py:223-263` at `77f5e03`) over every row of each file.
- On all three trade days, 0 rows are not known at their own tick and 0 are known at the gated tick before it. No row has an empty time, and the order out is the file's.
- `classify` gives each file the right layer name.

**(b) All 25 lie only under `afterwards/` on all three branches.** No layer key is in both places, and no layer of any branch is without an entry.

BUT THE NOTE THEY SHARE IS UNTRUE IN PART (MUST 1). `tools/kgraph/known_at.py:762` and the `placed` text of the 25 lines say "the known word of each of its columns is in the layer's own receipt beside it". Read on all three trade days:
- 12 layers have no known word for any column in any receipt beside them:
  - `research-fitting-{counts,groups,sets}-{calls,starts}`: FITTING-COUNTS holds one sentence for all groups ("every group is made from a whole cell and is known only afterwards") and words for the source members only;
  - the six `research-fitting-walk-...` layers.
- `research-swing-candidates` names 184 of its 703 columns; the rest stand under one text, `at_columns`.
- `research-swing-turns` has one blanket sentence: "only afterwards, every column".
- "which receipt beside it covers this layer cannot be told from the names" (groups and sets) can be told: FITTING-COUNTS lists those files by name with their sha256.

The kind, `afterwards`, is right for all 25.

**(c) The changed check.**
- One assertion says less than on `4e9eb27`: the equality of the table's layers and the branches' now subtracts `NOT_PLACED_YET` (`test_known_at.py:381`, and the counts at :531). It is paired with :382 and :532, which hold the three as entered and on no branch. That is what M2 asked. A name added to that list would excuse any unplaced layer, so the list must be emptied at the placing.
- THE FIGURES ARE THE BRANCHES' OWN. I made them again from the footers: 647 layers on 2023-10-02, a union of 763, 4,747 columns on each trade day, and each of the 25 per-layer counts equal on all three. 40,500, 40,427 and 44,210 are the old figures plus 4,747. 700 is 763 less 63.

WHAT MUST CHANGE IN `test_known_at.py` WHEN THE THREE ARE PLACED:
1. `NOT_PLACED_YET = ()` (:351). Lines 382 and 532 then hold trivially.
2. `SPLIT` gains `stack-lines` (338, 0, 0), `stack-calls` (65, 0, 0), `stack-closes` (5, 0, 0).
3. `TOTALS` to (3054, 40500, 17). `DAY_TOTALS` for 2023-10-03 to (3034, 40427, 17), for 2023-10-17 to (3054, 44210, 17).
4. 647 to 650 (:378); 763 to 766 (:381); 63 + 700 to 63 + 703 and 700 to 703 (:531).
5. The comments saying 647 layers and "not yet placed" (:348-350; `known_at.py:748-749`).

These follow by arithmetic from the footers of the made files. They hold if nothing else is placed in the same commits.

A SECOND CHECK HOLDS SUCH FIGURES: `tests/agent_program/test_decider.py:675-679`.
- It says 622 layers and 559 apart. The branch has 647 and 584 today, so by reading (not run) it already fails.
- After the placing: 650 and 584; 51 placed beside the rows becomes 54; `EXPECTED_ROOT_LAYERS` (:636-651) gains the three names.

## 5. THE PLANES PATH WITH THE 25 ENTRIES

**From the code: no cell, column name or file name of such a layer reaches what a decider reads.**
- `placing_entry` is None, so the layer goes to `not_placed` (`signal_packet.py:918-921`), never to `ps["layers"]`.
- The packet's lines, `planes_since.json`, `layers.json`, `plane_ids` and `plane_source` are made only from `ps["layers"]`.
- Its name is removed at :1296-1297, and row counts at :1301.
- Its names, columns and place go only to `afterwards_layers.json`, outside the mailbox (`serve.py:421-423`), by reference. All 25 hold more than 5,000 rows on all three trade days, so no cell is copied there either.
- The leak check looks again for `afterwards/` paths and hidden layer names (:1724-1754).

ONE NARROW GAP, not reached today: `planes_named` (:484-487) names parquet files of the markets-data checkout by FILE name, while :1297 and :1750 compare LAYER names. A file such as `research-swing-lows-20231002.parquet` in that checkout would be named to a decider. None of the 25 is there on any of the three trade days.

**Builder run 1069's second statement: so in part.** `ka.split` raises at a layer with no entry (:702). But "neither file catches KnownAtError" is not so: it is a ValueError (`known_at.py:828`), and `serve.py:341-342` catches ValueError. So a question handed to the door with planes was refused with a skip answer, and that layer's name was written into `refused.json` and the answer's reason. With the entries this no longer happens for these layers.

After the placing the door's planes path would put the three stack layers in every packet it builds. M3's "only when asked" holds for the feed alone. Nothing in them is later than the tick.

## 6. WHAT THE TRADER'S BUILDER SHOULD KNOW

- **Two kinds of empty.** In `kind`, `dipole_at_the_origin`, `began_by` and `m__...` an empty reading is the WORD `empty`. In `at_the_origin__<x>` it is a null. In the calls' numbers it is a null.
- **Null counts** (2023-10-02 / 10-03 / 10-17): the 51 counts on 5 / 2 / 2 calls, before the line's first flip; the standings on 7 to 9 / 4 to 6 / 4 to 8 calls. A null standing is not at or above any tenth.
- **`not on this table` has two meanings.** `m__start_steps_from_the_bail_level` says it on every starts' line (21,949 / 23,501 / 22,180), though the join table holds that column: there it is laid by thirds, which the walk refuses. The walk refuses a stack whose starts' table does not hold the member (`fitting_walk.py:642-646`). The layer itself does not say which tables hold it; the receipt's `known` keys (`starts`, `calls`) do.
- **`apart` and `apart_free` differ** on 27 / 28 / 38 calls: no start under one of the ten, a start under a way out without them. Those lines have no close row, and a null in `at_the_origin__<x>`. Read the two flags first; a null there is not leave to start.
- **Most closes fall inside an event:** 179,441 / 191,970 / 182,216 rows are not on an event's last row. The quote is read at the event's end, never on the close's own row.
- **Many rows share a tick:** at most 12 / 13 / 15 lines, 9 / 9 / 8 calls and 595 / 493 / 342 closes. Most closes are of lines no stack holds. j1 and j2 repeat the tick of the part that spoke.
- **The mirror:** quotes are in price steps, a sell's own is minus the best ask, its other minus the best bid, so a sell's are negative. Compare them with the feed's row after turning it into steps and mirroring it.
- **Types:** `table` and `side` int8 (`way` of the calls too); `way` of the closes is a string; keys, places and times int64; flags bool; quotes, standings and counts float64.
- **bq and x3q at the origin** say `no life at the quote` and `closed at the origin`, equal in number on each trade day. Neither gets a close row.
- **If `root/research_steps.py` is run again** after the placing, it would lay the three layers beside every step (:552-573), as the entries place them in the packet. Its present files are not changed by the placing.

## WHAT MUST BE MENDED

**MUST 1 (words only; a MUST by the brief's definition, "an entry untrue"). THE LAYERS ARE NOT MADE AGAIN.**
- Where: `tools/kgraph/known_at.py:762` (`_NOTE_20261227`) and the `placed` text of the 25 lines in the source JSON (`5dda8274`).
- Mend the sentence to: "where the layer's own receipt holds a known word for a column, it is beside it; the counts, groups, sets and walk layers of the fitting hold none column by column, and none of their readings is taken up without its own look at when it is known".
- For the groups and sets, `shown_by` then names FITTING-COUNTS-<day>.json.
- Then `SOURCE_COMMIT` to that commit, and the known-at check run again.
- WHAT IT DOES NOT TOUCH: the kind of any entry, the three stack layers, their entries, or anything the feed or the first paper run reads.

**NOTHING ELSE MUST BE MENDED BEFORE THE THREE LAYERS ARE PLACED ON THE DAILY FILES AND READ BY THE FIRST PAPER RUN.** Notes: the comment at `stack_layers.py:48`; the second readings of point 3; the figures of `test_decider.py`, to be changed with the placing.

## WHAT I COULD NOT SHOW
- The ways x3p and x3q on the lines I did not walk (24 of every 25).
- That the two line columns, the calls and the starts themselves are made without looking ahead. I took reviewer run 1065's read, and read `swing_fitting.py` only in the ranges below.
- The planes path on a real question: read, not run.
- The feed as builder run 1067 is changing it: I read only the committed text.
- That the layers' check ended "10 passed": I did not see those output files' text. The known-at check's ending I saw (15 passed, EXIT=0 2026-12-27T02:42:45Z).

## SEEN ONLY IN PART
- Seen whole: the brief, head, limits, plan, the three hand-backs, run 1065's read, `stack_layers.py` and its check, and the known-at diff (removed lines too).
- `fitting_walk.py`: 40-420, 525-665. `fitting_counts.py`: 40-420; 911-933 cut at 200 characters.
- `swing_fitting.py`: 455-571, 758-921, 955-1032; 196-300, 318-350, 670-757 cut at 330; searches cut at 200 and 260, some by `head`.
- `swing_trades.py`: 60-240; 262-338 cut at 220; 340-405 cut at 260. `swing_lows.py`: 272-317 and a search.
- `signal_packet.py`: 466-872, 878-1200, 1275-1312, 1535-1560, 1722-1947. `serve.py`: 318-430.
- `feed_rows.py` at `77f5e03`: 1-330. `known_at.py`: 815-904 and the diff.
- `test_known_at.py`: 1-60, 345-470, 490-600, cut at 300. `test_decider.py`: 625-700, cut at 260 and 400. `research_steps.py`: four ranges, cut at 240.
- `check-known-at-at-HEAD.out` and `check-known-at.out`: only the end, by a `tail` of 80 lines over all the files together.
- The receipts: names, known words and text heads (cuts of 300 to 700 characters). Of the 28 JSON lines: the first four whole, the other 24 by their common heads.

## MY SLIPS
- Three short inline python reads of JSON files and footers ran without `peak`.
- I read the free memory before my first script (12,670 MB available), not again before each later one.
- My reading script's expectation for `m__start_steps_from_the_bail_level` was wrong at first; the explanation is in point 6.
- My last command ended with a refused `tail` option after the folder was deleted. I did not run it again.
- One script imported `tests/agent_program/test_known_at.py` for its tables of figures. No test was run.

## RUNS, LEAVINGS, COUNT
- My scripts, one at a time, under `peak`, with no lock:
  - the made files: 12.5, 12.3, 11.2 s; 1,288, 1,339, 1,278 MB;
  - the closing ticks and the feed's keys: 18.6, 18.9, 16.1 s; 552, 574, 541 MB;
  - the branches' footers: 10.7 s, 455 MB;
  - the receipts' words: 8.9 s, 118 MB.
- `/home/user/out/r1070` is deleted; nothing of mine is left. No command was refused by the permission check.
- No check file, walk `main`, paper run, decider door, `root.stack_layers` or architect's program was run. No cloud tool. Nothing of 2023-10-18 or 2023-10-16 was opened.
- Tool calls, counted from my calls: 39 of 120, this hand-back included. Retries: 0.
