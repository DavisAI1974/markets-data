# Reviewer run 992 (Opus), ticket 48: the read of the price tables

Everything below this line is the agent's own report, word for word; nothing below it is the main session's.

## Hand-back 1 of 1

# Reviewer run 992 (Opus): ticket 48, the read of the price tables

PROVISIONAL AND GROSS. Counts are `with the trade / no change / against`. Trade days are always in the order 2023-10-02 ; 2023-10-03 ; 2023-10-17, each its own. "Program" is `/home/user/wt/b966/tools/decider/research_cases.py` at c10bc3f.

## What this read shows
- **The builder's figures are right; one sentence of its hand-back has the sign the wrong way round.** After a stored program start the quote goes AGAINST the trade more often than with it.
- **Part of that is the start trade's own effect.** The rest is about what any trade hitting the same side is followed by.
- **For most rules, several leans in the bid table alone are the gap between bid and ask closing**, not the market going one way. The `buy+sell` fires do not explain them.
- **Some other starts do have both quotes going with them on all three trade days**: trade legs, humps, and rules CL04, CL07, CL14 and CL17 (sections 3 and 6).

## How it was counted
My own script reads the stored rows through the rows gate and does not import the builder's program. I compared every line of the seven kinds' files at every exit: exit position, change, furthest with and furthest against, for both quotes. **No difference on any trade day.** Line counts also agree:

| Kind | 10-02 | 10-03 | 10-17 |
|---|---|---|---|
| program starts | 1,794 | 1,895 | 1,672 |
| move first steps | 33,131 | 36,454 | 34,337 |
| move second steps | 7,830 | 7,929 | 8,955 |
| humps | 2,326 | 2,416 | 2,192 |
| rules | 44,221 | 46,900 | 46,153 |

## 1. The sign
**From the start tick (known only afterwards):**

| Exit | up, bid | up, ask | down, bid | down, ask |
|---|---|---|---|---|
| 50 | 57/363/468 ; 58/462/426 ; 62/322/451 | 68/464/356 ; 76/552/318 ; 77/397/361 | 74/501/331 ; 61/561/327 ; 76/392/369 | 68/398/440 ; 53/414/482 ; 61/323/453 |
| 100 | 132/281/475 ; 132/346/468 ; 127/263/445 | 137/357/394 ; 153/441/352 ; 142/313/380 | 167/359/380 ; 161/415/373 ; 147/312/378 | 136/308/462 ; 136/342/471 ; 120/264/453 |
| 200 | 187/246/455 ; 209/283/454 ; 192/207/436 | 211/266/411 ; 232/322/392 ; 227/218/390 | 231/289/386 ; 224/324/401 ; 204/243/390 | 203/274/429 ; 185/300/464 ; 189/223/425 |
| 400 | 242/175/471 ; 296/199/451 ; 246/169/420 | 273/178/437 ; 325/223/398 ; 279/161/395 | 286/203/416 ; 289/219/441 ; 284/167/386 | 265/200/440 ; 255/220/474 ; 267/142/428 |
| 800 | 275/155/457 ; 357/162/427 ; 274/122/438 | 309/142/436 ; 385/152/409 ; 294/122/418 | 354/146/405 ; 315/171/463 ; 338/116/383 | 329/150/426 ; 295/165/489 ; 328/117/392 |
| exit state | 225/279/383 ; 302/308/336 ; 226/269/340 | 236/297/354 ; 311/303/332 ; 223/290/322 | 320/269/317 ; 269/311/369 ; 326/229/282 | 302/265/339 ; 257/289/403 ; 323/214/300 |
| exit state from 50 | 239/208/440 ; 315/239/392 ; 238/181/416 | 253/230/404 ; 329/242/375 ; 237/215/383 | 343/202/361 ; 286/237/426 ; 351/169/317 | 323/193/390 ; 274/214/461 ; 346/150/341 |
| hold state ends | 211/191/486 ; 252/290/404 ; 171/218/446 | 217/219/452 ; 262/311/373 ; 181/227/427 | 279/269/355 ; 237/274/438 ; 272/224/341 | 261/254/388 ; 233/251/465 ; 260/215/362 |
| program end (observation only) | 110/192/586 ; 136/243/567 ; 129/174/532 | 107/200/581 ; 130/254/562 ; 128/192/515 | 133/228/545 ; 114/238/597 ; 130/200/507 | 141/205/560 ; 116/203/630 ; 127/180/530 |

The one exception is the exit state for downs on the bid, which leans with the trade on 10-02 (320 to 317) and 10-17 (326 to 282).

