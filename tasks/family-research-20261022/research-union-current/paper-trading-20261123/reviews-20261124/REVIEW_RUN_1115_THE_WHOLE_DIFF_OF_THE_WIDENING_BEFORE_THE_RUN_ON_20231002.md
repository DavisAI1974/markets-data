Kept word for word by the main session from reviewer run 1115's hand-back (fifty-first session, 2026-12-29 UTC); the report begins on the next line.

# Reviewer run 1115

Read at tip `a186b1e9dc2ade487dc746f0444c3517cd7c345e` against `4c37c5e` and the stored programs. All of it is by reading. I ran no check, test or program of ours. I did open the record files that builder 1113 left for the two build days: `compare.json`, the headers and the check texts. Nothing of 2023-10-02, 2023-10-18 or 2023-10-16 was opened. I approve no merge; that is Greg's.

Path roots used below:
- TIP = `/home/user/out/s51/review-1115/tip`
- STORED = `/home/user/out/s51/review-1115/stored`
- PKG = `TIP/root_real_time`
- FEED = `TIP/tools/decider/real_time_feed.py`
- CMP = `TIP/tools/decider/real_time_compare.py`
- CHK = `TIP/tests/root_real_time`
- AGT = `TIP/tests/agent_program`

## (A) MUST BE MENDED BEFORE THE RUN ON 2023-10-02

Nothing must be mended before the `facts-only` run and its compare. What makes me say so:

1. **Statement for statement.** I held the ten ways out, the 51 forms, the 250 members, the 57 members, the calls, starts, lines and door against the stored programs. I found no statement that gives another value.
2. **The build days' records.** `/home/user/out/r1113/outputs/compare-<day>/compare.json`:

| | 2023-10-03 | 2023-10-17 |
|---|---|---|
| stack-lines rows, made / stored | 30,659 / 30,659 | 28,593 / 28,593 |
| stack-calls rows, made / stored | 7,158 / 7,158 | 6,413 / 6,413 |
| stack-closes rows, made / stored | 273,065 / 273,065 | 253,846 / 253,846 |
| differences | 0 | 0 |
| not_made_columns, not_made_ways | empty | empty |

   The values compared reconcile: 30,659 x 338 = 10,362,742; 28,593 x 338 = 9,664,434; 7,158 x 64 = 458,112 (63 columns and the hump, matched on the key); 273,065 x 5 = 1,365,325.
3. **The cut tape.** Five cuts on each of the two trade days showed 0 differences up to the cut.
4. **What stays unseen is not silent in the count.** A branch that ran for the first time on 2023-10-02 and gave another value would show as a difference in the compare. The gaps in what the compare NAMES are in (B).

One condition on how the result is read, not a mend: the compare exits 0 whatever it finds (CMP:513), and its printed summary leaves out the `not_made` lists (CMP:509). Read these in `compare.json`: `differences`, `not_made_columns`, `not_made_ways`, `the_run_stopped`. Reading the EXIT line alone is not enough.

## (B) SHOULD BE MENDED

**B-1. The runs a go allows are counted per file name, not in one place (my mend B10, partly closed).**
- Where: FEED:105-108 and FEED:145.
- What it does: the record is `<go file>.runs.jsonl`, and any folder that ends `paper-trading/go` passes.
- Failing case: the same go copied as `go-2.json` in the same folder, or into another `.../paper-trading/go`, finds no record and starts again at zero runs. The check itself makes such a folder in scratch (AGT/test_real_time_feed.py:132-135). The docstring says "its record of runs is one place".
- Mend: one record file per folder, counted by `go_id` whatever the file's name, with the folder pinned to the real one. Let a check pass another folder in explicitly.

**B-2. A trader's go need not name its file of stacks (my mend B8, left optional).**
- Where: FEED:136-139 and FEED:408.
- What it does: `if go["stacks_file_sha256"] and ...`, so a go with no such field runs with any file of stacks.
- Mend: refuse in `with-the-trader` when the field is missing. Does not touch the facts-only run.

