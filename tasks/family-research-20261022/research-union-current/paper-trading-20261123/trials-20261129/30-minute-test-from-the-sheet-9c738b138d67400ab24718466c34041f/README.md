# The 30 minute test fed from the trade day's sheet, with both deciders: run `9c738b138d67400ab24718466c34041f` (2026-11-29, thirty-third session)

ONE RUN, on Greg's go ("go test P1", 2026-11-29; the go file is `go-file.json`). Trade day 2023-10-02, 18:30:00 to 19:00:00
Eastern (the evening of 2023-10-01), the same half hour as the paper runs `ea4c1d2e` and `0f33fec4` of 2026-11-24.
Everything here is PROVISIONAL and GROSS: paper fills made by the platform's own matching of our paper orders against
its order book; no fee is in any figure; nothing is real until it clears live.

## What ran
`python3 -m tools.decider.paper_from_rows --rows <the stored files of root-rows-20231002 at 360fdaa> --platform <the
platform at 5eef294> --data <a checkout made for the run> --trade-day 2023-10-02 --from-ns 1696199400000000000 --to-ns
1696201200000000000 --expect-rows 2271 --go go-file.json --pace tape --publish-url https://github.com/DavisAI1974/markets-data`
(Markets `76088c6`). Started 2026-11-29T20:23:23Z; the stretch ran at the tape's own pace from about 20:24 to 20:54;
the program exited with code 0 at 21:20:35Z (the last 27 minutes went on pushing its journal, see FAULTS).
- THE FEEDER WAS THE SHEET: 9,699 stored rows fed from place 0; the 7,428 before 18:30 seated the platform's order book
  and warmed the rules' lines (469 start-up rows went to the book only); the stretch held the 2,271 rows proved before
  the first tick. No tape file was opened. No model, no tokens.
- ROW FOR ROW: after every row the platform's best bid and best offer against the row's stored ones: 0 differences. The
  platform's two natural gas lines against the stored ones: 18,460 compared, 0 differ.
- THE RULES SAW ONLY THE TICKS THE GATE PASSES (proved by the program: `rules_saw_only_gate_places` true).
- BOTH DECIDERS: the decider was handed every tick's row (one line a tick in `ticks.jsonl.gz`); at each of the 217
  opening signals the second decider (`decider_v2.py`, untouched) said take or skip: 139 take, 78 skip, every answer
  applied; a skip placed no order. The hold rule was the plain give-back plan, as last time.
- THE PAGE: live at `https://ng-paper-test.onrender.com` (a second Render service made for the test from the platform's
  session branch; the existing page was not touched); the journal pushed as it ran to `paper-runs/9c738b138d67400ab24718466c34041f`.

## The files
`header.json`, `program-header.json` (what the run took, the counts), `start.json`, `receipt.json`, `receive-ns.u64le`,
`events.jsonl.gz` (the journal, 5,666 rows), `ticks.jsonl.gz` (one line for every tick the gate passed, 9,230; 2,271 in
the stretch), `signals.jsonl.gz` (one line a question: what the second decider was handed, its answer, the three
counts), `afterwards.jsonl.gz` (never handed to a decider), `run.log`, `side-prints.log`, `page/` (screenshots).
MADE BY THE MAIN SESSION FROM THOSE, each trade and each tick its own line or its own count, no rate, no average, no
total as a last word: `TRADES_EACH_ITS_OWN_LINE.csv` (534 trades), `TRADES_COUNTS.json`, `KEEP_UP.json`,
`WITH_OR_AGAINST_COUNTS.json`, `LAID_AGAINST_LAST_TIME.json`, and `lasttime/` (the same sheet made from the kept journal
of `ea4c1d2e`).

## What it showed (counts; each figure one trade's or one tick's own)
1. THE SHEET FEEDS THE PLATFORM AS THE TAPE DID. Last time's run fed from the tape and this run fed from the sheet each
   journaled 449 signals; 445 are the same rule, action, side and tape nanosecond; the other 4 are the closes at the
   very end of the stretch (this run's last row is at 18:59:55.086, last time's stop at 19:00:00.002).
