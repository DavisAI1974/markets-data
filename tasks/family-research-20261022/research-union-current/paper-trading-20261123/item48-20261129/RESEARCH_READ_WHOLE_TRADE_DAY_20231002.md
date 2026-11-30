# The research read of the WHOLE trade day 2023-10-02 (2026-11-30, thirty-fifth session)

Greg, 2026-11-30: "We should be looking at the whole day to do the research and probably all 4 days and not just the 30 minutes.
The 30 minutes is just to run the test"; then "Do 1": the research reads trade days 2023-10-02, 2023-10-03 and 2023-10-17;
trade day 2023-10-18 is kept unseen as the test.

PROVISIONAL AND GROSS. ONE trade day so far (the other two follow). 45,340 step lines of the kept table (`c373dcb`), the same
program as the half hour's read (Markets `tools/decider/research_read.py`, at `6391084`). Three lines at the very end of the
trade day are set apart (their moves have no last step inside it); 45,337 in six cells. Every one of the table's 1,656
columns has a disposition: 310 laid (225 as a word, 60 as a sign, 25 as a side). Counts with their lines named; no
rate as a last word, nothing ranked. The large files (each reading's lines; each line's readings) are kept on markets-data
branch `research-read-20231002` (`62427194`); here: `RESEARCH_READ_COUNTS_20231002_WHOLE_TRADE_DAY.json`,
`RESEARCH_READ_DISPOSITIONS_20231002_WHOLE_TRADE_DAY.csv`, `run-research-read-20231002_WHOLE_TRADE_DAY.log`.

## The six cells (lines where the move went on / ended there)
best ask down 2,157 / 6,840; best ask up 2,155 / 6,839; best bid down 2,179 / 6,666; best bid up 1,992 / 6,665;
trade leg down 1,940 / 3,059; trade leg up 1,786 / 3,059. In every cell more lines ended at the step than went on,
as on the half hour.

## What the half hour could not show and the whole trade day does (went on / ended there, each a count of lines)
A step DOWN of the best bid is the step against a long; a step UP of the best ask is the step against a short.

| reading at the step's tick | best bid down | best ask up | best bid up | best ask down |
|---|---|---|---|---|
| 60-second dipole below zero | 1,270 / 3,522 | 870 / 3,314 | 852 / 3,099 | 1,171 / 3,678 |
| 60-second dipole above zero | 845 / 3,005 | 1,230 / 3,385 | 1,071 / 3,427 | 896 / 2,979 |
| 20-second line below zero | 1,353 / 3,616 | 780 / 3,095 | 786 / 2,909 | 1,197 / 3,720 |
| 20-second line above zero | 741 / 2,817 | 1,292 / 3,530 | 1,101 / 3,481 | 803 / 2,805 |
| the OTHER quote's run distance below zero | 941 / 1,893 | 1,123 / 4,744 | 277 / 1,003 | (its own run) |
| the OTHER quote's run distance above zero | 1,237 / 4,772 | 1,032 / 2,095 | 1,715 / 5,662 | (its own run) |

(For best ask down the other quote is the bid: its run distance above zero 250 / 658, below zero 1,907 / 6,182.)

READ AS IT STANDS (the main session's reading, his to correct):
1. THE FLOW LINES LEAN THE SAME WAY IN ALL FOUR QUOTE CELLS. Where the dipole stands on the side of the step (below zero at a step
   down, above zero at a step up) the move went on at more of the lines than where it stands on the other side:
   best bid down 1,270 of 4,792 against 845 of 3,850; best ask up 1,230 of 4,615 against 870 of 4,184; best bid up
   1,071 of 4,498 against 852 of 3,951; best ask down 1,171 of 4,849 against 896 of 3,875. The 20-second line does
   the same, a little more strongly. On the 248 lines of the half hour this could not be seen.
2. THE OTHER QUOTE RUNNING THE SAME WAY IS THE LARGER DIFFERENCE. Best ask up while the bid's run is up: 1,032 of 3,127 lines went
   on; while the bid's run is down: 1,123 of 5,867. Best bid down while the ask's run is down: 941 of 2,834; while it
   is up: 1,237 of 6,009. (By the code a distance below zero is a run down, `quote_runs.py:43-44`; a run can be old:
   its age is not yet read.)
3. NONE OF THEM PARTS THE LINES. Every reading has thousands of lines of both results. Each is A PIECE (his word for the
   dipole), not the answer. His rule holds for each: the lines that share a reading and differ in result are
   researched further across the other layers, many columns together; that is now done on thousands of lines a cell,
   not tens, and on three trade days.
