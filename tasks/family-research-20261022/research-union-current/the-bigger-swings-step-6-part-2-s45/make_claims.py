"""The claim files of step 6, part 2 (forty-fifth session): written before any joined result exists.
Each quote is looked up in its file and must stand, whole, on one line; the line number is taken from the file."""
import json, os, re, subprocess, sys
D = "/home/user/markets-data"
U = "tasks/family-research-20261022/research-union-current"
OUT = f"{D}/{U}/the-bigger-swings-step-6-part-2-s45/claim-files"
PAGE = f"{U}/the-bigger-swings-step-6-part-2-s45/THE_OPTIONS_OF_STEP_6_PART_2_20261226.md"
PAGE_COMMIT, PAGE_SHA = sys.argv[1], sys.argv[2]
ONE = f"{U}/ALL_RESEARCH_IN_ONE_PLACE.md"
DEC = f"{U}/root-redesign-20261116/ROOT_GAMEPLAN_DECISIONS.md"
GAME = f"{U}/GAMEPLAN_THE_BIGGER_SWINGS_20261226.md"
ARCH = f"{U}/architect-options-20261226/ARCHITECT_OPTIONS_BIGGER_SWINGS_AND_WHOLE_DAY_RUN.md"
_files = {}
def cite(path, quote, said_by):
    lines = _files.setdefault(path, open(f"{D}/{path}", encoding="utf-8").read().split("\n"))
    hits = [i + 1 for i, l in enumerate(lines) if quote in l]
    assert len(quote.split()) >= 6, quote
    assert hits, f"quote not on one line of {path}: {quote!r}"
    return dict(kind="cited", repo="markets-data", path=path, line_start=hits[0], line_end=hits[0], quote=quote, said_by=said_by)

SCOPE = ("the natural gas tape, the research trade days 2023-10-02, 2023-10-03 and 2023-10-17, each trade day and each way its own (six cells); a sell at a high is "
         "the same trade turned over; gross; PROVISIONAL; the option is offered to the deciders, paper trading is where it is tested, and no count of its "
         "record is a gate")
JOIN = ("the join table of step 6, part 2 (afterwards/swing-trades/ of each research trade day's daily files, made after this claim was committed), each "
        "distinct start its own line, read cell by cell with no total across cells; then the laid lines of a paper run (on Greg's go)")
KNOWN = dict(observation="the option names a column known only afterwards, or speaks at a place on the tape from a value received after it",
             record="the join table's check on the real tape (the table made again on the tape cut at an exchange event's end) and the known-at table tools/kgraph/known_at.py")
NOT_SEEN = ("NOT seen by anyone when this claim was committed: what a trade made, in steps at the settled quote, once a way out when right is joined to a bail; "
            "no such table exists and no paper outcome of this option exists.")
NET = "it is the trade day's own net way: the trades against it do not go on and the trades with it do, whatever this option reads"
GAP = ("what reads as price going on is the print crossing the gap (a low prints at the bid and a rise at the ask) with the quote unmoved: "
       "nothing stood at the settled quote")
BS06 = cite(ONE, "THE PRINT AND THE SETTLED QUOTE GIVE TWO DIFFERENT RECORDS OF THE SAME START", "the main session")
C = []
def claim(key, hypothesis, exact, mechanism, alternatives, falsifiers, seen, rests):
    C.append(dict(claim_key=f"bigger-swings:step6:{key}", hypothesis=hypothesis, exact_claim=exact, scope=SCOPE, mechanism=mechanism,
                  alternatives=alternatives, falsifiers=falsifiers + [KNOWN], artifact_repo="markets-data", artifact_path=PAGE,
                  code_commit=PAGE_COMMIT, artifact_sha256=PAGE_SHA,
                  data_manifest_hashes={"none": "no stored data file is read by the claim itself; the join table that will hold its first record was not made when the claim was committed"},
                  outcome_visibility=dict(outcome_seen=True, what=seen + " " + NOT_SEEN), inference=False, rests_on=rests,
                  proposer="the main session, forty-fifth session"))