**B-3. The "second thing" is not counted for the 300-second flow line, and its reads are not written.**
- Where: PKG/door.py:106-121 counts (c) and (d) over `self.lines` only (line20, line60). `PKG/wide.py:102-110` steps the flow line outside that count. FEED:267 writes the reads of `real.lines` only.
- Failing case: trades leave the 300-second span at an earlier tick of a nanosecond that later brings a sided trade. The line then holds an extra read, and `Turn.now` (wide.py:72-81) can end on another direction. `m__origin_flow_300s_turn` could differ in stack-lines while the header says (c) 0 and (d) 0.
- Shown or hidden: the compare shows the difference, but with no named cause.
- Mend: count (c) and (d) for the flow line too, and write its reads beside the other two.

**B-4. A counted case is never attached to most of the differences it could explain.**
- Where: CMP:98-101 attaches a case only where its line's name equals the difference's `line`. The labels are "table 0" or "table 1" for lines and closes (CMP:192, 221), "starts" (CMP:310) and "stacks".
- Effect: a (c) case on line20 is attached to reads, values, humps and calls of line20, and to nothing in stack-lines, stack-closes or the starts. There is also no single earliest difference over all labels.
- The same kind of wrong label: a doubled b1 row of line60's calls is written as line20 (CMP:357), and an order fault of the keys is always written as line20 (CMP:180).
- Mend: for labels that name no line, attach the earliest case of any line at or before the place. Add one overall first difference. Take the line from the key at 357.

**B-5. The compare never holds WHEN a row was handed over.**
- Where: `given_at_position_on_tape` is written on every row (FEED:235, 314) and stands nowhere in CMP (my search returned nothing). CMP holds the origin's and the close's own fields only.
- By reading, the door sets those fields from the tick in hand (door.py:177-180, 199-218; ways.py:270), so the two cannot differ today. The build-day checks do hold it (CHK/test_widening_1.py:108-109, 131; CHK/test_slice_5.py:120-121).
- On 2023-10-02 no check runs, so the compare alone cannot say it.
- Mend: one equality per row: given_at equals the origin's place, the call's tick, or the close's place.

**B-6. The trades part compares 7 of the trader's 10 counts for each stack.**
- Where: CMP:446 uses `COUNTS` of `stack_compare.py`.
- Not compared and not named in `not_compared`: `passing_with_a_quote_missing_at_the_origin`, `passing_closed_at_the_origin_or_no_life`, `closed_with_no_own_side_quote`. The second matters more now, because `at_the_origin__bq` and `at_the_origin__x3q` are filled.
- Mend: compare all ten, or name the three. Before a trader run, not before facts-only.

**B-7. What a stored table holds beyond our lists is not always named.**
- Where:
  - CMP:240-242 names closes' WAYS not made. A stored COLUMN of `stack-closes` outside the five of FEED:71 would not be named.
  - CMP:276 walks the made ticks only. A stored tick with no made value is not a difference.
  - CMP:394-395 holds a call's origin only where one was made. Unlike CMP:334-339 for starts, a missing origin is not said here; it would appear only as a missing row of stack-lines.
  - CMP:110 uses `.get`, so a column that is absent reads the same as an empty one.
- Today none is hidden: the stored closes hold exactly those five, and the ticks reconcile to the count.
- Mend: name the unlisted columns of the closes, name stored ticks with no made value, add the `else` branch for calls, and tell absent from empty.

**B-8. Memory: every line's words are held two to three times and written twice.**
- Where: door.py:203-212 keeps 317 words on every start and call for the whole trade day. The handed row holds them again (door.py:182), `feed.given` keeps a third dict (FEED:235), and the starts and calls at the origin are written once more as `word__` columns (FEED:283, 300).
- Measured by builder 1113: 4,200 MB and 3,940 MB. The machine shows 16,087 MB in all.
- This does not stop the 2023-10-02 run by any figure I have. It will matter for the trader mode, whose memory on this tip has never been measured.
- Mend: keep only the words a later tick or the compare reads, and let the rest go once handed.

