# Hand-back of reviewer run 1048

**READ TO:** markets-data `17a8808b1fd200b4cd3aa555c43e62b46c969962`; Markets `561f7615d96511e2760f12193e24c02800131e5b`. The page is unchanged since `0a4b4769`. Its sha256 equals the one in all thirteen claims, and all 33 cited quotes stand at their cited lines (own script, 22 MB). No stored data file was opened and nothing was counted. Every figure below is quoted from an entry.

**Names used:** PAGE = `/home/user/markets-data/tasks/family-research-20261022/research-union-current/the-bigger-swings-step-6-part-2-s45/THE_OPTIONS_OF_STEP_6_PART_2_20261226.md`. Claims are in `claim-files/` beside it. ALL = `ALL_RESEARCH_IN_ONE_PLACE.md`. Programs are under `/home/user/Markets/`. "n" marks a note; M1 to M12 are the musts, listed at the end.

**THE SHORT OF IT:** something must be mended before the join table is built, all of it in words. The most serious:
- B1's claim is already contradicted in all six cells by a count in BS-06.
- B3's claim cannot come out otherwise.
- The holds' claims cannot be read from the table as the page describes it.
- Eight claims do not say "for each start", so a cell would pool the starts.

---

## 1. THE PAGE, OPTION BY OPTION

### Things that touch several options

**(M1) What names one start.** PAGE:95 says "one start for a print, a side and a bail level". The kind of start is not in that key.
- Prints 100, 99, 98, 99: the last print is S4 for the low 99 (bail level 98). It is also S2 for the low 98 (bail level 98). Same print, side and level.
- One builder writes one line, another writes two.
- The program keeps the kinds apart: `root/swing_lows.py:608-615` builds the key inside one `prefix` (one start and bail level).
- The page also does not say whether a run sends one or two for such a print.

**(M2) S3 under the higher low has no single valley.** PAGE:66 makes the valley "the low for S1, S2 and S3".
- BS-06 counts 567, 600, 648, 556, 614, 622 distinct starts under the first low (ALL:1465). It counts only 526, 563, 596, 526, 583, 586 under the higher low (ALL:1567).
- So some distinct starts under the higher low stand for first lows at more than one price.
- X2, H1's falsifier and H2 all read the valley. On such a line two builders take two valleys.
- "What stood at the low" (PAGE:45-48) has the same trouble for any start that stands for many lows. "The first" (PAGE:95-96) is not said to be the one those readings come from.

**(M3) A print below the level inside the start's own event, for S2, S3 and S4.**
- PAGE:29-30: every way out is read "from the origin on, never before it". PAGE:52 has B1 as "the first print after the start", which can stand before the origin.
- The program starts at `start + 1` (`swing_lows.py:371`), so before the origin.
- PAGE:36-37 settles this for S1 only ("no start: broke inside its own event").
- It is few lines but it happens. S2 gave 3,059 starts, 3,058 of them with an event's end before the print bail (ALL:1528-1529). S4 has 4,692 against 4,690 and 5,024 against 5,020 (ALL:1586).
- X3 has the same gap: do prints between the start and the origin move the guard?

**(M4) The closing place when it is not a print.**
- B2 can fire at a moment when trades leave a line's span, with no tick (PAGE:56-58; `root/swing_bails.py:326-329`). Such a moment has no exchange event, yet PAGE:103-104 reads the result at "the end of the closing place's own exchange event". Two builders would take the last event's end before it, or the next one after it.
- PAGE:105's "closing print" is not said for BQ, X3's quote form, X1 at a tick with no print, or B2 at such a moment. The program uses the print standing.
- An empty own-side quote at the origin or the close is not said either. `swing_lows.py:381` leaves it empty; `swing_bails.py:304-306` holds the last one that stood.
- PAGE:82 ("read at every tick") and PAGE:57-58 (B2 also between ticks) say two things. A run called only at ticks acts on such a B2 at the next tick, so section 8 item 4's line-for-line check needs that said.

**(M5) Two ways out at one place.** The page has no word for a tie.
- B1 and B2 meet at one print on 2,665 to 3,347 lines a cell (BS-05 (2)).
- B2 and B3 meet at one print on 26 to 67 lines (BS-05 (4)).
- B1 and X1, B3 and X1, and BQ and X1 can also meet at one tick.
- The closing place is the same either way. What changes is which one "closed" it, and the B claims and J1 count exactly that.

