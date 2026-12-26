# Addendum 2 to the architect's options: the medium swings, and the dipole calling the flip

2026-12-26. **This replaces the earlier copy of Addendum 2.** It goes with `ARCHITECT_OPTIONS_BIGGER_SWINGS_AND_WHOLE_DAY_RUN.md` and `ARCHITECT_OPTIONS_ADDENDUM_1.md`; nothing in either is withdrawn. Everything here is an OPTION with its reason. Nothing is ranked, and all of it is provisional and gross.

**What Greg asked for.** A trade held for 9.9 hours pays about $145 on a micro and leaves the medium swings on the table. Take them, and go from long to short at the flips. Find the explanations that fit the trades, with no hardcoded tick amount. Use the dipole to get as close as possible to calling the flip.

**What each word means here**
- **The dipole** is the stored 60-second line (`dipole_60s`). The **20-second line** is the stored `exhaustion_20s`. No new line was made.
- **A call** is the moment the dipole comes over from one side to the other. **A life** is everything between two calls.
- **A medium turn** is a high or low after which price went at least 10 steps the other way. That is known only afterwards. It is used to know where the turns were, and is not offered as a start, a hold or an exit.
- **At the middle** means priced halfway between bid and offer. **At the quote** means bought at the offer and sold at the bid.
- **Slid** means the same readings laid on the tape at a shifted time of day. It shows what chance does.
- One price step is $1 on one micro.

**The caution, once more.** I have looked at all three trade days for these readings. A claim registered from this page should say so. Trade day 2023-10-18 was not opened.

---

# What the data is telling us

**1. No fixed wait does it.** Waiting 10 steps was a consistent loser. I also laid 36 waits by trades and by seconds after every high and low, and none gave the same result every time.

**2. The dipole is over early at nearly every medium turn.** See `FIG4_DIPOLE_AT_EVERY_TURN.png`: all 197 turns, one row each.

| | Dipole | 20-second line |
|---|---|---|
| On the new side with half or more of the swing still ahead | 182 of 197 | 192 of 197 |
| How far price had gone by then, the middle turn | 3 steps | 2 steps |

*What to take care with:* a slid dipole does this just as often (10-02: 58 of 64, slid 57; 10-03: 53 of 56, slid 53; 10-17: 70 of 77, slid 70). It changes side about 1,500 times a day, so a call is always near. Being there early is not yet calling the flip. **The work is telling the call at a turn from the extra ones.**

**3. The dipole's call carries money, and it is gone within milliseconds.** Flipping on every call, one micro, at the middle:

| Flip made | 10-02 | 10-03 | 10-17 |
|---|---|---|---|
| At once | $686 | $609 | $759 |
| At the next event | $476 | $434 | $568 |
| 1 millisecond later | $246 | $213 | $380 |
| 10 milliseconds later | $68 | -$2 | $165 |
| 100 milliseconds later | $60 | $24 | -$8 |
| 1 second later | $70 | -$12 | -$11 |

- Slid, the "at once" row stays between about -$170 and $160 a day, so the first figures are well past chance.
- At the quote every row loses. Each flip gives up about $1.35 to $1.40 between bid and offer, and there are about 1,500 flips.
- The 20-second line does the same with larger figures: $1,084, $947 and $1,308 at once; -$30, -$36 and $85 a second later.

**4. The call at a turn looks different from the others: a much bigger life has just ended.** The middle call of each kind:

| The old side's last life | At a turn (10-02, 10-03, 10-17) | Every other call |
|---|---|---|
| Trades in it | 54.5, 81.5, 73.5 | 6, 6, 6 |
| Contracts it won by | 21, 34, 20.5 | 3, 4, 4 |
| Steps price had run the old way | 9, 8.75, 10 | 2, 1.5, 2 |

All past what slid turns gave, on all three days. *What to take care with:* part of this is built in, because a medium turn by definition has a run before it.

**5. Keeping only the calls that end a big life takes away most of the extra calls, and some of the turns with them.** Each life is ranked only against those already seen that day, so nothing comes from later. The flip is made one second after the call, at the quote. See `FIG5_DIPOLE_BIGGER_CALLS.png` for every setting.

| Calls kept | 10-02: calls, at a turn, dollars | 10-03 | 10-17 |
|---|---|---|---|
| Every call | 1,560, 60, -$2,046 | 1,594, 56, -$2,194 | 1,436, 76, -$2,012 |
| Bigger than 80 in 100 so far | 206, 31, -$79 | 240, 35, -$137 | 199, 43, -$126 |
| Bigger than 90 in 100 | 98, 22, -$43 | 109, 23, -$125 | 102, 36, $0 |
| Bigger than 96 in 100 | 43, 16, -$8 | 50, 16, $62 | 36, 14, -$121 |

One call in 19 to 28 stood at a turn; among those bigger than 90 in 100 it is one in 3 to 5. No setting made money on all three days at the quote. At the middle, every setting shown stays inside what slid calls gave.

