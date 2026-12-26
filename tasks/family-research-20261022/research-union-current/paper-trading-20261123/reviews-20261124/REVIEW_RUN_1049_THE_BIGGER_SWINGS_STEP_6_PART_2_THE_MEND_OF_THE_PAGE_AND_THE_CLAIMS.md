# Hand-back of reviewer run 1049

**READ TO:** markets-data `513a614f` (the page as at `ada92f6b`, the claims as at `92b4630e`; neither has changed since); Markets `561f761`. My script checked all fourteen claim files. Each names the page at `ada92f6b`, its sha256 equals the page's, and all 36 cited quotes stand at their cited lines (22 MB, under the lock). No stored data file was opened and nothing was counted.

**Names:**
- PAGE = `/home/user/markets-data/tasks/family-research-20261022/research-union-current/the-bigger-swings-step-6-part-2-s45/THE_OPTIONS_OF_STEP_6_PART_2_20261226.md`
- MC = `make_claims.py` beside it. I read the claims there, whole (302 lines).
- ALL = `ALL_RESEARCH_IN_ONE_PLACE.md`. Programs are under `/home/user/Markets/`.
- "n" marks a note.

**THE SHORT OF IT:** eleven of the twelve musts are done; ten are true as written, and M8 has one sentence that contradicts the page's own rule. Three small mends in words are left before the build (R1 to R3, at the end).

---

## 1. THE TWELVE MUSTS

**M1, the kind in the name: DONE AND TRUE.** PAGE:68-70, 153-158. Sections 2 and 6 agree, and a shared print gives two lines that name each other.

**M2, the valley and the earliest low: DONE AND TRUE.** PAGE:75-78.
- Every valley is a low of the lows table: a dip's lowest print, taken the first time, has a higher print before it.
- n: "first seen" for S4 (PAGE:71-72) is not said to be the earliest low's. Take prints 101 (a low), 98, 100, 99 (a low), 98, 101. The last print is S4 for both lows with bail level 98, but each low has its own first 98.

**M3, a break inside the start's own event: DONE AND TRUE.** PAGE:64-66, 48-50.
- It holds for all four kinds. B1 now begins after the origin.
- The second half (bookkeeping begins at the start print) is contradicted by one sentence of X3. See M8.

**M4, read at ticks: DONE AND TRUE.** PAGE:38-42, 45-47, 98-101, 169-171.
- **Is it true that the columns hold "the read that print made"? Yes, by the program text.**
  - `root/research_columns.py:95-112` fills both columns through `standing(line, received, position)`.
  - `root/research_threads.py:157-169` takes the last read before the tick's nanosecond. At that nanosecond it also takes trades leaving, and a trade's read only where its place is at or before the tick's. At a print's tick that is the print's own read.
- **Can bail 2 and the exit state speak at one tick? No.** Both read the same two values. Bail 2 needs the dipole not with the trade; the exit state needs it with (`tools/decider/closing_pieces.py:224-236`). An empty dipole gives bail 2 only; an empty 20-second line gives neither.

**M5, ties: DONE AND TRUE.** PAGE:138-139.

**M6, S3 before the low broke: DONE AND TRUE.** PAGE:58-60. It agrees with `root/swing_lows.py:349`.

**M7, X2 needs a way up: DONE AND TRUE on the page.** PAGE:110-114. The X2 claim's record does not follow it. See M10.

**M8, X3 as two forms: DONE, BUT ONE SENTENCE IS NOT TRUE (R1).** PAGE:115-122.
- PAGE:50 and 115-117 start the highest print, the dip and the guard at the start's own print. PAGE:120-121 reads the quote form against the guard "after every print up to that event's end".
- PAGE:121-122 then says "At the origin the guard is the bail level … exactly as under BQ".
- Failing case: a start at 100 with bail level 98. Its own event also prints 99, then 101. By the first rule the guard at the origin is 99; by the second it is 98. With the own-side quote at 98, one builder closes X3Q at the origin and the other does not. BQ does not close there.
- I cannot say how often an event prints that way.
- The two forms as two claims: done and true (MC:213-223).

**M9, J1 and the handover: DONE AND TRUE on the page; one word in J2's claim (R3).** PAGE:142-148; MC:256-291.
- **Is J2 said one way only? Yes.**
  - *The dipole is with the trade at the origin:* "at or after the origin" covers it. The bails then never speak on that trade.
  - *Bail 2 and the first coming over at one tick:* they cannot meet.
  - *Bail 3 and the first coming over at one tick:* they can meet. By "from the first tick … ONLY the exit state closes" (PAGE:146), bail 3 does not close there.
