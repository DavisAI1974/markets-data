# The research read of the three research trade days, each whole: 2023-10-02, 2023-10-03, 2023-10-17 (2026-11-30, thirty-fifth session)

Greg, 2026-11-30: "We should be looking at the whole day to do the research and probably all 4 days and not just the 30 minutes.
The 30 minutes is just to run the test"; then "Do 1". TRADE DAY 2023-10-18 IS KEPT UNSEEN AS THE TEST: nothing of it was fetched,
opened or counted.

PROVISIONAL AND GROSS. Each trade day its own; nothing is added up across trade days. The same read on each (Markets
`tools/decider/research_read.py` at `6391084`; every in-play column of the trade day's step table as a word, a side or a sign,
laid against whether the move went on or ended there; every column with a disposition; each count with its lines
named). The tables: markets-data `research-steps-20231002` (`c373dcb`), `research-steps-20231003` (`0b3cca86`, made this session,
231.8 s), `research-steps-20231017` (`579ee421`, made this session). The reads' large files: `research-read-20231002`
(`62427194`), `research-read-20231003` (`196a3f8b`), `research-read-20231017` (`b51894ba`).

| trade day | step lines | set apart at the trade day's end | in the six cells |
|---|---|---|---|
| 2023-10-02 | 45,340 | 3 | 45,337 |
| 2023-10-03 | 48,145 | 5 | 48,140 |
| 2023-10-17 | 48,493 | 4 | 48,489 |

## What each reading shows, cell by cell and trade day by trade day
Each entry: lines where the move went on, of all lines with the reading ON THE STEP'S SIDE (below zero at a step down, above
zero at a step up) ; then the same with the reading on the OTHER side.

### THE 60-SECOND DIPOLE

| cell | 2023-10-02 | 2023-10-03 | 2023-10-17 |
|---|---|---|---|
| best bid, down | 1,270 of 4,792 ; 845 of 3,850 | 1,214 of 5,147 ; 773 of 4,077 | 1,263 of 4,470 ; 1,282 of 5,321 |
| best ask, up | 1,230 of 4,615 ; 870 of 4,184 | 1,090 of 4,847 ; 955 of 4,457 | 1,628 of 5,749 ; 778 of 3,439 |
| best bid, up | 1,071 of 4,498 ; 852 of 3,951 | 1,002 of 4,729 ; 969 of 4,463 | 1,534 of 5,937 ; 839 of 3,678 |
| best ask, down | 1,171 of 4,849 ; 896 of 3,875 | 1,081 of 5,012 ; 761 of 4,072 | 1,109 of 4,112 ; 1,232 of 4,950 |

### THE 20-SECOND LINE

| cell | 2023-10-02 | 2023-10-03 | 2023-10-17 |
|---|---|---|---|
| best bid, down | 1,353 of 4,969 ; 741 of 3,558 | 1,264 of 5,253 ; 695 of 3,856 | 1,473 of 5,060 ; 1,035 of 4,578 |
| best ask, up | 1,292 of 4,822 ; 780 of 3,875 | 1,188 of 5,178 ; 835 of 4,025 | 1,675 of 5,687 ; 702 of 3,391 |
| best bid, up | 1,101 of 4,582 ; 786 of 3,695 | 1,085 of 4,905 ; 843 of 4,123 | 1,523 of 5,660 ; 786 of 3,717 |
| best ask, down | 1,197 of 4,917 ; 803 of 3,608 | 1,083 of 4,942 ; 718 of 3,970 | 1,274 of 4,546 ; 1,011 of 4,320 |

### THE OTHER QUOTE'S RUN (its run distance on the step's side: it is running the same way)

| cell | 2023-10-02 | 2023-10-03 | 2023-10-17 |
|---|---|---|---|
| best bid, down | 941 of 2,834 ; 1,237 of 6,009 | 771 of 2,623 ; 1,250 of 6,788 | 1,191 of 3,757 ; 1,429 of 6,267 |
| best ask, up | 1,032 of 3,127 ; 1,123 of 5,867 | 947 of 3,213 ; 1,148 of 6,264 | 1,243 of 3,633 ; 1,207 of 5,748 |
| best bid, up | 1,715 of 7,377 ; 277 of 1,280 | 1,774 of 8,099 ; 255 of 1,319 | 2,021 of 8,045 ; 415 of 1,795 |
| best ask, down | 1,907 of 8,089 ; 250 of 908 | 1,691 of 8,364 ; 189 of 899 | 2,164 of 8,223 ; 272 of 1,145 |

## Read as it stands (the main session's reading, his to correct)
1. THE 20-SECOND LINE LEANS THE SAME WAY IN ALL TWELVE CELL-DAYS: with the line on the step's side the move went on at more of the
   lines than with it on the other side. Not by much, and never so as to part the lines.
2. THE 60-SECOND DIPOLE LEANS THE SAME WAY IN ELEVEN OF THE TWELVE, less strongly; on 2023-10-03, best bid up, it is the other way by
   a hair (1,002 of 4,729 against 969 of 4,463). "Works on these cells, not that one": said per cell and per trade day.
3. THE OTHER QUOTE RUNNING THE SAME WAY IS THE LARGEST DIFFERENCE, AND ONLY FOR THE STEPS THAT OPEN THE SPREAD: a step down of the best bid
   and a step up of the best ask (about a third of the lines went on against about a fifth, on each of the three trade
   days). For the steps that close the spread (best bid up, best ask down) it makes little or no difference, and at
   best ask down on two of the three trade days it leans the other way. A lead whose mechanism is to be named (both
   quotes moving is the price moving; one quote stepping away is the spread opening), still to be read with the run's
   age.
4. NONE PARTS THE LINES. Every reading has thousands of lines of both results on every trade day. Each is a piece. What is
   looked for is many columns acting together, on the trade day's sheet itself (every tick), with the columns added
   to it by `root/research_after.py`.
