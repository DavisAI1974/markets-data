# Reviewer run 1065 (2026-12-27 UTC, forty-ninth session): its hand-back, word for word, on the plan of the first paper run with the stacks (markets-data 24792e5b), read before anything is built

REVIEWER RUN 1065: ONE READ OF THE PLAN OF THE FIRST PAPER RUN WITH THE STACKS, BEFORE ANYTHING IS BUILT

Read at: markets-data `24792e5b` (plan, 229 lines, whole; branch claude/focused-ramanujan-qtxgbq), Markets `4e9eb27`, paper-trading-platform `7cf28a1`. Read only. "Plan:N" is a line of the plan. Counts are trade day 2023-10-02 only, lines and stacks only. No sum, no count of above or below and no trade's result was printed, summed or compared.

IN SHORT
- I found no look-ahead in the three layers.
- I found no place where the walk takes or refuses a line by something not known at that line's origin.
- I walked the plan's B4 order event by event over all 86 stacks. It gives the walk's own lines, closing rows and `closed_by`: 7,343 trades, 0 stacks differ. This needs the `prove` rule completed (MUST 5).
- Six things in the plan's words must change before the builders start. None changes the shape.

## 1. THE GUARD, G1 TO G9

**G1 (that a line exists): SO.**
- `at the low`: the first print at another price than the print before it (`root/swing_candidates.py:233-237`).
- `above`, `higher`, `back`: each is its own print, made from prints up to it (`root/swing_lows.py:338-362`). A `higher` is the print that makes the new high after the dip; `life` stops before the break. A `back` is the first print at or above the low after the break.
- A call is a hump's first read. Its tick is the trade's own row, or the first row received at or after that moment (`root/swing_fitting.py`, `the_calls`, "THE CALL'S TICK").
- `no_start` looks only at prints of the start's own event (`root/swing_trades.py`, `trades`, the loop `while j < n and eop[j] == settled`), so it is known at the origin.
- Measured: 28,954 lines, all with an origin, every origin an event's last row, every origin and tick pair (place, received time) equal to the stored row. 1,211 of them are no start under any way out. They still get a row, which says so with what is known at the origin.

**G2 (`stack-lines`): SO.**
- `Day._members` (`root/fitting_walk.py:584-601`) takes only `words` or `sign`, `later` None and a known word in `EARLY`. It gives 317 members on this trade day.
- No `_next_call_` name is among them (those are `AT_ITS_TICK`: `root/fitting_counts.py:189-191, 203-209, 240`). None of the four made readings known afterwards is among them (lines 235-240).
- Three "made" members needed following: `back_of_own_quote_steps_from_bail_2`, `back_of_other_quote_steps_from_bail_2`, `back_of_is_at_the_origin`. The first two have a value only where the back start's origin is AFTER bail 2's tick (`root/swing_fitting.py`, `the_starts`, `if b2 is not None and origin > b2`), so their emptiness is known at the origin too. The third joins "had not closed" and "never closed" in one word (`fitting_counts.py:232-234`).
- `count_at_the_origin_with_less_against_<form>` is read through `origin_last_call_line`: the last call whose tick is at or before the origin. Known at the origin.
- `apart`, `apart_free` (`fitting_walk.py:130-135`) and `dipole_at_the_origin` (`origin_line60`): as the walk reads them, known at the origin.
- `at_the_origin__<x>`: only `bq` (7,133 lines, no life) and `x3q` (7,133, closed at the origin) are ever filled. The other eight are 0.
- `tests/root/test_swing_fitting.py:1103-1175` cuts the tape at one event's end, makes both tables again and holds every early-known column equal. I read that check; I did not run it.

**G3 (`stack-calls`): SO.** The forms, the standings ("among the flips before it", `swing_fitting.py:403-415`), `began_by` and `is_a_flip` are known at the call. `seen_at_its_tick` is the stored column at that tick. A call not seen at its tick enters the count in the walk too (`fitting_walk.py:192-202`), so its row must be there.

