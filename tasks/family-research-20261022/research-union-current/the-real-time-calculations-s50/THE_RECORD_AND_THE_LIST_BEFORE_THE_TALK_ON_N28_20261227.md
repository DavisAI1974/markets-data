# N-28, before the talk: the record of what was said on Root making the calculations in real time, and the list of every calculation under the three stack layers (2026-12-27 UTC, fiftieth session)

NOTHING IS BUILT, RUN OR DECIDED HERE. This page is the two pieces of looking up his page orders before the talk (job 0, a and b), written by the main
session from the hand-backs of scout runs 1074 and 1075 (kept word for word: `paper-trading-20261123/scout-20261124/SCOUT_RUN_1074_...` and
`SCOUT_RUN_1075_...`). The quotes of part 1 were held against their source by the main session (the lines named). Part 2's column "how it takes its
input" is read from each program's own head words and the lines scout run 1075 quoted; that scout says itself that it read nine of the programs by
search and head words and not whole, so a line of part 2 is a pointer and not a reviewer's read. Times are the ledger's own measured figures; nothing
was run to get one; "not measured" where the ledger has none.

## Part 1. The record

WHAT "ROOT" NAMES IN THE RECORD: FOUR THINGS.
1. THE OLD ROOT of the Frankie box: the calculation stage of the full run (fetch, ingest, ROOT, principal inputs, cycle). DISCARDED on his word of
   2026-11-16: "Discard the old root outputs and calcs for that matter ... Root was done completely wrong on different levels"
   (`root-redesign-20261116/ROOT_GAMEPLAN_DECISIONS.md` lines 37 to 39).
2. ROOT REBUILT (Markets `root/`, from 2026-11-16): "ROOT is built to run the same way on a live feed as on the historical tape: one tick at a time,
   forward only, using nothing from later. A live connection is not part of this build, but nothing in the design may prevent it"
   (`root-redesign-20261116/SPEC-root.md` lines 18 to 19; approved by him 2026-11-16). The test of where a thing belongs: "if it puts a value on a
   tick, it is a ROOT calculation. If it reads rows and draws a conclusion, it is analysis" (the same file, lines 319 to 323).
3. THE SECOND VERSION OF ROOT, for live and other data (decided 2026-11-23): the platform's wishlist, item 9: "A SECOND VERSION OF ROOT does the live
   calculations. It sits beside ROOT, never replaces it, and uses ROOT's own calculation code so live and historical numbers come from the same math.
   DECIDED" and below it "Built in draft ... Live operation is unproven" (`paper-trading-platform` `docs/platform/OWN_PLATFORM_WISHLIST_20261123.md`
   lines 93 to 97). In the platform it is `paper_platform/inputs.py` (`StrategyInputs.at`, one message at a time).
4. A SESSION CALLED ROOT in two Frankie workflows of September 2026 ("Root's Frankie session runs off the host"; "Root ran the recorder on his own
   machine": Markets `.github/workflows/frankie_host_export_principal_request.yml` lines 1 to 6, `frankie_host_record_principal_response.yml` lines 2
   to 3): the one who ran Frankie's principal step. It makes no calculation in those lines.

HIS WORDS ON WHO CALCULATES IN REAL TIME, in the order of their dates (the decisions file unless named):
- 2026-11-16, lines 442 to 449: "After I thought about it, he's going to have to do the calcs too because that's what his real time environment will
  be like unless we have some other piece of calcs instead of him rt." THE SESSION'S ANSWER THERE: "ROOT is that other piece. It is built to run the
  same way on a live feed as on the historical tape, tick by tick, so in real time ROOT does the calculating and Frankie reads its columns and does
  the reasoning. A language model cannot keep an exact order book or do exact arithmetic on hundreds of thousands of ticks at the speed they arrive."
- 2026-11-16, lines 459 to 462: "So root will do this part in the build and then play a similar but slightly different role in rt." The session's
  words beside it: "In real time it would do the same calculations as each tick arrives, with only what has arrived so far. The real-time role is
  designed for, not built now."
- 2026-11-16, lines 401 to 406: "I think we should figure out all of the calcs we're wanting to do including sql step and the other new workflow step
  and any dipole and anything else, and have those all done in root. Thoughts? That way the other steps are just analysis, pattern matching and
  logic."
- 2026-11-23 (the nineteenth session), lines 5747 to 5756: "We talked about making root also do the live calcs along with the historical calcs"; and
  "We can make a second version of root that allows different data. We are in control of that". The session's words beside it: ROOT reads only the
  stored order-by-order files and `for_calculations()` passes only the four built trade days; the second version is added beside ROOT and reuses
  ROOT's calculation modules.
- 2026-11-24, lines 7027 to 7038: "Also is root running its part in real.time?" THE ANSWER THERE: "ROOT: yes for what the rules read. Every run works
  out `root/calcs/quote_runs.py`, `root/calcs/leg_peaks.py`, `root/book.py` and the dipole and exhaustion lines at every tape message, on the tape's
  nanosecond times ... Not shown since 2026-11-23: that they equal ROOT's stored lines" (also `paper-trading-20261123/AGENT_BUILD_CHECKLIST_20261124.md`
  lines 188 to 192).