- **Can its claim be shown false from section 8's table? Yes.** J2's place follows from the first closes of B2, B3 and X1 and the first tick the dipole was with the trade. The settled quote at each close is on the line.
- **R3:** MC:279-280 and 286 say the two differ only where J1 closes by a bail "AFTER the dipole had come over". They also differ where bail 3 speaks AT the very tick of coming over. "At or after" makes it true.
- n: J1's hypothesis (MC:257) says no state leaves a trade under its level without a way out. PAGE:144 says J1 stays open there while the 20-second line is not against it, with bail 3 behind. The exact claim is unaffected.

**M10, start by start, and the holds' own record: DONE AND TRUE for the trade-counting claims; NOT WHOLLY TRUE for X2 (R2).** MC:24, 135-137, 153, 215, 259, 280; PAGE:161-165.
- **Can H1 be read from the stored rides table? Yes.** It needs `new_high_of_the_ride`, `the_peak` and the two sides.
- **Can the three things that follow be read? Yes, from two columns.**
  - `after_the_peak` false: a new high came.
  - True, with a value in `seconds_to_the_low_breaking`: the low broke first.
  - True, with that column empty: neither.
- **Is the swing's low the page's valley? Yes, near enough.** For every start, the swing that begins at the valley has the same high so far as the trade from its start print on. What differs:
  - The rides table is not a table of trades. It holds the prints of S2's, S3's and S4's swings before their starts too.
  - Two touches of one low are two swings.
- **R2, what must be said for X2.** The table ends a swing at the print BEFORE its low breaks (`root/swing_rides.py:135-136`), and it holds only prints whose price differs from the one before (`:144`). The claim counts all "the prints at which it says close" (MC:198-200), and by PAGE:113-114 X2 also speaks below the valley.
  - Those prints are not in its named record. If a builder added them, every one would fall on "the low broke first", the side the claim needs.
  - H2 has only the repeated-price half of this.
- n, FOR THE BUILDER'S BRIEF, the easiest to get wrong: step 3's `line20_stands` and `line60_stands` say "on this side" or "on the other side" OF THE CANDIDATE'S OWN DIRECTION (`root/swing_candidates.py:69, 356`). A higher print joins step 3's line of the OTHER way (`root/swing_rides.py:151`). So at a new high "on this side" means AGAINST the ride; at a lower print it means WITH it. Read plainly, H1 comes out turned over. PAGE:162-164 does not say this.
- n: X2 and H2 count every print below the high. BS-04's first look counted LOWER prints only (ALL:1282). The builder must not cut to `print_is` lower.

**M11, five groups: DONE AND TRUE.** PAGE:172-173; MC:25, 194.
- n: H1's "peak" includes the last new high of a swing whose low never broke (`root/swing_rides.py:102-103`). The claim does not name that group.

**M12, claim by claim: DONE AND TRUE.** Each exact claim now has its own plain opposite as its first falsifier.

| Claim | Read at | What I found |
|---|---|---|
| B1 | MC:138-145 | No "earliest" and no "one step" in the exact claim. |
| B3 | MC:178-187 | Can come out either way now. That it closes fewer of both groups is said as an alternative. |
| BQ | MC:149-160 | The starts with no life at the quote are out; it is set against B1 on the first group. |
| S1 | MC:65-79 | The size on both sides is read at the origin. The gone levels are out. |
| S3 | MC:100-110 | Two claims, each falling alone. |
| S1 to S4 | MC:67, 86, 101, 117 | All name J1. |

**The notes: DONE AND TRUE.**
- What came of a trade, and the gap: PAGE:27-30.
- 22 and 34 lows: PAGE:77-78.
- The folder: PAGE:181.
- The five words of the level: PAGE:87-88.
- Verdict words out of B2: MC:164-172.
- DIST and CLOCK alternatives: MC:45-47. SPEED is in X2, H1, H2, B2, J1 and J2; the four starts do not carry it.

---

## 2. THE ADDENDUM'S PART 1

**A8: taken in, known at the tick, but NOT YET ONE WAY ONLY (n; no claim uses it).** PAGE:84-87, 187. A builder must choose:
1. **An earlier low at the same price.** "Beneath" says no; "under whose price no print has yet come" says yes. The architect's own program counts it (`addendum_1_measurements/programs/active.py:13`).
2. **"Printed before the start", read again at a bail.** Before the start or before the bail? His `active2.py:13` takes every low before the break's print.
3. **The trade day's low so far, at a bail.** With the bail's own print in it or not? His leaves it out, so his figure can go below zero.
4. **"The trade's own lows".** It is not said whether the higher low of S3 and the deepest print of S4 count among them.