2. THE DECIDER TOOK 139 OF THE 217 OPENINGS AND LEFT 78 (by ground: the 20-second line against the trade at the tick 32,
   the book against it 28, the dipole against it 17, the same rule already open on that run 1). A take opens the
   rule's own trade and up to three manager trades of the plan: 556 opening orders against last time's 868; every one
   of the 556 is among last time's, and the 312 not opened are the decider's 78 skips.
3. EACH TRADE'S OWN FIGURE (534 trades): 192 were closed by the give-back rule, in ticks of 0.001: -9: 3, -8: 3, -7: 15,
   -6: 15, -5: 3, -4: 6, -2: 8, -1: 57, 0: 52, +1: 22, +2: 8. The other 342 were still open at 19:00 and were closed
   by the run's own stop; those closes are NOT trade data.
4. WHY THE GIVE-BACK RULE SELLS AT ONCE: every one of its 192 closes had a highest open profit of 1, 2 or 3 ticks and
   was closed one tick back from it (high 1: 85 closed at 0 and 22 at -1; high 2: 40 at +1; high 3: 45 at +2). 20% of
   a profit under 6 ticks is less than one tick, so the first tick back closes the trade. No trade reached a high
   of 4 ticks.
5. WHY SOME CLOSES ARE DEEP: at 18:43:22 one tick closed 121 trades; three manager rules held 30 lots each and their 30
   closes filled one after another down the rule's own paper book (2.918 while the best bid was 2.918, then lower to
   2.909). The figure of each such trade goes with its place in that batch (`place_in_exit_batch`).
6. A TRADE THAT WAS NEVER IN PROFIT IS NEVER CLOSED BY THE GIVE-BACK RULE: 342 of the 534 stood open to the end.
7. THE SETUP KEPT UP WHERE A TICK LEFT IT ROOM: of the 2,271 ticks 1,043 were done before the next tick's own time. Of
   the 1,227 that were not, 1,159 had the next tick less than a millisecond behind (671 less than a tenth of one), 64
   had 1 to 10 ms, and 4 had 10 ms or more; those 4 were ticks where the second decider was asked. A whole tick took
   under 0.9 ms for half the ticks, under 2.5 ms for nine in ten; the slowest was 248 ms; none took a second. The
   second decider was asked on 151 ticks and took 0.3 to 89 ms. The largest question it was handed was 1.03 MB.
8. THE THREE COUNTS OF HIS "A", at all 217 signals: the earlier read of the exhaustion line was handed and never had a
   time of its own (217 of 217: its own time rides in its text); the fallback to the book's first level was never
   taken (0 of 217); the widths reached the program as line text (217 of 217). No signal was fired by a timer between
   rows (0), so the "cannot read" case did not arise. The guard named no problem at any question.
9. WITH OR AGAINST after each answer (builder 423's reading, his to correct: the first change of the one price that
   side depends on): the 139 takes: WITH 64, AGAINST 70, no change 5; the 78 skips: AGAINST 45, WITH 31, no change 2
   (the 20-second-line skips: AGAINST 21, WITH 11; the book skips: AGAINST 16, WITH 12; the dipole skips: AGAINST 8,
   WITH 7, no change 2). The steps left are a column named and left empty until ticket 48's table exists.

## FAULTS, said as they are
- THE MARKET'S PRICE LINE ON THE PAGE STOPPED at 18:35:05 tape time: the run program stopped posting the market's
  traded prices though it went on posting the journal (he saw it: "The market price line isn't working correctly").
  From 20:32 UTC the main session fed the missing prints to the page from the stored trade rows, each only after the
  run had passed its tick (`side-prints.log`); the program sent all 373 itself at its close. For the builder.