- 2026-11-29, lines 9379 to 9383: "the calcs should be exposed 1 tick at a time as the time moves for our 30 minute test. We will pretend that they
  are being calculated in real time."
- 2026-11-30, lines 10716 to 10723: "We can't see it before its timestamp but just because we foind it later, we can use it in real time. The
  calculations will be something that we have to do in real time when we get to that point". Decided there: "(3) EACH FINDING BECOMES A CALCULATION
  MADE AT THE TICK when the work goes live."
- 2026-12-27: his words of entry N-28.

WHERE IT IS NOT: the kept Codex, Desktop and ChatGPT pages of the repositories were searched for the same words and none speaks of it (scout run
1074, part C). No ChatGPT conversation is kept in the repositories; what a ChatGPT branch holds was not read. NOT READ BY THE SCOUT (its part E): about
sixty long lines of the decisions file from line 11365 on (the forty-fifth to forty-ninth sessions), the graph's claim lines, the ledger's lines 70,
86, 109 and 156.

## Part 2. The list: every calculation under the three stack layers

A. ALREADY MADE ONE TICK AT A TIME, FORWARD ONLY

| The calculation | The program today | How it takes its input | Time |
|---|---|---|---|
| The row of a tick and the order book (one book for the week) | `root/tape.py`, `root/rows.py`, `root/book.py` | one tape message at a time, forward only; in a platform run the same book at every message | not measured in the ledger |
| The exhaustion line (20 seconds) and the dipole line (60 seconds) | `crypto_ng/tick.py` (`reads`, `line`); stored by `root/crypto_ng_tick.py`; in the platform `paper_platform/inputs.py` (`Flow`) | one trade at a time in tape order, only trades already received | not measured |
| The runs of the quote and the trade legs | `root/calcs/quote_runs.py`, `root/calcs/leg_peaks.py` | one tick at a time; the platform makes both at every message | not measured |
| The other 16 calculations of `root/calcs/` (among them `book_totals`, which the candidates and the look-ahead read) | `root/part2.py` runs one over a trade day | each receives ticks one at a time through the gate; NOT called by the platform today | not measured |
| The trading of a stack (the count and the flips remade from the calls, the count turning, `prove`, a close waiting for its event's end, one trade at a time) | `tools/decider/stack_trader.py` over `tools/decider/feed_rows.py` | one tick at a time from what the feed hands | 104 s a trade day, 1,873 MB |

B. MADE ONLY AFTERWARDS TODAY: each program loads the whole trade day's stored tables and works on them at once, in this order

| The calculation | The program today | What its own words say | Time a trade day |
|---|---|---|---|
| Price's own swings (steps 1 and 1b) | `root/price_swings.py` | "EVERYTHING HERE IS KNOWN ONLY AFTERWARDS ... NO LINE EXISTS AT ITS ORIGIN'S OWN TICK"; whole-day passes | 5 to 10 s, 218 MB (42 to 45 s, 475 MB at most with pictures) |
| The humps of the two lines against price (step 2) | `root/swing_turns.py` | a hump is known "when the hump is over" | 5 to 13 s, 518 MB |
| Every candidate for a turn (step 3) | `root/swing_candidates.py` | reads every per-tick layer of the whole trade day; a low is known "only once price has printed beyond the low, or the trade day has ended" | 15 to 17 s, 1,529 MB |
| The ride (step 4) | `root/swing_rides.py` | what came after a start: later than the print "at three different moments" | 3 to 4 s, 1,093 MB |
| The way out when wrong (step 5) | `root/swing_bails.py` | a bail "holds nothing of the tape later than the place where the bail fires"; that it did NOT fire "is known only at the trade day's end" | 6 to 7 s, 399 MB |
| Every low on its own line (step 6, part 1) | `root/swing_lows.py` | whole-day tables | 6 to 7 s, 566 MB |
| The join table: a start's origin and the tick each of the ten ways out closes it (step 6, part 2) | `root/swing_trades.py` | the origin is "the last row of the start print's own exchange event"; each way out is decided at its own tick | 15 s, 987 to 1,245 MB |
| The look-ahead readings (D-08) | `root/look_ahead.py` | the readings "are made AT THE TICK, timed to the nanosecond", over a stored trade day | 38 to 41 s, 953 to 1,041 MB |
| The fitting's two tables: the calls of the two lines (a flip, a push, the standing under each measure, the counts) and the starts with their columns | `root/swing_fitting.py` | both tables are under `afterwards/` and "never handed to a decider" | 45 to 78 s, 1,789 to 2,169 MB |
| The 317 members of a line at its origin | `root/fitting_walk.py` (`Day`), with the readers of `root/fitting_counts.py` | "a layer reads only a column whose known-at word is the origin or earlier"; laid by words or sign, never by a third or a tenth | inside the next line |
| The three layers themselves (`stack-lines`, `stack-calls`, `stack-closes`) | `root/stack_layers.py` | "It makes NOTHING NEW": it writes what the walk read at a start, each row with the time it is known | 8 to 9 s, 1,417 to 1,490 MB |

The ledger's figures of part B added up by the main session (not measured as one run): about two and a half to three and a half minutes a trade day,
once the trade day's rows and per-tick layers exist.

C. MADE BETWEEN TRADE DAYS BY THEIR NATURE (never at a tick)

| The calculation | The program | Why | Time a trade day |
|---|---|---|---|
| The fitting's counts (the groups, the sets) | `root/fitting_counts.py` | "made from a whole cell of a trade day and is known only afterwards; nothing of it is handed to a decider" | 595 to 747 s, 2,963 to 3,099 MB |
| The walk of the stacks (which stack did what) | `root/fitting_walk.py` | "WHICH STACK TO WALK IS NOT KNOWN AHEAD" | 90 to 95 s for 18,225 stacks, 2,047 to 2,184 MB |
| The trade day's own net way | `root/fitting_counts.py` (`net_way`) | "KNOWN ONLY AFTERWARDS" | inside the above |

WHAT THE 86 STACKS OF THE FIRST PAPER RUN READ AT A TICK (the run's own `stack-pieces.json`, 42 pieces: 32 entry, 10 exit):
- of the rows: the best bid, the best ask, the exchange event and its end;
- of `stack-lines`: six kinds of start (the flips of the 60-second line; higher, under the low; at the low; above; higher, under the higher low;
  back), each with its side, `apart` and `apart_free`; the dipole at the origin; 8 of the 317 members; `at_the_origin__<way>`;
- of `stack-calls`: for the 60-second and the 20-second line, a call's way, whether it is a flip, its standing under four measures (the mean of the
  four, the fall into the low, print steps, prints), and the count of flips (buying less selling) in two forms; `came over`;
- of `stack-closes`: the closing tick of five of the ten ways out (b3, b2, x2, x3p, x1); the other five (b1, bq, x3q, j1, j2) are in the layer and
  no stack of the 86 reads them.

WHAT STANDS ON A READ AND NOT ON A PROGRAM: that every row of the three layers is knowable at its tick (reviewer runs 1065, 1070 and 1072 read it; the
known-at entries of the three layers say it). No program has yet made one of those rows forward only, from the tape.

## Part 3. What is put to him (the talk)

Written in the main session's report to him; his answers are recorded in the decisions file, "## Fiftieth session", and joined to entry N-28.

## Dated note, 2026-12-27 UTC, after auditor run 1076 (`paper-trading-20261123/audits-20261124/AUDIT_RUN_1076.md`): what the audit found of the two scouts, and what was held against it

- BOTH SCOUTS' HAND-BACKS ARE PARTIAL, and this page stands on them only as far as it says. Scout run 1075 read `root/stack_layers.py` and
  `root/fitting_walk.py` whole and the other programs of group B by 43 to 93 lines each (their head words) and by search: part 2's column "what its own
  words say" is each program's head words, held against the file by the main session (34 quotes of this page, all found); how each program's BODY takes
  its input has not been read by anyone for this page. Scout run 1074 read 208 of the decisions file's 11,757 lines and left cut lines unread.
- SCOUT RUN 1074 WROTE ITS REPORT TWICE; the kept hand-back is the second writing, and it dropped three of Greg's quoted words that the first held. The
  main session read the three at their source: `paper-trading-20261123/tickets-44-20261124/50.md` line 65 ("We've done all of those calcs and work to
  do this very job. We started with 32 initial strategies ..."), the decisions file line 1410 ("we hold off on labels and groups and identifiers until
  all 4 days have run all their calcs") and line 3223 ("And the pod ran the exhaustion calcs for 30k+ trades each day.for 4 days in a matter of
  minues earlier?"). NONE OF THE THREE SPEAKS OF WHO MAKES THE CALCULATIONS IN REAL TIME; part 1 is not changed by them. The first writing is in
  `paper-trading-20261123/transcripts/run-1074.jsonl.gz`.
- THE 59 CUT LINES OF THE DECISIONS FILE THE SCOUT DID NOT READ (11365 to 11757, the forty-fifth to the fiftieth session) were searched by the main
  session for a real-time word beside Root, Frankie or a calculation: the only places are his words of entry N-28 (line 11748) and this session's own
  lines. NOT READ BY ANYONE for this page: the 30 claim lines of the graph the scout's search returned cut, and five saved search outputs it never read
  back (the ChatGPT and conversation searches among them): "no kept Codex, Desktop or ChatGPT page speaks of it" stands on the previews of those
  searches and on the pages the scout named, not on a whole read.
- A SEARCH OF SCOUT RUN 1074 REACHED INSIDE A FILE NAMED FOR TRADE DAY 2023-10-18: a count-mode search over the whole research folder counted one
  matching line in `root-redesign-20261116/receipts/check-book-20231018.json` (a receipt of the book check). A count came back and no content; nothing
  of that file is in the hand-back or on this page. Said to him.