**The hand-back's sentence.** Builder 966's point 2 says "far more often [with] than against ... 455/246/187". In the would-take file 455 is `with_the_lean`, and the lean is AGAINST. The builder's own point 1 says this correctly; point 2 misreads its own column.

**What the start is (known at the start tick):**
- Every `buy` starts on a SELL trade and every `sell` on a BUY trade. That is the program's own rule (`crypto_ng/tick.py:15`).
- The buy starts trade at the bid in 882 of 888 ; 942 of 946 ; 820 of 835. The sell starts trade at the ask in 898 of 906 ; 946 of 949 ; 821 of 837.

**Is a buy started while the 20-second line is still on the selling side?** Often, but in fewer than half:

| Line at the start tick | 10-02 | 10-03 | 10-17 |
|---|---|---|---|
| buys: buying / selling / zero | 463 / 389 / 36 | 501 / 407 / 38 | 464 / 338 / 33 |
| sells: selling / buying / zero | 462 / 416 / 28 | 482 / 444 / 23 | 404 / 409 / 24 |

The turn's side is always the trade's side. At the turn's furthest point the line was already on the buying side for 230 ; 222 ; 245 of the buys. The quote's lean against the start is there at 200 ticks whichever side the line stands on.

## 2. The start tick
**The stored best prices at the start tick are those BEFORE the trade's own effect.** The trade's row says "no change". The order leaves, and the best price steps, on later rows of the same exchange event. Case: 2023-10-02 position 2872, a sell at 2.940. The bid is 2.940 at 2872 and 2873, and 2.939 at 2874.

- From the tick before, the start tick and the tick after, the counts are the same or differ by one or two starts. The tick after is still inside the event, so it does not separate the effect. The event's last tick does.
- That last tick comes at the middle start 145 ; 141 ; 145 microseconds after the start tick (largest 852 ; 1,953 ; 1,827).
- Change from the start tick to the end of its own event:
  - up, bid: 0/591/297 ; 0/665/281 ; 0/549/286
  - down, ask: 0/642/264 ; 0/648/301 ; 0/523/314

**The same exits counted from the end of the start's own event:**

| Exit | up, bid | up, ask | down, bid | down, ask |
|---|---|---|---|---|
| 50 | 131/485/272 ; 149/537/260 ; 138/431/266 | 79/469/340 ; 95/554/297 ; 87/402/346 | 81/509/316 ; 69/571/309 ; 86/400/351 | 145/482/279 ; 134/533/282 ; 148/440/249 |
| 200 | 266/265/357 ; 283/292/371 ; 264/213/358 | 221/264/403 ; 244/323/379 ; 237/216/382 | 236/292/378 ; 234/329/386 ; 214/240/383 | 264/284/358 ; 272/319/358 ; 266/233/338 |
| 800 | 326/147/414 ; 411/142/393 ; 309/129/396 | 310/142/435 ; 393/147/406 ; 294/129/411 | 359/144/402 ; 320/175/454 ; 342/117/378 | 363/144/398 ; 338/174/437 ; 371/114/352 |

- So a good part of the one step is the start's own event, but not all of it. What is left still leans against at 50 and 200 ticks on all three trade days.
- At 800 ticks it is no longer so everywhere: up bid on 10-03 and down ask on 10-17 lean with.
- At the exit state it does not hold on the quote that was hit. Up bid is 279/228/304 ; 355/247/265 ; 283/193/278, and down ask is 338/205/278 ; 307/218/329 ; 371/170/234.

**Known at the start tick:** the trade, its side and size, both best prices and sizes as they stood before it, and both lines. **Not known then:** whether that price will still stand once the trade's own event is over. A count from the start tick uses a price that was gone by the end of the event for about a third of the starts.

**Humps are the mirror case.** They start on a trade of their own side, so the quote they hit steps WITH them inside the event (up, ask: 572/625/0 ; 527/684/0 ; 593/559/0).

**Move runs:** the first step itself is already in the start tick's price. It is with the move from the tick before and zero from the start tick.

## 3. The rules
**`buy+sell` fires are almost none.** There are 1 ; 5 ; 7 fires, making 2 ; 10 ; 14 lines:
- CL16: 1 ; 3 ; 2
- CL04: 0 ; 2 ; 4
- CL15: 0 ; 0 ; 1

With them apart no rule's table changes by more than 4 in any figure at 200 ticks.

**What the bid's "same way whatever the direction" is: the gap closing.** After a CL03 fire at 200 ticks:

| CL03 | bid | ask |
|---|---|---|
| up | 2053/1436/994 ; 2195/1412/1051 ; 1930/1105/994 | 1162/1363/1958 ; 1116/1579/1963 ; 1180/1162/1687 |
| down | 1099/1344/1724 ; 1238/1593/2162 ; 1313/1180/1780 | 1978/1279/910 ; 2250/1635/1108 ; 2088/1124/1061 |

- The bid rises and the ask falls after either kind of fire. The gap narrowed in 3,123 of 4,483 ; 3,262 of 4,658 ; 2,686 of 4,029 up fires. CL03 fires when a quote has just stepped away.
- CL01, CL08, CL09 and CL13 show the same shape. CL02 shows it too.
- For these rules the bid table read alone does not say which way the market went.

**Both quotes read together** (bid change plus ask change, at 200 ticks from the end of the event; known only afterwards):

| Rule | up | down |
|---|---|---|
| CL03 | 2054/466/1963 ; 2196/490/1972 ; 1932/409/1688 | 1971/465/1731 ; 2266/540/2187 ; 2092/388/1793 |
| CL04 | 280/156/185 ; 241/96/149 ; 263/76/127 | 258/80/108 ; 334/158/185 ; 259/88/150 |
| CL07 | 264/92/165 ; 238/90/143 ; 255/77/177 | 217/53/130 ; 230/105/180 ; 199/51/130 |
| CL09 | 1054/158/896 ; 973/205/716 ; 1257/225/1069 | 1025/197/785 ; 1178/213/960 ; 1191/217/944 |
| CL14 | 1375/790/836 ; 1335/741/763 ; 1110/503/731 | 1282/632/731 ; 1441/824/838 ; 1172/444/740 |
| CL17 | 264/141/185 ; 237/96/120 ; 472/156/249 | 435/179/230 ; 383/148/238 ; 442/137/287 |
| CL06 (against) | 1386/895/2055 ; 1523/1019/2068 ; 1619/807/1983 | 1466/960/1886 ; 1419/993/2175 ; 1731/789/1989 |
| CL15 (against) | 732/307/947 ; 821/339/1098 ; 913/313/1078 | 793/339/967 ; 712/331/962 ; 961/334/1150 |

- For CL04, CL07, CL14 and CL17 the bid alone and the ask alone each lean with the trade, up and down, on all three trade days.
- CL14 and CL17 stand beyond all six moved-along counts of section 5 at all four exits I read both quotes at (50, 200, 800, exit state), on every trade day, both directions.
- SAID WITH IT: I looked at 32 rules, four exits and two directions to see this.
- Most CX rules have too few fires to say anything (for example CX01 5 ; 1 ; 3).

## 4. Overlap
A start is not counted again while the one before it, in the same direction, is still open. **Left, up | down:**

| Kind | at 200 | at 800 | exit state |
|---|---|---|---|
| program | 844 ; 890 ; 786 \| 865 ; 897 ; 790 | 528 ; 564 ; 504 \| 516 ; 561 ; 511 | 529 ; 527 ; 514 \| 485 ; 551 ; 432 |
| humps | 829 ; 837 ; 801 \| 816 ; 842 ; 734 | 477 ; 492 ; 472 \| 466 ; 504 ; 427 | 581 ; 576 ; 568 \| 517 ; 606 ; 476 |
| bid runs, first step | 2447 ; 2672 ; 2614 \| 2463 ; 2638 ; 2625 | 869 ; 936 ; 912 \| 883 ; 936 ; 914 | 1386 ; 1405 ; 1599 \| 1317 ; 1491 ; 1200 |
| ask runs, first step | 2476 ; 2702 ; 2573 \| 2447 ; 2667 ; 2561 | 879 ; 939 ; 909 \| 876 ; 944 ; 908 | 1326 ; 1354 ; 1476 \| 1305 ; 1532 ; 1158 |
| trade legs, first step | 1898 ; 2103 ; 1878 \| 1920 ; 2106 ; 1891 | 790 ; 864 ; 804 \| 799 ; 865 ; 811 | 925 ; 912 ; 905 \| 868 ; 1018 ; 759 |
| CL14 | 1830 ; 1837 ; 1569 \| 1675 ; 1901 ; 1573 | 760 ; 789 ; 718 \| 732 ; 801 ; 728 | 909 ; 839 ; 828 \| 790 ; 986 ; 675 |
| CL17 | 481 ; 369 ; 662 \| 642 ; 620 ; 676 | 316 ; 262 ; 412 \| 399 ; 389 ; 412 | 307 ; 249 ; 429 \| 368 ; 395 ; 363 |

