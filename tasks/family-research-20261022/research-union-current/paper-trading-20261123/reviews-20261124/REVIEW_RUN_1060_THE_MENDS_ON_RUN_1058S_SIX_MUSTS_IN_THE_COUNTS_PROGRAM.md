# Hand-back of reviewer run 1060, word for word (forty-seventh session, 2026-12-26; plan `run-plans/run-1060.json`, brief `run-plans/briefs-s47-20261226/run-1060.md`; it read Markets `65471b4` and markets-data `350e3a47`)

# Reviewer run 1060: the mends on run 1058's six musts, in the counts program of the fitting and its check

**READ TO:** Markets `65471b4` (the tip when I ended, nothing changed in the working copy); markets-data `350e3a47`. Nothing was edited, committed, fetched or written to the graph. No check file and no program was run. No count of what came was printed, summed or compared.

**Names**
- PROG = `/home/user/Markets/root/fitting_counts.py`
- CHECK = `/home/user/Markets/tests/root/test_fitting_counts.py`
- FIT = `/home/user/Markets/root/swing_fitting.py`
- TRADES = `/home/user/Markets/root/swing_trades.py`
- PAGE = `/home/user/markets-data/tasks/family-research-20261022/research-union-current/the-fitting-s46/THE_OPTIONS_OF_THE_FITTING_SAID_EXACTLY_20261226.md`

Figures in threes are 2023-10-02 | 2023-10-03 | 2023-10-17.

## IN SHORT
- **The six mends do in the program what the musts asked.** I found no count that is wrong for the words on its own row. No claim of section 5 is changed. **The counts need not be made again.**
- **Two things must be SAID (page and READ-FIRST) before the counts are read.** Both are words only.
  - **W1.** The column that says where the side beside the slid counts says nothing misses rows where the group fixes the close just as fully as in the rows it marks. The receipt says an empty cell means none of the cases holds.
  - **W2.** S8's new rows for the next call's standing under "less x1" are not the reading the page gives S8. They hold starts and closes the page leaves out.
- **One gap in the check (a note).** No test pins the new claim sets by name. They are there: I read them in the receipt of 2023-10-02, and the other two trade days hold the same stacks.

---

## 1. EACH MUST

### M1. A standing is laid by its third
- **(a) Program: done.** `both_sides` (PROG:131-134) answers no first for the two endings and for the table's own names (PROG:82-86). All 35 standings are third: 30 on the starts, 5 on the calls. The three named numbers are third on the starts. The guard (PROG:309-314) still stops on a third below zero.
- **(b) Check: second method.** `MAY_BE_LAID_BY_SIGN` (CHECK:60-74) is whole names, used at CHECK:453-458.
  - The unmended program could not pass; the kept record names 15 and 2 members.
  - A new member that is not in the list is wanted by its third. If it stands below zero it stops at CHECK:477. So none slips through.
  - *Is a name in the list that cannot stand below zero?* On the starts, no: every one stands below zero on some line of each trade day. On the calls, a few forms of the count (such as `every_flip`) and, on 2023-10-03, two places in the trade day's range never do on a given trade day. That is how the trade day went, not what they are.
  - *Is a both-sides number missing?* No. One would have stopped both files.
- **Note.** On the calls, `value_at_the_beginning` and `other_side_most_one_sided_value` stand on one side of zero in every cell, on all three trade days, because the cell already fixes the way. Their sign lay says nothing beyond zero and empty. They are only in A, and their tenths are there. The same holds for `every_flip` and some low tenths of the count. Say it; nothing to mend.

### M2. Closed inside the later tick's own event
- **(a) Program: done.** PROG:433 compares the two counts of exchange events. Both are "event of the row less event of the origin" from one list of events' ends (TRADES `close`; FIT:650, 983). So "at or below" is exactly "event of the closing row at or before the event of the tick's row". The words changed too (PROG:61).
- **(b) Check: truly a second method.** `Events` (CHECK:258-273) reads the stored rows' `exchange_event`. It asserts positions rise and events never fall. `later` (CHECK:285) compares those. The unmended program differed from it by 559, 523 and 70 lines.
- **Which ways out it is made for:** only the ten. I looked in all three trade days' files: **no lay holds a count form and a later-known member together.** So there are no rows of "the count turning", "the first of" or "bail 2 with the way back in" read from a later tick.
  - The check's outputs agree: only "the ten, read from a later tick" appears.
  - The code for the others reads right, but it is unrun and unheld. If such a set is laid later, it needs its own recount.
- **(c)** Nothing undone.

