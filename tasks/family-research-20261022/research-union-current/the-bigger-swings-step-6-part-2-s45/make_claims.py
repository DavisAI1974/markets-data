"""The claim files of step 6, part 2 (forty-fifth session), THIRD WRITING, after reviewer run 1048's read, the architect's addendum 1 and reviewer run 1049's read of the mend:
written before any joined result exists. Each quote is looked up in its file and must stand, whole, on one line; the line number is taken
from the file. The first writing is markets-data 5764f94a (thirteen files), the second 92b4630e (fourteen); these replace them (fourteen).
FOURTH WRITING (2026-12-26, for the registration on his word "And commit the 14", after the join table was made): the third is markets-data 1d5d019a; changed here are only
the sentence of H2 on a print at a repeated price (reviewer run 1052's must), the sentence that says when the claims were registered, and the line numbers of the grounds."""
import json, os, sys, glob
D = "/home/user/markets-data"
U = "tasks/family-research-20261022/research-union-current"
OUT = f"{D}/{U}/the-bigger-swings-step-6-part-2-s45/claim-files"
PAGE = f"{U}/the-bigger-swings-step-6-part-2-s45/THE_OPTIONS_OF_STEP_6_PART_2_20261226.md"
PAGE_COMMIT, PAGE_SHA = sys.argv[1], sys.argv[2]
ONE = f"{U}/ALL_RESEARCH_IN_ONE_PLACE.md"
DEC = f"{U}/root-redesign-20261116/ROOT_GAMEPLAN_DECISIONS.md"
GAME = f"{U}/GAMEPLAN_THE_BIGGER_SWINGS_20261226.md"
ARCH = f"{U}/architect-options-20261226/ARCHITECT_OPTIONS_BIGGER_SWINGS_AND_WHOLE_DAY_RUN.md"
ADD = f"{U}/architect-options-20261226/ARCHITECT_OPTIONS_ADDENDUM_1.md"
_files = {}
def cite(path, quote, said_by):
    lines = _files.setdefault(path, open(f"{D}/{path}", encoding="utf-8").read().split("\n"))
    hits = [i + 1 for i, l in enumerate(lines) if quote in l]
    assert len(quote.split()) >= 6, quote
    assert hits, f"quote not on one line of {path}: {quote!r}"
    return dict(kind="cited", repo="markets-data", path=path, line_start=hits[0], line_end=hits[0], quote=quote, said_by=said_by)

CELLS = "in each of the six cells (each research trade day and each way its own)"
EACH = "for each start and bail level its own (S1; S2; S3 under the low; S3 under the higher low; S4), the kinds never added together"
GROUPS = ("(a result at the own-side quote is above its place at the origin, unchanged, below, open at the end of the trade day, or without a quote: the "
          "unchanged, the open and those without a quote are written beside and counted as neither above nor below)")
SCOPE = ("the natural gas tape, the research trade days 2023-10-02, 2023-10-03 and 2023-10-17, each trade day and each way its own (six cells), each kind of "
         "start and bail level its own; a sell at a high is the same trade turned over; gross; PROVISIONAL; the option is offered to the deciders, paper "
         "trading is where it is tested, and no count of its record is a gate")
JOIN = ("the join table of step 6, part 2 (afterwards/swing-trades/ of each research trade day's daily files, made after this claim was committed), each "
        "distinct start its own line, each way out's first close found as if no other existed, read cell by cell and start by start with no total across "
        "cells or kinds; then the laid lines of a paper run (on Greg's go)")
RIDES = ("the record of the holds and the ride exit of step 6, part 2 (section 6 of the page): the stored table of step 4 (afterwards/swing-rides/) joined to "
         "step 3's line of the same print for the two lines' sides, once for each swing and print, counted by a checked program after this claim was "
         "committed, read cell by cell; beside it the first look's own unit (swings of 5 steps or more, each print once for the swing whose low is nearest). "
         "THE RECORD HOLDS the prints at a new price (a price other than the print before) inside a swing's life (from its low to the print before the low "
         "breaks); it is a record of rides, not of trades")
KNOWN = dict(observation="the option names a column known only afterwards, or speaks at a tick from a value received after it (a check of the program, not of the market)",
             record="the join table's check on the real tape (the table made again on the tape cut at an exchange event's end) and the known-at table tools/kgraph/known_at.py")
