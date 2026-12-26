"""Writes entry BS-05, N-22, the whole counts (section E), the decisions file's entry and the ledger's line. Figures are taken from the
receipts' and the looks' own output, never typed."""
import json, re
from pathlib import Path
U = Path("/home/user/markets-data/tasks/family-research-20261022/research-union-current")
FIG = Path("/home/user/out/main-s43/read/entry_figures.txt").read_text()
SC = json.load(open("/home/user/out/main-s43/read/stood_and_came.json"))
DAYS = ("20231002", "20231003", "20231017")
sec = {}
cur = None
for line in FIG.splitlines():
    m = re.match(r"\[(.+)\]$", line)
    if m:
        cur = sec.setdefault(m.group(1) + (" / look" if m.group(1) in sec else ""), {})
    elif cur is not None and ": " in line:
        if line.startswith("THE DIP"):
            cut = line.index("10 or more: ") + len("10 or more: ")
        else:
            safe = line.replace("(2, backstop 3)", "(2; backstop 3)")
            first = safe.index(", ") if ", " in safe else len(safe)
            cut = safe.rindex(": ", 0, first) + 2
        cur[line[:cut - 2].strip()] = line[cut:]
def f(kind, label, look=False):
    d = sec[kind + (" / look" if look else "")]
    bare = label.rstrip(": ")
    hit = [k for k in d if k == bare] or [k for k in d if k.startswith(label)] or [k for k in d if k.startswith(bare)]
    assert len(hit) == 1, (kind, label, hit)
    return d[hit[0]]
NP, L20, L60 = "a new price", "the 20-second line came over", "the dipole came over"
def state_rows(kind_key):
    """At the break, lines where the break came first: n and those that then went on 5 steps or more, for three states."""
    names = (("the sellers back at the break's own print (bail 2 there)", "A sellers back at the break (bail 2 at bail 1's own print)"),
             ("the 20-second line against the trade and the dipole with it", "B at the break: 20s line against the trade, dipole with the trade"),
             ("the 20-second line with the trade and the dipole against it", "B at the break: 20s line with the trade, dipole against the trade"),
             ("both lines with the trade", "B at the break: 20s line with the trade, dipole with the trade"))
    out = []
    for said, key in names:
        cells = []
        for d in DAYS:
            for w in ("up", "down"):
                tot, on = 0, 0
                for had in ("the break came first (no print above the entry by 2 steps before it)", "price had gone 2 steps or more before the break"):
                    r = SC.get(f"{d} | {kind_key} | {w} | {had}", {}).get(key)
                    if r:
                        tot += r["n"]; on += r["went"]["5 to 9"] + r["went"]["10 to 19"] + r["went"]["20 or more"]
                cells.append(f"{on:,} of {tot:,}")
        out.append(f"  {said}: " + ", ".join(cells) + ".")
    return "\n".join(out)
def waiting(kind_key):
    cells = []
    for d in DAYS:
        for w in ("up", "down"):
            g = s = c = 0
            for k, v in SC.items():
                if k.startswith(f"{d} | {kind_key} | {w} | "):
                    for r in v.values():
                        g += r["past"]["gave"]; s += r["past"]["same"]; c += r["past"]["cost"]
            cells.append(f"{s:,} | {c:,} | {g:,}")
    return ", ".join(cells)