**G4 (`stack-closes`): SO.** Each of the ten is decided from prints, quotes and lines up to its tick (`swing_trades.py:349-401` and the closes in `trades`; the same in `swing_fitting.ways_out`). `j2` asks only whether the dipole had come over before that tick, which is known there. Measured: 258,286 closes, none at or before its origin; each one's stored quote change equals the quote at its event's end (0 differ). That a way never closes is in no row.

**G5 (the order at one tick): SO.** It matters often: 1,954 of the 7,343 trades are taken on the very row the stack's trade before closed on.

**G6 (`prove`): SO ONLY IF** taking any trade clears the remembered side. The plan does not say it: MUST 5.

**G7: SO as a rule.** Nothing in the layers carries a value back.

**G8 (kind `known`): SO.** `Walk._known` (`tools/decider/feed_rows.py`) hands a row when its (time, place) is at or before the tick's. Every key here is a stored row the gate passes, so it is handed at exactly its own tick. The walk must start at the trade day's first row (note N3).

**G9: SO, and it proves less than it reads.** See point 6.

## 2. THE TRADER AGAINST THE WALK, BRANCH BY BRANCH

I wrote B4 as an event-by-event trader over the same arrays and compared it with `fitting_walk.walk`: the line taken, the row closed on, `closed_by`. All 86 stacks: 7,343 against 7,343, 0 stacks differ.

- **`bisect_left(o, max(c[i], o[i] + 1), i + 1)` (line 367): the same.** A close is always in a later event than its origin, so the next line may lie on the closing row or after it.
- **Two lines at one origin: the same.** The first passing line in (table, key) order is taken and the second finds the stack busy. 8,951 origins hold more than one line, 12 at most.
- **A close on the row of the next line's origin: the same**, closes before lines.
- **A part closing at a tick of the origin's own event:** cannot arise. Origins are events' ends, and every search is strictly after the origin (lines 236, 291, 304).
- **`cat` values:** `BEFORE` and `NEVER` belong to `fitting_counts` and are never made by `fitting_walk.first_of`. The walk's own `NEVER` is the place `1 << 62`, another thing under the same name. `NOT_WITH` is refused by the count's own layer anyway. `APART` is `apart` or `apart_free`. `NO_QUOTE` is a trade with no figure; the walk goes on from its close.
- **The tie in `first_of` (lines 329-334):** the lowest code wins among the parts that are not one of the ten: turning, then flip, then print. A trade must therefore be held to the event's end after a first part has spoken. Two parts spoke in one event in 100 trades of the 86.
- **The open mark:** `Q["last"]` is the trade day's last row here, so the plan's rule gives it. 50 trades are open at the end.
- **Is a line taken or refused by something not known at its origin? NO.** `Walked.can` (line 386) leaves out only `AT_ORIGIN`, `NO_LIFE`, `APART`, `NOT_WITH` and missing origin quotes. `bailed` is written when a trade is taken but is read only for lines at or after its close.

## 3. THE FEED

- **Names:** no layer is called `stack-lines`, `stack-calls` or `stack-closes`, in the folder or in the table. The existing `stack-...` entries carry other names. `m__...` columns do not meet the `after.` wall (`feed_rows.py`, `layer_files`).
- **Rows sharing one key:** `_fact_rows` sorts by key only, and the sort is stable, so they come in the file's order. The file's order is therefore part of the contract. Plan:90-91 gives it for the calls, not for the lines (N2).
- **The proof (plan:119-123) is not enough: MUST 4.**
- **What the whole trade day holds that the span does not:**
  - 4 part files of 262,144, 262,144, 262,144 and 34,238 rows for the rows and for 21 per-tick layers.
  - 12 part files of book pictures, about 46.1 million rows. This is the only layer with more than one row group in a part.
  - Windows with no row of a layer; rows with an empty time.
- **"A row group at a time" (plan:117) reads nothing in pieces for the layers stored today:** every fact layer is one file of ONE row group (up to 110,284 rows by 61 columns). See N1.

