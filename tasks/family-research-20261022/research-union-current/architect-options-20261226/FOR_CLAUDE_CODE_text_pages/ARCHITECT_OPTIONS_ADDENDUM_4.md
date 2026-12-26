# Addendum 4: which way is the day going, measured on four days

2026-12-26. Answers `ARCHITECT_OPTIONS_ADDENDUM_3.md`, steps 1 to 6. Everything here is provisional and gross. One price step is $1 on one micro. Bought at the offer, sold at the bid, one second after a reading changes. Nothing is ranked and nothing is dropped.

**The caution.** 10-02, 10-03 and 10-17 have been looked at many times. 10-16 is new to these measurements. Three of the four days fell and one rose, and none was sideways. 2023-10-18 was not fetched or opened.

## Which trade days there are

| Trade day | What markets-data holds |
|---|---|
| 10-02, 10-03, 10-17 | full daily files |
| 10-16 | the whole raw tape, no daily files. Built here for this measurement |
| 10-04 | the first two hours only |
| 10-05, 06, 09, 10, 11, 12, 13 | nothing |
| 10-18 | full daily files. The test, left alone |

**How 10-16 was built.** With the project's own `root` row and book programs, cut to the columns read here. The same build made 10-03 again with no difference on any of its 879,497 rows, both flow lines and the book totals read here included. Where the 10-16 build and the stored 10-17 file overlap (422 rows), nothing differs.

**The run of days still to get.** 10-04, 05, 06, 09, 10, 11, 12 and 13 close the gap. With the four here that is twelve trade days in a row, right up to the test day, and nobody picks any of them. The stored files cost about 8 cents a day from the vendor, so about 70 cents in all.

**What code needs to know before building them**
- `root/tape.py` lets only four trade days into a calculation (`BUILT_TRADE_DAYS`). New days need Greg's word and a change there.
- `book_totals` stops on 10-16. In the opening event (position 765) five fills name orders the book does not hold. Here they were written down and set aside.
- The raw file of 2023-10-17 also holds the first two hours of 10-18. It is not needed for any of these days.

## What the data is telling us

**1. The first flip was right on all four days, and it is the opening trade.** Held to the end it made $108, $96, $54 and $59. It comes 0.36 to 0.70 seconds after 6 pm. On 10-03 the dipole had gone back 3.4 seconds later, and that second flip lost $102. On 10-17 it went back in 0.4 seconds and lost $64. Four in a row comes up 1 time in 16 by luck. More days will say.

**2. The day's side of the open settled by mid-morning, and only on days like these.** The last time each one changed (known only afterwards), and what was still left:

| | 10-02 | 10-03 | 10-16 | 10-17 |
|---|---|---|---|---|
| Price against the first trade | never changed | 7:35 am, 100 left | never changed | 9:00 am, 62.5 left |
| How far a contract moves price, buying less selling | 9:43 am, 63 left | 8:06 am, 84.5 left | 4:10 am, 40.5 left | 3:00 am, 51 left |

Held and changed all day, price against the first trade made $108, -$154, $54, -$148. It crossed back and forth 104 and 83 times on the other two days. The contract reading made $104, $12, $20, $58, and slid readings had as good a worst day 62 times in 100. On 10-16 price came back 64.5 steps from its low, and both stood on the wrong side while it did.

**3. One reading made money on all four days, and it worked the swings both ways.** It counts the big flips so far and holds the side that has more of them. See `FIG9_THE_COUNT_OF_BIG_FLIPS.png`.

| | 10-02 | 10-03 | 10-16 | 10-17 |
|---|---|---|---|---|
| Made | $148 | $144 | $32 | $189 |
| Trades, and how many made money | 14, 12 | 5, 5 | 3, 2 | 7, 6 |
| From its longs / from its shorts | $36 / $112 | $121 / $23 | -$6 / $38 | $63 / $126 |
| Worst one trade stood | -$42 | -$19 | -$90 | -$37 |
| Held one way all day, the better way | $108 | $96 | $54 | $60 |

*In plain words:* a big flip to buying means a big selling push has just run out. When more selling pushes than buying pushes have run out so far, it is long.

*Against chance:*
- Slid 400 times, this reading never made as much in all ($513). Any of the 22 readings laid did so 1 time in 100.
- Its worst day ($32) is not hard to get. Some reading had as good a worst day in half the slid rounds.
- On 10-16, the new day, slid readings did as well 24 times in 100.
- Each day's count laid on the other days did less on 10-02, 10-03 and 10-17. On 10-16 two of the other three did better.
- It needs big flips. With every flip counted it lost on all four days. From 0.72 to 0.92 most settings made money on most days, and seven were up on all four (0.72, 0.74, 0.76, 0.82, 0.84, 0.88, 0.90). With the flips' sides dealt at random, that many settings did so 3 times in 100. The 0.90 came from the last chat and was not chosen here.

**4. Taking only the medium flips that go its way.** In at a big flip on the count's side, out at the next one the other way: $56, $12, $47, $95. The same flips taken both ways: -$38, -$123, $59, -$1.

**5. The dipole's own standing did not name the day.** By the clock it stood with buyers nearly all day on 10-02 and 10-17, and both days fell. The whole order book leaned to buyers on all four days, falling or rising.

**6. The day before.** It went on the same way into 10-02 and 10-17 and turned round on 10-03. The day before 10-16 is not stored.

## Two things in Addendum 3 to set right
- "Open to close" on 10-02 was read from a Sunday morning quote, ten hours before the open. From 6 pm the days went -104, +99 and -63.
- Those tables end on a quote from the 5 pm to 6 pm hour, when nothing trades. Ended at 5 pm, the first flips made $108, $96 and $59. With the day's direction, 148 of 162 big flips made money, and against it 23 of 147. On 10-16 it is 41 of 56 and 15 of 54.

## The options

**D9. Fetch and build the eight days, 10-04 to 10-13.** *Reason:* four days cannot tell a reading of the day from a lean that fits falling days, and there is no sideways day yet. *What it leaves open:* the run is one contract and one month.

**F12. Carry the count of big flips so far beside every flip.** To buying less to selling, as a number, with the size of push it was counted at. *Reason:* point 3. It is known at the tick. *What it leaves open:* on 10-16 it stood long all the way down to the day's low, $90 against it, and it has no way out of its own.

**F13. Take the medium flips only on the count's side.** *Reason:* point 4. It carried less risk than holding on three of the four days, and made less.

**A12. Carry how far a contract moves price, buying less selling.** *Reason:* point 2. It changed its mind 2 to 23 times a day. *What it leaves open:* it is close kin to price against the open.

**F14. Lay the first trades after 6 pm on every new day.** *Reason:* point 1. It needs only the first second of each day.

**Not laid yet:** the weather, storage and curve figures; the flow over 300 seconds; the count's own way out.

---

**With this page:** `FIG8_WHICH_READING_KNEW_AND_WHEN.png`, `FIG9_THE_COUNT_OF_BIG_FLIPS.png`, four `DAY_` pictures, `WHICH_WAY_THE_DAY_IS_GOING.xlsx` (32,598 trades and 419 big flips, one line each), and `addendum_4_measurements.zip` (programs and tables).

**Checks made.** Every reading was made again at 24 cut moments from only what was there: 600 compared, none differ. The count's trades were walked a second way: the same. The 309 big flips came out the same as the workbook's.