ORDER = "in the order 2023-10-02 up, down, 2023-10-03 up, down, 2023-10-17 up, down"
E = f"""- BS-05 (EXIT, HOLD; THE BIGGER SWINGS) STEP 5, THE WAY OUT WHEN WRONG: FOR EVERY CANDIDATE OF STEP 3, WHERE EACH OF THREE BAILS WOULD HAVE CLOSED ITS TRADE, WHAT STOOD
  THERE AND WHAT CAME. ALMOST EVERY LOW IS BROKEN BEFORE THE TRADE DAY ENDS, OFTEN LONG AFTER PRICE HAD GONE THE TRADE'S WAY; AT A NEW PRICE THE LOW IS THE ENTRY, SO THE BREAK
  IS ONE STEP AGAINST; THE SELLERS ARE BACK AT THE BREAK'S OWN PRINT ON MORE THAN HALF; BAIL 3 NEVER CLOSES LESS THAN 2 STEPS AGAINST; WHERE PRICE THEN WENT ON, BAIL 2 HAD
  MOSTLY ALREADY FIRED AND BAIL 3 MOSTLY HAD NOT; NEITHER THE TWO LINES AT THE BREAK NOR THE DEPTH AND LENGTH OF THE STAY BELOW THE LOW TELLS THE BREAK THAT GOES ON FROM THE
  ONE THAT DOES NOT; ALL OF IT ON ALL THREE TRADE DAYS AND BOTH WAYS (2026-12-26, forty-third session; his word: "Yes go ahead with step 5"). READ HIS WAY: what stood and
  what came, no right or wrong, no line drawn; THE THREE BAILS ARE THREE OPTIONS, each with its record, never a gate; a trade that goes further is better. PROVISIONAL AND
  GROSS (no fee, fill, slippage or other cost in any figure); each trade day and way its own. IT STANDS ON X-04 (the line back against the trade once the dipole is with
  it), H-03 and H-07 (the two lines against the trade and the hold state) and on BS-03 and BS-04, and reads the same two lines at the break of price's own low instead of
  at the stored program's trades.
  THE TABLE (Markets `root/swing_bails.py`, `db2f831`; built `9dc8a24`, mended `6bfe94d`, words `db2f831`). ONE LINE FOR EVERY CANDIDATE OF STEP 3'S TABLE, LINE FOR LINE
  (16,850 | 17,730 | 16,286 lines on 2023-10-02 | 2023-10-03 | 2023-10-17, 112 columns). The trade: bought at the candidate; THE LOW WE BOUGHT is the candidate's
  `low_price` (for a first print at a new price the low is the print before, so the entry stands one step from it or is the turn itself; for a line coming over it is the
  lowest print of the hump's stretch). A candidate for a turn down is the same trade turned over. THE THREE BAILS (WHERE WE BAIL: Greg, 2026-12-26, the forty-second
  session's page): BAIL 1 the low breaks (the first print after the entry below the low). BAIL 2 the low breaks AND THE SELLERS ARE BACK: the first place on the tape
  where the print standing is below the low while the 20-second line is below zero and the 60-second dipole is not above zero (below, at zero or empty), read at every
  print and at every moment trades leave a line's span: THIS ONE CLOSES THE TRADE. BAIL 3 a second lower low: after bail 1 a print above the lowest print so far (a bounce
  of any size, its size carried), then a print below that lowest print: THE BACKSTOP. A dip that stays at or above the low is never a bail. ALL THREE ARE WRITTEN DOWN ON
  EVERY TRADE; `closed_by` is his rule (bail 2 or bail 3, whichever fires first on the tape). Beside each bail: its place on the tape, its print, the best bid and ask
  standing there and the bid's and the ask's change from the entry (each its own; the row of a trade shows the book before that trade took from it; no fill is assumed, so
  neither change is a trade's result at the quote), how far price had gone and how far against before it, the seconds and the tape trades from the entry, each line's
  value and side there, whether it fired in the first stay below the low or a later one, and AFTERWARDS how far price came back, the first stay below the low (its end,
  length, deepest print, each line's most with and most against in it) and how far price then went on past the entry before a print below that deepest print.
  WHEN A COLUMN IS KNOWN: everything of a bail but `bail<n>_steps_came_back` and `bail<n>_before_it_went_on` holds nothing later than the place where the bail fires (the
  check cuts the tape at eight bails and the program's own making on the cut tape gives the same columns); that a bail did NOT fire is known only at the trade day's end.
  The table lies in `afterwards/swing-bails/` of each research trade day's daily files (`root-rows-20231002` `403cea2`, `root-rows-20231003` `13545e0`,
  `root-rows-20231017` `ccea3b7`, each with READ-FIRST.txt and its receipt) and is never handed to a decider as it is.
  THE CHECK (7 tests on the real tape): the table is step 3's placed table line for line; the three bails by a plain walk from each entry over the stored reads of the
  two lines; the first stay and how far price went on by a plain walk; the quote at the entry and at each bail through the rows gate; every column says when it is known
  and every count of the receipt recounted; the tape cut at eight bails. 7 passed on each of the three research trade days at `db2f831` (31 to 35 s, 642 MB at most: no
  lock); shown red on SIX deliberate mistakes, none committed. READ TWICE BY REVIEWER 1040 (kept word for word, `reviews-20261124/REVIEW_RUN_1040_*.md`): no wrong figure
  found in the tables (its own count from the stored rows: 2,040 figures of 20 lines agreed, then 100 of the ten new columns, 0 differed); its two must-mend points were
  both in the receipt (a key marked known at the entry; lines falling out of one group of counts) and were mended; its second read: nothing must be mended.
  LINES ARE NOT SEPARATE TRADES: many candidates stand on one low and share what came after it. The lines whose low broke stand on far fewer distinct first breaks:
  {FIG.splitlines()[1].split(': ')[1]} on the three trade days. Every count below is of LINES, cell by cell; the receipt gives each cell's distinct first breaks.
  WHAT THE RECEIPT HOLDS (counted by the program and counted again by the check). CANDIDATES AT A NEW PRICE, {ORDER}.
  (1) THE LOW NEVER BROKE BEFORE THE TRADE DAY'S END on {f(NP, 'the low never broke')} of {f(NP, 'candidates')} candidates; it broke on all the others. HOW FAR PRICE HAD
  GONE THE TRADE'S WAY BEFORE THE LOW BROKE (lines): no print between the entry and the break {f(NP, 'had gone no print between')}; 0 steps {f(NP, 'had gone 0 ')}; 1 step
  {f(NP, 'had gone 1 ')}; 2 to 4 {f(NP, 'had gone 2 to 4')}; 5 to 9 {f(NP, 'had gone 5 to 9')}; 10 to 19 {f(NP, 'had gone 10 to 19')}; 20 or more
  {f(NP, 'had gone 20 or more')}. So a bail alone does not describe a trade: the low of a trade that went 20 steps is broken too, later; the way out when right and the
  bail are read together (step 6).
  (2) BAIL 2 fired AT BAIL 1'S OWN PRINT on {f(NP, "bail 2 at bail 1's own print")} lines; in the first stay below the low (that print among them) on
  {f(NP, 'bail 2 fired in the first stay')}; only in a later stay, after price had been back at or above the low, on {f(NP, 'bail 2 fired in a later stay')}; never on
  {f(NP, 'bail 2 never fired')}.
  (3) BAIL 3 fired in the first stay on {f(NP, 'bail 3 fired in the first stay')}; only in a later stay on {f(NP, 'bail 3 fired in a later stay')}; never on
  {f(NP, 'bail 3 never fired')}.
  (4) HIS RULE: closed by bail 2 {f(NP, 'closed by bail 2:')}; by bail 3 {f(NP, 'closed by bail 3:')}; by both at one print {f(NP, 'closed by bail 2 and bail 3')}; by
  neither before the trade day's end {f(NP, 'closed by neither')}.
  (5) WHAT CAME AFTER THE FIRST STAY BELOW THE LOW: how far price then went on past the entry before a print below the stay's deepest print; for each group the lines,
  and in brackets (bail 2 had fired before that print; bail 3 had; neither had). Not back to the entry before that lower print: {f(NP, 'then went on not back to the entry')}.
  0 steps: {f(NP, 'then went on 0:')}. 1 step: {f(NP, 'then went on 1:')}. 2 to 4: {f(NP, 'then went on 2 to 4')}. 5 to 9: {f(NP, 'then went on 5 to 9')}. 10 to 19:
  {f(NP, 'then went on 10 to 19')}. 20 or more: {f(NP, 'then went on 20 or more')}. So where price went on 5 steps or more, bail 2 had fired before on most lines and
  bail 3 on the smaller part; and where price went on 0 to 4 steps, bail 2 had fired before on most lines as well.
  THE SAME FIVE COUNTS FOR THE TWO OTHER KINDS OF CANDIDATE (the 20-second line came over; the dipole came over) are in THE FULL COUNT TABLES, section E, whole. They
  lean the same way on every trade day and way; for a line coming over the low is the hump's lowest print, so its break is not always one step from the entry.
  A FIRST LOOK, BY SCRATCH SCRIPTS OF THE MAIN SESSION ON THE TABLES, NOT COUNTED A SECOND WAY AND NOT READ BY A REVIEWER (the scripts and their whole output are kept:
  `the-bigger-swings-step-5-first-look-s43/`; N-21 (g) holds for them). Candidates at a new price, {ORDER}; the two other kinds in section E.
  (6) WHERE EACH OPTION CLOSES, in steps against the entry, print to print, as 1 | 2 | 3 to 4 | 5 to 9 | 10 or more. Bail 1: {f(NP, 'bail 1 closes', True)}. Bail 2:
  {f(NP, 'bail 2 closes', True)}. Bail 3: {f(NP, 'bail 3 closes', True)}. His rule: {f(NP, 'his rule (2, backstop 3) closes', True)}.
  (7) AFTER EACH OPTION'S OWN CLOSE, the lines on which price went 5 steps or more past the entry before a print below the close, of the lines it fired on. Bail 1:
  {f(NP, 'bail 1: after its close price went 5', True)}. Bail 2: {f(NP, 'bail 2: after its close price went 5', True)}. Bail 3: {f(NP, 'bail 3: after its close price went 5', True)}.
  His rule: {f(NP, 'his rule (2, backstop 3): after its close price went 5', True)}. And the lines on which price did not come back to the entry before a print below the
  close. Bail 1: {f(NP, 'bail 1: after its close price did not', True)}. Bail 2: {f(NP, 'bail 2: after its close price did not', True)}. Bail 3:
  {f(NP, 'bail 3: after its close price did not', True)}. His rule: {f(NP, 'his rule (2, backstop 3): after its close price did not', True)}.
  (8) WAITING FROM BAIL 1 TO A LATER BAIL 2 (the lines where the sellers were not back at the break's own print), as bail 2 closed at the same price as bail 1 | lower |
  higher: {waiting(NP)}.
  (9) WHAT STOOD AT THE BREAK, AND THE LINES ON WHICH PRICE THEN WENT ON 5 STEPS OR MORE (of the lines in that state):
{state_rows(NP)}
  The share that went on is much the same in every state on every trade day and way: THE SIDE OF THE TWO LINES AT THE BREAK DOES NOT SORT WHAT CAME.
  (10) THE DIP ITSELF. Lines that then went on 5 steps or more: n and the deepest print below the low as 1 | 2 | 3 to 4 | 5 to 9 | 10 or more steps:
  {f(NP, 'THE DIP, lines that went on 5 steps or more', True)}. Lines that went on 0 to 4 steps: {f(NP, 'THE DIP, lines that went on 0 to 4', True)}. A break of ONE STEP
  is the commonest in both groups; the deep stays (5 steps or more) are a larger part of the group that went on. How long the stay lasted and whether either line was
  ever with the trade inside it are in section E: a stay under one second is the commonest in both groups.
  CAUTIONS THAT GO WITH EVERY READING OF IT. (a) Lines share lows (above). (b) Every steps figure is print to print; the quote is beside it, not in it; reviewer 1040
  counted that at bail 1 the print stands beyond the closing side's quote in 1,791 | 1,797 | 1,542 lines and inside it in 424 | 264 | 451. (c) Bail 3's bounce is of ANY
  size: it was one step in 5,732 | 6,387 | 5,578 lines and reached the low in 13,086 of 15,994 | 13,532 of 16,463 | 12,078 of 15,532 (reviewer 1040, on `9dc8a24`). (d) A
  bail in a later stay comes after price had been back at or above the low: `bail<n>_in_the_first_stay` tells which. (e) "Went on" is counted to the first print below the
  stay's deepest print, not to the trade day's end: of the 1,243 | 1,266 | 1,104 lines "not back to the entry" by that count, 921 | 918 | 835 did print at or beyond the
  entry later in the trade day (reviewer 1040). (f) The three `bail<n>_received_ns` columns hold empty cells: plain pandas rounds them; read them with pyarrow.
  WHAT EACH BAIL IS, AS A PIECE (all valid, each an option with this record, tested in paper trades; none registered yet: that is step 6, on his word). Bail 1 closes
  soonest and nearest (one step at a new price) and closes the lines that then went on as readily as the others. Bail 2 waits for the two lines; where it waited it mostly
  closed at bail 1's price or lower. Bail 3 closes 2 steps or more against, and on the lines that went on it had mostly not fired. WHAT IS LEFT UNEXPLAINED is entry N-22.
"""
N = """- N-22 (START, HOLD, EXIT; THE BIGGER SWINGS) WHAT STEP 5 LEAVES TO BE EXPLAINED (2026-12-26, forty-third session; from BS-05; nothing here is started). (a) WHICH BREAK
  OF THE LOW GOES ON: the side of the two lines at the break (BS-05 (9)) and the depth and length of the stay (BS-05 (10)) do not sort it. TO BE LAID ON THE BREAKS NEXT,
  each known at the break's tick: the book at the low (the size resting there and deeper, and whether it was pulled or taken), the MBO messages of the break (the size of
  the breaking print, how many orders it took, what was added behind it), the tape's speed, the larger size at the best quote (D-01), and the columns step 3 already
  carries on the candidate's line. (b) THE LOW AND THE ENTRY AT ONE PRICE: at a new price the bail is one step from the entry, so every one-step dip closes the trade. A
  start that leaves room (an entry that waits for a line to come over, or for a higher low) is a question of step 6's design. (c) THE BAIL AND THE EXIT WHEN RIGHT AS ONE
  WAY OUT: almost every low is broken later in the trade day, so a bail is read only beside where the trade would have been taken off (BS-04). (d) BAIL 3'S BOUNCE OF ANY
  SIZE: a one-step bounce is the commonest; what a bounce must be before the second low says something is not laid. (e) THE FIRST LOOK'S COUNTS (BS-05 (6) to (10)) are
  made again by a checked program before a piece is registered from them (N-21 (g)). (f) THE SAME READING AT THE QUOTE: the table carries the bid's and the ask's change
  beside every bail; no count has been made on them yet.
"""
figs = Path("/home/user/out/main-s43/read")
SECTION_E = ("### E. The whole counts of step 5 of the bigger swings (entry BS-05; three research trade days)\n\n"
             "Part 1: the receipt's counts (checked) and the first look's counts (scratch scripts; not counted a second way), for all three kinds of candidate, "
             + ORDER + ".\n\n```\n" + FIG.rstrip("\n") + "\n```\n\n"
             "Part 2: a first look (scratch script): what stood at the break and how far price then went on, every state of the two lines, each trade day, kind and way its own; "
             "the lines where price had gone 2 steps or more before the break apart from those where the break came first; under each state where bail 2 came later, "
             "what waiting for it gave or cost in steps.\n\n```\n" + (figs / "stood_and_came.txt").read_text().rstrip("\n") + "\n```\n\n")
p = U / "ALL_RESEARCH_IN_ONE_PLACE.md"
t = p.read_text()
assert "- BS-05 (" not in t and "### E. The whole counts of step 5" not in t
i = t.index("- N-21 (START, DIRECTION, HOLD, EXIT; THE BIGGER SWINGS)")
j = t.index("## 9. OLDER BODIES OF RESEARCH")
n21 = t[i:j]
old_f = "(f) THE GAMEPLAN'S STEP 5 (the way\n  out when wrong) and STEP 6"
assert n21.count(old_f) == 1, n21.count(old_f)
n21_new = n21.rstrip("\n") + "\n  [2026-12-26, forty-third session: (f)'s STEP 5 IS ANSWERED BY ENTRY BS-05; what it leaves is N-22. Step 6 stays on his word.]\n"
t = t[:i] + E + n21_new + N + t[j:]
k = t.index("## OWED (what is still to be copied into this file")
t = t[:k] + SECTION_E + t[k:]
p.write_text(t)
print("entry", len(E), "N-22", len(N), "section E", len(SECTION_E))
