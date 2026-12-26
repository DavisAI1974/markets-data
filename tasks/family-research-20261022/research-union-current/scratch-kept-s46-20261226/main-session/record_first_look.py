"""Writes this stretch of the forty-sixth session into the record: the decisions file (his words), the one research file (a line
under N-27 that names the first look and says it is not a finding), the first look's own page, the page's third dated note, the
ledger. Run once; each insert is checked to be made exactly once."""
from pathlib import Path
R = Path("/home/user/markets-data/tasks/family-research-20261022/research-union-current")

# ---- the first look's own page
look = R / "the-fitting-s46/FIRST_LOOK_AT_20231002_NOT_A_FINDING_20261226.md"
look.write_text('''# The fitting: a first look at trade day 2023-10-02, on Greg's ask. NOT A FINDING, NOT ENTERED AS ONE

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
''')

# ---- the decisions file
d = R / "root-redesign-20261116/ROOT_GAMEPLAN_DECISIONS.md"
t = d.read_text()
add = ('''- HIS WORDS WHILE THE COUNTS WERE BEING MADE, AND WHAT IS DECIDED BY THEM (the same session). "How did it do before the trip?"; "So what did it find on the one trade day"; "I'm curious about the 1st day. Obviously things will change but I'm curious"; "What about the look ahead?"; and then: "Let's start a new chat soon. And why don't you also start with Desktops initial research sftacks and make adjustments from there instead of reinventing the wheel so to speak". TAKEN AS: (1) A FIRST LOOK at trade day 2023-10-02 was given him in the chat before the reviewer had read the counts program, marked as that; it is kept on its own page (`the-fitting-s46/FIRST_LOOK_AT_20231002_NOT_A_FINDING_20261226.md`), named under entry N-27, and is NOT a finding. (2) THE READING PROPER, in the next chat, BEGINS FROM THE ARCHITECT'S OWN STACKS AS HE BUILT THEM (his addenda 2, 4 and 5: the count of his big flips, the higher low, bail 2 and the rest, each as he defined it), laid on our own tables by our own checked program, and is ADJUSTED FROM THERE piece by piece (what each of our pieces adds to his stack, what fills its holes, what each bail takes); our stacks S1 to S10 stand beside as what they are. His choice 2 stands: none of the architect's figures is entered and none of his programs is run; his stacks are OPTIONS, nothing is ranked. (3) A NEW CHAT is started once what this chat made is in git and on the daily files.
''')
assert "How did it do before the trip?" not in t
d.write_text(t.rstrip("\n") + "\n" + add)

# ---- the one research file: a line under N-27
a = R / "ALL_RESEARCH_IN_ONE_PLACE.md"
lines = a.read_text().split("\n")
at = [i for i, l in enumerate(lines) if l.startswith("- N-27 (")]
assert len(at) == 1
end = at[0] + 1
while end < len(lines) and lines[end].strip() and not lines[end].startswith("- "):
    end += 1
new = ("- N-27, WHERE IT STANDS (2026-12-26, forty-sixth session): THE TWO TABLES AND THE COUNTS ARE BUILT AND CHECKED ON THE THREE RESEARCH TRADE DAYS; NOTHING OF THEM IS A FINDING YET. The page that says them exactly, with the stacks' claims written before any table existed: `the-fitting-s46/THE_OPTIONS_OF_THE_FITTING_SAID_EXACTLY_20261226.md` (second writing, three dated notes). The programs: Markets `root/swing_fitting.py` (`558ff91`; read by reviewer run 1057, its four musts mended) and `root/fitting_counts.py` (`8e172b0`; reviewer run 1058 reads it). A FIRST LOOK at trade day 2023-10-02 alone was given Greg on his ask before that read (S10, S1, the look-ahead, and the look-ahead beside the count): `the-fitting-s46/FIRST_LOOK_AT_20231002_NOT_A_FINDING_20261226.md`. IT IS NOT DRAWN FROM AS A RESULT: the reading on all three trade days is entered here when it is made, and it begins from the architect's own stacks adjusted piece by piece (Greg, the same day; the decisions file). OPEN UNDER THIS ENTRY: the reading itself; the slid counts say nothing beside a way out that depends on the member laid (to be said on the page with a comparison that works there); D10, F17, F18 and D9 are his and wait.")
assert not any("N-27, WHERE IT STANDS" in l for l in lines)
lines.insert(end, new)
a.write_text("\n".join(lines))