**n. Which read of a line stands at a print** is in `swing_bails.py:23-25` ("with the read that print made") and not on the page. X2, H1 and H2 need the same sentence.

### Option by option

| Option | (a) one way only? | (b) against the program | (c) known at its tick |
|---|---|---|---|
| S1 | Yes. n: PAGE:45-46 lists four words for the level; the program has a fifth, 'no own-side quote' (`swing_lows.py:92`) | Agrees (`:9-10`, `:416`) | Yes, at the origin |
| S2 | Yes, but for M1 and M3 | Agrees (`:346-348`) | Yes |
| S3 | **(M6)** PAGE:39-41 leaves out "before the low broke". A higher low made after a break and a return would fit the page's words | Differs. Program: "…then a print above that highest print: the start is that print), **before the low broke**" (`:103-104`); the code cuts at the break (`:349`) | Yes |
| S4 | Yes: "at or above" is said, and it is the first return after the first break | Agrees (`:358-361`) | Yes |
| B1 | But for M3. A print AT the level is not a bail | Agrees (`:371`), but for M3 | Yes |
| BQ | Yes, the origin included | Agrees (`:385`; an empty quote is no reading) | Yes, at the event's last row |
| B2 | But for M3 and M4 | Agrees for the low as level (`swing_bails.py:301`, `:366`) | Yes, by the clock where no tick stands |
| B3 | Yes | Agrees (`:370-375`) | Yes |
| X1 | Yes: strictly after the origin | Agrees (`tools/decider/closing_pieces.py:224-236`; `tools/decider/row_deciders.py:233`) | Yes |
| X2 | **(M7)**, below | No program closes by it. `root/swing_rides.py:153-154` holds both distances and they agree | Yes |
| X3 | **(M8)**, below | None built | Yes |
| H1 | Yes. n: "still against" is read at the print only; say so | None built; `swing_rides.py:140` agrees on a new high | Yes |
| H2 | Yes, but for M2 | None built | Yes |
| J1 | See point 2 | None built | Yes |

**(M7) X2's formula and its last sentence disagree.**
- S1 at 99, next print 98: the highest since the start is 99. "Highest minus print" is 1, "print minus valley" is -1, so the formula closes.
- PAGE:68-69 then says "it cannot speak before there has been a way up".
- Say that the highest print must stand above the valley.
- n: for S2 the way up is already one step at the start. The first print back at the low closes by X2 where both lines are against.
- n: after a rise, X2 also speaks at any print below the valley with both lines against. There it speaks where B2 speaks.

**(M8) X3 is two ways out and the claims treat it as one.**
- PAGE:72 writes both forms. The claims say "under the guard that moves up (X3)" without saying which.
- The page does not say whether the quote form is read AT the origin, as BQ is. If it is, every level-gone start closes at its origin with no change.
- The order inside one event is not said: does a guard moved by a print of the event hold at that event's own end?
- "Its highest print so far" (PAGE:70-71) does not say since when.

**n. Bails carried to new levels.** `swing_bails.py` lays B2 and B3 only for step 3's candidates and their low. For S3 under the higher low and for S4 they are new work, not a copy.

**n. PAGE:50 against BQ.** The heading says a dip that stays at or above the level "is never a bail". BQ closes when the quote is below the level though no print was.

---

## 2. THE CORRECTION OF J1

**Can bail 2 and the exit state speak at one tick? No, wherever both read the same value of the dipole.**
- B2 needs the 20-second line below zero and the dipole not above zero (`swing_bails.py:301`). An empty read counts as 0 (`:266`).
- X1 needs the line below zero and the dipole above zero, neither empty (`closing_pieces.py:232-235`; `_sign` gives None at zero, `:96-97`).
- An empty line or a line at zero: neither speaks. An empty dipole or one at zero: only B2 can.

**NOT SHOWN:** that the feed's `exhaustion_20s` and `dipole_60s` at a print's tick are the reads that print made. B2 uses those; X1 reads the feed. If the feed's value were one read behind, both could speak at one tick. The lines that fill those two columns were not in my brief and I did not search for them. The join table's check should hold the two equal at every print.