**B-9. If the writing of the facts itself fails, no header is written.**
- Where: FEED:461-469. `write_facts` runs outside the `try` that ends at 459.
- Failing case: a full disk, or a column pyarrow cannot type. The run stops with some files and no header, so nothing names the stop.
- Mend: write the header first with the stop named, or put the writing inside its own guard.

**B-10. Assertions that let a difference pass where a case is counted.**
- Where: CHK/test_slices_3_4.py:130-139 and CHK/test_slices_1_2.py:116-133 accept every difference at or after the first counted (c) or (d).
- It passed nothing so far: both build days count (c) 0 and (d) 0. The four widening checks have no such allowance.
- Mend: none needed for these two days. If a trade day with cases is ever checked, hold each difference to its own case.

**B-11. Text and small guards.**
- `PKG/__init__.py:1-5` still says "the ten members" and "its two readings". `PKG/book.py:15` says "the two readings the pieces read". `PKG/members.py:1` has the same stale count.
- `PKG/wide.py:39` is an `assert`, which is gone under `python -O`. The rest of the package raises.
- `PKG/wide.py` 147-148, 159, 241-249, 290-293 types stored words literally instead of taking them from `root/`. The text check cannot see that. A changed stored word would show in the compare.
- The wall is by name only (FEED:93-102). This is B11 of review 1103, not taken. The header carries each file's sha256 (FEED:435).

## (C) THE TWELVE ANSWERS

### 1. Known at the tick

By reading, everything added is known at the tick it is handed at. "Origin" is the last row of the exchange event.

| Added | File and line | What it waits on |
|---|---|---|
| b1 | ways.py:220-226 | The first print after the origin under the level |
| bq at the origin | ways.py:108-112 | The origin row's own settled quote |
| bq later | ways.py:228-232, 258-260 | An exchange event's end with a quote on the own side |
| x3q at the origin | ways.py:113-117 | The same row's quote and the guard carried up to it |
| x3q later | ways.py:233-237 | An event's end; the guard as every print up to then has moved it (171-180) |
| j1 | ways.py:138-149 | The tick at which b2, b3 or x1 first closes |
| j2 | ways.py:143-144, 248-251 | x1, or b2/b3 before the dipole came over. "Come" is updated before that tick's closes, so the same tick is not "before", as stored |
| line20's calls | door.py:155-171 | The hump's first read, at the tick that saw it |
| The 51 forms | calls.py:41-50, forms.py | The flips made up to and with this call |
| The 250 members | members.py:45-82 | The last call made so far, asked at the origin |
| Last call at or before the origin | calls.py:56-59; door.py:128, 135 | Calls are made before the origin's lines, so one made at the origin's own tick is counted, as stored |
| Book readings at 2, 5, 10 levels and whole | wide.py:184-193 | The book after the origin's row |
| Six line readings, with the turn | wide.py:72-81, 194-195 | Reads made up to the tick |
| The flow line | wide.py:58-63, 102-110 | The same `Line` as the other two, with a span of 300 seconds |
| Extremes, range, first print | wide.py:198-218 | Prints before the start print, and that print |
| Hold state | wide.py:228-233 | Prints up to the origin and both lines at it |
| The low's level at its event's end | wide.py:117-124, 167-177 | The end of the low's own event, at or before the origin |
| Bail 2 of the "back" kind | wide.py:162-165, 178-180, 262-282 | Closes up to and with this tick |
| `Starts.earliest` | starts.py:106-116 | Complete at the print that decides the starts; used in that tick (door.py:127) |

- A line added at its origin's tick cannot close at it, because closes run first (door.py:129-135).
- The prefix checks and the cut tape hold this on the two build days. The cut tape's rows with no tick are held in part only:

| | Held / not held in full, by cut |
|---|---|
| 2023-10-03 | 0 of 152, 0 of 94, 10 of 133, 0 of 86, 0 of 81 |
| 2023-10-17 | 0 of 62, 0 of 99, 2 of 135, 32 of 152, 11 of 277 |

- Those rows are made after the last tick, and no tick is handed them.

