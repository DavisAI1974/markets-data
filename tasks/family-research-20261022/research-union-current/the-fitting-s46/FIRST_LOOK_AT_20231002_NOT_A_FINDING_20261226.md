# The fitting: a first look at trade day 2023-10-02, on Greg's ask. NOT A FINDING, NOT ENTERED AS ONE

Forty-sixth session, 2026-12-26. Greg, while the counts of the other two trade days were still being made: "So what did it find on the one trade
day"; "I'm curious about the 1st day. Obviously things will change but I'm curious"; "What about the look ahead?". The figures below are what he was
told in the chat, kept here so they do not live only there.

WHAT THIS IS AND IS NOT. ONE trade day (2023-10-02; price ended about 117 steps below its first print: a falling trade day). Read from the counts
of `root.fitting_counts` BEFORE any reviewer had read that program (reviewer run 1058 reads it after), on the text of Markets `d7a2179` (2023-10-02's
counts were made again afterwards on `8e172b0`; that text changes nothing for this trade day, whose tables hold no wholly empty column). Gross: the
own-side quote's change in price steps, no fee, fill, slippage or cost, no mid price. Nothing here is ranked, no row is set over another, no count
is a gate. The claims these readings belong to were in git before any table existed (the page `THE_OPTIONS_OF_THE_FITTING_SAID_EXACTLY_20261226.md`,
section 5). IT IS NOT COUNTED AGAIN AS A FIRST LOOK: the reading proper is made on all three research trade days after the reviewer's read, and that
is what is entered. The scripts and their whole outputs: `scratch-kept-s46-20261226/main-session/first-look/`.

"above / below" is where the own-side quote stood against the start's origin when the way out closed (the lines unchanged, open and apart are in the
kept outputs). "Buys" are the lines of way up (a buy at a low); "sells" the lines of way down (a sell at a high, the same turned over).

## 1. Stack S10: the starts with the count of flips of the 60-second line on their side, held different ways (starts at the low)

Three of the 51 forms of the count, as examples; the whole table (10 cells, 51 forms, 22 ways out: 10,714 rows) is `s10-all-forms-20231002.csv`.

| the count's form | side | starts | held to the count turning | the print bail first | bail 2 first | bail 2, the way back in, then the turning | the exit state alone |
|---|---|---|---|---|---|---|---|
| print steps, standing 0.8 and up | sells | 2,077 | 1,479 / 299 (213 open), middle +8, -13 to +47, 16 closing ticks | 242 / 1,437, middle -1 | 336 / 1,430 | 1,197 / 563, middle +4 | 714 / 652, middle 0 |
| print steps, standing 0.8 and up | buys | 2,140 | 1,812 / 157, middle +12, -12 to +39, 15 closing ticks | 211 / 1,453, middle -1 | 260 / 1,493 | 1,532 / 427, middle +8 | 750 / 729, middle 0 |
| number of prints, standing 0.8 and up | buys | 1,949 | 448 / 1,327, middle -13, -55 to +26, 13 closing ticks | 110 / 1,360, -5 to +26 | 159 / 1,396 | 362 / 1,380 | 542 / 814 |

What was said of it: (a) a bail in front of the count closes most of those starts first, about one step below: it takes the far runs with the far
falls (what the architect saw in his own count: "his stack did worse than the count"); (b) the way back in after bail 2 gives most of it back where
the count held; (c) "held to the count turning" is a handful of long holds: about 2,000 lines close at about 15 ticks, because every start between
two turnings closes at one tick; (d) what the count gives depends on which figure measures the push: the same buys at the low are above 1,812 to 157
by print steps and below 1,327 to 448 by number of prints, where the bail is what kept the worst at -5 instead of -55; (e) the exit state alone on the
same starts is about even, middle 0, at hundreds of closing ticks; (f) with EVERY flip counted the count is 0 or 1 all trade day (flips alternate), so
on this trade day no sell ever had it above zero and no buy below; (g) at low tenths of several figures the count hardly turns and most lines are
still open at the trade day's end.