## 4. THE SHAPE

**Borne out by the code:**
- With a list, every other rule and manager sends no order: `rules_switched_off` (`paper_from_rows.py`), `session.py:433-435, 447-449`.
- The signals are still journaled (`session.py:424`). Rule starts and the other kinds of start are still laid (`row_deciders.py`, `_signal`, `_other_start`). An empty list is refused today (`set_up`), so a new word is needed, as the plan says.
- A hold call is asked only for a trade that holds a contract, so none is made.

**Not said in the plan:** the second decider is NOT asked. At `session.py:433` a switched-off rule takes the first branch; `_ask_decider` stands in the `elif` after it. So no decider of any kind is asked anything in this run. MUST 6.

**Greg's rules:**
- The two readings side by side, gross, with no fill, follow his words as the brief gives them.
- I found no mid price, cost, pooling, averaging, ranking, or fixed count of ticks, trades or seconds as a start, a hold or an exit. The 20,000 and 2,000 rows are file sizes.
- The plan does not repeat what the walk's head (`fitting_walk.py:37-38`) and READ-FIRST:150-153 say: these stacks were chosen after sums were seen and have been FITTED to these trade days (N8).

## 5. WHAT IT LACKS, AND WHAT A RUN CAN BE MADE WITHOUT

**Lacks:**
- MUSTs 1 to 6.
- Memory over a whole trade day beyond the feed. Every rule's opening keeps two whole ticks to the run's end, orders on or off (`row_deciders.py`, `_open`; `opening_records` says it is "a figure written, not a release"). The kept half hour's header gives 16,671,831 bytes for 2,271 rows. ARITHMETIC, NOT A MEASURE: at that rate 819,783 rows is about 6 GB, beside the 3.4 GB the kept run used. B3 does not touch this (N4).

**Can be made without:** the shortest run that trades the stacks at the tick is step 6, the trader over the feed alone. For it `--order-rules none`, the 32 rules, the laid lines and the platform session are not needed. Steps 7 and 8 add the runner his words name. Which of them he calls the first paper run is his.

## 6. THE COMPARE

**Equality proves:** the handing of the three layers, the order at a tick, one trade at a time, the count, the flips and the quotes.

**It does not prove, and a faulty trader or layer could still compare equal in these cases:**
- (a) A wrong or late-known column in `stack-lines`. The layers and the compare are both made from `Day`, so both would be wrong alike. The guard rests on B1's second reading and on the reviewer, not on the compare.
- (b) That the ten are decided at their tick (the plan says so).
- (c) Branches none of the 86 uses: `bq` and `x3q` (so `at_the_origin__` is never tested), the print across, `brought`, and the count read `above zero`. All 86 use his kept reading. `prove` is in 4 stacks.
- (d) A quote missing at an origin: 0 such starts on this trade day.
- (e) The counts (`lines_offered`, `passing`, `passing_while_a_trade_was_open`, `passed_over_by_prove`), the seconds and the layers' readings written on each line. B5 does not compare them (N5).
- (f) On the half hour, a stack that takes no trade in both.

## WHAT MUST BE CHANGED BEFORE THE BUILDERS START

**MUST 1. B1's refusals refuse B1's own columns (plan:96-101).**
- A column of the lines layer is refused unless its word is in `EARLY`. `at_the_origin__<x>` is made from the column `<x>`, whose word is `AT_ITS_TICK` (`swing_trades.py`, `PER_OUT`, first entry). The closes layer's source columns carry the same word and no rule is given for them. A builder must either stop or loosen the refusal himself.
- Change to: "`at_the_origin__<x>` is the one derived column whose source word is later. It may hold only `closed at the origin` or `no life at the quote`; it is refused if filled for any way out but bq and x3q; its known word in the receipt is the origin; for every other line it is empty and says nothing of a later close. In `stack-closes` the only source words allowed are `at the closing tick where it closed` (AT_ITS_TICK) and keys; no row is written for a way out that did not close."