### 2. A stored value that depends on later rows

- None of the columns now made depends on a later row.
- The three layers hold only members laid by words or by a sign (`STORED/root/stack_layers.py:147`, `fitting_walk.py:592`). No third, tenth, rank or share over the trade day is in them, so none is made.
- The standings are shares among earlier flips only (calls.py:35-46), as the stored text says.
- One member comes from a column known afterwards. `back_of_is_at_the_origin` is handed in the stored wording for the origin, which says "not closed" and never "never closed" (wide.py:275-276).
- No hand-back names a value to be put to Greg here, and I found none that needed it. See 10 for what this leaves out.

### 3. The 51 forms and the 250 members

- `forms.py` equals `swing_fitting.counted` (670-701): every flip, the tenths at or above, the weighted sums, an empty standing skipped. They are kept in exact fractions and turned to a float only when handed.
- `members.py:45-82` equals `fitting_counts.py:254-267` and `swing_fitting.py:897, 965-966`.
- **Why 48, 50 and 50 of 51:** the stored program holds all 51 in every family. The five "missing" ones were already among the ten members of before:
  - line20 at the origin: `the_mean_of_the_four_weighted`, `print_steps_weighted`, `print_steps_at_0_3`;
  - line60 at the origin: `the_mean_of_the_four_at_0_9`;
  - the count at a call's origin: `the_mean_of_the_four_at_0_9`.
- So it is 48 + 50 + 51 + 51 + 50 = 250, and 255 with the five. It is the split of the work, not a gap.

### 4. The 57 members

- 26 for the starts only, 13 for the calls only and 18 for both make 57. They are the names of `members-split.json` (`w3a_not_of_the_count`, 57 names).
- Held by reading to `swing_fitting.py` (418-430, 441-450, 572-581, 635-639, 696-701, 823, 948-1029), `look_ahead.py` (259-269, 332-346), `swing_lows.py` (439-464, 535-546), `swing_turns.py` (306-323) and `fitting_counts.py` (176-182, 224-233). No difference found.
- No row of either build day meets some words, so on those the reading is the only evidence. See 7.

### 5. The join of run 1111

- Each builder's intent is whole. I found nothing lost.
- **Written only at the join:** the import line of `calls.py`, the compare's column filter, the column line of check 20, and lines of `test_widening_3a`.
- **Made twice, equal by reading:**
  - the first flip: calls.py:45 and wide.py:139;
  - a low's last print: prints.py:58 and wide.py:152-153;
  - `began_by`: calls.py:86 and wide.py:159;
  - `m__origin_line60` beside `dipole_at_the_origin`: the stored layer holds both too.
- Nothing is left unmade: the names made equal the stored `m__` names on every row (CHK/test_widening_3b.py:102-107).

### 6. The mends

| Mend | As asked, by reading | Held by a check |
|---|---|---|
| B1 first difference by place | Yes, CMP:88-102 | Yes, AGT/test_real_time_feed.py:311-314 |
| B2 moved numbers once | Yes, CMP:124-129 | Yes, 315-317 |
| B3 a stop keeps what was made | Yes, FEED:454-466 | Yes, 278-287. Not where the writing itself fails (B-9) |
| B4 cheap checks before a run is used | Yes, FEED:405-423 | Yes, 235-249 |
| B5 a doubled row is a difference | Yes, CMP:114-122 | For a made row of stack-lines, 328-340. Not for a stored row or the other tables |
| B6 an unmatched stored call's line | Yes, CMP:407-409 | Yes, 321-323 |
| B7 the trades part | Right by reading, CMP:413-450 | **None; never run.** It translates the calls' keys, puts the record's type in the identity, writes unequal numbers of stacks, and names a missing header. See B-6 |
| B8 the go's file of stacks | Partly: optional | The refusal is held in `the-book-alone`; not that a trader's go must name one |
| B9 a check's go on build days only | Yes, FEED:133-135 | Yes, 221-226 |
| B10 one place for the runs | Partly | The folder's name is held; a copy under another name is not tried |
| B12 the cut tape's rows of no tick | Yes, AGT/test_real_time_cut_tape.py:115-131 | It is the check. The branch for a hump held only in the fields no print enters met 0 rows in all ten cuts |
| B11 | Not taken | Open |