# ---- the page's third note
p = R / "the-fitting-s46/THE_OPTIONS_OF_THE_FITTING_SAID_EXACTLY_20261226.md"
t = p.read_text()
note = ('''
## THIRD NOTE OF 2026-12-26 (forty-sixth session): WHAT THE COUNTS PROGRAM'S OWN RUNS AND CHECK ADDED, AND A FIRST LOOK TAKEN ON HIS ASK

**(1) THE COUNT AT THE ORIGIN IS A MEMBER ON THE CALLS** (the second note's F1 carried through): `count_at_the_origin_with_less_against_<form>`, the
count on the line `origin_last_call_line` names, turned to the call's way, in each of the 51 forms; the ways out with the count turning are laid on
it and not on the count at the call's own place (which is laid under the ten). The calls so lay 242 members on each trade day (the starts 294).

**(2) ONE RULE FOR A CLOSING TICK, everywhere in the counts:** only a line that closed has one (above, unchanged, below, no own-side quote, closed at
the origin, no life at the quote); a line open or counted apart has none. Beside the distinct closing ticks stand THE DISTINCT ORIGINS.

**(3) A COLUMN EMPTY ON EVERY LINE OF A TRADE DAY** is stored in the starts table with no type of its own (2023-10-03: 7 columns; 2023-10-17: 35; all
of the count turning at one tenth of one standing: on that trade day no start had that count on its side and saw it turn). The counts program reads
it as empty: every line stands in its group "empty".

**(4) THE CHECK OF THE COUNTS** (5 tests on the real stored files: every line's group made again by a plain sort and exact fractions; rows of the
first lays counted again line by line, the slid counts and spreads with them; the profile; the receipt) passed on all three research trade days. It
stopped the program four times before that, each said in reviewer run 1058's brief.

**(5) A FAULT OF SECTION 5 SEEN IN THE FIRST LOOK:** beside a way out that itself depends on the member laid (the count turning and "the first of a
way out and the count turning", laid by the count's own sign; a later-known member read from its own tick) THE SLID COUNT SAYS NOTHING: a slid line
is counted apart about half the time, so the count stands outside its slid counts by construction. Such a row's side is not read. What comparison is
fair there is put to reviewer run 1058 and is said here when it is settled.

**(6) A FIRST LOOK WAS TAKEN BEFORE THE REVIEWER'S READ OF THE COUNTS PROGRAM, ON GREG'S ASK** ("So what did it find on the one trade day"): trade day
2023-10-02 only; S10, S1, the look-ahead, and (laid later by the same function, on his word "pair that with the look ahead") the size at the best
quote beside one form of the count. It is on its own page, `FIRST_LOOK_AT_20231002_NOT_A_FINDING_20261226.md`, and is not a finding. So from here on
the main session HAS SEEN results of 2023-10-02 for those stacks; the claims of section 5 were in git before any table existed and are not changed.
One of them read the wrong way round on that trade day (S3: no life at the quote stood more often where the size leaned WITH the trade): it stays as
written, with that beside it.

**(7) WHERE THE READING BEGINS (Greg, the same day):** "start with Desktops initial research stacks and make adjustments from there instead of
reinventing the wheel": the architect's own stacks as he built them, laid on these tables by the one function that lays a count, then adjusted piece
by piece; S1 to S10 stand beside. None of his figures is entered.
''')
assert "THIRD NOTE OF 2026-12-26" not in t
p.write_text(t.rstrip("\n") + "\n" + note)
print("written")