### M3. Line by line
- **(a) Program: done.** `line_by_line` (PROG:456-473), laid at PROG:829-831.
  - Order of the words, last write winning: open; closed at the origin; no life; not with the count; no start.
  - "Open" is either way open, unless the line is apart. A change is said only where both closed with a quote.
  - `against_x1` (PROG:476-479) gives what it gave before.
- **(b) Check: second method.** CHECK:304-317 asks the same order from the top down and builds each side from its own plain recount. The unmended program had no such rows.
- **(c)** Nothing undone. Three things to know when reading are in point 6.

### M4. Words known at the tick
- **(a) Program: done.** PROG:203-209 and 230-233.
  - I compared old and new words on every line. Each new word is made of whole old words: "the call first" and "the call came, the level never broke" are one word; S7's two last words are one; all else is unchanged.
- **(b) Check: done.** CHECK:162-165 and 174-176, in plain words.
- **(c)** Nothing undone. PROG:641-645, 660-663 lay them.

### M5. The quote bail at the first event's end
- **(a) Program: done.** PROG:213-218, laid at PROG:670. The stop at PROG:214 guards its one assumption.
- **(b) Check:** the word is made again (CHECK:168-173). That the claim set exists is not pinned (point 5).

### M6. Where the slid counts say nothing
- **(a) Program:** the column, the receipt's words and the second slide are there, and right for the cases listed.
- **(b) Check:** the second slide is built by hand (CHECK:609-621). `depends_of` (CHECK:484-509) carries the same list of names as PROG:789-790, so an omission in that list is shared.
- **(c)** There is such an omission: **W1**, in 3(d).

---

## 2. RUN 1058'S NOTES

| Note | Taken? |
|---|---|
| `slides_made` counts equal shifts twice | Yes, in the receipt |
| S10 named as read from A | Yes (PROG:975-980), asserted at CHECK:765 |
| S3's two sets on the calls | Yes (PROG:626-627) |
| The first second's lines stand in A | Yes |
| The trade day's own net way | Yes: down, up, down |
| The next call's standing under "less x1" | Laid, but not as the page reads S8: **W2** |
| A guard never closed is in no comparison | Yes, in the receipt |
| `known` is the value's | Yes |
| Every lay there, with every line | Yes (CHECK:664-709) |
| The three tables' sha256 in the fixture | Yes (CHECK:419-420) |
| The check's rules said its own way | Yes for the sign list, the later tick and the ten names. `SF.FORMS`, `STR.RESULTS`, `SF.BACK_IN[0]`, `STR.KINDS` and the category numbers still come from the programs |
| The column `on` asserted | No |

The calls' total of 72,128 lays is the same before and after. That is a true coincidence: 160 sign lays of the two standings went, and 160 claim-set lays came.

---

## 3. WHAT GOES BEYOND RUN 1058'S WORDS

**(a) `start_steps_from_the_bail_level` by sign on the calls: right.** A start's print is at or above its own level. A call's level is the call's low, and a later print can stand under it.

**(b) M4's readings as members: no harm.** Each new word is a function of the old one, so a set holding both makes the same groups as the old word alone. The whole stack's profile is unchanged. Some sets of the profile and of B now say the same grouping twice, or one inside the other. Two such rows are not two findings. A set holding the old word stays known only afterwards.

**(c) The line-by-line ways under every form: right.** They stand in A and B. No claim set on the starts holds a count form, so none is in C. "Not read from a later tick" never comes up in these lays. The comment at PROG:838 that a difference has no later reading is not so in general: the difference is the same, with the lines closed by then set apart. W2 needs exactly that.

**(d) The column of cases.** No row is marked that should not be. `back_of_is` under b2 is rightly unmarked, since that bail 2 is another line's. "The first of" and line-by-line ways carry both their parts.

### W1 (MUST, words only). Rows that should be marked and are not

These follow from the ways out by what they are:

| Member | Way out not marked | Why the group fixes the close |
|---|---|---|
| `life_at_the_quote`; `the_quote_bail_at_the_origin_or_the_first_event` | **x3q** | The guard is never below the bail level (TRADES:370-376). So a line with no life is "closed at the origin" there, every time (TRADES:384-385, 558) |
| `origin_own_quote_steps_from_the_bail_level` (starts and calls) | **bq and x3q** | "Below zero" IS "no life at the quote". I held this on every started line of the three trade days: the same lines |
| `the_exit_state_closed_at_the_next_tick` | **j1 and j2** | j1 is the first of three that includes x1. For j2, the dipole is with the trade at that next tick, so only x1 can close it. A line that says "true" closes there at x1's own tick |

- *How many rows* (starts):

