# Reviewer run 1095 (2026-12-27 UTC, fiftieth session): its hand-back, word for word (the one read of the plan of the real-time ROOT and its blind test, entry N-28, before any builder starts)

# Reviewer run 1095

Everything below is from reading. No program of ours was run. Program lines are those of the byte copies under `/home/user/out/s50/programs/`. "The plan" and "the list" are the two pages under `RU/the-real-time-calculations-s50/`. The numbers M, S and N are names, not an order of weight.

## MUST BE MENDED BEFORE A BUILDER STARTS

**M1. The build never exercises the test day's seat.**
- 2023-10-02 is a Monday. Its stored files begin at the exchange's Sunday start-up, with the cleared book: `root/tape.py:152-153`; `tests-root/test_tape.py:44` (first record is the clear) and `:66` (the start-up is written for Oct 2).
- `root/look_ahead.py:152` seats from the stored picture only when the first row is not a clear: `if action[0] != CLEAR:`. On 2023-10-02 no picture is used and the book is built from the start-up rows.
- 2023-10-03 and 2023-10-17 are Tuesdays, and their files begin mid-week (`test_tape.py:67-72`). Both build days take the picture branch, so the test day would be the first run of the other branch.
- Plan C2 describes one way for every trade day ("the stored book picture of the first written row, and any stored rows before...").
- Change: write both branches into C2. Allow one check of the seat and book walk alone on 2023-10-02 before the test, held only to each row's own totals. That opens no old calculation. If you do not want it, say in F that this branch is first run in the test.

**M2. Section 0 of the list lacks four columns the seat and book check need.**
- `_stands` (`look_ahead.py:213-220`) reads `bid_total_size`, `ask_total_size`, `bid_levels` and `ask_levels`. It decides whether the picture stands before or after its own row's change (`:154`, `:173`), and it is the only row-by-row check of the walked book (`:182`).
- Change: add the four as check columns, used for the seat and the check and for no reading. Or say the feed does the seat and check with them and the package never gets them.

**M3. "Asking for no layer" can hand every layer, and the old calculations' files are opened even when it is asked rightly.**
- `feed_rows.py:290`: `wanted = self.only_layers is None or layer in self.only_layers`. The default `None` hands all layers except the three stack layers. The call must be `only_layers=()`.
- Even then, `layer_files` opens the schema of every parquet in the folder outside `afterwards/` (`feed_rows.py:93`, `_names`). That includes the stack layers, the research columns and the stored lines.
- Change: give the run a folder that holds ONLY the trade day's `rows-*` files and, where the seat needs it, the book picture. Then the old calculations cannot be reached. A list of opened files written by the program itself is not proof.

**M4. The package's text test does not hold what C1 says.**
- C1 says the package does not import `pyarrow`, `pathlib` or `root.tape`, and also that it imports from `root.swing_lows`, `root.swing_trades`, `root.swing_fitting`, `root.look_ahead` and `root.fitting_counts`.
- Those modules import `Path` and `root.tape`, directly or through each other (`swing_lows.py:70,78`; `look_ahead.py:64,72`). They also hold functions that open stored tables (`swing_fitting.py:1091` `read`; `leg_renders.py:112` `table`). A call such as `SF.read(...)` holds none of the forbidden words.
- Change: allow only named imports of constants and words from a written list, and have the test check the import list itself. State the claim as "its own text opens nothing". M3's folder is the real wall.

**M5. The checks "every row and every column" of slices 3, 4 and 5 and of C3 (a) cannot pass as written.**
- `stack-closes` holds all ten ways (`stack_layers.py:194`); the plan makes five.
- `stack-lines` holds every sign or word member and ten `at_the_origin__` columns (`stack_layers.py:127-148`); the plan makes ten members and five of those columns.
- `stack-calls` holds every form of the count and `standing__contracts` for BOTH lines (`stack_layers.py:182-185`). List item 9 makes two forms on line60 and three others on line20. The two handed count columns are filled in the stored table on line20 rows and would not be made there.
- `stack-lines` also holds line20's calls. Their `count_at_the_origin_...the_mean_of_the_four_at_0_9` is line20's own count (`fitting_counts.py:261-265`), a form item 9 does not make for line20.
- Change: write one table naming, for each layer, the exact rows and columns made and compared. Everything outside it is listed as not made and not compared.