# ---- the starts
claim("start:at_the_low",
      "A first print at a new lower price that the buyers resting at that price absorb is where a swing up can begin, and a trade bought there is in as low as it can be.",
      "The start S1 of the options page says up at a low (a first print at a price below the print before it); the trade begins at its origin (the last row of that print's own "
      "exchange event) with its bail level at the low's price. Joined to a way out when right, in each of the six cells more of the starts whose level still stood at the origin "
      "with the larger size at the best quote under the low are closed with the own-side quote above its place at the origin than of the starts whose level was gone.",
      "A low prints when a sell takes the bid. Where the bid at that price still stands after the whole exchange event, the buyers resting there were larger than what was sold "
      "into them: the selling was absorbed, and the larger size at the best quote goes with the quote's next change its way (entry D-01). Where the level is gone, the selling "
      "went through everything that rested there and nothing stood behind the start.",
      [GAP, NET, "the clock: later in the trade day price goes less far, so a start's record follows the time of the trade day and not what stood at the low"],
      [dict(observation="in a cell, under his rule or the exit state (J1) and under the guard that moves up (X3) alike, the starts whose level still stood with the larger size "
                        "under the low are closed with the own-side quote above its place at the origin on no larger a part than the starts whose level was gone", record=JOIN)],
      "Seen on the three research trade days before this claim was written (entry BS-06 and the architect's tables): how far price went from this start before a bail, from print "
      "to print and at the settled quote, by the level's word and by the size under the low.",
      [cite(DEC, "We don't need to leave room for the bail. We want to get in as low or high as possible.", "Greg"), BS06,
       cite(ONE, "THE LARGER SIZE AT THE BEST QUOTE AND THE QUOTE'S NEXT CHANGE, ABOUT TWO TO ONE", "the main session")])
claim("start:above",
      "A low that has held one trade (a buyer has paid above it before it broke) is a level that was defended once, and a trade started at that print stands on it.",
      "The start S2 of the options page says up at the first print above a low, before the low broke; the trade begins at that print's origin with its bail level at the low's price. "
      "Joined to a way out when right, in each of the six cells the starts closed with the own-side quote above its place at the origin are more than those closed below it.",
      "The first print above the low is a buyer taking the ask while the low still stands: the selling that made the low did not carry on at once. The start gives up one "
      "print of price for that fact, and its bail keeps the low as the level whose break says the fact no longer holds.",
      ["the start is itself a print at the ask and the next print is as often at the bid: its print-to-print record reads low because of the gap and its settled-quote record "
       "reads high for the same reason turned over, with no market reason in either", NET,
       "about three lows in five give this start, so its record is the record of the lows that lasted one trade, not of anything the start adds"],
      [dict(observation="in a cell, under his rule or the exit state (J1) and under the guard that moves up (X3) alike, the starts closed with the own-side quote below its place at "
                        "the origin are as many as, or more than, those closed above it", record=JOIN)],
      "Seen on the three research trade days before this claim was written (entry BS-06 and the architect's tables): how far price went from this start before a bail; at the "
      "settled quote more of these starts went one and two steps than a price with no lean gives on all six cells, from print to print fewer.",
      [BS06, cite(ONE, "THE STARTS THAT WAIT ARE GIVEN BY FEWER LOWS AND STAND FURTHER FROM THE LOW", "the main session"),
       cite(DEC, "It's totally fine to get in a little after.", "Greg")])
claim("start:higher",
      "A higher low is the first fact on the tape that buyers came back above the low before price went on: the dip was bought before it reached the low.",
      "The start S3 of the options page says up at the print that goes above the first rise after a dip that stayed above the low; the trade begins at that print's origin, "
      "once with its bail level under the first low and once with it under the higher low, each its own trade. Joined to a way out when right, in each of the six cells the "
      "starts closed with the own-side quote above its place at the origin are more than those closed below it, for each of the two bail levels.",
      "After the low, price rose, came back and stopped short of the low, then went above its first rise: buyers met the dip above the low, so more than the one resting "
      "level stands behind the turn. The bail under the first low leaves room for a second dip; the bail under the higher low is the nearer level whose break says the buyers "
      "who met the dip are gone.",
      ["only about one low in five ever gives this start before it breaks, so its record is the record of the lows that had already gone on, seen late (it is judged on its survivors)",
       NET, "one print is the start of up to 22 lows, so a record by lows counts one moment many times: any lean by lows is the few busy moments"],
      [dict(observation="in a cell, counted once for each distinct start, under his rule or the exit state (J1) and under the guard that moves up (X3) alike, the starts closed with "
                        "the own-side quote below its place at the origin are as many as, or more than, those closed above it, for both bail levels", record=JOIN)],
      "Seen on the three research trade days before this claim was written (entry BS-06 and the architect's tables): how far price went from this start before a bail, for both "
      "bail levels, by lows and counted once for each distinct start.",
      [BS06, cite(ONE, "THE STARTS THAT WAIT ARE GIVEN BY FEWER LOWS AND STAND FURTHER FROM THE LOW", "the main session"),
       cite(ARCH, "price rose, dipped, stayed above the low, then printed above its first rise", "the architect")])