| Rows | 2023-10-02 | 2023-10-03 | 2023-10-17 |
|---|---|---|---|
| Life under x3q | 511 | 516 | 505 |
| M5's reading under x3q | 105 | 107 | 97 |
| The next tick, under each of j1 and j2 | 257 | 263 | 243 |
| The own quote at the origin, under each of bq and x3q | 73 | 72 | 77 |

  On the calls the own quote has 60, 59 and 60 rows under each of bq and x3q.
- *The failing case:* the group "no life at the quote" under x3q. Every line is closed at the origin, so none can be above. Its slid copies can be. Its side is fixed whatever the market did, and the column is empty beside it. These are S3's and S6's own claim sets.
- *The second slide does not help:* it keeps lines closed at the origin and with no life (PROG:71).
- *More weakly:* members of the first going back read from the ORIGIN are unmarked (30,380, 30,280 and 30,350 rows). The page's section 5 already says such a reading is partly decided by the grouping. Case 5 names only the next call. `back_in_is` under j1 and j2 leans the same way.
- **Mend (no counts made again):** in the page's next note and READ-FIRST write: "An empty cell in `the_way_out_depends_on_the_member_laid` does not say the side can be read on these rows: [the table above]. They are read as case 4. Members of the first going back read from the origin are read as case 5."
- When the program is next run for another reason, add them to `MADE_FROM` and to CHECK's own list.

**(e) The second slide: it is the fair twin asked for.**
- It leaves out the four kinds named and goes round among the others in the cell's order.
- On every row it is stored empty exactly where every line can be read. I held this on all rows of all three trade days: 0 differ.
- A group's own count of above, unchanged or below holds only readable lines, so the two sides compare like with like.
- *Where it still says nothing:* the count's sign alone and case 4 (both said), and W1's rows (not said).
- *Two notes:*
  - Where a row says "2; 4", the receipt gives two answers. Case 4 is the one that holds.
  - In a set of two with the count's sign, the second slide IS fair for the other member among the starts with the count. The receipt is stricter than need be.
- It also takes away most of case 6, since lines that are no start are left out.

**(f) The trade day's own net way: say it on the page.** It enters no count and no group, and the receipt names its file and sha256 (PROG:911-919). The module's first lines need one sentence in READ-FIRST: "beside the three tables the program reads the stored prints file, for the net way only". No new run for it. The check reads the same file the same way, so it holds the copy, not the idea.

**(g) Memory: no fault in the rows.** The empty second slide is a masked list of the full length (PROG:749-751), and the sampled rows read back right after such gaps. The largest file is 58 MB on 2023-10-02 against the 95 MB the check allows. The program's "about 45 MB" is loose.

---

## 4. KNOWING AHEAD
- `<line>_next_call_with_before_the_level_broke`: "at its own tick where it came". Right. It asks only whether the bail's tick is at or before the call's.
- `back_of_is_at_the_origin`: "at the origin". Right (FIT:1024-1029 compares the back start's origin with bail 2's tick).
- `the_quote_bail_at_the_origin_or_the_first_event`: "only afterwards", and its text says one event later. That is later than it needs, never earlier.
- None is laid as known earlier than it is.
- The second slide and the column of cases make no group from a line's result. The slide uses what came only to say which lines can be read.

---

## 5. THE CHECK FILE

| Test | Method | What it still leans on |
|---|---|---|
| The test day refused | Direct | Nothing |
| Every line's group | Second | The receipt for WHICH members are laid, and for "words" where a column holds no number |
| One row in so many | Second | The category numbers, `SF.FORMS`; the row's own words name the way |
| Every lay is there | Second for ways and lines | The receipt's members, stacks and claim sets |
| The profile | Second | The receipt's stacks |
| The receipt | Direct | |

- **Would a lay forgotten in both the program and the receipt pass?** Yes. If a claim set fell out of `stacks_of`, both would lack it and the check would pass. This covers M4's, M5's, S8's and the calls' new sets.
  - In this build they are all there. I read S1, S3, S7, S8, S5, S6, S2 and the flip alone on 2023-10-02; the other two trade days' stacks are equal.
  - *Note, worth doing:* write the claim sets of the page in CHECK by hand and hold the receipt to them. It changes only the check, so the counts stand.
- **Would a wrong way-out name pass?** No. The check names them itself (CHECK:636-660).
- **What is sampled:** one row in 401, and one in 53 of the rare ways.
  - *Asserted as reached:* ten kinds (CHECK:626-630) and each case 1 to 5 (CHECK:631-632). A case counts even where it stands only beside another.
  - On 2023-10-03 no row marked 4 alone was sampled, so life at the quote under bq and the next tick under x1 were held there only by the shared code.
- **Not asserted as reached:** M4's and M5's rows by name, and each branch inside bail 2 with the way back in.
- **A field no assertion holds:** `on`. I looked: each lay carries one text only, on all three trade days.