- THE JOURNAL'S BRANCH FELL BEHIND AND TOOK 27 MINUTES AFTER THE STRETCH TO CATCH UP: the program pushes once for every
  journal row instead of the newest state only, as last time's runner did at the tape's pace. For the builder.
- A BUILDER'S CHECK RAN BESIDE THE RUN for about two minutes from 20:23 UTC (builder 432, said by itself): the seating
  and the first tape minute (322 ticks, 114 kept up). Those ticks are to be read apart.
- A SKIPPED SIGNAL'S CARD shows its bid and ask in the tape's whole units, not as a price; an open trade's card shows
  no open figure. For the builder.

## ADDED after auditor 434's read of builder 432's transcript (2026-11-29, thirty-third session)

The line above "A BUILDER'S CHECK RAN BESIDE THE RUN for about two minutes from 20:23 UTC" is made exact here; the line
is kept as written. Builder 432 ran TWO checks and TWO small runs of its own program between 20:22:15 and 20:25:36 UTC.
The first check (65 s) and the first program run (17 s) ended by 20:23:45, during the seating of the book. The second
pair (a check of 63 s and a program run of about 17 s, from 20:24:15) fell INSIDE the stretch at the tape's pace, about
tape time 18:30:12 to 18:31:35. THE TICKS TO READ APART are those before tape 18:31:40 (the `first_tape_minute` count of
`KEEP_UP.json` covers the ticks before 18:31:00: 322 ticks, 114 kept up).

## ADDED 2026-11-29, thirty-fourth session: EACH RULE'S OWN WRITTEN CLOSE LAID BESIDE EACH TRADE (from this run's kept journal; nothing run again)

Greg: "Why aren't we using the excel sheet data? ... It feels like we're relitigating and redoing work already done";
"That's supposed to be our feed for the 30 minutes test because it already has everything we need in it."
Read from `events.jsonl.gz` and `TRADES_EACH_ITS_OWN_LINE.csv` only. Files: `RULES_OWN_CLOSE_BESIDE_EACH_TRADE.csv` (534 lines, one a
trade), `RULES_OWN_CLOSE_COUNTS.json`. PROVISIONAL AND GROSS. A result "at the quote" is one contract closed at the best
bid (a buy) or the best offer (a sell) of the close signal's own row: no fee, no walking of the book.

- THE JOURNAL HOLDS 217 CLOSE SIGNALS, one for each of the 217 opening signals, each from the rule that opened (191 say
  "written close condition reached"). Under the give-back plan none placed an order. Every one of the 534 trades maps
  to its signal's close; for 7 trades that close is the end of the stretch (not trade data), leaving 527.
- THE RULES' OWN CLOSES COME SOONER THAN THE GIVE-BACK'S, NOT LATER. From the opening to the rule's own close: under 10 seconds
  for 335 trades; 10 to 60 seconds for 144; 1 to 5 minutes for 40; over 5 minutes for 8. Of the 192 trades the
  give-back closed, the rule's own close fell before the give-back's for 184, on the same tick for 4, after it for 4.
- WHERE EACH TRADE STOOD AT ITS RULE'S OWN CLOSE, in ticks: of the 527, 25 stood above zero, 12 at zero, 490 below zero. The
  192 the give-back closed: -8: 3, -7: 4, -6: 6, -5: 12, -4: 23, -3: 29, -2: 41, -1: 56, 0: 1, +1: 17 (each against
  its own result in the run: lower for 119, the same for 22, higher for 51). The 335 the give-back never closed: -6:
  3, -5: 10, -4: 41, -3: 66, -2: 116, -1: 80, 0: 11, +1: 6, +2: 1, +4: 1 (each against where the stop found it: higher
  for 317, the same for 12, lower for 6).
- READ AS IT STANDS: the rules' own closes let go of the losing trades the give-back never closed, and they let go of
  nearly everything within seconds, most of it one to four ticks down, which is about what it costs to get in at one
  side of the quote and out at the other (the spread at the opening was 1 to 7 ticks; 2 ticks for 198 trades). Neither
  exit that exists rides a run.