NOT_SEEN = ("NOT seen by anyone when this claim was committed: what came of a trade, in steps at the settled quote, once a way out when right is joined to a bail on "
            "these starts; no such table exists and no paper outcome of this option exists. (Entry PT-01 (e) holds laid lines of OTHER kinds of start beside every "
            "exit, the exit state among them, on one half hour of 2023-10-02: an exit with none of these bails.) The architect looked at all three research trade "
            "days for his first page and for addendum 1 before anything was registered. REGISTERED IN THE REAL GRAPH ON GREG'S WORD OF 2026-12-26 (\"And commit the 14\") AFTER the join table had been made, placed on the daily files and entered as entry BS-07 of the one research file, which the proposer has read: the text of this claim is that of markets-data 1d5d019a, committed before that table existed, and nothing in it was changed afterwards but the line numbers of its grounds, this sentence and, in the claim of the hold H2 alone, one sentence on where a hold at a print at a repeated price is counted.")
NET = "it is the trade day's own net way: the trades against it do not go on and the trades with it do, whatever this option reads"
GAP = ("what reads as price going on is the print crossing the gap (a low prints at the bid and a rise at the ask) with the quote unmoved: "
       "nothing stood at the settled quote")
CLOCK = ("the clock: later in the trade day price goes less far, so a start's record follows the time of the trade day and not what the start reads; and the "
         "tape's speed (the architect's addendum 1, C6): on a slow tape the two lines move little and J1 speaks late, so the record follows how fast the tape was")
DIST = ("distance: a trade the exit state alone would close above its origin mostly stood further from its level, so any close at that level sorts the two "
        "groups by distance alone and not by what the bail reads")
SPEED = ("the tape's speed (the architect's addendum 1, C6): a line strongly against tends to come on a slow tape, and a slow stretch lasts longer by the "
         "clock; read in price steps or in prints the lean may not be there")
NESTED = "a print inside several swings is counted in each, so a lean may be the few long swings counted many times"
BS06 = cite(ONE, "THE PRINT AND THE SETTLED QUOTE GIVE TWO DIFFERENT RECORDS OF THE SAME START", "the main session")
C = []
def claim(key, hypothesis, exact, mechanism, alternatives, falsifiers, seen, rests):
    C.append(dict(claim_key=f"bigger-swings:step6:{key}", hypothesis=hypothesis, exact_claim=exact, scope=SCOPE, mechanism=mechanism,
                  alternatives=alternatives, falsifiers=falsifiers + [KNOWN], artifact_repo="markets-data", artifact_path=PAGE,
                  code_commit=PAGE_COMMIT, artifact_sha256=PAGE_SHA,
                  data_manifest_hashes={"none": "no stored data file is read by the claim itself; the table that will hold its first record was not made when the claim was committed"},
                  outcome_visibility=dict(outcome_seen=True, what=seen + " " + NOT_SEEN), inference=False, rests_on=rests,
                  proposer="the main session, forty-fifth session"))

# ---------------- the starts: the way out named is J1 (his rule or the exit state, whichever speaks first); X3P's record is written beside, not part of the claim
SEEN_START = ("Seen on the three research trade days before this claim was written (entry BS-06 and the architect's tables): how far price went from this start "
              "before a bail, from print to print and at the settled quote, at every distance read (1, 2, 5, 10 and 20 steps), by lows and counted once for "
              "each distinct start, beside a price with no lean, on all six cells")