---

## 6. THE RULES, AND WHAT WOULD MISLEAD

**The rules.** I found nothing in the mends, the receipt's words or the fifth note that pools, averages, ranks, costs, uses a mid price, draws a cut-off, gives a verdict or makes a number up. No tick, trade or second count is a start, a hold or an exit. Trade day 2023-10-18 is refused first.

### W2 (MUST, words only). S8's next-call rows under "less x1"
- *Page (S8):* the next call's standing counts "where the dipole was not with the trade at the origin, read from that call's event's end".
- *Code:* PROG:664-666 lays it on EVERY start, and PROG:838 and 873 make the difference from the ORIGIN only.
- *What the rows hold that the page leaves out:*
  - Starts whose dipole was with the trade at the origin. Such starts with a next call exist on all three trade days.
  - Lines where a way out had closed before the call came. "The level broke before it" exists on all three. On those the print guard had closed by then, since it is never below the level. The standing was not yet known when the comparison was over.
- *How many rows:* 1,650, 1,557 and 1,566. They are marked case 5 and say "the origin", so each row is true to its own label. It is not S8's claim.
- **Mend (no counts made again):** in the page's next note and READ-FIRST: "S8's claim is read from the rows of the last call WITH the trade. The next-call rows under 'less x1' are on every start and from the origin; they are not the page's reading and are not read as S8's record." The page's own reading can be laid later by the same function: on the starts with the dipole not with the trade, with lines closed by the call's event's end apart.

**What a reader of the new rows must be told (notes)**
- **"Unchanged" line by line is mostly one close, not a tie.** Where the turning came first, both ways closed at the same tick and the difference is 0. The same holds for the way back in where bail 2 did not come first or no way back in was taken. S10's claim asks "lower" against "higher", so read those two beside each other and "unchanged" apart.
- **S10's longest-held lines are in no comparison.** Where the count never turned by the trade day's end, the row says open, even if the bail had closed. The receipt says this only for S8.
- **S10 under bq and x3q leaves out the lines closed at the origin.** They are apart, so what the bail cost there is not in it.
- **How long, in a line-by-line row, is a difference** and can be below zero. The receipt's words for the spreads say only "to the close".
- **Distinct closing ticks in a line-by-line row are the FIRST way's.**

---

## WHAT MUST BE DONE BEFORE THE COUNTS ARE READ
Nothing in the program or the counts must be mended before they are placed. **NO COUNT IS MADE AGAIN.** Two things must be written on the page and in READ-FIRST, with the placing:
- **W1.** The rows where the way out depends on the member and the column does not say so. The words are in 3(d).
- **W2.** S8's next-call rows are not S8's reading. The words are in point 6.

Everything else here is a note. The one I would take soon is pinning the claim sets in the check.

## WHAT I COULD NOT SHOW
- That counts the mends should not touch are the same as before. The unmended output is deleted, and comparing would mean reading counts.
- That the later reading of a way made with a turning is right when run. No lay holds one.
- Any result. I looked at none.

## SEEN ONLY IN PART
- **Whole:** PROG 1-1004; CHECK 1-778; run 1058's hand-back; the brief, the head and my limits; the kept red record, its script, and the seven run and check outputs.
- **The diffs:** of PROG, the removed lines (with a 14,000-character `head` that I believe was not reached), beside the whole new file. Of CHECK, no diff was printed; I read the new file whole, so I did not see what was taken out of it.
- **PAGE:** lines 221-363 and 527-683. Not 1-220 or 364-526.
- **TRADES:** 104-128, 365-407, 488-600, and search hits cut at 60 lines.
- **FIT:** about 634-672, 726-762, 966-992, 1005-1032, and search hits cut at 120, 40 and 20 lines.
- **The receipts:** by script. The new keys were printed from 2023-10-02 only; members, not-laid lists and stacks were compared for equality on the other two. The reasons for "not laid" and the full member texts were not printed.
- **The counts files:** labels, ways out, the column of cases, the lines laid and readable (compared, not printed), and the null mask of the second slide.

## MY OWN SLIPS
- My second script printed, for three trade days, which of the old S1 words exist. That "the level broke, no call came" stands on no line of 2023-10-17 is a word of what came.
- Each of my two scripts was written and started in one command, both in the foreground.

**Scripts:** two, each once, under the heavy lock and `peak`: 0.1 s, 16 MB; 54.2 s, 826 MB. `/home/user/out/r1060/` is deleted; nothing is left.

**Tool calls:** 25 with this one, against 120. No retry, no sub-agent, no graph write. No outside service was called, and nothing of trade day 2023-10-18 was opened.