**MUST 2. B2's check cannot be green at step 2 (plan:105-111, 210, 214).**
- `tests/agent_program/test_known_at.py:340` asserts that the table's layers are EXACTLY those the three branches hold (738). Lines 337 and 489 hold 622 and 63 + 675. Entries added at step 2 name layers that are placed only at step 5, so the check fails between, and its counts change again after.
- Change to: "Until step 5 the check names the three layers in a list `not placed yet` and holds the rest exactly as today. In the commit that records the placing the list is emptied and the counts are brought up to the branches' new tips. The check is green at both."

**MUST 3. "Without it the run is byte for byte what it is today" is not true once the layers are placed (plan:117-118, 169-170).**
- `layer_files` takes every parquet file beside the rows, and `Walk` by default hands every layer that has an entry. After step 5 every run without `--stacks` would hold the three layers in `tick.facts`, count them in `ticks.jsonl.gz` (`handed`, `question_bytes`) and name them in the header.
- Change to: "The three stack layers are handed only when asked for (`--stacks`, or `only_layers`). Otherwise the walk opens none of them and names them in `not_handed` as `not asked for by this run`. Without `--stacks` every record of the run is what it is today, but for those three names in `not_handed` and the receipt's name in the documents list. The check is made with the three files IN the folder."

**MUST 4. The proof of the feed's mend never crosses a border of the mend (plan:115-123).**
- The span is 9,699 rows. The new part is 20,000 rows and the first stored part 262,144, so no new part border and no stored part border is inside it. A row of any layer lost or doubled at a border would go unseen: the compare reads only the stack layers.
- Change to: "The part size and the window are parameters. The proof is made (i) over the kept span with a part and a window small enough that several borders fall inside it; (ii) old against new over a short window across EACH of the three stored part borders, and over the trade day's last rows; (iii) for each layer, over the whole trade day, the new walk's count of rows handed and of rows with no time equals the count read from the files' keys."

**MUST 5. `prove` as written does not equal the walk (plan:150-152, 196-197).**
- The walk replaces the remembered side at EVERY trade taken (`fitting_walk.py:366`): a trade taken clears it, on either side, and it stands again only if that trade is closed by its one of the ten. The plan says only when it is set. Measured with no clearing: one `prove` stack differs (7,341 trades against 7,343).
- Change to: "Under `prove`, TAKING any trade, on either side, clears the remembered side. When a trade closes and its `closed_by`, settled at the event's end, is its one of the ten, the side and that trade's quote to be opened at (the ask for a buy, the bid for a sell) are remembered."

**MUST 6. The plan does not say that no decider is asked (plan:56-60).**
- His words, quoted at plan:6-9, are "THE PAPER RUNNER WITH THE DECIDERS" and the stacks "as entries the deciders are offered". In this shape the second decider is not asked, no hold call is made, and every stack takes every start that passes. `stack-pieces.json` lists the pieces; nothing is offered to anyone. The plan puts the rules' orders to him as "HIS TO CORRECT" but not this.
- Change to: "SAID TO HIM BEFORE STEPS 6 TO 8: in this run NO DECIDER IS ASKED ANYTHING: not the second decider at a start, not the hold call. The stacks trade by their own rules, side by side. The stack pieces as options in front of the deciders are the next step (section 6). His to correct." The builders need not wait for his answer.

## NOTES (nothing must wait on them)

