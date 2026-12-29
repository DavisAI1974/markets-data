"""Fifty-first session: keeps the records of the ONE run of the calculations alone of the widened real-time ROOT on trade day 2023-10-02 and its compare,
enters the result once under N-28 and brings the ledger up to date. Run once."""
import json, pathlib, shutil
D = pathlib.Path("/home/user/markets-data")
U = D / "tasks/family-research-20261022/research-union-current"
O = pathlib.Path("/home/user/out/s51/run-20231002")
K = D / "paper-trading/the-widened-real-time-root-on-trade-day-20231002-20261229"
(K / "the-calculations").mkdir(exist_ok=True); (K / "compare").mkdir(exist_ok=True)
for f in sorted((O / "facts").iterdir()): shutil.copy2(f, K / "the-calculations" / f.name)
for f in sorted((O / "compare").iterdir()): shutil.copy2(f, K / "compare" / f.name)
shutil.copy2(O / "run-facts-only.txt", K / "run-facts-only.txt"); shutil.copy2(O / "compare.txt", K / "compare.txt")
c = json.loads((O / "compare/compare.json").read_text()); h = json.loads((O / "facts/real-time-header.json").read_text())
s = c["sections"]
assert c["differences"] == 0 and c["the_run_stopped"] is None and all(v["differences"] == 0 for v in s.values())
assert s["stack-lines"]["not_made_columns"] == [] and s["stack-calls"]["not_made_columns"] == [] and s["stack-closes"]["not_made_ways"] == []
assert (s["stack-lines"]["made"], s["stack-calls"]["made"], s["stack-closes"]["made"]) == (28954, 7005, 258286)
rows = "\n".join(f"| {k} | {v.get('made', v.get('ticks'))} | {v.get('stored', v.get('stored_with_a_tick', v.get('ticks')))} | {v['values_compared']:,} | {v['differences']} |" for k, v in s.items())
(K / "README.md").write_text(f"""# The widened real-time ROOT held to the stored layers of trade day 2023-10-02 (fifty-first session, 2026-12-29 UTC)

ONE run of `tools.decider.real_time_feed` in mode `facts-only` (Markets `a186b1e`; program sha256 `{h['program_sha256']}`) over the whole trade day
(18:00 Eastern of 2023-10-01 to 17:00 Eastern of 2023-10-02; 819,783 rows of the gate, 887 rows outside it walked for the book alone), then its compare.
The program read a folder that held only the trade day's 16 row files and book picture files (links to the files of `root-rows-20231002` at `16990a8`);
the calculations already made were not in it. No trader, no trade, no decider, no order, no result figure: no line for any trade.
Go file: `paper-trading/go/go-20261229-the-widened-real-time-root-the-calculations-alone-trade-day-20231002.json` (in git and pushed at 10:30:13 UTC, markets-data
`38b138ae`; the run's line beside it, `utc_start` 10:30:45 UTC). The result is entered once, in `ALL_RESEARCH_IN_ONE_PLACE.md`, entry N-28 (the third line joined
2026-12-29). The stored layers were made from this trade day afterwards: equality says the widened version makes the same values, not that nothing is known ahead
(the prefix checks and the cut tape hold that, on the two build days).

| section | made | stored | values compared | differences |
|---|---|---|---|---|
{rows}

Read in `compare/compare.json` (reviewer run 1115's condition: the compare exits 0 whatever it finds): `differences` 0; `not_made_columns` empty for stack-lines and
stack-calls; `not_made_ways` empty for stack-closes; `the_run_stopped` null. The run: 143.0 s, 3,953 MB at most, under both locks; the compare: 13.2 s, 2,098 MB.
The run's own counts (`the-calculations/real-time-header.json`): the book seated on nothing (the first stored row clears the book) and held to every row; clears
inside the trade day 0; ticks with a side of the book empty 0; the second thing (c) 0 and (d) 0; reads after the last tick 0; starts 21,949; calls 4,459 of line20
and 2,546 of line60; lines added to the ways 27,716; the most lines open at once 2,051.

Kept here: the 12 files of what was made and the header (`the-calculations/`), the compare (`compare/`), the two logs, the script (`run_the_one_run_and_its_compare.sh`).
Gross; no fee, fill model or slippage; provisional.
""")
line = ("  JOINED 2026-12-29 UTC, FIFTY-FIRST SESSION (ANSWERED: the widened version is read by the reviewer and held to trade day 2023-10-02; the widening of work 0 is at its end; OPEN: the trader's mode on the widened version was never run; the reviewer's eleven should-mends are put to him): "
 "THE WIDENED REAL-TIME ROOT EQUALS THE STORED LAYERS ON TRADE DAY 2023-10-02, A TRADE DAY NO BUILDER OF THE WIDENING OPENED (the main session's ONE run of the calculations alone, Markets `a186b1e`, and its compare; on his words \"And go for the rest too\" and his page's work 0 (d); go file `paper-trading/go/go-20261229-the-widened-real-time-root-the-calculations-alone-trade-day-20231002.json`). "
 "Made at the tick against stored: `stack-lines` 28,954 rows of 28,954, 9,786,452 values (338 columns: all 317 members), 0 differences; `stack-calls` 7,005 of 7,005, 448,320 values (all 51 forms), 0 differences; `stack-closes` 258,286 of 258,286, 1,291,430 values (all ten ways out, every kind of start and call), 0 differences; "
 "the reads of both lines (71,220 | 71,204), both lines' value at every one of the 819,783 ticks, the 7,005 humps, the 21,949 starts and the fitting's calls: 0 differences. NOT MADE: nothing in any of the three layers. The run did not stop. 143.0 s and 3,953 MB for the trade day; the compare 13.2 s. "
 "WHAT THIS TRADE DAY DID NOT EXERCISE (the run's own counts): no clear inside the trade day, no tick with a side of the book empty, no case (c) or (d) of the second thing, no read after the last tick; the book was seated on nothing (the first row clears it), as in the fiftieth session's test. "
 "WHAT IT DOES NOT SAY: that nothing is known ahead (the stored layers were made afterwards; the prefix checks and the cut tape hold that, on the two build days only); anything about the trader, the stacks or a trade; what any piece is worth; any speed for a live feed. "
 "BEFORE IT, REVIEWER RUN 1115 read the whole diff of the widening (`4c37c5e` to `a186b1e`) statement for statement against the stored programs and found NOTHING THAT MUST BE MENDED before this run, and eleven things that should be (none changes a value made; `paper-trading-20261123/reviews-20261124/REVIEW_RUN_1115_THE_WHOLE_DIFF_OF_THE_WIDENING_BEFORE_THE_RUN_ON_20231002.md`, its section B). "
 "IT ALSO MARKED, FOR WHAT AN AGENT CAN BE OFFERED (work 1): numbers the stored layers laid only by thirds or tenths over a whole trade day are in no layer, so they are not on offer at the tick; an agent is handed words or signs, not the figures under them (the standings, the forms on the calls and the quotes at the origin excepted); "
 "the push, the last flip at or above, the count turning, C14, C15 and the \"HIS\" reading are made by the stack trader from calls and rows, not by the real-time ROOT. "
 "Records: `paper-trading/the-widened-real-time-root-on-trade-day-20231002-20261229/`. Gross; provisional.\n")