### 7. Never exercised

"Shown" means the facts-only run and its compare on 2023-10-02 would show it.

| Branch | Could it run on 2023-10-02 | Shown or hidden |
|---|---|---|
| (c) and (d) of the second thing on line20/line60 (door.py:111, 120). Both days count 0 | Yes, facts-only | Shown and counted. The case is not attached to lines or closes (B-4) |
| The same on the flow line | Yes, facts-only | The value is shown; the cause is not named (B-3) |
| A first row that clears the book, so nothing is seated (FEED:168-169). Both build days begin with a cancel | Yes. The package before the widening ran it that day | Shown: the book is held to every row |
| A clear inside the trade day (door.py:98) | Yes | Shown by the book's own hold and the tally |
| An empty side of the book: readings 0, `LEVEL_WORDS[4]`, no own-side quote for bq/x3q or the quote members. 0 such ticks | Yes | Shown where it touches a line or a close; the tally says if it happened |
| A call with no level (`NO_LOW`), and `low_is`/`why_no_low` empty | Yes. I did not establish that the build days hold none | Shown |
| Words "at bail 2's own tick", "H2", "to buying": reported absent on 2023-10-03; 2023-10-17 was not looked at by me | Yes | Shown |
| Reads after the last tick (door.py:223-233). 0 on both whole days; the cut tape runs it | Yes | Shown in the reads |
| Stops: a price that is no whole step, a print with no price, a row out of order, a book that does not stand, no hump room, no book picture | Only on such data | Shown: the run stops, says so, exit 1 |
| Alignment stops and the count stop (FEED:228-231, 451) | Only if the files disagree | Shown as a stop |
| A stop before the walk exists (FEED:442-459) | Unlikely | Shown in the header |
| `write_facts` failing | Only on disk or type faults | A traceback, no header (B-9) |
| A stored row twice, or a row made twice outside stack-lines | Only on a fault | Shown by `keyed`, never tried |
| `the_run_stopped` in a compare of a stopped run (CMP:510-511) | Only after a stop | Shown, never tried |
| `with-the-trader` whole, its stop, `_with_the_trader` (FEED:477-493), `the_trades` | No, not in facts-only | Not shown at all |
| A real go (not a check's) for `facts-only` (FEED:405-423) | **Yes: it will be the first one on this tip** | A refusal is printed and no run is used. The last step is `take_a_run`, after all refusals |
| A sha that is not hex, a go that changed while read | Only on such a go | Refused |

Exercised, and so not in the list: bq and x3q AT the origin met 7,559 lines on 2023-10-03 and 7,911 on 2023-10-17, equal to the stored words.

### 8. The checks and the compare

**Every column on every stored row: yes, on both build days.**

| Layer | Held by | Rows |
|---|---|---|
| stack-lines, 338 | test_widening_1.py:98-107 (every column the package hands, in the stored order). The names are held to the stored table by 3b:102-107 for `m__`, and to a list by slices_3_4:234 for the rest. The values again by 3a:101-110 (57), 3b:110-133 (250) and slices_3_4:225-253 (31) | All |
| stack-calls, 65 | test_widening_1.py:128-136; test_widening_2.py:87-110 (51 forms, their names read from the stored table); slices_3_4:192-207 | All |
| stack-closes, 5 | test_slice_5.py:105-131; test_widening_1.py:98-126 | All |

- **How a missed column would be said:**
  - A stored column of stack-lines or stack-calls that is neither `m__` nor a form and is not made would be printed by slices_3_4 (205-206, 244-247). It would not fail that check. The run's `not_made_columns` says it too, and both are empty.
  - The columns compared in test_widening_1 are taken from what the package hands (line 85), not from the stored table. That gap is closed by the other two checks above.
- **Subsets:**
  - test_slices_1_2 holds table 0 only (line 250), beside the whole-table checks.
  - The value checks of slice 13 hold line60's flips only (line 279).
  - The compare's "fitting calls" hold five forms and the four figures and standings, not all 51. Those 51 are held by stack-calls.
- **The package against itself:** only the prefix checks and the cut tape, where that is the point. No other check does so. The length asserts before each `zip` stop an early end. No comparison was empty: the counts are printed and reconcile.
- **Can the compare say "no difference" while a stored column is neither compared nor named?**
  - stack-lines and stack-calls: no. A column not in the lists is named under `not_made_columns`. That name is left out of the printed line.
  - stack-closes: yes, for a column beyond the five (B-7). None exists today.
  - `afterwards/` tables: only chosen columns are read, and the rest are not named. They are not the three layers.
  - It also does not hold when a row was handed (B-5).
- **Assertions changed or removed:** I read the removed lines of every check hunk. What went is the narrowing: only the five ways, only line60's flips, line20's forms skipped, and the counts of what was not made. Each was replaced by an assertion over all rows. The exact set of names in slices_1_2:257 became a set with the wider members. I found nothing that was held before and is now held by no check.
- `test_b1_b2_b5_b6` leaves real sided trades out of a copy and asserts that differences are found (245,411 on 2023-10-03; 213,236 on 2023-10-17). So the compare is shown able to find a difference.

### 9. The trader's mode

- `stack_trader.py` is unchanged: its sha256 is `59adbf49deac0315be65722293f76c47141aab7d3488f19c1d6e8f114f500062`, equal to FEED:58, and the run stops if it differs (FEED:403).
- By reading, the 86 stacks would read the same after the widening. Each stack names its line, form, kind and way. The order calls, closes, lines is kept (FEED:193-195). Calls carry more forms and rows, but a stack reads only its own.
- `at_the_origin__bq` and `at_the_origin__x3q` are now filled, so a stack that ends by one of them can be closed at its origin, as it was with the stored layer.
- This mode has never run on this tip. Its time and memory are not measured.
- **Can it open an old calculation?** Not through the wall as built:
  - the folder may hold only the row files and the book picture files (93-102);
  - the walk is asked for no layer (444);
  - a tick that carries one stops the run (185-190);
  - the package opens nothing (CHK/test_text.py).
  - What remains is a file with the right name and other content (B11 of review 1103).
- **Another trade day without a go?** No (384-385). 2023-10-18 and 2023-10-16 are refused with or without one (87-90), before any path is read.
- **More runs than the go allows?** Yes, through a copied go file (B-1). Not with the one file.

### 10. Every piece apart, and the line is use

**Counts from the code's own lists**

| Layer | Made up of | Total |
|---|---|---|
| stack-lines | 11 plain, 10 `at_the_origin__`, 317 `m__` (10 + 57 + 250) | 338 |
| stack-calls | 14 plain, 51 forms | 65 |
| stack-closes | table, key, way, place, time | 5, over ten ways |

- **Does it make what no column holds?** No column is handed beyond the stored ones. Kept inside only: the flow line's humps, `Starts.lows`, `ways.b1`, the exact values of the ten members, and the tallies. The last two and `ways.b1` are read by the checks or the compare. I found no reader for the flow line's humps.
- **Does it leave one out?** No column of the three layers is left out.
- **What a new stack can already use, each piece apart:** every member's word, every form of either line at every call, every kind of start and call, and every way out by itself.
- **What stands in the way:**
  1. Numbers the stored layers laid only by thirds or tenths are in no layer (a last call's standings, seconds since a call, and others). They are not on offer at the tick. Stored thirds and tenths are known only when the trade day is over, so they could not be handed as they are. The number itself could be.
  2. An agent is handed words or signs ("with the trade", "above zero"), not the figures under them. The exceptions are the standings, the forms on the calls, and the quotes at the origin. A stack that needs "by how much" would need the figure handed.
  3. Some pieces the stacks use are made by the trader from calls and rows, not by the package: the push, the last flip at or above, the count turning, C14, C15 and the "HIS" reading. A builder of new stacks reaches them only through `stack_trader.py`.
  4. The keys of line20's calls overlap the starts' numbers. Only `table` tells them apart, so a new reader must use both.
- Points 1 to 3 are for Greg to hear. They are not faults in what was directed.

### 11. The standing rules

- **Costs:** no fee, fill, slippage, cost or mid enters the package, the feed or the compare. A search found only the feed's own line saying "no fee, fill or slippage" (FEED:25). bq and x3q read the own-side quote and assume no fill.
- **Trade day:** the bounds come from `trade_day_bounds` and the trader's day end. Rows outside go to the book alone (door.py:63-68). The one clock figure, the opening, is counted back from the close (wide.py:87-88).
- **Nothing made up:** the checks use real stored rows. Two of them leave real rows out, or write a real row twice, in scratch.
- **Unchanged since `697d49e`:** `files-changed.txt` lists nothing under `root/`, `crypto_ng/` or `tests/root/` since `4c37c5e`. For `697d49e` I rely on the main session's empty `git diff --stat`. I held only `stack_trader.py` by sha256.
- **crypto_ng:** only `reads` and `line` (lines.py:15), as his word of 2026-12-27 allows.
- **AWS:** no new dependency on it in the changed files I read.
- **Ranked, averaged, pooled:** nothing is, across calls, lines or trade days. The mean of a call's four standings is the stored column, named as a mean (calls.py:40).
- **Fixed counts:** new code makes none a start, a hold or an exit. As a fact, what the stored things carry:
  - the lines' spans are 20, 60 and 300 seconds;
  - x2 closes when price is back more than half (ways.py:202), a share and not a count;
  - the hold state uses the same half;
  - `the_first_second_after_the_open` carries one second as a word of a member;
  - forms carry tenths (0.1 to 0.9), and the book readings 1, 2, 3, 5 and 10 levels;
  - none of the ten ways carries a count of ticks, trades or seconds.
- **Settlement:** nothing in the widened code marks or leaves out the settlement window. The rule "Exclude the settle window from every backtest" stands in his trading rules. The question from review 1103 is unanswered as far as I have seen. A calculations-alone run is no backtest. The question belongs before a trader run is read for results.
- **Scope:** the plan put the widening after the test on 2023-10-02, and this run is again on that trade day. That is one more use of a day already seen, not an unseen one.

### 12. What the run on 2023-10-02 can and cannot show

**It can show:**
- That every row and column of the three layers, the reads, values, humps and starts, and the compared part of the calls, equal the stored ones on a third trade day, one the widened tip has not been checked on.
- That a book beginning with a clear, with nothing seated, still stands with every row.
- Whether (c), (d), an empty side or a clear inside the trade day happens there, by the tallies.
- That a real go is read and one run recorded, and the run's time and memory.

**It cannot show:**
- That nothing is known ahead. Equality with a table made afterwards does not say that; only the prefix checks and the cut tape do, and they are held to the build days.
- Anything about the trader, the stacks or the trades part of the compare.
- That a branch with no case that day is right.
- Any speed for a live feed. A whole-run time over stored files is not the time of one tick, and no per-tick time is recorded.
- What any piece is worth, or whether anything carries to another trade day.
- That it would hold on a feed with gaps, late messages or restarts.

If a difference appears, the first place in the reads or humps is the place to look. A single early read moves many later rows: 37 trades left out gave 245,411 differences.

**Speculation:** a word column that is empty on a whole trade day may have been read as numbers by `fitting_counts.columns_of` (114-115) and be missing from that day's stored layer. The compare would then show a difference in every cell of it, with no fault in the package. The package before the widening did not make most of these columns, so its clean run there does not answer this.

## (D) WHAT I COULD NOT DETERMINE AND WHY

1. Whether 2023-10-02 holds any (c), (d), empty side, inside clear or missing column. I may not open it.
2. Whether the flow line met any (c) or (d) on the two build days. It is not counted, and I ran nothing. The compared words do equal the stored ones there.
3. The trader's time and memory on this tip. It was never run.
4. Memory on 2023-10-02. I have only the build days' figures.
5. That `root/`, `crypto_ng/`, `tests/root/` and the existing tools files are unchanged since `697d49e`. I had the main session's record, not the repository.
6. Which stored words of the 57 never occur on 2023-10-17. I did not count them.
7. Whether Greg has answered the settlement question anywhere I was not pointed to.
8. Some stored programs were read by the parts the brief located, and long lines were cut in my output at 420 to 600 characters. A statement beyond a cut was not seen. The build days' equality is what covers that.
9. His rules: I read them in the CLAUDE.md that came with my session. For the copy `/home/user/out/s51/CLAUDE-at-aef7d72.md` I listed only the headings of the two sections and read the changed text in the diff. I did not read the copy's two sections whole.
10. `/home/user/out/s51` also holds hand-backs of runs 1117 and 1118. I did not open them. If they changed the code, this report does not cover it.

## (E) WHAT I READ

Lines read against `wc -l`.

| File | Read |
|---|---|
| `PKG/`, 13 files | 1,489 of 1,489 |
| FEED | 497 of 497 |
| CMP | 517 of 517 |
| CHK/test_widening_1, _2, _3a, _3b | 174, 149, 150, 162: whole (635) |
| CHK/test_slices_1_2, test_slices_3_4 | 330 and 331: whole, cut at 200 and 240 characters a line |
| CHK/test_slice_5, test_text, stored_rows | 184, 110, 47: whole |
| AGT/test_real_time_feed, test_real_time_cut_tape | 340 and 178: whole |
| **All eleven check files** | **2,155 of 2,155** |
| `diff-4c37c5e-to-tip.diff`, 3,069 lines | The checks' hunks: headings and every removed line. The CLAUDE.md hunk whole. The rest read as the tip's files |
| `STORED/root/stack_layers.py` | 1-292, whole |
| `STORED/tools/decider/stack_trader.py` | 1-524, whole |
| `STORED/root/swing_fitting.py` | 82-1075, cut at 420 to 600 characters |
| `STORED/root/swing_trades.py` | 255-565 |
| `STORED/root/fitting_counts.py` | 60-345, cut at 520 characters |
| `STORED/root/fitting_walk.py` | 110-345, 480-720 |
| `STORED/root/look_ahead.py` | 60-430, cut at 500 characters |
| `STORED/root/swing_lows.py` | 120-640, cut at 500 characters to 430 |
| `STORED/root/swing_turns.py` | 130-345 |
| `STORED/crypto_ng/tick.py` | 55-240 |
| `STORED/tools/decider/feed_rows.py` | 265-330, 838-915, and its list of functions; not whole, as told |
| `STORED/tools/decider/stack_compare.py` | The lines of `COUNTS` only |
| `paper_platform/answers.py` | 344-385 (`read_go`) |
| `members-split.json` | Names of the 10 and the 57; the count of the 250 |
| head.md, run-1115.md, plan of the widening | 73, 118, 50: whole |
| Review of run 1103 | 251: whole |
| Hand-backs 1105, 1107, 1109, 1111, 1113 | 209, 231, 185, 164, 164: whole |
| Audits 1106, 1108, 1110, 1112, 1114 | 209, 176, 173, 219, 124: whole |
| `/home/user/out/r1113/outputs` | Both `compare.json` and both headers, by fields; the EXIT, PEAK, pass and count lines of the check texts, by search |

My context was summarized once during the run. For what I read before that, the line ranges and results come from that summary. After it I read again all of FEED (40-497), CMP (20-517), `wide.py`, `calls.py` and most of `ways.py`, `door.py`, `lines.py` and `starts.py` for the line numbers cited here.

**Tools, counted from my calls:** Read 4, Bash 59, SubagentHandback 1. In all 64. Of these, Read 4 and Bash 33 are the summary's count of the part before it. The only program run was inline python under `/home/user/out/bin/peak`, twice after the summary, to print fields of JSON files. I changed no file.
