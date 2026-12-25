# Builder run 966 (Sonnet), ticket 48: the trades the stacks do not explain; then the trades a plan could take

Everything below this line is the agent's own report, word for word; nothing below it is the main session's.

## Hand-back 1 of 2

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


## Hand-back 2 of 2

BUILDER 966: the plan tables are made and committed locally (no push). Part B is set down unfinished. PROVISIONAL AND GROSS. Each trade day its own. 2023-10-18 is refused and was not opened.

WORKING COPY /home/user/wt/b966, branch b966cases:
- ab80903: the new command `--part plan` in tools/decider/research_cases.py, with 6 checks in tests/agent_program/test_research_cases.py.
- f60a1d2: ST-02 quote column plus unfinished Part B. afa54e3: Part A.
- Checks: the 6 plan checks pass (50 s, peak 1,033 MB), and the changed quote-column check passed in the run before. I did not run the whole file again.

OUTPUT /home/user/out/cases/plan/:
- research-cases-plan-cells.csv: 2,370 lines, the large table. It has found_on, taken_on, base, direction, measure, cell, lean on a, a's three counts, b's counts with and against the lean, and the quote columns.
- research-cases-plan-would-take.csv: 168 lines, the small table, given whole below.
- research-cases-plan-tape-speed.csv (6 lines) and research-cases-plan-READ-FIRST.txt.
- The command: `python3 -m tools.decider.research_cases --part plan --out ...` (6 s, 1 GB).
- Part A's output in /home/user/out/cases/A/ was made again after the quote column change. together.csv now has 668 lines.

CHECKED AGAINST STORED FILES:
- N-03, ST-01 (as stored) and ST-03: counts on a and b equal each day's stored base file, and leans equal the stored lean.
- N-03 and ST-01 (as stored): counts also equal the stored six-pair laid files.
- ST-02: b's cells equal the stored "dipole & bid run" takes, program and quote.
- One difference from a plain majority: ST-03's `none` cell (no dipole side) has no lean, as in its stored base. A count would have given it one, in 30 lines.

WHAT THE QUOTE FILES DO AND DO NOT HOLD:
- The quote's own result over a whole trade is NOT stored, and I did not make it.
- Beside each cell the large table has the quote's next change from the start tick (best bid and best ask) and from each mark (50 to 800, trades still open).

KNOWN WHEN:
- Known at the tick: direction and cell for N-03 and ST-01 "so far" (start tick), ST-03 (tick before the start), ST-02 (200 ticks).
- Only afterwards: ST-01's tape speed word as stored, and every result (length third, ended or open, quote's next change).

TAPE SPEED SO FAR: the trades that change word, and so cell, against the stored word (up of up trades, down of down trades):
| trade day | up | down |
|---|---|---|
| 10-02 | 240 of 888 | 241 of 906 |
| 10-03 | 262 of 946 | 274 of 949 |
| 10-17 | 183 of 835 | 179 of 837 |