p = U / "ALL_RESEARCH_IN_ONE_PLACE.md"; t = p.read_text().split("\n")
at = [i for i, l in enumerate(t) if l.startswith("- N-29, PLANNED, NOT DESIGNED, NOT BUILT")]
assert len(at) == 1 and t[at[0] - 1].startswith("  JOINED 2026-12-29 UTC, FIFTY-FIRST SESSION (ANSWERED IN PART: everything the three stored layers")
t.insert(at[0], line.rstrip("\n")); p.write_text("\n".join(t))
led = U / "WHAT_IS_DONE_AND_IS_NOT_DONE_AGAIN.md"
led.write_text(led.read_text() + "- **FIFTY-FIRST SESSION: THE ONE RUN OF THE CALCULATIONS ALONE OF THE WIDENED REAL-TIME ROOT ON TRADE DAY 2023-10-02 AND ITS COMPARE ARE MADE: NO DIFFERENCE (2026-12-29 UTC, 10:30:45 to 10:33:18). NOT DONE AGAIN; THE GO ALLOWED ONE RUN AND IT IS USED.** "
 "On Markets `a186b1e` (working copy clean, held by the script), platform `7cf28a1`, the daily files of `root-rows-20231002` at `16990a8`, under both locks. The go file was in git and pushed (markets-data `38b138ae`, 10:30:13 UTC) before the run's line was written beside it (10:30:45). "
 "`stack-lines` 28,954 rows and 9,786,452 values, `stack-calls` 7,005 and 448,320, `stack-closes` 258,286 and 1,291,430, the reads, the values at every tick, the humps, the starts, the fitting's calls: 0 differences; nothing not made; the run did not stop (read in compare.json by the four fields the reviewer named). 143.0 s, 3,953 MB; the compare 13.2 s, 2,098 MB. "
 "THE RESULT IS ENTERED ONCE, under N-28 (the third line joined 2026-12-29). Records: `paper-trading/the-widened-real-time-root-on-trade-day-20231002-20261229/` (its README; what was made, 12 files and the header; the compare; the logs; the script). By `scratch-kept-s51-20261229/main-session/keep_the_run_on_20231002.py`. "
 "CORRECTED HERE: the launch message of auditor run 1116 said the run started \"about 11:00 UTC\"; it started at 10:30:40; the auditor was told by a message while it worked. "
 "WORK 0 OF HIS PAGE (the widening) IS AT ITS END but for auditor run 1116's report. NEVER RUN ON THE WIDENED VERSION: the mode with-the-trader.\n")
print("kept", sum(1 for _ in K.rglob("*") if _.is_file()), "files")