claim("start:at_the_low",
      "A first print at a new lower price that the buyers resting at that price absorb is where a swing up can begin, and a trade bought there is in as low as it can be.",
      "The start S1 of the page says up at a low; the trade begins at its origin with its bail level at the low's price. UNDER J1 (his rule or the exit state, whichever "
      f"speaks first), {CELLS}: of the starts whose level still stood at the origin, a larger part of those with the larger size ON THE OWN SIDE at the best quote AT THE "
      "ORIGIN are closed with the own-side quote above its place at the origin than of those with the larger size on the other side (equal sizes are a third group, "
      "written beside). The starts whose level was gone, or that had no own-side level at the print, are NOT in this claim: their own-side quote already stands below "
      f"the low at the origin; their record is written beside. {GROUPS}",
      "A low prints when a sell takes the bid. Where the bid at that price still stands after the whole exchange event, the buyers resting there were larger than what was "
      "sold into them: the selling was absorbed. The larger size at the best quote goes with the quote's next change its way (entry D-01), so where the own side is "
      "also the larger at the origin the first change of the quote is more often the trade's way, and a trade whose first change is its way is further from its "
      "level when a way out speaks.",
      [GAP, NET, CLOCK,
       "the size at the best quote speaks of the quote's very next change only, which is over long before J1 closes: any difference at the close is that one step carried along, not the low"],
      [dict(observation="in a cell, under J1, of the starts whose level still stood at the origin, the part closed with the own-side quote above its place at the origin is no "
                        "larger for those with the larger size on the own side at the origin than for those with the larger size on the other side", record=JOIN)],
      SEEN_START + ", by the level's word and (entry BS-06 (4)) by the size at the best quote read on the low's own row.",
      [cite(DEC, "We don't need to leave room for the bail. We want to get in as low or high as possible.", "Greg"), BS06,
       cite(ONE, "THE LARGER SIZE AT THE BEST QUOTE AND THE QUOTE'S NEXT CHANGE, ABOUT TWO TO ONE", "the main session")])
claim("start:above",
      "A low that has held one trade (a buyer has paid above it before it broke) is a level that was defended once, and a trade started at that print stands on it.",
      "The start S2 of the page says up at the first print above a low, before the low broke; the trade begins at that print's origin with its bail level at the low's "
      f"price. UNDER J1 (his rule or the exit state, whichever speaks first), {CELLS}, more of these starts are closed with the own-side quote above its place at the "
      f"origin than below it. {GROUPS}",
      "The first print above the low is a buyer taking the ask while the low still stands: the selling that made the low did not carry on at once. The start gives up one "
      "print of price for that fact, and its bail keeps the low as the level whose break says the fact no longer holds.",
      ["the start is a print at the ask and the own-side quote at the origin is the bid, a step or more under it: 'above its place at the origin' then needs only the "
       "bid to tick up once, the tape's own one-step movement, with no market reason in it", NET, CLOCK,
       "about three lows in five give this start, so its record is the record of the lows that lasted one trade, not of anything the start adds"],
      [dict(observation="in a cell, under J1, the starts closed with the own-side quote above its place at the origin are no more than those closed below it", record=JOIN)],
      SEEN_START + "; at the settled quote more of these starts went one and two steps than a price with no lean gives on all six cells, from print to print fewer.",
      [BS06, cite(ONE, "THE STARTS THAT WAIT ARE GIVEN BY FEWER LOWS AND STAND FURTHER FROM THE LOW", "the main session"),
       cite(DEC, "It's totally fine to get in a little after.", "Greg")])
claim("start:higher",
      "A higher low is the first fact on the tape that buyers came back above the low before price went on: the dip was bought before it reached the low.",
      "The start S3 of the page says up at the print that goes above the first rise after a dip that stayed above the low, before the low broke; the trade begins at "
      "that print's origin, once with its bail level under the first low and once with it under the higher low, each its own trade. IT IS TWO CLAIMS, ONE FOR EACH BAIL "
      f"LEVEL, AND EACH CAN BE SHOWN FALSE ALONE: under J1 (his rule or the exit state, whichever speaks first), {CELLS}, counted once for each distinct start, more of "
      f"these starts are closed with the own-side quote above its place at the origin than below it. {GROUPS}",
      "After the low, price rose, came back and stopped short of the low, then went above its first rise: buyers met the dip above the low, so more than the one resting "
      "level stands behind the turn. The bail under the first low leaves room for a second dip; the bail under the higher low is the nearer level whose break says the "
      "buyers who met the dip are gone.",
      ["only about one low in five ever gives this start before it breaks, so its record is the record of the lows that had already gone on, seen late (it is judged on its survivors)",
       NET, CLOCK, "the start is a print at the ask above the first rise: its own-side quote at the origin can stand a step or more under it, so 'above' needs little"],
      [dict(observation="in a cell, under J1, for EITHER of the two bail levels, counted once for each distinct start, the starts closed with the own-side quote above its "
                        "place at the origin are no more than those closed below it (that bail level's claim is then shown false, the other stands or falls on its own)",
            record=JOIN)],
      SEEN_START + ", for both bail levels.",
      [BS06, cite(ONE, "THE STARTS THAT WAIT ARE GIVEN BY FEWER LOWS AND STAND FURTHER FROM THE LOW", "the main session"),
       cite(ARCH, "price rose, dipped, stayed above the low, then printed above its first rise", "the architect")])