- **N1.** B3: say "a batch of rows at a time" (`iter_batches`), not "a row group at a time". A window that calls `read_table(...).filter` would decode a whole 262,144-row part again for every window (328 columns in the research columns).
- **N2.** Say the order of `stack-lines` (origin, table, key) and of `stack-closes` (tick, table, key, way). Say that the parts written by B3 keep names that sort in order (`tape.stored_row_files` sorts by name).
- **N3.** `tools.decider.stack_trader` must always build `Walk(..., warm_ns=None)`. The class default is 0, and `resolve_warm` gives 60 s under a check's go; either would hand the earlier lines away from their origin and leave the counts short. Its command line also lacks `--platform`, which the platform's `read_go` needs.
- **N4.** B5's header should write the bytes of the opening records at the stages of the run, and step 7 should say the whole trade day's memory from them before step 8 is put to him.
- **N5.** The compare should also hold the walk's counts for each stack, and the seconds. `Walked.go` gives the counts.
- **N6.** "Print" means a row with action T. 251,653 rows of the first part file that are not trades hold a price (`swing_lows.stored_rows` drops them). None of the 86 reads the print across, so this run would not show the fault.
- **N7.** The builder's check should exercise the branches of point 6 (c) with real placed stacks. The compare over the 86 cannot.
- **N8.** Add to section 1 that the 86 were reached after sums were seen and have been fitted to these three trade days.
- **N9.** 1,775 of 1,801 seconds, 360 hours and 18 TB are the architect's figures. I did not check them. 9,699 rows, 2,271 rows, 1,969 s, 3,442 MB and 460,981 hold calls are in the kept header.

## WHAT I COULD NOT SHOW, AND WHAT I SAW ONLY IN PART

**Could not show:**
- That a whole trade day fits in memory or time.
- That the managers' firings are still laid when their parents send no order: none is named among the kept run's laid kinds.
- The other two trade days.
- `root/look_ahead.py`'s own making of its twelve readings: I read only where they are taken at an origin.
- Anything of the layers themselves; they do not exist.

**Seen whole:** the brief, the head, the limits, the plan; `fitting_walk.py`; `paper_from_rows.py`; `after_stretch.py`; READ-FIRST (lines 1-19 in a tool's preview, 20-237 whole).

**Seen in part:**
- `fitting_counts.py` 40-135 and 155-402.
- `swing_trades.py` 1-584.
- `swing_lows.py` 1-80 and 268-508.
- `swing_fitting.py` 1-570 and 700-1045; not 571-699, which holds `life` and part of `counted`, so the count's own adding-up was not read.
- `feed_rows.py` 28-335, 463-477 and 595-700.
- `row_deciders.py` 60-90, 195-450, 482-575, 664-930, 1056-1070 and 1154-1268.
- `known_at.py` 1-28 and 745-836; the entries by a search cut at 110 characters, first 80 hits.
- `tape.py` 215-262. `row_feed.py` 15-60 and 125-200. The platform's `session.py` 405-460.
- `test_fitting_walk.py`, `test_swing_trades.py`: a search only, cut at 220 characters, first 40 hits.
- `test_swing_fitting.py` 1100-1175 cut at 240 characters. `test_known_at.py` 1-40 cut at 240 and 322-345 cut at 260.
- `swing_candidates.py` 170-200 cut at 260 characters, and 233-247.
- THE TWO RECEIPTS named in the brief were not opened as files. I read the known words through the modules that hold them (`SF.CALL_KNOWN`, `SF.START_KNOWN`, `STR.COLUMNS`) and through `Day.members`, not the receipts' own text.

**My own slips:**
- I did not open those two receipts.
- My event-by-event trader read the walk's arrays in memory, not planned layer files. It shows the order of B4, not the handing.
- It built `Day` and `Walked`, which hold each line's quote change in memory. None was printed, summed or compared; `Walked.go` was not called.
- One count in my first script was left unfinished and gave nothing.

**Runs of my own:** three scripts, each under the heavy lock and `peak`: 7.1 s and 1,075 MB; 1.8 s and 89 MB; 28.7 s and 1,269 MB. `/home/user/out/r1065` is deleted; nothing of mine is left. No command was refused. No check file, no walk `main`, no paper runner, none of the architect's programs, no AWS, RunPod, Render, Supabase or GitHub tool, nothing of 2023-10-18 or 2023-10-16.

**Tool calls, counted from my calls: 40 of 120, this hand-back included. Retries: 0.**