**Is J1 exactly "whichever speaks first"?**
- As the page now defines it, yes. That holds even in a tie, because the place is the same. B3 with X1, and B2 with B3, can tie (M5).
- The different reading places do not break this. They do mean X1 can be true between two ticks and not be read. Moments and ticks also need one order, equal nanoseconds included.

**(M9) But the sentence "it does not [need a memory]" is not true of the design it corrects.**
- The architect's C2: "Until the dipole has come over, bail 2 with bail 3 behind it. **Once it has, the exit state … takes over**" (his page, lines 70-110, under C2). That is a handover, and it needs a memory.
- Case: the dipole comes over while the 20-second line is with the trade, so X1 is silent. The dipole then falls back to zero or below, the line turns against, and price prints under the level. J1 closes by bail 2. The handover does not.
- PAGE:87 and the claim's "two lives" still tell the handover's story.
- PAGE section 9 says "none dropped" and does not name the handover.
- Mend: say J1 is first-to-speak, and name the handover as its own option, built or not. The table can serve both if it holds the first place the dipole was with the trade.

**n. What J1 amounts to.** Below the level, whenever the 20-second line is against, either B2 or X1 speaks. So J1 stays open below its level only while the line is not against (B3 behind it). This sharpens J1's second alternative.

---

## 3. THE THIRTEEN CLAIMS

### Said once for several

**(M10) "In each of the six cells" does not say "for each start and bail level".**
- This holds for B1, BQ, B2, B3, X2, X3, H1 and H2. Only J1 says "for each start".
- Read as written, a cell adds S1, S2, S3 (twice) and S4 together. That is pooling, and it counts one print more than once.

**(M11) Trades closed with the quote unchanged.**
- X3 and J1 claim "above … on the larger part". Their falsifiers ask for "below … as often as above".
- With many unchanged, the claim is untrue and the falsifier is silent.
- Unchanged is an ordinary case. For S1 with the bid standing at the low and a guard one step up, a print at the low closes with the bid still at the low. X1 can also close one tick after the origin.
- H2 has the same hole: the claim says "than were not", the falsifier counts only those that went below the valley. Neither by the trade day's end is a third group.

**S2, S3 and S4: "joined to a way out when right" names none, while the falsifier needs J1 AND X3 both to fail.** Failing under one alone leaves the claim neither standing nor shown false. S1 has the same shape. Say it in the exact claim: "under at least one of J1 and X3 (which form)".

**n. The second falsifier** (a value received later) is a check on the program, not on the market. It is sound and it is the same in all thirteen.

**n. A missing alternative for all the claims that compare bails:** a trade X1 would close above its origin mostly stood further from its level, so any close at that level sorts them by distance alone.

**n. The clock** is an alternative only in S1. It belongs to every start.

### Each claim

| Claim | (a) can it be shown false | (b), (c) mechanism and alternatives | (d) what was seen |
|---|---|---|---|
| S1 `start_at_the_low.json:4,14` | **(M12)** "The larger size … under the low" has no moment (below). The level-gone group is measured from a quote already below the low, and X3's quote form may close it at the origin, so the claim can hold by construction | A why (absorbed selling). Missing: the gone group's lower place at the origin | True (BS-06 (1), (4)) |
| S2 `start_above.json` | Yes, but for J1/X3 | A why. The gap is named | True |
| S3 `start_higher.json:4,14` | **(M12)** The claim says "for **each** of the two bail levels"; the falsifier needs it "for **both**". One level failing is not counted | A why. Survivors named | True |
| S4 `start_back.json:31` | Yes, but for J1/X3 | A why. Missing: M1's overlap with S2 | n: true but short. At 20 steps 2023-10-17 up also stands under a price with no lean (print; quote by lows and counted once), and the "more on all six" at 1 and 2 steps at the quote is not said |
| B1 `bail_print_below_the_level.json:4,13,17` | **(M12)** see below | A why | True, but see below |
| BQ `bail_quote_below_the_level.json:4,13` | Yes: it is not nested in B1. **(M12)** The starts whose quote already stood below the level at the origin are not said to be in or out of "the part it closes". In, BQ closes all of them | A why. The sorted group is named | True (1,236 of 3,429 and the like: fewer than half in all six) |
| B2 `bail_the_level_breaks_and_the_sellers_are_back.json` | Yes. The falsifier is the claim's own opposite | A why. Distance is missing | True (BS-05 (8), (9)) |
| B3 `bail_a_second_lower_low.json:4,13` | **(M12)** No, see below | A why | True |
| X2 `exit_ride_back_….json:14` | Yes, its own opposite. Needs what came after the close | A why. Distance is named | True (21 to 30, ALL:1290) |
| X3 `exit_the_guard_moves_up.json` | M8, M11 | A why | As far as I read: C1 in the architect's lines 70-110 gives no count. His tables were not read |
| H1 `hold_a_new_high_….json:30` | Not from the table as described (point 4) | A why. The ride's age is named | n: true but short. The very comparison it claims (0 to 24 against 49 to 74 of 1,000) was seen on all six cells; only the first half is said |
| H2 `hold_a_way_back_….json` | Not from the table as described; M11 | A why. Distance is named | True as a range over the 24 stacked cells. H2's own state is not a printed cell |
| J1 `joined_….json:4,18` | First falsifier: M11. Second: readable if point 4's list is held. "No trade is left open … that a bail or the exit state could have closed" is true by construction and has no falsifier | A why, but it is the handover's why (M9) | True |