claim("start:back",
      "A low that broke and was bought back to its own price found no sellers to carry the break on: the deepest print of the stay below is the new valley.",
      "The start S4 of the page says up at the first print back at or above a low after its first break; the trade begins at that print's origin with its bail level at "
      f"the deepest print of the stay below. UNDER J1 (his rule or the exit state, whichever speaks first), {CELLS}, counted once for each distinct start, more of these "
      f"starts are closed with the own-side quote above its place at the origin than below it. {GROUPS}",
      "Price printed under the low and came back to it: the break was sold and then bought through, so those who sold the break hold a sale under where price now trades and the stay's "
      "deepest print is where the buyers were found. The dip itself sets the room: the bail is under that deepest print.",
      ["almost every low breaks later in the trade day and nearly every low gives this start, so it is close to every low taken later: its record is the tape's own two-way "
       "movement and no reading of a turn", NET, CLOCK,
       "the same print is often also the first print above a lower low with the same bail level (S2 of that low): its record is then S2's record under another name"],
      [dict(observation="in a cell, under J1, counted once for each distinct start, the starts closed with the own-side quote above its place at the origin are no more "
                        "than those closed below it", record=JOIN)],
      SEEN_START + ".",
      [BS06, cite(ONE, "ONE PRINT IS THE START OF MANY LOWS FOR THE STARTS `higher` AND `back`", "the main session"),
       cite(ARCH, "the bail goes under the deepest print of the dip, so the dip itself sets the room", "the architect")])

# ---------------- the bails: each read against the exit state alone (X1 as if no bail existed)
BS05 = cite(ONE, "ALMOST EVERY LOW IS BROKEN BEFORE THE TRADE DAY ENDS, OFTEN LONG AFTER PRICE HAD GONE THE TRADE'S WAY", "the main session")
TWO = ("Two groups of trades are set side by side, each trade sorted by what THE EXIT STATE ALONE (X1 as if no bail existed) comes to: those it closes with the "
       "own-side quote above its place at the origin, and those it closes below it (the unchanged, those it never closes and those without a quote are further "
       "groups, written beside).")
def tells(b): return (f"{TWO} {CELLS[0].upper() + CELLS[1:]} and {EACH}: {b} speaks before the exit state's own close on a SMALLER part of the first group than of the second.")
def tells_not(b): return (f"in a cell, for a start and bail level, {b} speaks before the exit state's own close on as large a part, or a larger part, of the trades the exit "
                          "state alone closes above the origin as of those it closes below it")
claim("bail:print_below_the_level",
      "A print under the level a trade was started on says the level is gone, and it says so more often on the trades that do not come to anything.",
      "The bail B1 of the page says close at the first print after the origin below the trade's bail level. " + tells("B1"),
      "The start stood on a level; a trade printing under it has taken what rested there. It is the nearest and soonest way out of the three that read prints and asks "
      "nothing of the two lines.",
      [DIST, "a print under the level is often one sell crossing a level that is refilled at once: the own-side quote never stood below the level, so the bail reads a print and not the book",
       "at a new price the bail is one step from the entry on most lines, so it closes every one-step dip: what it reads is the tape's one-step bounce, not a broken level"],
      [dict(observation=tells_not("B1"), record=JOIN)],
      "Seen on the three research trade days before this claim was written (entries BS-05 and BS-06): where this bail closes, how far price had gone before it and how "
      "far it went on after; that it mostly closes one step under the entry at a new price and on some lines two steps or more; and that it closes the lines that then "
      "went on as readily as the others.",
      [BS05, cite(GAME, "BAIL 1, the low breaks: price trades below the low. The tightest; the one most likely to be shaken out by a small dip.", "the main session, his rule of 2026-12-26")])