Every kind, rule and exit is in `thin992.csv`. **The leans hold on what is left at 200 ticks:**
- Program, from the event's end: up bid 255/256/333 ; 261/278/351 ; 250/196/340. Down ask 252/274/339 ; 255/304/338 ; 253/218/319.
- CL14, both quotes together: up 858/469/503 ; 848/493/496 ; 731/336/502. Down 820/378/477 ; 871/526/504 ; 772/301/500.
- CL17, both quotes together from the start tick: up 230/133/118 ; 193/102/74 ; 369/140/153. Down 351/153/138 ; 326/139/155 ; 378/134/164.
- One plan holding only one trade at a time, either direction: 656+664 ; 687+691 ; 616+612 program starts are left at 200 ticks.

## 5. The guard
`slid()` (Program:1151) rolls results within one direction. For `every start` the counts therefore cannot change: 455/246/187 is given back three times. A kind's starts by themselves have no guard in the builder's tables. READ_FIRST_STARTS point 2 (Program:1444) says the slides are "the guard that shares this", which does not hold for that base.

I counted three guards, each moved along by a quarter, a half and three quarters of the trade day, same direction, read the same way:
- **(a) any ticks:** the same number of ticks moved along.
- **(b) like ticks:** the same action and side, with the same step of the best prices at that tick.
- **(c) for the program:** every other trade of the same side.

**Program, up, bid, at 200 ticks from the event's end:**

| | 10-02 | 10-03 | 10-17 |
|---|---|---|---|
| real | 266/265/357 | 283/292/371 | 264/213/358 |
| (a) | 277/300/311, 301/296/291, 301/298/288 | 326/322/298, 319/328/299, 326/351/269 | 298/234/303, 278/264/293, 283/247/305 |
| (b) | 270/296/322, 242/307/339, 241/313/334 | 272/323/351, 278/298/370, 266/303/377 | 258/238/339, 271/233/331, 267/252/316 |
| (c) | 4572/5573/6330 | 5605/6585/7512 | 4685/4328/5813 |

**So the program's starts differ from ticks taken anywhere, but hardly from other trades hitting the same side.** With both quotes read together, at none of the four exits, in neither direction and on none of the trade days does the lean AGAINST stand beyond all three like counts. The turn of the line adds nothing visible to it in this count.

Guard (b) does not carry how wide the gap was at the tick, so for the gap-closing rules it is a weaker guard.

## 6. Nothing falls away; the move kinds apart
**Every start has a line, with three things to say:**
- **Humps left out without a line.** Humps that began on no trade: 2,133 ; 2,163 ; 1,911 of 4,459 ; 4,579 ; 4,103. `hump_starts` (Program:1391-1395) skips them. The columns file says "the trade on which a hump began", but no file gives the number left out.
- **Starts with no exit tick** are blank in the start's line and counted in the would-take column `no_exit_tick_or_quote`. For the program: 10-02 one at 400, two at 800, one at each exit state, three at the hold state's end; 10-03 none; 10-17 one at 800. For the rules at 800 ticks: 77 ; 35 ; 32.
- **CL01 and CL02 do fire in the stored rules table.** CL01: 257 ; 298 ; 399. CL02: 359 ; 235 ; 346. Every one of the 32 rules fires at least once on every trade day. CX15 has no buy on 10-03 and no sell on 10-17.

**Exit state already standing at the start.** 161 ; 174 ; 146 program starts reach the exit state inside their own start event, because it already held at the start. Their "exit" is the next ticks. The READ-FIRST does not say so.

**The move kinds apart, both quotes together, at 200 ticks from the event's end:**

| Kind | up | down |
|---|---|---|
| bid runs, first step | 1897/1576/3190 ; 2148/1812/3428 ; 2473/1454/3479 | 3038/678/2947 ; 3213/807/3368 ; 3448/664/3294 |
| ask runs, first step, down only | see `joint992.csv` | 2018/1672/3149 ; 2092/1771/3518 ; 2418/1325/3184 |
| trade legs, first step | 1380/626/1053 ; 1591/739/1124 ; 1392/462/976 | 1430/631/998 ; 1497/792/1164 ; 1388/430/1012 |
| trade legs, second step | 567/199/329 ; 590/252/347 ; 626/179/395 | 597/203/345 ; 528/236/374 ; 605/190/383 |
| humps | 606/188/403 ; 602/232/377 ; 597/181/374 | 596/184/349 ; 561/230/414 ; 577/136/327 |