claim("start:back",
      "A low that broke and was bought back to its own price found no sellers to carry the break on: the deepest print of the stay below is the new valley.",
      "The start S4 of the options page says up at the print back at or above a low that had broken; the trade begins at that print's origin with its bail level at the deepest "
      "print of the stay below. Joined to a way out when right, in each of the six cells, counted once for each distinct start, the starts closed with the own-side quote above "
      "its place at the origin are more than those closed below it.",
      "Price printed under the low and came back to it: the break was sold and then bought through, so those who sold the break stand wrong-sided at the low and the stay's "
      "deepest print is where the buyers were found. The dip itself sets the room: the bail is under that deepest print.",
      ["almost every low breaks later in the trade day and nearly every low gives this start, so it is close to every low taken later: its record is the tape's own two-way "
       "movement and no reading of a turn", NET,
       "one print is the start of up to 34 lows, so a record by lows counts one moment many times"],
      [dict(observation="in a cell, counted once for each distinct start, under his rule or the exit state (J1) and under the guard that moves up (X3) alike, the starts closed with "
                        "the own-side quote below its place at the origin are as many as, or more than, those closed above it", record=JOIN)],
      "Seen on the three research trade days before this claim was written (entry BS-06 and the architect's tables): how far price went from this start before a bail, by lows "
      "and counted once; at twenty steps the two cells against the trade day's own net way stand under a price with no lean.",
      [BS06, cite(ONE, "ONE PRINT IS THE START OF MANY LOWS FOR THE STARTS `higher` AND `back`", "the main session"),
       cite(ARCH, "the bail goes under the deepest print of the dip, so the dip itself sets the room", "the architect")])

# ---- the bails
BS05 = cite(ONE, "ALMOST EVERY LOW IS BROKEN BEFORE THE TRADE DAY ENDS, OFTEN LONG AFTER PRICE HAD GONE THE TRADE'S WAY", "the main session")
TELLS = ("on the trades a way out when right would have closed with the own-side quote above its place at the origin had no bail closed them, this bail closes as large a part "
         "as on the trades it would have closed below it (in a cell, with the exit state X1 as the way out when right): it does not tell the wrong trade from the dip inside the ride")
claim("bail:print_below_the_level",
      "A print under the level a trade was started on says the level is gone; closed there, a trade is closed at the least distance against.",
      "The bail B1 of the options page says close at the first print after the start below the trade's bail level. Joined to a way out when right it is the earliest of the four "
      "bails to close on every trade, it closes a trade started at a new price one step against, and it closes the trades that then went on as readily as the others.",
      "The start stood on a level; a trade printing under it has taken what rested there. It is the nearest and soonest way out when wrong and asks nothing of the two lines.",
      ["a print under the level is often one sell crossing a level that is refilled at once: the own-side quote never stood below the level, so the bail reads a print and not the book",
       "at a new price the bail is one step from the entry, so it closes every one-step dip: what it reads is the tape's one-step bounce, not a broken level"],
      [dict(observation="in a cell, a trade is closed by another of the four bails at a place on the tape before this one", record=JOIN),
       dict(observation="in a cell, this bail closes a smaller part of the trades that a way out when right would have closed above the origin than of those it would have closed "
                        "below it, by the same margin as his bail 2 does: it tells them apart as well as the bail that waits for the lines", record=JOIN)],
      "Seen on the three research trade days before this claim was written (entries BS-05 and BS-06): where this bail closes, how far price had gone before it and how far it went on after.",
      [BS05, cite(GAME, "BAIL 1, the low breaks: price trades below the low. The tightest; the one most likely to be shaken out by a small dip.", "the main session, his rule of 2026-12-26")])