claim("bail:quote_below_the_level",
      "The level is gone for a trade when the own-side quote stands below it after a whole exchange event, not when one print crosses it.",
      "The bail BQ of the page says close at the first event's end, the origin included, where the own-side quote stands below the trade's bail level. THE STARTS WHOSE "
      "OWN-SIDE QUOTE ALREADY STOOD BELOW THE LEVEL AT THE ORIGIN have no life at the quote and are NOT in this claim (written beside). Of the others: " + TWO +
      f" {CELLS[0].upper() + CELLS[1:]} and {EACH}: BQ speaks before the exit state's own close on a smaller part of the FIRST group than the print bail B1 does.",
      "A print under the level can be one sell into a level that still stands or is refilled within the event; the settled own-side quote under the level says that after "
      "everything the event did no buyer rests at the level any more. It reads the book where the print bail reads the tape.",
      [DIST, "the quote bail can land deeper than the print bail (a first break can print two or more steps below the low and the quote settle lower still), so what it "
       "keeps of the first group it pays for on the second",
       "the starts in this claim are only those whose level still stood at the origin: a group already sorted by the level's word"],
      [dict(observation="in a cell, for a start and bail level, of the starts with a life at the quote, BQ speaks before the exit state's own close on as large a part, or a "
                        "larger part, of the trades the exit state alone closes above the origin as the print bail B1 does", record=JOIN)],
      "Seen on the three research trade days before this claim was written (entry BS-06): how far the own-side quote rose from the settled moment before this bail; where "
      "the bid still stood at a low when its event ended it was gone before it had risen a step more often than not, on all six cells.",
      [BS06, cite(ONE, "THE QUOTE BAIL (the first event's end, from the start's settled moment on, where the own-side quote stands below the level", "the main session")])
claim("bail:the_level_breaks_and_the_sellers_are_back",
      "A break of the level with the selling fading is a poke to be held through; a break with the sellers back in both lines is a break that goes on.",
      "The bail B2 of the page (his bail 2, the one that closes by his rule) says close at the first tick after the origin at which the print standing is below the "
      "trade's bail level while the 20-second line is against the trade and the 60-second dipole is not with it. " + tells("B2"),
      "Under the level with the 20-second line on the sellers' side and the dipole not come over, the last 20 and the last 60 seconds are both the sellers': the leader of "
      "the move into the low is still leading. A break while the 20-second line is with the trade is selling that no longer moves the flow.",
      [DIST, "the sellers are back at the break's own print on more than half of the lines, so this bail is the print bail on most trades and a wait on the rest that "
       "mostly ends at the same price or lower",
       "the side of the two lines at the break does not sort what came next (entry BS-05 (9)): the wait reads the lines' lag behind price, not the market", SPEED],
      [dict(observation=tells_not("B2"), record=JOIN)],
      "Seen on the three research trade days before this claim was written (entry BS-05): where this bail fires by the clock, that where it waited it mostly closed at "
      "bail 1's price or lower, that the side of the two lines at the break did not sort what came, and that where price then went on 5 steps or more bail 2 had "
      "mostly already fired (and had mostly fired where it went on 0 to 4 steps as well).",
      [BS05, cite(GAME, "BAIL 2, the low breaks AND the sellers are back: price below the low while the 20-second line is on the sellers' side and the dipole has not come over.", "the main session, his rule of 2026-12-26"),
       cite(DEC, "Go with your recommendations on all three", "Greg")])
claim("bail:a_second_lower_low",
      "A trade whose low broke, bounced and broke again has two lower lows against it: the backstop for when the lines never speak.",
      "The bail B3 of the page (his bail 3, the backstop) says close where, after the print bail, a print stood above the lowest print since the start and a later print "
      "stands below that lowest print. " + tells("B3"),
      "One break of the level can be a poke; a bounce that fails and a second, lower low is the tape itself making the lower lows of a move down. It reads price alone, so "
      "it speaks where the two lines never do. (From print to print it never closes less than two steps under the level: that follows from what it is and is no part "
      "of the claim.)",
      [DIST, "the bounce is of any size and a one-step bounce is the commonest: the second lower low is then the tape's one-step movement twice, not a failed bounce",
       "it always comes after the print bail, so it closes fewer trades of BOTH groups than the print bail does: that alone says nothing of what it reads"],
      [dict(observation=tells_not("B3"), record=JOIN)],
      "Seen on the three research trade days before this claim was written (entry BS-05): where this bail fires, that it never closes less than 2 steps against, and that "
      "where price then went on it had mostly not fired.",
      [BS05, cite(GAME, "BAIL 3, a second lower low: price broke the low, bounced, and broke the new low too.", "the main session, his rule of 2026-12-26")])

# ---------------- the ride exit and the holds: their record is counted on the stored rides table, once for each swing and print
BS04 = cite(ONE, "WHILE BOTH LINES STILL STAND AGAINST THE RIDE IS SELDOM THE PEAK", "the main session")
THREE = ("Three things can follow such a print, each its own group: a new high of the ride came; the low broke first; neither by the trade day's end (written beside, "
         "counted as neither).")
