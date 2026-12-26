"""Appends THE FIFTH NOTE to the fitting's exact page: the six musts of reviewer run 1058 mended. The figures of the runs are read
from the runs' own logs (argv: the Markets commit that holds the mends)."""
import json, re, sys
from pathlib import Path
commit = sys.argv[1]
L = Path("/home/user/out/s47/logs")
days = ("20231002", "20231003", "20231017")
def run(day):
    t = (L / f"run-counts-{day}.txt").read_text()
    d = json.loads(t[t.index("{"):t.index("\nseconds")])
    peak = re.search(r"PEAK seconds=([\d.]+) mb=(\d+) rc=0", t)
    assert "EXIT=0" in t
    return d, float(peak.group(1)), int(peak.group(2))
def check(day):
    t = (L / f"check-counts-{day}.txt").read_text()
    m = re.search(r"(\d+) passed in ([\d.]+)s", t); peak = re.search(r"PEAK seconds=([\d.]+) mb=(\d+) rc=0", t)
    assert "EXIT=0" in t and "failed" not in t and m.group(1) == "6"
    lays = re.findall(r"(starts|calls): lays wanted and found, each with every line: (\d+)", t)
    return float(m.group(2)), int(peak.group(2)), dict(lays)
R, C = {d: run(d) for d in days}, {d: check(d) for d in days}
three = lambda f: " | ".join(f(d) for d in days)
n = lambda v: f"{v:,}"
NET = three(lambda d: json.loads(Path(f"/home/user/out/s47/counts/{d}/FITTING-COUNTS-{d}.json").read_text())["the_trade_days_own_net_way"]["way"])
note = f"""
## FIFTH NOTE OF 2026-12-26 (forty-seventh session): THE SIX MUSTS OF REVIEWER RUN 1058 ARE MENDED IN THE COUNTS PROGRAM AND ITS CHECK; NOT YET READ BY A REVIEWER; THE COUNTS NOT YET PLACED

Greg, 2026-12-26: "Leave the tables as placed, go ahead with the six mends". SO THE TWO TABLES ARE NOT GIVEN DECLARED TYPES: a column that is empty on
a whole trade day keeps no type of its own (the folder's READ-FIRST names it; the counts program reads such a column as a number column no line
holds). The mends are in Markets `{commit}` (`root/fitting_counts.py`, `tests/root/test_fitting_counts.py`); no claim of section 5 is changed by them.
Figures in threes are 2023-10-02 | 2023-10-03 | 2023-10-17.

WHAT EACH MEND IS
- **M1.** `both_sides` answers NO first for a name that ends `_standing` or `_standing_mean_of_the_four`, and on the starts for the three numbers
  `back_of_print_steps_from_bail_2`, `first_going_back_highest_print_steps_from_the_bail_level` and `start_steps_from_the_bail_level`: each is laid
  by its THIRD. ONE THING DIFFERS FROM THE REVIEWER'S WORDS AND IS SAID: on the table of CALLS `start_steps_from_the_bail_level` does stand below
  zero on lines (on a call the start print can stand below the call's bail level), so there it stays by its sign; the program's own guard (a number
  laid by its third may stand below zero on no line) holds this on every trade day. THE CHECK now holds A LIST OF ITS OWN of the members that may
  be laid by their sign (whole names, each a number that can stand on both sides of zero by what it is); how a number is laid is no longer taken
  from the receipt, and every standing is held to be laid by its third (35 standings).
- **M2.** From a later tick, a line is "apart: closed by the end of that tick's own exchange event" where its way out's count of exchange events from
  the origin is at or below the tick's (both counted from the origin's event). THE CHECK finds the same lines ITS OWN WAY: it reads the stored rows'
  own exchange event numbers from the daily files and asks whether the row the way out closed at lies in the tick's event or an earlier one.
- **M3.** ONE WAY OUT LESS ANOTHER, LINE BY LINE, is one function (`line_by_line`; S8's "less x1" is made by it and is unchanged). Under every form of
  the count on the starts (both lines), wherever that form is a member (A, B and C): each of the ten "the first of <way out> and the count turning,
  less the count turning, line by line", and "bail 2, the way back in, then the count turning, less the first of b2 and the count turning, line by
  line". Only where both closed with a quote; open where either never closed; a line either way sets apart is apart (closed at the origin, no life
  at the quote, the count not with the trade, no start). A line-by-line way has no reading from a later tick (a difference of two ways out is read
  from the origin only). THE CHECK says each again line by line from the two ways' own plain recounts.
- **M4.** Two named readings in words KNOWN AT THE TICK, the present ones kept beside: `<line>_next_call_with_before_the_level_broke` ("the call came
  before the level broke", "at one tick", "the level broke before it"; empty where no call came; known at the call's tick, so it is read from the
  origin and from the call's event's end) and `back_of_is_at_the_origin` ("it had not closed" and "it never closed" are one word: "bail 2 of its
  low's start at the low had not closed by this origin"). Each is a member of its stack (S1, S7) and is laid in its claim sets: S1 the new word
  alone and with each standing of the next call by its tenth; S7 the new word alone and with the four words.
- **M5.** A named reading `the_quote_bail_at_the_origin_or_the_first_event` ("no life at the quote", "closed at the first event's end after the origin",
  "later or never"; KNOWN ONE EXCHANGE EVENT LATER than the origin), laid with the size at the best quote as a claim set of S3. The program stops
  if a quote bail ever closed before the first event's end and is not "no life".
- **M6.** THE WORDS: BESIDE A WAY OUT THAT ITSELF DEPENDS ON THE MEMBER LAID, THE SIDE BESIDE THE SLID COUNTS SAYS NOTHING AND IS NOT READ. Section 5's
  "A count is said by its side beside its slid counts" holds only where the way out does not depend on the member. WHAT IS WRITTEN FOR IT, ON EVERY
  ROW: (1) a column `the_way_out_depends_on_the_member_laid` that names the cases that hold on the row, each by its number, empty where none does:
  1, a form of the count under a way out made with its own turning; 2, a member known at a later tick, read from that tick; 3, a member of the first
  going back under what came after it; 4, a member made from the way out's own columns (life at the quote and M5's reading under a way made of bq;
  the exit state at the next tick under x1; which came first and M4's word under b1; `back_in_is` under b2); 5, weaker, a next call read from the
  origin. A sixth holds a little everywhere and is said in the receipt (a member is empty on a line that is no start). (2) THE SECOND SLIDE (the
  reviewer's proposal, taken): the same slide made AMONG THE LINES THAT CAN BE READ under the row's way out (left out: no start, the count not with
  the trade, closed by the end of the later tick's own event, that tick never came), in its own columns `slid_among_the_readable`,
  `slides_made_among_the_readable`, `side_among_the_readable_...`, with `lines_of_the_lay_that_can_be_read`. Where every line of the lay can be
  read it IS the first slide: `slid_among_the_readable` is then stored EMPTY and the other columns repeat the first slide's. WHAT IS FAIR WHERE: for
  cases 2 and 3 and a TENTH of the count in case 1, the second slide; for the count's SIGN in case 1 no slide (every readable line is in the group
  "above zero"): the same line under two ways out (M3's rows) and the count's groups under the ten ways out; for case 4 none: the member under the
  OTHER ways out.

THE REVIEWER'S NOTES, TAKEN: `slides_made` is said in the receipt (two slides of one shift are both counted in a lay under 21 lines); S10 is named
in the receipt as read from A, with the ways out it is read under; on the CALLS the sizes of the best quote with the best 2 and 3 levels, and the
two turns, are claim sets of THE FLIP ALONE; the receipt says that in A the first second's lines still stand among the other lines' groups; THE
TRADE DAY'S OWN NET WAY is in the receipt (its last stored print against its first: {NET}; it is in no count and no group); the next call's standings are claim sets of S8, so they are laid under "less x1" too; the receipt says a line whose guard or exit state
never closed is in no line-by-line comparison; the receipt says `known` is when a member's VALUE is known and that its third and tenth are known
only at the trade day's end. THE CHECK: a new test builds the whole list of lays of A, B and C from the receipt's members, stacks and claim sets
and holds it against the files (none missing, none more, and each lay's groups hold every line it is laid on); the three tables' sha256 are held
in the fixture, before any count is read; a latent fault of the check is mended (a stack whose own name holds a comma was looked up by half its
name when its profile was sampled).

SHOWN TO FAIL FIRST. The check's new rules were held against the UNMENDED program's output of 2023-10-02 (Markets `8e172b0`, run once more for
this): its own list named 15 members of the starts laid by sign that are to be laid by third (12 standings and the three numbers) and the 2
standings of the calls; and under x3q, bq and b1 read from the first going back its rule set 559, 523 and 70 more lines apart than the unmended
program had (the reviewer's own figures for that trade day). That output is deleted; the record of the comparison is kept
(`scratch-kept-s47-20261226/main-session/checks-and-runs/red-20231002.txt`). Those three figures are counts of lines set apart, a word of what
came; no other count of a result was printed or read in making the mends.

THE RUNS AFTER THE MENDS (the program, then its whole check with the folder the program wrote; each under both locks):
- the program: {three(lambda d: f"{R[d][1]:.0f} s, {n(R[d][2])} MB")}; rows of the first lays on the starts {three(lambda d: n(R[d][0]["starts"]["rows_of_the_first_lays"]))},
  on the calls {three(lambda d: n(R[d][0]["calls"]["rows_of_the_first_lays"]))} (before the mends: 873,164 and 506,084 on 2023-10-02).
- the check, 6 tests, 6 passed on each: {three(lambda d: f"{C[d][0]:.0f} s, {n(C[d][1])} MB")}; lays wanted and found, each with every line, on the starts
  {three(lambda d: n(int(C[d][2]["starts"])))}, on the calls {three(lambda d: n(int(C[d][2]["calls"])))}.
THE PROGRAM NOW STANDS OVER 4,000 MB at its highest (the second slide's columns are held in memory with the first's while a cell is written), so it
and its check take BOTH locks.

WHERE IT STANDS: the mends are PROPOSED. ONE reviewer's read of them comes next (run 1060); the counts are placed in `afterwards/swing-fitting/`
after it, with their own lines in READ-FIRST, and are read only then.
"""
p = Path("/home/user/markets-data/tasks/family-research-20261022/research-union-current/the-fitting-s46/THE_OPTIONS_OF_THE_FITTING_SAID_EXACTLY_20261226.md")
s = p.read_text()
assert "## FIFTH NOTE" not in s and s.endswith("\n")
p.write_text(s + note)
print(note[-1900:])