claim("bail:quote_below_the_level",
      "The level is gone for a trade when the own-side quote stands below it after a whole exchange event, not when one print crosses it.",
      "The bail BQ of the options page says close at the first event's end, from the origin on, where the own-side quote stands below the trade's bail level; where the quote already "
      "stands below the level at the origin the trade has no life at the quote and is written as that. Joined to a way out when right, in each of the six cells it closes a smaller part "
      "of the trades that the way out when right would have closed above the origin than the print bail does.",
      "A print under the level can be one sell into a level that still stands or is refilled within the event; the settled own-side quote under the level says that after everything "
      "the event did no buyer rests at the level any more. It reads the book where the print bail reads the tape.",
      ["the quote bail can land deeper than the print bail (a first break can print two or more steps below the low and the quote settle lower still), so what it keeps of the good "
       "trades it pays for on the others", "where the level is already gone at the origin this bail fires at once, so its record holds only the lows whose level still stood: a group already sorted"],
      [dict(observation="in a cell, with the exit state X1 as the way out when right, this bail closes as large a part of the trades that would have been closed above the origin as the print bail does", record=JOIN)],
      "Seen on the three research trade days before this claim was written (entry BS-06): how far the own-side quote rose from the settled moment before this bail; where the bid "
      "still stood at a low when its event ended it was gone before it had risen a step more often than not, on all six cells.",
      [BS06, cite(ONE, "THE QUOTE BAIL (the first event's end, from the start's settled moment on, where the own-side quote stands below the level", "the main session")])
claim("bail:the_level_breaks_and_the_sellers_are_back",
      "A break of the level with the selling fading is a poke to be held; a break with the sellers back in both lines is the trade being wrong.",
      "The bail B2 of the options page (his bail 2, the one that closes by his rule) says close at the first place on the tape where the print standing is below the trade's bail level "
      "while the 20-second line is against the trade and the 60-second dipole is not with it. Joined to a way out when right (the exit state X1), in each of the six cells it closes a smaller "
      "part of the trades that the way out when right would have closed with the own-side quote above its place at the origin, had no bail closed them, than of the trades it would have closed below it.",
      "Under the level with the 20-second line on the sellers' side and the dipole not come over, the last 20 and the last 60 seconds are both the sellers': the leader of the move "
      "into the low is still leading. A break while the 20-second line is with the trade is selling that no longer moves the flow.",
      ["the sellers are back at the break's own print on more than half of the lines, so this bail is the print bail on most trades and a wait on the rest that mostly ends at the same price or lower",
       "the side of the two lines at the break does not sort what came next (entry BS-05 (9)): the wait reads the lines' lag behind price, not the market"],
      [dict(observation=TELLS, record=JOIN)],
      "Seen on the three research trade days before this claim was written (entry BS-05): where this bail fires, that where it waited it mostly closed at bail 1's price or lower, and "
      "that the side of the two lines at the break did not sort what came.",
      [BS05, cite(GAME, "BAIL 2, the low breaks AND the sellers are back: price below the low while the 20-second line is on the sellers' side and the dipole has not come over.", "the main session, his rule of 2026-12-26"),
       cite(DEC, "Go with your recommendations on all three", "Greg")])
claim("bail:a_second_lower_low",
      "A trade whose low broke, bounced and broke again has two lower lows against it: the backstop for when the lines never speak.",
      "The bail B3 of the options page (his bail 3, the backstop) says close where, after the print bail, a print stood above the lowest print so far and a later print stands below "
      "that lowest print. It never closes less than two steps against; joined to a way out when right, in each of the six cells it closes a smaller part of the trades that the way out "
      "when right would have closed above the origin than the print bail does.",
      "One break of the level can be a poke; a bounce that fails and a second, lower low is the tape itself making the lower lows of a move down. It reads price alone, so it "
      "speaks where the two lines never do.",
      ["the bounce is of any size and a one-step bounce is the commonest: the second lower low is then the tape's one-step movement twice, not a failed bounce",
       "it closes two steps or more against every time, so what it keeps of the good trades it pays for on the others"],
      [dict(observation="in a cell, with the exit state X1 as the way out when right, this bail closes as large a part of the trades that would have been closed above the origin as the print bail does", record=JOIN)],
      "Seen on the three research trade days before this claim was written (entry BS-05): where this bail fires, that it never closes less than 2 steps against, and that where price "
      "then went on it had mostly not fired.",
      [BS05, cite(GAME, "BAIL 3, a second lower low: price broke the low, bounced, and broke the new low too.", "the main session, his rule of 2026-12-26")])