Left out and worth one line: his own limits. The two are "mostly one reading", they rest on few separate stretches, and no mechanism is offered.

**B8: DONE AND TRUE.** PAGE:71-74. "First seen" is said for each kind, but for M2's note on S4.

**C6: DONE for the trades.** PAGE:82-84, 174-175.
- n: not said for the holds' record, which is where he asks for it ("before any hold or exit leans on it"). The table already holds the seconds, the prints and the steps still to come. His pointer to S-08, H-03 and H-07 is not carried.

**D7: DONE AND TRUE.** PAGE:79-81. The lows' numbers are step 3's `candidate_line` (`root/swing_lows.py`, `low_line`).

**Beyond the addendum:** A8 read at the start as well as at the break, the distinct prices, and the size of the main session's "own lows" rule. None contradicts him.

---

## 3. ALSO ASKED

**(a) Broken, half done, or two ways**
- R1, R2 and R3; the four choices in A8; the sides of step 3 at a new high.
- n: PAGE:89, "step 3's line of the same print", with the seconds and steps of the way in. For S2, S3 and S4 the start print's own step 3 line is a candidate for the OPPOSITE way. The low's line seems meant (my reading). Say which.

**(b) Verdict word, rank, pool, fixed count, cost, crypto**
- No rank, pooled figure, cost or crypto figure, and no fixed count as a start, hold or exit. The "5 steps or more" (MC:35) is the first look's own unit, laid beside.
- n: "wrong-sided" in S4's mechanism (MC:119) is said of the sellers. "When right" is in PAGE's headings and is the entries' own term.

**(c) `outcome_visibility`: true in all fourteen, against BS-04, BS-05 and BS-06.** Short in three places (n):
- **B2** (MC:174-175) leaves out what BS-05 says nearest to its claim: where price then went on, bail 2 had mostly already fired (ALL:1305-1306, 1353-1354).
- **B1** (MC:146-147) leaves out that it closes the lines that then went on "as readily as the others" (ALL:1386).
- **X2 and H2** do not say the first look was of lower prints only.

For J1, J2 and the NOT_SEEN sentence I did not read X-04 or PT-01. I rest on run 1048 and on the quotes standing.

---

## 4. WHAT MUST BE MENDED BEFORE THE JOIN TABLE IS BUILT (three, words only)

- **R1, PAGE:121-122.** Take out "At the origin the guard is the bail level … exactly as under BQ". Say instead that at the origin the guard is as it stands after the start event's prints, mostly the bail level, and where the own-side quote stands below it the trade closes there.
- **R2, the X2 claim (MC:198-206), the H2 claim (MC:243-249) and PAGE:161-165.** Say the record holds the prints at a new price inside the swing's life. X2's speaking below the valley and at a repeated price is on the trades' lines and not in this count.
- **R3, the J2 claim (MC:279-280, 286).** "At or after the tick the dipole came over", in the exact claim and in the falsifier.

A changed page has a new commit and sha256, so all fourteen claim files must be made again from it. The notes on A8, on step 3's sides at a new high and on PAGE:89 can go in the same edit or in the builder's brief. Whether these three words want another read is the main session's to weigh.

---

## WHAT I COULD NOT SHOW
- How often a start's own event moves the guard (R1), or bail 3 falls on the tick of coming over (R3).
- That the stored columns equal the reads on the real files. I read the program text only; the table's check should hold them equal at every print.

## SEEN ONLY IN PART
- Markets: `research_columns.py` 1-60 and 95-112; `research_threads.py` 157-179; `closing_pieces.py` 96-112 and 211-238; `row_deciders.py` 231-252; `swing_bails.py` 1-60 and 225-380; `swing_lows.py` 1-175 and 300-440; `swing_candidates.py` 60-72, 325-375 and a few searched lines.
- markets-data: ALL 1241-1650; the addendum 1-50; `READ-FIRST.md`, its last 14 lines; the architect's page 107-109 and searched lines; `active.py` and `active2.py`, their first lines, printed cut at 600 and 700 characters.
- Read whole: the page, run 1048's hand-back, `make_claims.py`, `swing_rides.py`, this brief, the head, my limits. The claim files were opened by my script only.

## OWN SLIPS
- I ran a few searches and opened the two architect programs and part of `swing_candidates.py`, which the brief did not name.
- Two pieces I asked for came back empty, because the files were shorter than I had allowed for.
- 0 retries, no sub-agent, no AWS tool, nothing of 2023-10-18. One script: `/home/user/out/r1049/quotes.py`.

**TOOL CALLS:** 22 of 50, this hand-back included. I cannot read my own token sum or wall clock.