**B1 (M12), in three parts:**
1. **"The earliest of the four bails to close on every trade" is already untrue in all six cells by an entry written before the claim.** BQ closes AT THE ORIGIN where the quote already stood below the level. BS-06 counts 1,384, 1,251, 1,277, 1,501, 1,668, 1,784 such starts at the low with an event's end before the print bail (ALL:1510-1511). It is true against B2 and B3, by construction.
2. **"It closes a trade started at a new price one step against"** is not so on every line. BS-05 (6) has bail 1 at two steps on 27 to 85 lines a cell and at 3 to 4 steps on 0 to 19 (ALL:1359). No falsifier covers it.
3. **The second falsifier leans on B2's margin.** If neither bail tells the two groups apart, both margins are nothing and "the same margin as bail 2" is met, though B1's claim stands. Its plain opposite is: B1 closes a smaller part of those X1 would close above than of those it would close below.

**B3 (M12).** B3 always comes after B1, so the trades it closes before X1 lie inside the trades B1 closes before X1. "A smaller part than the print bail" can only be untrue at exact equality. "Never less than two steps against" is also true by construction, from print to print. A form that can come out either way is B2's own: above against below.

**S1's size (M12).** Two moments exist. BS-06 (4) reads the size on the print's own row; the claim's words point to the origin. `swing_lows.py` carries the other side's size only before the print (`:153`), not at the event's end.

**(d) Did anyone see a joined result?** None of the entries I read holds one.
- BS-05 closes by the bails alone. BS-06 has the best reached before a bail. X-04 has no bail.
- n: PT-01 (e) holds laid lines of other kinds of start beside every exit, the exit state among them, each with the bid's and the ask's change (one half hour, 2023-10-02 up to 19:00). That is an exit without these bails, so the statement stands. A reader should be told those lines exist.

**(e)** No average, rank, cost or crypto figure is in any claim, and no fixed count is used as a start, hold or exit. Pooling is possible by M10. n: B2 says "the wrong trade" and "the trade being wrong", which are verdict words against "we don't want to count anything right or wrong". "The trade whose level broke with the sellers back" says it without them.

---

## 4. WHAT THE JOIN TABLE MUST HOLD

**One line for each distinct start** (key: kind, print, side, bail level; the first low or lows it stands for; the valley used):
1. The trade day, way, start print and place, origin, how many lows and which is the first, and the other kinds that share the same print, side and level.
2. The lows and starts that are none ("broke inside its own event", never given), kept as lines or in a table beside.
3. At the origin: the own-side and other-side quote, the level's word, the size on EACH side; the size before the print beside it; both lines' sides; the clock.
4. For EACH of B1, BQ, B2, B3, X1, X2, X3 print form and X3 quote form, **its first close found as if no other existed**: its place, moment, whether a tick or trades leaving, the print standing, the settled own-side and other-side quote and which event's end it was read at, both lines, or "never by the end". The B claims and J1 rest on this independence.
5. J1's place and which piece or pieces spoke, ties named.
6. The first place the dipole was with the trade, the origin's own state said apart (J1's second falsifier, and the handover).
7. For X3: how many times the guard moved before the close, and the guard then.
8. For X2, AFTER its close: whether a new high came before a print below the valley, or neither by the end.