IN_THE_RECORD = ("THE CLAIM IS ABOUT THE PRINTS OF THE RECORD: the prints at a new price inside a swing's life, EVERY such print below the ride's high so far (the higher "
                 "prints among them; the first look counted the lower prints only, and that count is written beside).")
claim("exit:ride_back_more_than_half_with_both_lines_against",
      "On a way back inside a ride, price nearer its valley than its high with both lines against the trade is the ride being over, not a dip inside it.",
      "The way out X2 of the page says close at a print below the trade's highest print, where that highest print stands above the valley, both lines are against the "
      f"trade and the print is nearer the valley than the highest print. {IN_THE_RECORD} Where it speaks at a print at the same price as the print before, or below the "
      f"valley, is on the trades' own lines and is NOT in this claim. {THREE} {CELLS[0].upper() + CELLS[1:]}, once for each swing and print: of the prints of the "
      "record at which it says close, those followed by a new high of the ride are FEWER than those where the low broke first.",
      "A dip inside a ride gives back the smaller part of the way up while the last 20 seconds stay the buyers'; once the sellers have both the 20 and the 60 seconds and "
      "price has given back more than half, the leader has changed and the high so far is the peak more often than not.",
      ["back more than half is nearer the low, so part of what it reads is the distance itself and not the market", NET, SPEED, NESTED,
       "the first look it comes from was a scratch count by distinct print on swings of 5 steps or more known only afterwards: on every swing, known at the tick, the lean may not be there"],
      [dict(observation="in a cell, once for each swing and print, of the prints of the record at which this way out says close, those followed by a new high of the ride are as many as, "
                        "or more than, those where the low broke first", record=RIDES)],
      "Seen on the three research trade days before this claim was written (entry BS-04, a first look by a scratch script on swings of 5 steps or more, each print once, not "
      "yet made again by a checked program; LOWER PRINTS ONLY): on a way back more than half with both lines against, a new high was still to come on 21 to 30 in 100, "
      "against 42 to 60 in 100 where both lines were with the ride.",
      [BS04, cite(ONE, "on a way back, both lines against the trade and price back more than half of the way up", "the main session")])
claim("exit:the_guard_moves_up",
      "A ride is a run of higher lows; the first print under the last dip's low is the ride's own flip, read from price alone.",
      "The way out X3 of the page keeps a guard that begins at the trade's bail level and moves up to each dip's lowest print once price prints above its highest print; "
      "the print form X3P closes at the first print below the guard, the quote form X3Q at the first event's end with the own-side quote below the guard. IT IS TWO "
      f"CLAIMS, ONE FOR EACH FORM, AND EACH CAN BE SHOWN FALSE ALONE: {CELLS} and {EACH}, of the trades the form closes AFTER THE GUARD HAS MOVED AT LEAST ONCE, more "
      f"are closed with the own-side quote above its place at the origin than below it. {GROUPS}",
      "While a ride goes on, each dip is bought above the dip before it. The guard is the last level at which buyers were found; a print under it is the first lower low, "
      "the same fact a bail reads at the start, carried up the ride. The bail and the way out when right are one sentence.",
      ["the guard moves on any dip and any new high, a one-step dip among them: it then closes on the tape's one-step movement near every high and takes a step or two from each ride",
       "a guard one dip under the high gives back the whole last leg before it closes: on the bigger swings the exit state or the ride exit closes nearer the peak",
       "a guard that has moved at least once stands on a trade that has already made a new high after a dip: the group is sorted by having gone on, so 'above' is what was chosen", NET],
      [dict(observation="in a cell, for a start and bail level, for EITHER form: of the trades it closes after the guard has moved at least once, those closed with the "
                        "own-side quote above its place at the origin are no more than those closed below it (that form's claim is then shown false)", record=JOIN)],
      "Nothing of this way out was counted by the main session on any trade day before this claim was written; the higher low it is built from was counted as a start "
      "(entry BS-06). The architect's page names it as his option C1; his tables were not read for it.",
      [cite(ARCH, "Each time price dips and then prints a new high, that dip's low becomes the guard. Trading below the guard closes.", "the architect"), BS06])