**6. After a big life ends, the far runs come more often.** From one second after the call, how often price went five times what the trade stood to lose, before passing the old side's furthest price (even odds is 17 in 100):

| | 10-02 | 10-03 | 10-17 |
|---|---|---|---|
| All calls | 17 | 16 | 18 |
| Bigger than 90 in 100 so far | 23 | 19 | 25 |
| Bigger than 96 in 100 so far | 24 | 24 | 27 |

Same way on all three days. Slid readings did as well about 4 times in 100, and I tried several things to get here, so it is a lead and not settled. Paying back the risk just once did not lean the same way every day.

**7. Other explanations at the highs and lows.** 19 were laid on all 30,290, asking how often price paid back the risk before the low broke. Even odds is 50 in 100; the range is over three days, up and down.

| What stood there | In 100 |
|---|---|
| Our side's size at the price grew past what was showing before it was hit | 55 to 62 |
| The 20-second line came over | 52 to 60 |
| The size resting against us was taken | 51 to 56 |
| The dipole came over | 48 to 61 |
| A higher low (or lower high) | 47 to 56 |
| The largest sale of the fall came at the low | 13 to 28 |
| Selling was absorbed at the low | 19 to 28 |
| More was sold here than at the low before | 25 to 32 |

The last three are the ones often read as "the selling is spent". On these days they leaned against the turn. The largest sale of the fall stood at the low on none of the 200 medium turns.

**8. Two things stood beside the dipole's better calls, the same way on all three days.** Dollars a call at the middle, counted at once:

| | With it (10-02, 10-03, 10-17) | Without it |
|---|---|---|
| A fresh trade brought it over, and not old trades leaving the 60 seconds | 0.54, 0.48, 0.78 | 0.27, 0.22, 0.16 |
| More size resting on our own best quote | 0.50, 0.50, 0.74 | 0.38, 0.26, 0.35 |

These carry the same few milliseconds as point 3.

**9. What did not separate from chance.** Stacks of two and three explanations (1,224), stacks beside the dipole's call (4,675), and flips made by weighing each life against the ones since the last flip (18 ways). A few came out up on all three days; slid readings did that as often. Every one is kept in the tables.

**10. Stops do not change the result of following the dipole.** Flipping on every call one second later, at the quote:

| | 10-02 | 10-03 | 10-17 |
|---|---|---|---|
| No stop | -$2,049 | -$2,198 | -$2,019 |
| 10-step stop | -$2,049 | -$2,198 | -$2,039 |

The 10-step stop was hit 5 times in 4,599 trades. The dipole nearly always flips first, at a loss of about $2. Fifteen stop sizes, a stop at the old push's furthest price and a stop that follows price were also laid, on every call and on the big calls alone. Of 286 ways on the big calls, none was up on all three days. Taking a call and then ignoring the dipole until the stop is hit turns into 1 to 63 trades a day. Several stop sizes there were up on all three days, by $5 to $103 a day, but shifted calls reached as far, and most of it is one trade that rode the whole day. `FIG6_ONE_SWING_FOLLOWED.png` shows one real swing, trade by trade.

**11. The 309 big calls, read one at a time.** Each is drawn whole in the three books, and laid together in `FIG7_ALL_309_BIG_FLIPS.png`.
- *There are three kinds.* 81 stood at a medium turn. 35 stood inside a swing already going their way, so they were on the right side too. At 193 the old way kept going.
- *At the flip.* 56 readings were laid: the life before, the book, the orders added and pulled at the best price, refills, the size resting, the earlier big flips. None told ahead of time how far price would go, past what shifted readings gave. The right ones had already come back a little further from the old push's furthest price (60, 73 and 65, where 50 is no lean); that is partly how a turn is defined.
- *At the first flip-back.* How far price then stood above the old furthest price leaned 76, 76 and 77. In the lowest quarter of flips 16, 7 and 12 in 100 were on the right side; in the highest quarter 64, 67 and 65. From that moment on, what was left paid back its risk about as often as even odds.
- *Weak readings stacked.* The leans were learned on two days and laid on the third. For how far price went, the third day came to 0.24, -0.05 and 0.08 (0 is no lean). Shifted flips did as well 14 times in 100.

---

# The options

F1 to F6 keep their earlier numbers. F7 to F11 are new.

**F1. Aim the start piece at the medium swings first.**
*Reason:* there are dozens a trade day, so a piece gets a record made of many separate moments. The day-long run comes about once.

**F2. Give every start piece two figures: how far past the turn it spoke, and how often it spoke with no turn behind it.** One line a turn, each kept.
*Reason:* point 2 shows the first figure alone misleads. A line that changes side all day is always early.
*Now laid* for the dipole, the 20-second line and the 19 explanations.