**Falsifiers that need something the page does not say the table will hold:**
- **H1 and H2: every print at which the hold speaks.** For H1 also every new high with both lines WITH the trade. For each, what came: a new high first, below the valley first, or neither. PAGE:76 promises only what each hold said at a way out's close. A second table (a line for each start and print), or counts for each start line, is needed. Say also whether a print is counted once a trade or once in all: BS-04 counted distinct prints. (Part of M10.)
- X2: item 8.
- J1's second falsifier: item 6.
- S1: the size on both sides at the named moment.

**Counts to write, cell by cell and start by start:** above, unchanged, below, never closed, no quote.

---

## 5. ANYTHING ELSE

- **n, for Greg, the one most likely to mislead.** PAGE:17 speaks of "what a trade made", and the claims count the OWN-SIDE quote's change only. A buy opened by taking at the ask and closed by taking at the bid stands lower by the gap at the origin (BS-06 says so, ALL:1451). In PT-01 (d) the gap at the fills was 1 to 7 steps, 2 most often. So "closed above" by one step is not a trade that made a step. The page should carry BS-06's sentence. No fill enters; both quotes are already on the line.
- **n.** PAGE:96 says "up to 34 lows for S3 and S4". It is 34 for S4 and 22 for S3 (ALL:1465-1466).
- **n.** The claims name the folder `afterwards/swing-trades/`; the page's section 8 does not.
- **n.** ALL:1314 (BS-05) says that for a first print at a new price "the low is the print before". The program says it is the entry itself (`swing_bails.py:127`). A builder reading the entry would take the wrong level.
- **n.** S1's level-gone starts have no life at the quote under BQ. The page says that well, and the same sentence is owed for X3's quote form (M8).

---

## WHAT MUST BE MENDED BEFORE THE JOIN TABLE IS BUILT (words only; no program exists yet)

- **M1** the kind of start in the key.
- **M2** which valley, and which low's readings, a distinct start carries.
- **M3** a break inside the start's own event for S2, S3 and S4.
- **M4** the quote and print of a close that is not a print; an empty quote.
- **M5** ties.
- **M6** "before the low broke" in S3.
- **M7** X2 needs a way up.
- **M8** X3's two forms, the origin, the order inside an event, and which form each claim means.
- **M9** J1 is first-to-speak and not the handover; the handover named.
- **M10** "for each start and bail level" in the eight claims; the holds' own readings promised by the page.
- **M11** the unchanged and the neither groups in X3, J1 and H2.
- **M12** claim by claim: B1 (earliest; one step; its second falsifier), B3 (cannot come out otherwise), BQ (starts with no life at the quote), S1 (the size's moment; the gone group), S3 ("each" against "both"), and the way out named in S1 to S4.

By the page's own account the claims are not in the real graph, so they can be written again before any joined result exists. The new files should name the page at its new commit and sha256.

## WHAT I COULD NOT SHOW
- That the feed's two lines at a print equal the stored reads B2 uses (point 2).
- How often M1's shared starts, M3's breaks in S3, or unchanged closes occur. A count would say, and I made none. None is needed to mend the words.
- What the architect's tables hold.

## SEEN ONLY IN PART
- `closing_pieces.py` 96-112 and 211-238; `row_deciders.py` 231-252 and 822-850.
- The architect's page 70-110; the gameplan 120-132.
- ALL: 246 (first line of D-01 only), 429-433, 942-978, 1241-1650.
- Read whole: the page, the thirteen claims, `swing_lows.py`, `swing_bails.py`, `swing_rides.py`. `make_claims.py` and the scratch register output were not opened.

## OWN SLIPS
- Two prints were too long and came back cut (some of the claims, `swing_lows.py`). Both were printed again in pieces and read whole.
- The first folder listing went through `tail`.
- One `git status` and a few line-number greps in ALL were run for citations.
- 0 retries, no sub-agent, no AWS tool, nothing of 2023-10-18. One script, under the lock and `peak`: `/home/user/out/r1048/quotes.py`.

**TOOL CALLS:** 23 of 60, this hand-back included. I cannot read my own token sum or wall clock.