THE TRADES A PLAN WOULD TAKE (the small table, whole). Each line is b, base, direction, measure, then the floors.
- A trade is taken when its cell leans the same way on BOTH other trade days.
- First block: every cell. Second block: at least 15 trades in the cell on each of those two days (the laid program's figure; I chose no other).
- Format: `taken with/middle/against sSKIPPED X+Y`.
- For lengths, "with" is the third the cell leans to, "against" the other end, "middle" the middle third.
- X = taken in cells leaning the first word (shortest; ST-02 program: ended; quote: with). Y = the second (longest; open; against).
- After the last bar: ALL of b's trades of that direction by first/middle/second word, and n = no place at 200 ticks.
- For ST-02 quote, "middle" would be a trade with no next change (none here).
- ST01so = tape speed so far (usable at the tick). ST01st = as stored (not usable at the tick).

```
b    base      dir  measure        every cell                      | cell>=15                        | all b
1002 N03     up   ticks   873 331/286/256 s15 461+412   | 873 331/286/256 s15 461+412   | 296/296/296 n0
1003 N03     up   ticks   928 358/311/259 s18 474+454   | 907 343/309/255 s39 453+454   | 315/316/315 n0
1017 N03     up   ticks   835 314/279/242 s0 489+346    | 801 300/269/232 s34 455+346   | 278/279/278 n0
1002 N03     down ticks   569 215/198/156 s337 117+452  | 536 196/188/152 s370 84+452   | 302/302/302 n0
1003 N03     down ticks   929 342/308/279 s20 477+452   | 916 335/304/277 s33 464+452   | 316/317/316 n0
1017 N03     down ticks   563 230/185/148 s274 93+470   | 535 217/178/140 s302 65+470   | 279/279/279 n0
1002 N03     up   trades  528 214/160/154 s360 116+412  | 522 211/157/154 s366 110+412  | 296/296/296 n0
1003 N03     up   trades  938 352/314/272 s8 484+454    | 907 332/310/265 s39 453+454   | 315/316/315 n0
1017 N03     up   trades  475 202/151/122 s360 129+346  | 441 189/141/111 s394 95+346   | 278/279/278 n0
1002 N03     down trades  250 97/99/54 s656 121+129     | 213 73/90/50 s693 84+129      | 302/302/302 n0
1003 N03     down trades  580 224/184/172 s369 128+452  | 556 210/177/169 s393 104+452  | 316/317/316 n0
1017 N03     down trades  489 186/168/135 s348 93+396   | 461 173/159/129 s376 65+396   | 279/279/279 n0
1002 N03     up   seconds 857 342/288/227 s31 427+430   | 851 339/287/225 s37 427+424   | 296/296/296 n0
1003 N03     up   seconds 922 400/311/211 s24 437+485   | 891 386/300/205 s55 437+454   | 315/316/315 n0
1017 N03     up   seconds 835 373/279/183 s0 461+374    | 801 357/268/176 s34 455+346   | 278/279/278 n0
1002 N03     down seconds 897 363/299/235 s9 420+477    | 864 352/283/229 s42 412+452   | 302/302/302 n0
1003 N03     down seconds 920 388/311/221 s29 468+452   | 907 382/304/221 s42 455+452   | 316/317/316 n0
1017 N03     down seconds 810 356/269/185 s27 340+470   | 801 350/268/183 s36 331+470   | 279/279/279 n0
1002 ST01so  up   ticks   809 392/264/153 s79 426+383   | 772 374/247/151 s116 393+379  | 296/296/296 n0
1003 ST01so  up   ticks   882 408/294/180 s64 428+454   | 840 375/288/177 s106 388+452  | 315/316/315 n0
1017 ST01so  up   ticks   761 381/246/134 s74 439+322   | 722 355/236/131 s113 405+317  | 278/279/278 n0
1002 ST01so  down ticks   889 429/293/167 s17 407+482   | 864 412/287/165 s42 384+480   | 302/302/302 n0
1003 ST01so  down ticks   890 432/297/161 s59 442+448   | 868 417/293/158 s81 422+446   | 316/317/316 n0
1017 ST01so  down ticks   766 386/254/126 s71 419+347   | 746 375/247/124 s91 399+347   | 279/279/279 n0
1002 ST01so  up   trades  855 419/282/154 s33 426+429   | 815 397/270/148 s73 393+422   | 296/296/296 n0
1003 ST01so  up   trades  883 415/296/172 s63 429+454   | 840 382/289/169 s106 388+452  | 315/316/315 n0
1017 ST01so  up   trades  761 364/255/142 s74 439+322   | 722 340/243/139 s113 405+317  | 278/279/278 n0
1002 ST01so  down trades  889 429/298/162 s17 407+482   | 864 412/292/160 s42 384+480   | 302/302/302 n0
1003 ST01so  down trades  891 435/297/159 s58 443+448   | 868 418/293/157 s81 422+446   | 316/317/316 n0
1017 ST01so  down trades  768 383/252/133 s69 421+347   | 746 372/245/129 s91 399+347   | 279/279/279 n0
1002 ST01so  up   seconds 798 317/268/213 s90 405+393   | 784 311/264/209 s104 405+379  | 296/296/296 n0
1003 ST01so  up   seconds 829 354/279/196 s117 403+426  | 824 351/277/196 s122 403+421  | 315/316/315 n0
1017 ST01so  up   seconds 704 312/232/160 s131 405+299  | 682 306/222/154 s153 391+291  | 278/279/278 n0
1002 ST01so  down seconds 831 339/269/223 s75 389+442   | 807 334/257/216 s99 388+419   | 302/302/302 n0
1003 ST01so  down seconds 823 351/273/199 s126 422+401  | 801 343/264/194 s148 410+391  | 316/317/316 n0
1017 ST01so  down seconds 710 315/227/168 s127 290+420  | 699 309/224/166 s138 284+415  | 279/279/279 n0
1002 ST01st  up   ticks   783 401/249/133 s105 453+330  | 746 382/233/131 s142 420+326  | 296/296/296 n0
1003 ST01st  up   ticks   793 404/258/131 s153 436+357  | 752 372/253/127 s194 397+355  | 315/316/315 n0
1017 ST01st  up   ticks   788 397/264/127 s47 426+362   | 755 376/253/126 s80 395+360   | 278/279/278 n0
1002 ST01st  down ticks   868 426/286/156 s38 544+324   | 838 409/277/152 s68 516+322   | 302/302/302 n0
1003 ST01st  down ticks   833 433/267/133 s116 481+352  | 775 404/252/119 s174 461+314  | 316/317/316 n0
1017 ST01st  down ticks   706 373/234/99 s131 400+306   | 685 361/227/97 s152 379+306   | 279/279/279 n0
1002 ST01st  up   trades  873 454/287/132 s15 453+420   | 839 432/278/129 s49 420+419   | 296/296/296 n0
1003 ST01st  up   trades  906 466/303/137 s40 437+469   | 864 433/297/134 s82 397+467   | 315/316/315 n0
1017 ST01st  up   trades  787 402/258/127 s48 425+362   | 755 381/249/125 s80 395+360   | 278/279/278 n0
1002 ST01st  down trades  789 409/263/117 s117 437+352  | 727 373/244/110 s179 405+322  | 302/302/302 n0
1003 ST01st  down trades  840 443/272/125 s109 488+352  | 775 409/251/115 s174 461+314  | 316/317/316 n0
1017 ST01st  down trades  624 341/203/80 s213 304+320   | 603 329/196/78 s234 283+320   | 279/279/279 n0
1002 ST01st  up   seconds 797 321/261/215 s91 399+398   | 775 311/255/209 s113 396+379  | 296/296/296 n0
1003 ST01st  up   seconds 885 385/295/205 s61 418+467   | 872 379/290/203 s74 418+454   | 315/316/315 n0
1017 ST01st  up   seconds 726 321/246/159 s109 404+322  | 703 314/238/151 s132 391+312  | 278/279/278 n0
1002 ST01st  down seconds 703 295/232/176 s203 441+262  | 649 279/203/167 s257 408+241  | 302/302/302 n0
1003 ST01st  down seconds 886 377/297/212 s63 514+372   | 833 351/276/206 s116 463+370  | 316/317/316 n0
1017 ST01st  down seconds 682 306/229/147 s155 364+318  | 673 301/228/144 s164 355+318  | 279/279/279 n0
1002 ST03    up   ticks   872 334/290/248 s16 470+402   | same                            | 296/296/296 n0
1003 ST03    up   ticks   925 353/309/263 s21 475+450   | same                            | 315/316/315 n0
1017 ST03    up   ticks   822 307/274/241 s13 476+346   | same                            | 278/279/278 n0
1002 ST03    down ticks   892 323/300/269 s14 438+454   | same                            | 302/302/302 n0
1003 ST03    down ticks   933 344/313/276 s16 494+439   | same                            | 316/317/316 n0
1017 ST03    down ticks   821 323/275/223 s16 357+464   | same                            | 279/279/279 n0
1002 ST03    up   trades  872 326/290/256 s16 470+402   | same                            | 296/296/296 n0
1003 ST03    up   trades  925 342/313/270 s21 475+450   | same                            | 315/316/315 n0
1017 ST03    up   trades  822 318/276/228 s13 476+346   | same                            | 278/279/278 n0
1002 ST03    down trades  892 314/296/282 s14 438+454   | same                            | 302/302/302 n0
1003 ST03    down trades  933 331/313/289 s16 494+439   | same                            | 316/317/316 n0
1017 ST03    down trades  821 309/274/238 s16 357+464   | same                            | 279/279/279 n0
1002 ST03    up   seconds 872 353/292/227 s16 470+402   | same                            | 296/296/296 n0
1003 ST03    up   seconds 925 406/309/210 s21 475+450   | same                            | 315/316/315 n0
1017 ST03    up   seconds 822 364/272/186 s13 476+346   | same                            | 278/279/278 n0
1002 ST03    down seconds 892 363/293/236 s14 438+454   | same                            | 302/302/302 n0
1003 ST03    down seconds 933 396/313/224 s16 494+439   | same                            | 316/317/316 n0
1017 ST03    down seconds 821 363/269/189 s16 357+464   | same                            | 279/279/279 n0
1002 ST02prog up  200t    466 285/0/181 s0 277+189      | 457 278/0/179 s9 268+189      | 230/0/236 n422
1003 ST02prog up  200t    502 288/0/214 s0 291+211      | 496 282/0/214 s6 285+211      | 235/0/267 n444
1017 ST02prog up  200t    446 262/0/184 s0 250+196      | 438 257/0/181 s8 242+196      | 204/0/242 n389
1002 ST02prog down 200t   490 280/0/210 s5 240+250      | 489 279/0/210 s6 239+250      | 237/0/258 n411
1003 ST02prog down 200t   416 245/0/171 s108 142+274    | 406 240/0/166 s118 132+274    | 249/0/275 n425
1017 ST02prog down 200t   388 230/0/158 s73 170+218     | 386 228/0/158 s75 168+218     | 222/0/239 n376
1002 ST02quot up  200t    461 279/0/182 s5 272+189      | 457 278/0/179 s9 268+189      | 232/0/234 n422
1003 ST02quot up  200t    496 303/0/193 s6 285+211      | 496 303/0/193 s6 285+211      | 281/0/221 n444
1017 ST02quot up  200t    441 241/0/200 s5 242+199      | 438 241/0/197 s8 242+196      | 234/0/212 n389
1002 ST02quot down 200t   217 119/0/98 s278 101+116     | 216 118/0/98 s279 101+115     | 262/0/233 n411
1003 ST02quot down 200t   388 200/0/188 s136 261+127    | 382 195/0/187 s142 261+121    | 263/0/261 n425
1017 ST02quot down 200t   351 171/0/180 s110 237+114    | 349 169/0/180 s112 237+112    | 234/0/227 n376
```

HOW TO READ IT:
- Most trades fall in some agreeing cell, so "taken" is not a narrow set of good trades.
- The three length bases are judged against an all-trade split of about one third each.
- "With" is a lean, not most of the trades: N-03 on 10-02 up by ticks is 331 with, 286 middle, 256 against, of 873.
- A length lean says how long the program's trade ran, not whether it gained. The tables hold no price result.

PART B, WHERE IT STOOD (three lines):
1. Written as `--part b` in research_cases.py and committed in f60a1d2 (layers on cases, three slides, ST-03 up against down, its checks).
2. Only a named part ran (ST-01 by ticks, one slide: 104 s, 2.5 GB; its scratch output is deleted). The whole run was not made; my estimate is about 4 minutes and 3 GB.
3. One run of its checks had no Part B failure, but that was before this change of order and nothing of Part B is reviewed or finished.

A FINDING THE MAIN SESSION NEEDS (it bears on the one research file's ST-03 and H-11, not on the tables above):
- The stored ST-03 unexplained list (208 | 230 | 115 by ticks) was made when only each day's first twenty second pieces and the 32 block were laid on the other days. The stored order files hold no `ordered_cells`.
- I reproduced that list exactly (no trade differs, all three measures and days) by laying the same way.
- With today's program, which lays every reading, the unexplained are 6 | 16 | 18 by ticks, 4 | 16 | 12 by tape trades and 385 | 407 | 317 by seconds.
- With so many pieces able to qualify, this may partly be chance. I started the same count on slid results and stopped it when the order changed, so that is not known.
- ST-03's cases in Part A and the ups-against-downs question rest on the stored list. It is a named fault in how the entry was counted, so the entry can be opened again under the one-file rule if you choose.

AGAINST THE LIMITS:
- Wall clock: about 61 of 180 minutes.
- Model calls: about 70 of 130, my own estimate.
- Tool calls: about 80 of 130, my own estimate.
- Tokens: the harness figure is not visible to me. It was 289,561 at the Part A hand-back, against 1,300,000.
- One background measure of mine was stopped. No network use, no push, nothing written to markets-data or the platform repo.