A FAULT OF THE DESIGN SEEN HERE: beside a way out that itself depends on the member laid (the count turning, and "the first of a way out and the
count turning", laid by the count's own sign) THE SLID COUNTS SAY NOTHING: a slid line is "not with" about half the time, so the count stands above
every slid count by construction. Put to reviewer run 1058; to be said on the page with a comparison that does work there.

## 2. Stack S1 (the low is there first, the call confirms), starts whose dipole is not with the trade at the origin, the call first, read from the
## call's own event's end under the exit state, by the tenth of the standing of the push that ended

About even above and below at most tenths of all four figures and their mean, in every cell, and INSIDE the slid counts at nearly all of them; no
steady growth with the standing. At the top tenth the two sides part by the trade day's own way: by print steps the sells at the high are 38 / 10 and
the buys at the low 13 / 25; by the fall into the low 32 / 17 and 4 / 28; by number of prints it is the other way for the sells (28 / 42) and 0 / 38 for the
buys. The whole output: `s1-the-call-first-20231002.txt`. On this trade day the claim's "more so the higher the standing" does not show.

## 3. Stack S3: the look-ahead's size at the best quote at the origin, under the exit state

| kind of start | side | size with the trade | size against the trade |
|---|---|---|---|
| at the low | buys | 760 / 761 | 600 / 986 |
| at the low | sells | 841 / 746 | 668 / 803 |
| above | buys | 581 / 369 | 538 / 512 |
| above | sells | 679 / 363 | 546 / 447 |
| back | sells | 381 / 182 | 386 / 286 |
| back | buys | 360 / 241 | 370 / 284 |

In the four cells at the low and above, both ways, the counts stand outside all 20 slid counts on the side the look-ahead entry (D-08) says; "back"
and the two "higher" kinds stand inside them. WITH LIFE AT THE QUOTE ONLY: buys at the low, size against 485 / 862, size with 428 / 455; sells at the
high, against 551 / 698, with 501 / 483; above: buys with 410 / 278, against 448 / 459; sells with 504 / 298, against 461 / 395. THE CLAIM'S OTHER HALF
WAS THE WRONG WAY ROUND ON THIS TRADE DAY: where the size leaned WITH the trade at a start at the low, 945 of 2,352 buys and 862 of 2,415 sells had no
life at the quote; where it leaned against, 352 of 2,314 and 298 of 2,111. The page's "what else could explain it" had named it: once the quote has
stepped under the level, the size on the new best quote was never hit. So "size with the trade" at a low is two things, laid apart by the claim set
(size and life together). The whole outputs: `s3-size-at-the-best-quote-20231002.txt`.

## 4. LAID LATER, ON HIS ASK ("pair that with the look ahead"): the size at the best quote beside the count of flips (form: print steps, standing 0.8
## and up, by its sign), under the exit state. Made by `pair.py` with the counts program's own functions (`lay`, `codes_of`, `side`)

| | buys at the low | sells at the high | buys, above | sells, above |
|---|---|---|---|---|
| count with, size with | 383 / 307 | 382 / 282 | 281 / 139 | 321 / 161 |
| count with, size against | 305 / 362 | 302 / 341 | 284 / 216 | 241 / 184 |
| count against, size with | 291 / 357 | 322 / 402 | 249 / 185 | 235 / 177 |
| count against, size against | 239 / 482 | 241 / 383 | 204 / 240 | 212 / 222 |

With both on the trade's side the lines lean above, with both against below, with one each between, in all four columns; each still says something
alone. Under "held to the count turning" the size makes almost no difference (buys at the low: 863 / 81 with, 801 / 61 against; about 15 closing
ticks). One form of 51, one trade day; "back" and "higher" mostly inside their slid counts. The whole output: `pair-20231002-print_steps_at_0_8.txt`.

## NOT READ in this first look

S2, S4 (beyond the above), S5, S6, S7, S8, the flip alone (the table of calls), how long each look-ahead reading had stood, the best 2 and 3 levels,
the other 50 forms beside the look-ahead, and trade days 2023-10-03 and 2023-10-17.

## ADDED AFTER REVIEWER RUN 1058's READ (the same day): WHICH OF ITS SIX MUSTS TOUCH THIS FIRST LOOK

The reviewer was given none of these figures. M1 (standings laid by sign) touches none of them: sections 1, 3 and 4 use the count's sign and the
size's words, section 2 the standings' tenths, which were right. M2 touches section 2: among the lines read from the call's own event's end, a line
that closed inside that event was counted "unchanged" (0 to 24 lines a way out and trade day from the next call, by the reviewer's count), so the
above and below of section 2 stand and the unchanged are a few too many. M4 touches section 2: "the call first" there is only the starts whose
level broke LATER; the starts whose level never broke (302 lines on 2023-10-02, by the reviewer's count) stood in another word and are not in it.
M3 says section 1 is not yet the claim's own comparison (the same start under two ways out, line by line). M5 says the other half of section 3's
claim was never counted. M6 is the fault of the slid counts named in section 1, in six cases. None of the figures above is made again here; the
reading proper is made after the mends.