# ---- the ways out when right, the holds
BS04 = cite(ONE, "WHILE BOTH LINES STILL STAND AGAINST THE RIDE IS SELDOM THE PEAK", "the main session")
claim("exit:ride_back_more_than_half_with_both_lines_against",
      "On a way back inside a ride, price nearer its valley than its high with both lines against the trade is the ride being over, not a dip inside it.",
      "The way out X2 of the options page says close at a print below the highest print since the start where both lines are against the trade and the print is nearer the trade's "
      "valley than that highest print. In each of the six cells, of the trades it closes, fewer made a new high of the ride afterwards (before a print below the valley) than did not.",
      "A dip inside a ride gives back the smaller part of the way up while the last 20 seconds stay the buyers'; once the sellers have both the 20 and the 60 seconds and price has "
      "given back more than half, the leader has changed and the high so far is the peak more often than not.",
      ["back more than half is nearer the low, so part of what it reads is the distance itself and not the market", NET,
       "the first look it comes from was a scratch count by distinct print on swings of 5 steps or more known only afterwards: on every start, known at the tick, the lean may not be there"],
      [dict(observation="in a cell, of the trades this way out closes, as many or more made a new high of the ride afterwards (before a print below the valley) as did not", record=JOIN)],
      "Seen on the three research trade days before this claim was written (entry BS-04, a first look by a scratch script, not yet made again by a checked program): on a way back "
      "more than half with both lines against, a new high was still to come on 21 to 30 in 100.",
      [BS04, cite(ONE, "on a way back, both lines against the trade and price back more than half of the way up", "the main session")])
claim("exit:the_guard_moves_up",
      "A ride is a run of higher lows; the first print under the last dip's low is the ride's own flip, read from price alone.",
      "The way out X3 of the options page keeps a guard that begins at the trade's bail level and moves up to each dip's lowest print once price prints above its highest print so far; "
      "a print below the guard closes (the print form) and an event's end with the own-side quote below the guard closes (the quote form). In each of the six cells the trades it "
      "closes after the guard has moved at least once are closed with the own-side quote above its place at the origin on the larger part.",
      "While a ride goes on, each dip is bought above the dip before it. The guard is the last level at which buyers were found; a print under it is the first lower low, the same "
      "fact a bail reads at the start, carried up the ride. The bail and the way out when right are one sentence.",
      ["the guard moves on any dip and any new high, a one-step dip among them: it then closes on the tape's one-step movement near every high and takes a step or two from each ride",
       "a guard one dip under the high gives back the whole last leg before it closes: on the bigger swings the exit state or the ride exit closes nearer the peak"],
      [dict(observation="in a cell, the trades this way out closes after the guard has moved at least once are closed with the own-side quote below its place at the origin as often as above it", record=JOIN)],
      "Nothing of this way out was counted on any trade day before this claim was written; the higher low it is built from was counted as a start (entry BS-06).",
      [cite(ARCH, "Each time price dips and then prints a new high, that dip's low becomes the guard. Trading below the guard closes.", "the architect"), BS06])
claim("hold:a_new_high_with_both_lines_against",
      "A new high of the ride made while both lines still stand against the trade is a young ride, not its peak.",
      "The hold H1 of the options page says stay at a print above the highest print since the start where both lines are against the trade. In each of the six cells, of the new highs "
      "at which it says stay, the ones that were the last high before a print below the valley are fewer than of the new highs made with both lines with the trade.",
      "The two lines look back 20 and 60 seconds; at a new high with both still on the sellers' side the buying is newer than either line can show, so the ride has only begun. "
      "It is the hold state of H-03 and H-07 seen from price's own swings.",
      ["it is the ride's age under another name: early new highs are seldom the peak whatever the lines say", NET],
      [dict(observation="in a cell, the new highs at which this hold says stay were the last high of their ride as large a part of the time as the new highs made with both lines with the trade", record=JOIN)],
      "Seen on the three research trade days before this claim was written (entry BS-04, a first look by a scratch script, not yet made again by a checked program): a new high made "
      "with both lines against the ride was the peak in 0 to 24 of 1,000.",
      [BS04, cite(ONE, "both lines against the ride: 11 of 495 (22), 7 of 486 (14), 9 of 603 (15)", "the main session")])