claim("hold:a_new_high_with_both_lines_against",
      "A new high of the ride made while both lines still stand against the trade is a young ride, not its peak.",
      "The hold H1 of the page says stay at a print above the trade's highest print at which both lines are against the trade. "
      f"{CELLS[0].upper() + CELLS[1:]}, once for each swing and print: of the new highs of a ride at which both lines are against it, a SMALLER part were the peak "
      "(the table's own peak: the last new high of that swing, and for a swing whose low never broke the furthest by the trade day's end; the count with those swings "
      "apart is written beside) than of the new highs at which both lines are with it.",
      "The two lines look back 20 and 60 seconds; at a new high with both still on the sellers' side the buying is newer than either line can show, so the ride has only "
      "begun. It is the hold state of H-03 and H-07 seen from price's own swings.",
      ["it is the ride's age under another name: early new highs are seldom the peak whatever the lines say", NET, SPEED, NESTED],
      [dict(observation="in a cell, once for each swing and print, the new highs of a ride at which both lines are against it were the peak on as large a part, or a larger "
                        "part, as the new highs at which both lines are with it", record=RIDES)],
      "Seen on the three research trade days before this claim was written (entry BS-04, a first look by a scratch script on swings of 5 steps or more, each print once, not "
      "yet made again by a checked program): THE VERY COMPARISON THIS CLAIM MAKES, on all six cells: a new high made with both lines against the ride was the peak in 0 to "
      "24 of 1,000, with both lines with the ride in 49 to 74 of 1,000.",
      [BS04, cite(ONE, "both lines against the ride: 11 of 495 (22), 7 of 486 (14), 9 of 603 (15)", "the main session")])
claim("hold:a_way_back_with_the_line_with_the_trade_and_back_half_or_less",
      "A way back that gives up half or less of the way up while the last 20 seconds are still the buyers' is a dip inside the ride.",
      "The hold H2 of the page says stay at a print below the trade's highest print, where that highest print stands above the valley, the 20-second line is with the "
      f"trade and the print is no nearer the valley than the highest print. {IN_THE_RECORD} Where it speaks at a print at the same price as the print before is NOT in "
      "this claim and is counted NOWHERE yet: the join table holds no column of a hold (this sentence was corrected on 2026-12-26 after reviewer run 1052 read the "
      "built program: as first committed it said such a print \"is on the trades' own lines\", which is not so). "
      f"{THREE} {CELLS[0].upper() + CELLS[1:]}, once for each swing and print: of the prints of the record at "
      "which it says stay, those followed by a new high of the ride are MORE than those where the low broke first.",
      "A dip that the buyers of the last 20 seconds still lead, and that has given back the smaller part of the way up, is profit being taken inside a move that still has its leader.",
      ["half or less of the way up is far from the low, so part of what it reads is the distance itself: a new high is nearer than the valley", NET, SPEED, NESTED],
      [dict(observation="in a cell, once for each swing and print, of the prints of the record at which this hold says stay, those followed by a new high of the ride are no more than "
                        "those where the low broke first", record=RIDES)],
      "Seen on the three research trade days before this claim was written (entry BS-04, a first look by a scratch script on swings of 5 steps or more, each print once, not "
      "yet made again by a checked program; LOWER PRINTS ONLY): on a way back half or less, a new high was still to come on 58 to 81 in 100 in every one of the 24 stacked cells; this "
      "hold's own state (the 20-second line with, back half or less, whatever the dipole) was not printed as a cell of its own.",
      [BS04, cite(ONE, "ON THE WAY BACK, A NEW HIGH IS STILL TO COME MORE OFTEN WHERE THE 20-SECOND LINE IS STILL WITH THE", "the main session")])