**M6. C3 (a) compares 37 columns, but the trader reads more.**
- Not among the 37: `stack-lines` `table`, `key`, `origin_position_on_tape`, `origin_own_quote_steps`, `origin_other_quote_steps` (`stack_trader.py:186, 248-252, 292`).
- Change: compare every column handed.
- C3 (b) says "field for field", but a call's `key` is in every trade record (`stack_trader.py:300`) and is a different number by design. Say that (b) translates the call keys by the match made in (a).

**M7. One case of thing 2 breaks the one-to-one match and carries to the trade day's end.**
- Take a line above zero. Trades leaving take it below zero, and a buy at that same nanosecond brings it back. The stored line has one read and no crossing (`crypto_ng/tick.py:93-109`). Booked at the first tick of that nanosecond there are two reads, two extra humps, two extra calls, and flips where the line changed side.
- From then on every later hump number of that line, every later standing (`swing_fitting.py:403-415`) and every running count (`:679-699`) can differ, and so can members, count-turning exits and trades.
- Change the list: say this, not only "every tick where this differs". Change C3: match calls by line, tick and way, then order within the tick, never by hump number. Name the FIRST difference of each line and mark the later ones as standing after it, while still writing all.

**M8. The list says calls are "Known at the call's tick". Two of their columns are not.**
- `no_way_out_read` reads the later prints of the call's own exchange event (`swing_fitting.py:868-873`) and its known word is the origin (`:260`). So `apart` and `apart_free` of a call are known at its ORIGIN.
- A builder following item 6 would fix `apart` too early.
- Change: split item 6 in two. At the call's tick: line, way, flip, figures, standings, count, seen. At the origin: whether its level broke in its own event, `apart`, `apart_free`, the members, the row of `stack-lines`.

**M9. "For every start and every call" (item 12) is wrong.**
- A close is stored only for a line that is not `apart` (`stack_layers.py:198`), and only after the origin (`:203`).
- Calls not seen at their tick, with no low, or broken in their own event have no ways out.
- Change the sentence.

**M10. The member on a call that is `apart` but free is EMPTY, and the list does not say so.**
- `origin_last_call_line` is filled only where `no_way_out_read` is empty (`swing_fitting.py:914`). So `count_at_the_origin_...` is empty on a call with no low or a broken level, though a last call exists.
- The list says these members come "from the last call of the line at or before the origin".
- Every one of the 86 stacks ends with the count turning. Those with none of the ten use `apart_free` (`stack_trader.py:269`), so such calls ARE offered.
- Say also that members are handed as WORDS: "above zero", "zero", "below zero", "empty", "not on this table", "true", "false" (`fitting_walk.py:584-601`; `fitting_counts.py:152-155`).

