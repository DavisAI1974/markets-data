# The widened real-time ROOT held to the stored layers of trade day 2023-10-02 (fifty-first session, 2026-12-29 UTC)

ONE run of `tools.decider.real_time_feed` in mode `facts-only` (Markets `a186b1e`; program sha256 `430eeace87aa33f673b9f60e09ece575f2a0b7caa94494d23ba52051078b5d4f`) over the whole trade day
(18:00 Eastern of 2023-10-01 to 17:00 Eastern of 2023-10-02; 819,783 rows of the gate, 887 rows outside it walked for the book alone), then its compare.
The program read a folder that held only the trade day's 16 row files and book picture files (links to the files of `root-rows-20231002` at `16990a8`);
the calculations already made were not in it. No trader, no trade, no decider, no order, no result figure: no line for any trade.
Go file: `paper-trading/go/go-20261229-the-widened-real-time-root-the-calculations-alone-trade-day-20231002.json` (in git and pushed at 10:30:13 UTC, markets-data
`38b138ae`; the run's line beside it, `utc_start` 10:30:45 UTC). The result is entered once, in `ALL_RESEARCH_IN_ONE_PLACE.md`, entry N-28 (the third line joined
2026-12-29). The stored layers were made from this trade day afterwards: equality says the widened version makes the same values, not that nothing is known ahead
(the prefix checks and the cut tape hold that, on the two build days).

| section | made | stored | values compared | differences |
|---|---|---|---|---|
| stack-calls | 7005 | 7005 | 448,320 | 0 |
| stack-lines | 28954 | 28954 | 9,786,452 | 0 |
| stack-closes | 258286 | 258286 | 1,291,430 | 0 |
| reads line20 | 71220 | 71220 | 569,760 | 0 |
| reads line60 | 71204 | 71204 | 569,632 | 0 |
| values line20 | 819783 | 819783 | 819,783 | 0 |
| values line60 | 819783 | 819783 | 819,783 | 0 |
| humps | 7005 | 7005 | 35,025 | 0 |
| starts | 21949 | 21949 | 416,735 | 0 |
| fitting calls | 7005 | 7005 | 176,096 | 0 |

Read in `compare/compare.json` (reviewer run 1115's condition: the compare exits 0 whatever it finds): `differences` 0; `not_made_columns` empty for stack-lines and
stack-calls; `not_made_ways` empty for stack-closes; `the_run_stopped` null. The run: 143.0 s, 3,953 MB at most, under both locks; the compare: 13.2 s, 2,098 MB.
The run's own counts (`the-calculations/real-time-header.json`): the book seated on nothing (the first stored row clears the book) and held to every row; clears
inside the trade day 0; ticks with a side of the book empty 0; the second thing (c) 0 and (d) 0; reads after the last tick 0; starts 21,949; calls 4,459 of line20
and 2,546 of line60; lines added to the ways 27,716; the most lines open at once 2,051.

Kept here: the 12 files of what was made and the header (`the-calculations/`), the compare (`compare/`), the two logs, the script (`run_the_one_run_and_its_compare.sh`).
Gross; no fee, fill model or slippage; provisional.

A MARK ON THE GO FILE (auditor run 1116, 2026-12-29): under `his_words_beside_it` the sentence beginning "(d) THE MAIN SESSION holds the widened version" is a sentence of the session's page, which he gave as his first message; it is not a sentence he wrote for this run. The go file is not changed (its sha256 stands in the record of its one run).
