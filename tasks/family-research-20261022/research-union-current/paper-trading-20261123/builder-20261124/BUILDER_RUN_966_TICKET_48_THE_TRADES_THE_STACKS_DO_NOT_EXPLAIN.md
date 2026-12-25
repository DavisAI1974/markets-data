# Builder run 966 (Sonnet), ticket 48, the job HOLD: the trades the stacks do not explain, trade by trade

Everything below this line is the agent's own report, word for word; nothing below it is the main session's.

## Hand-back 1 of 1

# Builder run 966 (Sonnet): ticket 48, job HOLD, Part A (the cases, one line a historic trade)

PROVISIONAL AND GROSS. Each trade day its own. Trade day 2023-10-18 is refused in code and in a check, and none of it was opened. Nothing was pushed. Part B is not started; I am waiting for your message.

**Answer:** Part A is made and checked. Every stored count I was given is met except one: **ST-02's quote column**. I stopped that column and fitted nothing.

## What differs (ST-02)

| trade day, ups, of rows | 2023-10-02, 466 | 2023-10-03, 502 | 2023-10-17, 446 |
|---|---|---|---|
| program, entry = stored marks (met) | 285 | 288 | 262 |
| quote, entry (ST-02) | 281 | 306 | 242 |
| quote, stored marks and take files | 284 | 308 | 248 |

- **CX03 adds nothing in the stored marks.** At 200 ticks, CX03's "relative to the trade" reading is `none` on every row except one (2023-10-17, downs, `other`).
- **So the base of three reads like a base of two.** The program count of `dipole & bid run` alone equals that of `dipole & bid run & CX03` on all three days, ups and downs: 285/288, 288/303, 262/274. The quote's next change is also 284 for both on 2023-10-02 ups.
- **The stored marks come from an earlier program.** They name CX03 "its condition holds at this tick". Today's `research_combine` names it "worked over this tick and the tick before it", so I take the base names from the stored take file.
- **Cause of the 281 | 306 | 242: not found.** No base, mark or depth in the stored take files gives those three together. My guess, not checked: they were counted when CX03 still read otherwise (an earlier commit of builder 463).
- **What is in the table:** the quote column says `not made: the entry's count is not met by the stored marks`. `research-cases-st02-quote-differs.csv` holds the stored marks' counts, ups and downs. If you say to fill the column from the stored marks, it is a small change.

## Counts met (rebuilt with the kept programs' own functions)

- **Bases and exceptions:** the base cells, exception trades, best second piece, its moved count and the unexplained counts equal the stored files for N-03 and ST-01. This holds for all three measures, both directions, all three days.
- **N-03 lines by ticks:** 524 | 428 | 463.
- **ST-01 still unexplained by ticks, up/down:** 115/115 | 127/108 | 95/99.
- **ST-01 by tape trades, up/down:** 96/106 | 97/79 | 92/86. By seconds: 127/135 | 136/162 | 112/106.
- **N-03 still unexplained, up/down:**

| measure | 2023-10-02 | 2023-10-03 | 2023-10-17 |
|---|---|---|---|
| ticks | 85/94 | 86/50 | 71/65 |
| tape trades | 68/79 | 82/86 | 59/68 |
| seconds | 145/121 | 143/179 | 133/144 |

- **ST-03 still unexplained:** ticks 208 | 230 | 115, tape trades 86 | 106 | 101, seconds 417 | 409 | 353. Up/down by ticks: 196/12, 208/22, 62/53.
- **ST-02 at 200 ticks, program, right/wrong/no place:**

| direction | 2023-10-02 | 2023-10-03 | 2023-10-17 |
|---|---|---|---|
| up | 285/181/422 | 288/214/444 | 262/184/389 |
| down | 288/207/411 | 303/221/425 | 274/187/376 |

No cell is a tie.

## The together table, whole

My reading of "a case", yours to correct: for ST-01 and ST-03, a trade still unexplained; for ST-02, a trade on the wrong side for the program.

Where a figure is `a+b`, a = trades with a place at 200 ticks and b = trades that had ended before 200 ticks. Columns naming ST-02 can only hold trades with a place.

**2023-10-02 (1,794 trades)**

| measure, direction | none | ST-01 only | ST-02 only | ST-03 only | 01 and 02 | 01 and 03 | 02 and 03 | all three |
|---|---|---|---|---|---|---|---|---|
| ticks up | 204+311 | 15+50 | 106 | 59+31 | 6 | 7+30 | 62 | 7 |
| ticks down | 243+362 | 40+42 | 184 | 1+1 | 23 | 4+6 | 0 | 0 |
| ticks both | 447+673 | 55+92 | 290 | 60+32 | 29 | 11+36 | 62 | 7 |
| tape trades up | 245+329 | 26+39 | 157 | 11+43 | 15 | 3+11 | 7 | 2 |
| tape trades down | 250+365 | 36+39 | 181 | 1+3 | 26 | 1+4 | 0 | 0 |
| tape trades both | 495+694 | 62+78 | 338 | 12+46 | 41 | 4+15 | 7 | 2 |
| seconds up | 217+310 | 3+17 | 136 | 29+50 | 0 | 36+45 | 19 | 26 |
| seconds down | 205+306 | 6+4 | 168 | 30+48 | 5 | 47+53 | 14 | 20 |
| seconds both | 422+616 | 9+21 | 304 | 59+98 | 5 | 83+98 | 33 | 46 |