**M11. The go file.**
- The trader's `read_go_for` asks for a go that names `tools.decider.stack_trader` (`stack_trader.py:39, 462`). `go_limits` (`feed_rows.py:876-892`) reads only `rows_at_most` and `given_by`.
- Used as C2 says, the FIRST paper run's go (same program name, trade day and stretch) would open this run too. Nothing in the lines I read holds it to its `runs_allowed`; the platform's `read_go` has no byte copy and I did not read it.
- Change: C2 has its own program name in the go and holds `runs_allowed` itself (the head's line from auditor run 1073, point 8).

**M12. Slice 6 has no way to run.**
- C2 is refused without a go and always runs the trader; slice 6 wants a whole day on two trade days with no trade made.
- Change: add a facts-only mode that never builds a `Trader`, with its own allowance. The leakage gate runs through that same mode.

**M13. "Uses ROOT's own calculation code" is not what is planned.**
- Section A quotes the decision of 2026-11-23: the second version "uses ROOT's own calculation code so live and historical numbers come from the same math".
- C1 rewrites the calculations forward and imports only constants and words. The heading "THE SAME MATH" says more than that.
- Change: say plainly that it is a second writing, shown equal on the trade days compared and on no other. Greg should hear it, because it differs from what was decided.

## SHOULD BE MENDED

**S1. `crypto_ng.tick.reads` CAN be called at a tick.** The plan says it cannot.
- By reading `tick.py:77-112`: give it the sided trades still inside the span at the last read plus the new one, with `until_ns` one nanosecond past the tick, and keep only the new reads. Every older trade has left, so bought and sold are right.
- It needs calling only at a sided trade or when the oldest trade is due to leave.
- That calls both functions exactly as they are and copies nothing. I have not run it; a builder would show it on real tape, read for read.

**S2. The list makes more than the 86 stacks need.** The only call kind any stack starts from is "the flips of line60" (14 stacks).
- So the `stack-lines` rows, members and closes of line20's calls, and of line60's calls that are not flips, are read by no piece.
- The `stack-calls` rows of both lines are needed: line20 for standings and members.
- Greg asked for only the necessary calculations. Make them only if you want the wider check, and say so.

**S3. Thing 2's last sentences are too wide.** The stop at `swing_turns.py:183` catches a separate leaving read that shares a nanosecond with a print, which means a print with NO side. A sided trade is merged with the leaving and stops nothing (`tick.py:93-109`). "Never happened on the three trade days" is therefore shown for unsided prints only. Say also which comes first when the first tick of that nanosecond is itself an unsided print.

**S4. The 30-minute test does not support thing 2.**
- The draft's `Flow.expire` takes off all due trades in one step (`inputs.py:27-35`), so several leaving moments between two ticks make one value. Its values at ticks can equal the stored ones while its reads do not.
- The real-time ROOT must make a read at EVERY leaving moment, because humps, stretches and calls are made from reads.
- That test was also on 2023-10-02 itself.

**S5. Exact arithmetic.** Standings, their mean and the counts are exact fractions, and the tenths are compared as `v >= Fraction(t, 10)` (`swing_fitting.py:412, 684, 694`). Require fractions in the package and one conversion to a float at hand-out.

**S6. The order of calls inside a tick is not in the plan.** The stored order is line, then hump (`stack_layers.py:164`). A forward program makes them by moment, so a line60 call can come before a line20 call. The trader keeps its state by line, so I found no change to a trade from the order ACROSS lines. The order WITHIN a line matters. Write "line, then hump".

**S7. The same number in three places.** Say that `stack-calls.call_line`, `stack-lines.key` (table 1) and `stack-closes.key` (table 1) are one number. The trader stops if they are not (`stack_trader.py:138, 186-187`). Refuse a hump number that reaches the large fixed number.

**S8. The start's order words.** The sort is `(print, kind's place in ORDER, -way, level)` (`swing_trades.py:325-327`). Buys come before sells, the level is in price steps turned over for a sell, and lines that are no start are numbered too. The plan says only "kind, then way, then level".

**S9. Rows outside the trade day that stand between trade-day rows.** `the_book` walks every stored row; the feed's walk gives only the rows the gate passes. If an outside row stands between the first and last trade-day row, the kept book would miss it. Have the seat step prove there is none, or hand it for the book only.

**S10. The leakage gate as planned is thin.**
- A program handed one row at a time gives the same facts for the same first rows by construction.
- Make the cut in the FILE and run the whole feed on it. Put cuts inside an exchange event, between ticks that share a nanosecond, and just before calls, origins and closes.
- Add a second comparison: the stored programs' own functions run on the tape cut at an event's end. They are written to take it (`swing_trades.py:745-747`; `swing_fitting.py:381`; `look_ahead.py:129`). That shows what was knowable by then.

**S11. Name what the build days never exercised.** At least: a leaving at a later row's nanosecond, an unsided print there, a clear inside the trade day, a side of the book empty, the Monday seat. `root/tape.py:191` already keeps such a list.

**S12. Time.** Every start and call not closed under all five ways stays open and is looked at again at later prints. The plan measures memory only. Measure the seconds and the most lines open at once on the first whole build day.

**S13. The table of the 42 pieces** leaves out columns the trader reads: M6's five, and from the rows `position_on_tape`, `received_time_ns`, `action`, `price`, `exchange_event`, `ends_exchange_event` (`stack_trader.py:197-201, 242`). Section 0 and C1 do hold them. Add a line to the table.

## NOTES

- N1. `ends_exchange_event` is the tape's own flag on the row (`root/rows.py:56`, `:240`), not made from the next row. It is known at its tick. `exchange_event` is the place of the event's first tick (`rows.py:238-239`), also known.
- N2. SPECULATION, my own arithmetic: with nanosecond times, a trade leaving at exactly a later row's nanosecond should be very rare. Expect zero cases on a trade day, which also means the build cannot show that this branch works.
- N3. I found no settlement-window exclusion in the trader or the walk by search. The test would inherit whatever the first run did; the standing rule says every backtest excludes it.
- N4. If C3 (a) shows no difference in anything the trader reads, the trades must be the same: the trader is one unchanged program with no chance in it. The trader step then checks only the wiring.

## THE QUESTIONS

**1. The list against the pieces.** Nothing a piece reads is missing as a calculation. Missing: M2's four check columns, M10's empties and words, and which forms are made for which line (M5). Not needed by any piece: S2. The columns the trader reads from handed `stack-lines`, `stack-calls` and `stack-closes` rows are all in C1's list; I found none that C1 leaves out.

**2. Known when the list says.** Item by item:
- Start's number: yes. Every start is decided at its own start print (`swing_lows.py:338-362`), so all starts with a smaller number are known by then.
- `no_start`: yes, at the origin (`swing_trades.py:452-455`).
- A call's tick and `seen_at_its_tick`: yes, at that tick (`swing_fitting.py:827-837`). For trades leaving, the tick comes after the moment.
- `no_way_out_read`: only at the origin (M8).
- The hump's low: yes. It reads prints up to the call's own print (`swing_turns.py:306-312`).
- The four figures, standings and count: yes, earlier calls only.
- Members from the last call: yes, if the calls of the origin's own tick are worked BEFORE its lines. The stored search takes a call at that same tick (`swing_fitting.py:951`). Write this order into the plan.
- b2 and x1: yes, tick by tick. b3: yes, a later wait on b1.
- x2: yes. The highest print runs from the start print; only a print whose row is after the origin can close (`swing_trades.py:356-358`).
- x3p: yes. Prints of the origin's own event only move the guard (`:380-382`), and each later print is held to the guard before it (`:392`).
- Reads of a later row that are only the shape of a whole-day pass: `_nearest`, `after`, `up`, `ride_exit`, `the_guard`, and the numbering at `swing_fitting.py:885-886`. The one VALUE that truly leans on a later row is thing 2.

**3. The three things.** Thing 1 and thing 3 are stated rightly; calls with no tick are not in the layers at all (`stack_layers.py:98, 160` with `fitting_walk.py:204`). For thing 2:
- Booking at the first tick is right: with no sided trade to come, it is exactly what the stored line does, and waiting would be late in that case.
- What can differ: the value at ticks of that nanosecond before the trade; one extra read, and the trade's read then has none leaving; a hump beginning earlier, on "trades leaving" and another tick; extra humps and calls; then M7's carry.
- I found no other place where a stored value the pieces read leans on a later row.

**4. The keys.** The order is kept. The stored calls run line20 by hump, then line60 by hump (`swing_turns.py:279-283`; `swing_candidates.py:297-303`; `swing_fitting.py:784, 885`), and line index then hump number gives the same order for any two. Every other use in the trader is as a name, the closes included. `origin_last_call_line` is used only inside the calculation. After thing 2 the order still holds but the numbers do not match (M7).

**5. Blind.** The ways through are M3 (default layers; schemas opened) and M4 (functions inside imported modules). The trader itself is handed the whole stored row, not section 0 only; it reads none of the other columns. The seat's picture holds the book, not a calculation. The stacks file holds no result but its choices are fitted to 2023-10-02. Constants carry words and forms, not values.

**6. The standing rules.**
- Formulas: the same figure. Keeping the span forward by hand is a second writing of `reads`; S1 avoids it. The amendment that allows calling `reads` and `line` names the paper runner. `root/look_ahead.py:68` already calls both, but a new package is a new user: say so to Greg.
- At the tick: yes.
- Gates: the feed's walk takes its ticks through `rows_for_calculations` (`feed_rows.py:456`). The seat's outside rows do not come through a gate, as in `look_ahead`; the book-only use is allowed.
- Package place: calculation modules live in `root/calcs/`, and the existing test searches only there (`test_tape.py`, `test_calculation_code_cannot_read_the_tape_itself`). A top-level package is outside that test and is a departure to be put to Greg with its reason.
- No fee, fill or slippage in it. No AWS, S3 or boto3 dependency in the plan.

**7. The build's checks.**
- Right tables, wrong extent (M5).
- Equality on two trade days is good evidence for the shared branches and none for S11's. The seat is the one known to differ (M1).
- 2023-10-02 is unseen by the new code only. The old programs were made and checked on it, and the stacks were fitted on it.
- `odcore/leakage.py` does not fit. It wants whole arrays and a value at an index, and it shuffles later prices and sizes (`leakage.py`, `assert_no_leakage`), which makes a tape that never was. The cut tape of S10 tests the same thing on real rows. The standing rule names that file, so the substitution must be written down and told to Greg, not made silently.

**8. What Greg will take from it.** Add to F and G:
- 7,343 is lines over 86 stacks side by side; one start can be in many stacks. It is not 7,343 different trades.
- A match repeats a known result. It is not a second confirmation that the stacks make anything.
- "Blind" means the program did not open the old calculations. It does not mean the trade day was new to the people or the stacks.
- It does not show that ROOT can keep up with a live feed, nor that the book part works live.
- A difference from thing 2 is not a mistake of the real-time ROOT; there the stored line knew something early.

**9. The home.** Markets beside `root/` is workable: the constants, stored programs and checks are there, and the platform already imports Markets (`inputs.py:6-9`). What cuts across the draft is that two programs would then make the two lines, `Flow` and the new one. Say which one the live runner will use, that the draft's quote runs and legs are not on this list, and that the draft is unchanged for now.

**10. A sturdier way.** Three changes to the shape:
- (a) Facts first, trader after. Run the facts-only mode on the test day and compare; run the trader only on Greg's go. It separates "are the calculations right" from "a paper run".
- (b) Call `reads` itself (S1).
- (c) Use the stored programs on the cut tape as the truth of what was knowable (S10).

I see no simpler replacement for the forward port: remaking the whole-day pass at every tick would be far too slow, and that would be no real-time program.

## THE LINES I READ

- Whole: `head.md`; the brief; the plan; the list; the table of the 42 pieces; `stack_layers.py`; `stack_trader.py`; `stack_compare.py`; `crypto_ng/tick.py`; `inputs.py`; `swing_turns.py`; `swing_fitting.py`; `research_columns.py`; `tape.py`; `calendar.py`; `leakage.py`; `test_tape.py`.
- In part:
  - `swing_trades.py` 1-811 of 812
  - `swing_lows.py` 180-599
  - `swing_candidates.py` 1-420
  - `look_ahead.py` 1-400
  - `leg_renders.py` 1-190
  - `research_threads.py` 1-240
  - `fitting_walk.py` 1-345 and 540-640
  - `fitting_counts.py` 72-368 and 905-922
  - `feed_rows.py` 40-175, 205-535, 540-645, 825-922 (this holds `Tick`, `Walk` and `_known`, and more than the brief named)
  - `swing_bails.py` 227-283
  - `crypto_ng_tick.py` 231-239 and 375-425
  - `rows.py` 50-58, 72-78, 200-262, 340-383
  - `checks.py` 100-118
  - `known_at.py` 745-762
  - `WHAT_THE_RECORD_SAYS_BY_DATE...` 20-75
- By search lines only: other lines of `rows.py`, `checks.py`, `book.py`, `store.py`, `swing_lows.py`, `known_at.py`, and the import lines of ten `root/` programs. One of these searches was cut by `head -70`.
- Hand-backs 1090 to 1092: search lines only, each cut at 420 characters and the search at 60 lines. Hand-backs 1077 to 1083: line counts only. I did not hold the hand-backs against the programs, so I report no difference between them.
- `feed_counts.py`: not read. The platform's `answers.py`: no copy, not read.
- The stacks file: its kinds, counts, layers, ways out and `prove`, by a short inline read under `peak` (13 MB). I took no lock for it; the head asks for one on a first run.
- Not opened: the first paper run's trades or header, `architect-options-20261226/`, anything of trade days 2023-10-18 or 2023-10-16.

## TOOL COUNT

37 calls before this hand-back, counted from my calls: 22 Read and 15 Bash. The hand-back is the 38th.