- A quote's step TOWARD the other quote mostly goes back. A step AWAY from it is about even with both quotes together, because the gap closes from both sides. Bid and ask runs therefore say different things and should not share a table.
- Trade legs go with the move on both quotes, on all three trade days. The first step is mostly inside what like trades give. The second step is beyond all three like counts at 50 and 200 ticks, except down on 10-03.
- Humps also go with their side on both quotes. In most cells like trades give nearly the same.

## 7. The labels
- Every column of every kind's file has a line saying when its value is known.
- `with_the_lean`, the slides (apart from section 5) and the floor of 15 are worded as the code does them.
- `best_bid_at_start` and `best_ask_at_start` say "known at the start tick" (Program:1265, 1429). That is true, but nothing says they stand BEFORE the start trade's own effect.
- `price_step` says "known at the start tick", but it is worked out from the whole trade day's prices (Program:1009-1012). It is 1,000,000 on all three trade days.
- Starts inside the settlement window are not marked. Program: 4 ; 4 ; 4. Humps: 8 ; 9 ; 16. Move first steps: 560 ; 933 ; 676. Rules: none. This is a count and not a backtest, so I only state it.
- `research-cases-starts-columns-hump-start.csv` and `research-cases-starts-columns-move-first-step.csv` are left from earlier part runs, beside the full columns file.
- Nothing of 2023-10-18 was opened. No fee, fill, spread or slippage enters any figure. The gap appears only as a description.

## What a plan could have known, and what it could not
- **At the start tick:** kind, direction, trade side, both lines, and the best prices and sizes before the trade's own effect.
- **About 145 microseconds later, at the middle start:** the best prices after it.
- **Only afterwards:** every count above, including which rules lean. A lean from 10-02 and 10-03 is earlier in time only for 10-17.

**On his condition ("if the price table shows they carry"):** in these counts the program's starts, taken by themselves in the program's direction, do not show the quote going with them at the fixed marks. The exit state is mixed. I did not count again the cells laid on those starts, nor whether any cell turns the lean.

## Speculation (labelled as such)
- The program's start is a passive one: it waits for a trade to hit its side. That alone could give the lean against it.
- CL14 and CL17 both fire on a trade at a quote that has recently stepped. That may be one mechanism, not two.

## Files and limits
My files are in `/tmp/claude-0/s/586082708822/scratchpad/r992/`:
- Scripts: `count992.py`, `count992_lib.py`, `joint992.py`, `extra992.py`, `show.py`
- Outputs: `counts992.csv`, `thin992.csv`, `guard992.csv`, `joint992.csv`, `compare992.txt`, `run.out`

They are in scratch, so anything you want kept has to be copied.

| Limit | Allowed | Used |
|---|---|---|
| tool calls | 80 | 31, the hand-back apart |
| sub-agents | 0 | 0 |
| graph writes | 0 | 0 |
| wall clock | 5,400 s | about 700 s to the last count, then this report |
| retries | 0 | 0 |
| tokens | 900,000 | not visible to me |
| model calls | 80 | not visible to me; fewer than the tool calls |

Nothing was committed, pushed or fetched. The working copy `/home/user/wt/b966` is clean.

## Open after this read
**For the builder:**
1. Program:1391-1395 and 1440: say in a file how many humps are left out and why.
2. Program:1444: for `every start` the slides are the same by construction. Add a guard that moves the starts along the tape.
3. Program:1265 and 1429: say the best prices at the start are before the trade's own effect. Add the change from the end of the start's own event beside the present one.
4. Split the three move kinds into their own tables, and add the two quotes read together, so a closing gap is not read as a direction.
5. Program:1009-1012 with 1265: the `price_step` label. Program:1283: say the exit state may already stand at the start.

**For the main session:**
1. Correct the builder's point 2 wherever it has been quoted. The brief's reading of 455 as AGAINST is right.
2. The brief's two suppositions do not hold: `buy+sell` fires are not why the bid goes one way, and CL01 and CL02 do fire.
3. The builder's cells on program starts (N-03, ST-01, ST-03) and its "beats the slides" counts were not counted again. They were made from the start tick, so the start's own event is in them.
4. CL04, CL07, CL14, CL17 and the second step of a trade leg are the starts where both quotes go with the trade on all three trade days. Whether they are looked at next for START is yours and Greg's.

**What code cannot hold:** whether "carry" means the program's direction, or also a steady lean against it, is Greg's to say.