claim("hold:a_way_back_with_the_line_with_the_trade_and_back_half_or_less",
      "A way back that gives up half or less of the way up while the last 20 seconds are still the buyers' is a dip inside the ride.",
      "The hold H2 of the options page says stay at a print below the highest print so far where the 20-second line is with the trade and the print is no nearer the valley than "
      "that highest print. In each of the six cells, of the prints at which it says stay, more were followed by a new high of the ride (before a print below the valley) than were not.",
      "A dip that the buyers of the last 20 seconds still lead, and that has given back the smaller part of the way up, is profit being taken inside a move that still has its leader.",
      ["half or less of the way up is far from the low, so part of what it reads is the distance itself: a new high is nearer than the valley", NET],
      [dict(observation="in a cell, of the prints at which this hold says stay, as many or more were followed by a print below the valley before a new high of the ride as were followed by a new high", record=JOIN)],
      "Seen on the three research trade days before this claim was written (entry BS-04, a first look by a scratch script, not yet made again by a checked program): on a way back half "
      "or less, a new high was still to come on 58 to 81 in 100.",
      [BS04, cite(ONE, "ON THE WAY BACK, A NEW HIGH IS STILL TO COME MORE OFTEN WHERE THE 20-SECOND LINE IS STILL WITH THE", "the main session")])
claim("joined:his_rule_or_the_exit_state",
      "A trade has two lives: before the dipole has come over only a break of its level with the sellers back says it was wrong; once the dipole is with it, the 20-second line "
      "turning back against it says the move is over.",
      "The joined way out J1 of the options page closes a trade at whichever of bail 2, bail 3 and the exit state (X1) speaks first (bail 2 and the exit state can never speak at "
      "one tick: one needs the dipole not with the trade, the other needs it with). In each of the six cells and for each start, the trades it closes by the exit state are closed "
      "with the own-side quote above its place at the origin on the larger part, and no trade is left open to the trade day's end that a bail or the exit state could have closed.",
      "The exit state alone never speaks when the dipole never comes over to the trade (the short run left 82 of the rules' own buys open); his rule alone closes a trade that "
      "went right only when its low breaks, long after the peak. Each covers the part of a trade's life the other is silent in.",
      ["the exit state is only a modest lean against the quote's next change (entry X-04), so the trades it closes are closed where the lines' own lag puts them, near the origin either way",
       "almost every trade's close then comes from bail 2 at the break's own print, so the joined way out is the print bail under another name on most trades", NET],
      [dict(observation="in a cell, for a start, the trades this way out closes by the exit state are closed with the own-side quote below its place at the origin as often as above it", record=JOIN),
       dict(observation="in a cell, the trades closed by a bail before the dipole had ever come over to them would have been closed above the origin by the guard that moves up (X3) on as large a part "
                        "as the trades the exit state closed: the two lives are not two", record=JOIN)],
      "Seen before this claim was written: the exit state on the stored program's trades (entry X-04) and on one half hour of paper trades (entry PT-01); bail 2 and bail 3 on the "
      "three research trade days (entry BS-05). The two joined on one trade's line have been counted by no one.",
      [cite(ONE, "THE EXIT STATE: THE LINE BACK AGAINST THE TRADE ONCE THE DIPOLE IS WITH IT", "the main session"), BS05,
       cite(ONE, "THE EXIT STATE ALONE IS NOT A WAY OUT OF A TRADE THE DIPOLE NEVER COMES WITH", "the main session"),
       cite(DEC, "Go with your recommendations on all three", "Greg")])

os.makedirs(OUT, exist_ok=True)
keys = set()
for c in C:
    assert c["claim_key"] not in keys; keys.add(c["claim_key"])
    name = c["claim_key"].split("step6:")[1].replace(":", "_") + ".json"
    open(f"{OUT}/{name}", "w", encoding="utf-8").write(json.dumps(c, indent=1, ensure_ascii=False) + "\n")
    print(name, "grounds:", [(g["path"].split("/")[-1][:28], g["line_start"]) for g in c["rests_on"]])
print(len(C), "claim files")