# ---------------- the joined ways out
claim("joined:his_rule_or_the_exit_state",
      "His rule and the exit state read the same two lines from two sides, so joined they leave a trade under its level open only while the 20-second line is not against "
      "it, with bail 3 behind.",
      "The joined way out J1 of the page closes a trade at whichever of bail 2, bail 3 and the exit state (X1) speaks first; bail 2 and the exit state can never speak at "
      f"one tick. {CELLS[0].upper() + CELLS[1:]} and {EACH}: of the trades J1 closes BY THE EXIT STATE, more are closed with the own-side quote above its place at the "
      f"origin than below it. {GROUPS}",
      "Bail 2 speaks only while the dipole is not with the trade and the exit state only while it is, each with the 20-second line against: between them every state with "
      "the 20-second line against is covered, and bail 3 covers a second lower low while the 20-second line is not against. The exit state alone never speaks when the "
      "dipole never comes over to the trade (the short run left 82 of the rules' own buys open); his rule alone closes a trade that went on only when its low breaks, "
      "long after the peak.",
      ["the exit state is only a modest lean against the quote's next change (entry X-04), so the trades it closes are closed where the lines' own lag puts them, near the origin either way",
       "almost every trade's close then comes from bail 2 at the break's own print, so the joined way out is the print bail under another name on most trades",
       "a trade the exit state closes is one the dipole came over to, that is one that had already gone its way for the better part of 60 seconds: the group is sorted by having gone on", NET, SPEED],
      [dict(observation="in a cell, for a start and bail level, the trades J1 closes by the exit state that are closed with the own-side quote above its place at the origin "
                        "are no more than those closed below it", record=JOIN)],
      "Seen before this claim was written: the exit state on the stored program's trades (entry X-04) and on one half hour of paper trades (entry PT-01); bail 2 and bail 3 "
      "on the three research trade days (entry BS-05). The two joined on one trade's line have been counted by no one.",
      [cite(ONE, "THE EXIT STATE: THE LINE BACK AGAINST THE TRADE ONCE THE DIPOLE IS WITH IT", "the main session"), BS05,
       cite(ONE, "THE EXIT STATE ALONE IS NOT A WAY OUT OF A TRADE THE DIPOLE NEVER COMES WITH", "the main session"),
       cite(DEC, "Go with your recommendations on all three", "Greg")])
claim("joined:the_handover",
      "A trade has two lives: before the dipole has come over only a break of its level with the sellers back says it will not go on; once the dipole has come over, "
      "only the 20-second line turning back against it says the move is over.",
      "The joined way out J2 of the page (the architect's C2) closes by bail 2, with bail 3 behind it, until the first tick at or after the origin at which the dipole is "
      "with the trade, and from that tick on by the exit state only. It differs from J1 only on the trades J1 closes by a bail AT OR AFTER the tick the dipole came "
      "over (bail 3 can speak at that very tick; bail 2 cannot). "
      f"{CELLS[0].upper() + CELLS[1:]} and {EACH}: on those trades, J2's close stands with the own-side quote ABOVE J1's close on more trades than below it (those J2 "
      "leaves open at the end of the trade day, the unchanged and those without a quote are written beside and counted as neither).",
      "Once the last 60 seconds have been the buyers', the trade has been carried by a move of its own; a later break of the old level with the dipole fallen back is then "
      "more often a dip inside that move than its end, and the line turning against with the dipole with it is the reading that the move is over.",
      ["after the dipole has come over and fallen back, the exit state needs it to come over AGAIN before it can speak: J2 then waits on a line that may never come back, and holds a trade down a break that goes on",
       "the trades on which the two differ are few and are all trades that broke their level after going on: what J2 gains or gives up there is the size of that one break", NET, SPEED],
      [dict(observation="in a cell, for a start and bail level, on the trades J1 closes by a bail at or after the tick the dipole came over, J2's close stands with the own-side quote "
                        "above J1's close on no more trades than below it", record=JOIN)],
      "Seen before this claim was written: the exit state (entries X-04 and PT-01) and bail 2 and bail 3 (entry BS-05), each alone. The handover has been counted by no one; "
      "the architect's page names it as his option C2 and gives no count of it in the lines read.",
      [cite(ARCH, "Until the dipole has come over, bail 2 with bail 3 behind it. Once it has, the exit state", "the architect"),
       cite(ONE, "THE EXIT STATE: THE LINE BACK AGAINST THE TRADE ONCE THE DIPOLE IS WITH IT", "the main session"), BS05])

os.makedirs(OUT, exist_ok=True)
for old in glob.glob(f"{OUT}/*.json"):
    os.remove(old)
keys = set()
for c in C:
    assert c["claim_key"] not in keys; keys.add(c["claim_key"])
    name = c["claim_key"].split("step6:")[1].replace(":", "_") + ".json"
    open(f"{OUT}/{name}", "w", encoding="utf-8").write(json.dumps(c, indent=1, ensure_ascii=False) + "\n")
    print(name, "grounds:", [(g["path"].split("/")[-1][:24], g["line_start"]) for g in c["rests_on"]])
print(len(C), "claim files")