**F3. The flip as one piece.** The start for one way closes the other way and opens its own.
*Reason:* one claim to register, and no turn is missed between a close and the next start.
*What it costs:* a false call is paid twice.

**F4. Close at the turn, and wait for the other side to speak.**
*Reason:* it gives up some of the swing for fewer false flips. Beside F3 on the same turns, it shows what being always in is worth.

**F5. Two trades beside one another: one rides, one works the medium swings.** Each has its own start, way out and record.
*Reason:* the long run gave back 28 steps on its way up. One way out cannot sit through that and also be gone by then.

**F6. Lay which way the bigger move is going beside every flip.**
*Reason:* on all three days, late flips that went with the day's direction gained and the ones against it lost.
*What it leaves open:* the day's direction is known only afterwards. The question is whether anything known at the tick speaks for it, such as price's place in the day so far (A8).

**F7. The dipole calls the flip, and the life that just ended is carried beside the call.** At every call, write the old side's last life: its trades, the contracts it won by, how far price went in it, how far price had run, and where each stands among the lives already seen that day.
*Reason:* points 4 and 5. It is the clearest difference between a call at a turn and all the extra ones, it is known at the tick, and it needs no tick amount. It narrows about 1,500 calls a day to about 100. It does not by itself say which of the 100 is the turn (point 11).
*Form:* carry the standing as a number. A cut-off would be a fixed count under another name.

**F8. If the call itself is the trade, it has to be made in the same event or the next.**
*Reason:* point 3. By 10 milliseconds most of it has gone.
*What it needs first:* how long an order really takes to reach the exchange from where this will run. A paper record that fills at once would show money that cannot be had. Carry the delay as its own column.

**F9. Rest an order at our own best quote at the call, and do not cross to the other side.**
*Reason:* the call is worth something at the middle and loses at the quote. The gap between them is what crossing costs.
*What it leaves open:* an order that rests may not fill, and the ones that fill may be the ones that go wrong. The tape shows every order in line, so a paper fill can wait its true turn. **Not measured.**

**F10. After a big life ends, use a way out that leaves room for a far run.**
*Reason:* point 6. What leaned the same way every day was the far runs. How often a trade paid back its risk did not.
*What it leaves open:* the ways out laid so far are in point 10. None was up on all three days.

**F11. Give the first flip-back its own line in the record.** At the first flip-back after a big call, write how many steps price stands above the old push's furthest price, and what share of the old run it has won back.
*Reason:* point 11. It is the reading that parted the right flips from the wrong ones most clearly, the same way on all three days, and it is known at the tick.
*What it leaves open:* it says which kind of flip this probably was. It did not say that staying in from there pays better than even. Use it to sort the record, and do not register it as a start.

**C7. Bail 2 and the furthest runs.** The three furthest-going breaks I drew went only one step past the low or high and were back over in 7, 591 and 7 milliseconds. Candidate 1736 was closed by bail 2 at the break's own print and then went 145.
*Option:* lay C5 (out, then allowed back in) on exactly these, and write what the second start would have cost.
*Reason:* it keeps the owner's rule as it is and asks only what coming back in is worth.

**A9. A4 is partly laid.** On all 12,041 distinct first breaks I read when the trade's own side alone rests again at the low's own price, and with how much size. (It never did on 265.) Taken by itself, coming back later leans with going further. With the depth of the dip taken out, nothing is left past slid outcomes, in all six cells.
*Still not laid from A4:* whether the selling carries on into that size.

**A10. The life pictures (A5) exist for six, and the program draws any candidate.** Three breaks that went furthest, each beside a near twin that did not go on: `LIFE_1A` to `LIFE_3B`.
*What they show:* at the break the twins look alike. In the day they do not: the three that went on stand at a turning point of the day, the twins partway through a move.
*What to take care with:* the furthest-going breaks nearly always stand at a turn, so this is partly how they were chosen. Breaks that went far from the middle of the day's range have not been drawn.

**A11. "Did not go on" ends a life on one step, and all three twins show it.** Later the same day they went 87, 117 and 87 steps the trade's way, after first going 24, 2 and 20 steps against.
*Option:* beside `went_on`, carry how far price later went the trade's way, and the most it stood against the trade before that. Both are known only afterwards, so they stay in `afterwards/`.
*Reason:* a swing that needed 2 more steps of room is not the same as one that never came.

**D8. One line a turn.** Many candidates stand on one medium turn. A flip's record names its turn, so the count is of turns and not of candidates.

---

**With this page:** `FIG4_DIPOLE_AT_EVERY_TURN.png`, `FIG5_DIPOLE_BIGGER_CALLS.png`, `FIG6_ONE_SWING_FOLLOWED.png`, `FIG7_ALL_309_BIG_FLIPS.png`, the three picture books, `THE_309_BIG_FLIPS.xlsx`, the six `LIFE_` pictures, and `addendum_2_measurements.zip`: every dipole call and every turn as its own line, the tables behind the counts here, and the programs.