**2023-10-03 (1,895 trades)**

| measure, direction | none | ST-01 only | ST-02 only | ST-03 only | 01 and 02 | 01 and 03 | 02 and 03 | all three |
|---|---|---|---|---|---|---|---|---|
| ticks up | 202+332 | 9+39 | 147 | 62+30 | 9 | 15+43 | 46 | 12 |
| ticks down | 251+390 | 43+26 | 193 | 4+2 | 24 | 5+7 | 1 | 3 |
| ticks both | 453+722 | 52+65 | 340 | 66+32 | 33 | 20+50 | 47 | 15 |
| tape trades up | 258+351 | 18+25 | 190 | 9+37 | 18 | 3+31 | 4 | 2 |
| tape trades down | 274+384 | 24+28 | 202 | 3+5 | 17 | 2+8 | 2 | 0 |
| tape trades both | 532+735 | 42+53 | 392 | 12+42 | 35 | 5+39 | 6 | 2 |
| seconds up | 221+329 | 3+7 | 172 | 18+58 | 4 | 46+50 | 12 | 26 |
| seconds down | 209+319 | 24+14 | 170 | 23+57 | 14 | 47+35 | 9 | 28 |
| seconds both | 430+648 | 27+21 | 342 | 41+115 | 18 | 93+85 | 21 | 54 |

**2023-10-17 (1,672 trades)**

| measure, direction | none | ST-01 only | ST-02 only | ST-03 only | 01 and 02 | 01 and 03 | 02 and 03 | all three |
|---|---|---|---|---|---|---|---|---|
| ticks up | 226+314 | 28+26 | 155 | 5+36 | 24 | 3+13 | 4 | 1 |
| ticks down | 240+313 | 23+27 | 161 | 1+21 | 20 | 10+15 | 2 | 4 |
| ticks both | 466+627 | 51+53 | 316 | 6+57 | 44 | 13+28 | 6 | 5 |
| tape trades up | 226+316 | 28+31 | 168 | 6+24 | 13 | 2+18 | 3 | 0 |
| tape trades down | 228+344 | 26+13 | 163 | 5+8 | 15 | 15+11 | 3 | 6 |
| tape trades both | 454+660 | 54+44 | 331 | 11+32 | 28 | 17+29 | 6 | 6 |
| seconds up | 199+300 | 1+4 | 145 | 21+48 | 0 | 41+37 | 10 | 29 |
| seconds down | 215+278 | 7+10 | 157 | 20+53 | 3 | 32+35 | 8 | 19 |
| seconds both | 414+578 | 8+14 | 302 | 41+101 | 3 | 73+72 | 18 | 48 |

## Labels and limits of Part A

- **When a value is known** is in `research-cases-columns.csv`. ST-01's cell is known only afterwards, because the tape-speed word is placed among the whole trade day's trades. N-03's cell is known at the start tick, ST-03's at the tick before, ST-02's at the 200th tick. Every lean, place and result is known only afterwards.
- **What "each case on its own line" holds so far:** the line has the stacks' cells, leans, places, the best second piece, and the trade's length, third and ending. It does not yet join L1's 1,658 columns, the book, the MBO counts or the trade before. The trade number and start position join them in Part B.
- **ST-02's entry counts are ups only.** The entry does not say so.

## Commit, files, check

- **Commit** `afa54e3` on `b966cases`, local only, prefixed "PROPOSED, NOT YET READ BY THE REVIEWER".
- **Program:** `/home/user/wt/b966/tools/decider/research_cases.py`. `research_layers_laid.py` and `research_layers_stack.py` were not edited.
- **Check:** `/home/user/wt/b966/tests/agent_program/test_research_cases.py`, 10 passed in 52 s through the research lock.
- **Run:** `MARKETS_PLANES_GIT=/home/user/planes.git MARKETS_DATA=/home/user/markets-data PYTHONPATH=/home/user/wt/b966 python3 -m tools.decider.research_cases 20231002 20231003 20231017 --out /home/user/out/cases/A` (44 s, peak 923 MB).
- **Outputs** (4.4 MB, not in git) in `/home/user/out/cases/A/`:
  - `research-cases-<trade day>.csv` (1,794 | 1,895 | 1,672 lines)
  - `research-cases-together.csv` (324 lines)
  - `research-cases-n03-beside-st01.csv` (319 lines)
  - `research-cases-st02-quote-differs.csv` (6 lines)
  - `research-cases-columns.csv` (50 lines)
- The working copy `/home/user/wt/b966` stays for Part B. 26 GB of disk is free.

## Figures against limits

| figure | used | limit |
|---|---|---|
| model calls | about 28 | 130 |
| tool calls | 40, plus this hand-back (Bash 31, Read 7, Write 2) | 130 |
| tokens, without cache reads | about 325 thousand (input, cache writes, output) | 1,300,000 |
| tokens, with cache reads | about 5.9 million | 1,300,000 |
| wall clock | about 23 minutes | 180 minutes |

If cache reads count in the harness's total, the token figure is passed by about 4.6 million. The token sums come from my transcript file, not from the harness.

