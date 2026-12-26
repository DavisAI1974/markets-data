"""Places the exits tables beside the kept run and writes entry PT-02 with the receipt's per-piece counts (taken from the receipt, never typed)."""
import gzip, hashlib, json, shutil
from pathlib import Path
RUN = Path("/home/user/markets-data/paper-trading/13dd4a06e157480988cb1aa6a07a76b2")
U = Path("/home/user/markets-data/tasks/family-research-20261022/research-union-current")
A, B = Path("/home/user/out/b1041/pt02"), Path("/home/user/out/main-s43/pt02-quote")
out = RUN / "readings-s43"
assert not out.exists()
out.mkdir()
shas = {}
for src in (A / "EXITS-FROM-HOLDS.json", A / "exits-first-close-by-trade.csv", A / "exits-first-close-by-trade-and-piece.csv",
            B / "EXITS-AT-THE-QUOTE.json", B / "exits-at-the-quote-by-trade.csv", B / "exits-at-the-quote-by-trade-and-piece.csv", B / "exits-at-the-quote-moments.csv"):
    raw = src.read_bytes()
    shas[src.name] = hashlib.sha256(raw).hexdigest()
    if len(raw) > 1_000_000:
        with open(out / (src.name + ".gz"), "wb") as fh, gzip.GzipFile(fileobj=fh, mode="wb", mtime=0, filename="") as g:
            g.write(raw)
    else:
        shutil.copy(src, out / src.name)
r = json.load(open(B / "EXITS-AT-THE-QUOTE.json"))
(out / "READ-FIRST.txt").write_text(f"""readings-s43/ : THE EXITS FROM THE KEPT JOURNAL (forty-second and forty-third sessions, 2026-12-26; entry PT-02 of ALL_RESEARCH_IN_ONE_PLACE.md)

What it is: for every trade of this kept short run (845) and every exit piece (58 names), the first hold call on which the piece said close, and the best bid and ask
of the stored rows standing there, with the bid's change and the ask's change from the trade's first hold call. ONE HALF HOUR (18:30 to 19:00 Eastern of trade day
2023-10-02). Nothing here is a finding about an exit: it is the record of which piece spoke where, kept to be laid beside the next runs.

Files (the two large tables are gzip; the sha256 below is of the table unpacked):
  EXITS-FROM-HOLDS.json, exits-first-close-by-trade.csv (845 lines), exits-first-close-by-trade-and-piece.csv.gz (49,010 lines)
      made by Markets tools/decider/exits_from_holds.py from holds.jsonl.gz of this run
  EXITS-AT-THE-QUOTE.json, exits-at-the-quote-by-trade.csv (845), exits-at-the-quote-by-trade-and-piece.csv.gz (49,010), exits-at-the-quote-moments.csv (777)
      made by Markets tools/decider/exits_at_the_quote.py from the tables above and the trade day's stored rows

READ WITH IT, every time:
  - Quotes and changes are whole price steps (a step is 0.001 dollar). A change is counted WITH THE TRADE AS PLUS (a buy: later minus earlier; a sell: earlier minus later).
  - THE ROW OF A TRADE SHOWS THE BOOK BEFORE THAT TRADE TOOK FROM IT.
  - The quote and change columns hold no fill, fee or cost. BUT the two pieces give_back and give_back_also_before_profit read their open profit from the paper
    venue's opening FILL: which tick is their first close, and the open_profit inside their reason and reading, rest on that fill.
  - The 845 trades come from 217 parent starts and share ticks: a count of trades is not a count of separate market moments (the moments table has each moment once).
  - A trade's rows end where the run's own picking closed it ({r['trades_by_closed_by']['exit state']} trades, on the exit state) or the half hour ended
    ({r['trades_by_closed_by']['end of input']}): "never said close" means "not before the trade ended".
  - rule_close and the trade's own rule_<rule>_close are ONE reading under two names.
  - Plain counts only; nothing is averaged, ranked or summed across pieces. PROVISIONAL AND GROSS.

sha256 of each table as made:
""" + "".join(f"  {v}  {k}\n" for k, v in shas.items()))
def dist(d):
    return " ".join(f"{k}:{v}" for k, v in sorted(d.items(), key=lambda kv: int(kv[0]))) or "none"
said, never_lines, whole = [], [], []
for name, c in r["by_piece_name"].items():
    bid, ask = c["trades_by_the_bids_change_from_first_hold_call_to_first_close"], c["trades_by_the_asks_change_from_first_hold_call_to_first_close"]
    line = (f"{name}: said close on {c['trades_it_ever_said_close_on']} trades; distinct moments buy {c['distinct_moments']['buy']}, sell {c['distinct_moments']['sell']}; "
            f"the earliest alone {c['trades_it_was_the_earliest_to_say_close_on_alone']}, with others {c['trades_it_was_the_earliest_to_say_close_on_with_others']}; "
            f"went on saying close {c['trades_it_went_on_saying_close_from_its_first_close']}, fell silent again {c['trades_it_fell_silent_again']}, "
            f"its first close was the trade's last hold call {c['trades_its_first_close_was_the_trades_last_hold_call']}")
    if c["trades_it_ever_said_close_on"]:
        said.append("  " + line + f". The closing side's quote from the trade's first hold call to the piece's first close, steps:trades, buys by the bid [{dist(bid.get('buy', {}))}], sells by the ask [{dist(ask.get('sell', {}))}].")
    whole.append(line + f"\n    buys: by the bid's change [{dist(bid.get('buy', {}))}]; by the ask's change [{dist(ask.get('buy', {}))}]\n    sells: by the bid's change [{dist(bid.get('sell', {}))}]; by the ask's change [{dist(ask.get('sell', {}))}]\n    every call no reading, by the words of the first reason: "
                 + ("; ".join(f"{k}: {v}" for k, v in c["trades_on_which_every_call_was_no_reading_by_the_words_of_the_first_reason"].items()) or "none"))
never = r["pieces_that_never_said_close"]["names"]
rc = r["rule_close_and_the_trades_own_rule_close"]
E = f"""- PT-02 (EXIT; PAPER) THE EXITS FROM THE KEPT JOURNAL OF THE SHORT RUN: FOR EVERY TRADE AND EVERY EXIT PIECE, THE FIRST HOLD CALL ON WHICH THE PIECE SAID CLOSE, AND THE
  QUOTE OF THE STORED ROWS STANDING THERE. ONE HALF HOUR; 845 TRADES FROM 217 PARENT STARTS ON 777 DISTINCT MOMENTS; {len(said)} OF THE 58 PIECE NAMES EVER SAID CLOSE.
  NOTHING HERE IS A FINDING ABOUT AN EXIT YET: IT IS THE RECORD OF WHICH PIECE SPOKE WHERE, KEPT TO BE LAID BESIDE THE NEXT RUNS (2026-12-26, forty-second and
  forty-third sessions; his words of 2026-12-25: "We will have to test the exits after we do the starts"). PROVISIONAL AND GROSS. No run was made for it: it reads
  the kept journal of PT-01's run (`paper-trading/13dd4a06e157480988cb1aa6a07a76b2/`, the half hour 18:30 to 19:00 Eastern of trade day 2023-10-02) and the stored rows.
  WHAT WAS MADE. (i) Markets `tools/decider/exits_from_holds.py` (builder run 1034, `a7ab5f8`; read by reviewer 1035): from `holds.jsonl.gz`, for every trade
  and every piece, the first hold call on which the piece said close, its reason and its reading; 845 trades, 49,010 trade-and-piece lines. (ii) Markets
  `tools/decider/exits_at_the_quote.py` (builder runs 1041 and 1043, `b6da690`, `8d0dfee`, `e35bca1`; read by reviewer 1042): beside every first close the best bid
  and ask of the stored rows standing at that tick and the bid's and the ask's change from the trade's first hold call, each its own, in whole price steps, counted
  with the trade as plus; and every MOMENT once beside its trades (a piece, a side, a tick: 777). THE CHECKS, on the real kept run and the real stored rows:
  `tests/agent_program/test_exits_at_the_quote.py` 9 passed (11 s, 434 MB, no lock; shown red twice by the builders); `tests/agent_program/test_exits_from_holds.py`
  9 passed at builder 1041's commit `488611e`, brought in as `8d0dfee` (261 s, 418 MB; it unpacks 12 GB of journal: not run again unless its files change). REVIEWER 1042 counted 84 figures of the second table
  and 30 of the moments table again from the stored files by its own walk: 0 differed; three pieces' own journaled quotes (743, 547 and 74 trades) agreed with the
  tables on every trade. THE TABLES AND BOTH RECEIPTS are placed beside the kept run: `paper-trading/13dd4a06e157480988cb1aa6a07a76b2/readings-s43/` (READ-FIRST.txt).
  WHAT THE RECEIPT HOLDS. The run's own picking ended {r['trades_by_closed_by']['exit state']} trades on the exit state and {r['trades_by_closed_by']['end of input']} were open at the end of the half hour. Of the 58 piece
  names {len(said)} said close on at least one trade and {len(never)} never did before the trade ended (all 9 `(hold)` pieces among them: a hold piece does not say close).
  EACH PIECE THAT SAID CLOSE, ITS OWN LINE, AS THE RECEIPT HOLDS IT (plain counts; nothing averaged, ranked or summed across pieces):
""" + "\n".join(said) + f"""
  THE NAMES THAT NEVER SAID CLOSE BEFORE THE TRADE ENDED (a zero here is not a finding about an exit): {', '.join(never)}.
  CAUTIONS THAT GO WITH EVERY READING OF IT (reviewer 1035's points 5a to 5j and reviewer 1042's read; both kept word for word, `reviews-20261124/REVIEW_RUN_1035_*.md`,
  `REVIEW_RUN_1042_*.md`). (a) A TRADE'S ROWS END WHERE THE RUN CLOSED IT OR THE HALF HOUR ENDED: "never said close" means "not before the trade ended"; the piece the
  run itself acted on (`line_against_the_trade_once_the_dipole_is_with`) has its first close on the trade's last hold call on all 496 trades it closed, so nothing
  after it was seen. (b) "EVERY CALL NO READING" IS SEVERAL DIFFERENT THINGS (the state did not hold; a measure that is not a saying; another rule's close; the rule has
  no written close; a ground read only for its listed rules; no hump under way at the origin; does not speak on the trade's side): section F holds each piece's reasons
  word for word. (c) THE 845 TRADES COME FROM 217 PARENT STARTS AND SHARE TICKS: a count of trades is not a count of separate market moments; the moments are counted
  beside every piece. (d) `rule_close` AND THE TRADE'S OWN `rule_<rule>_close` ARE ONE READING UNDER TWO NAMES: either has a first close on {rc['trades_where_either_has_a_first_close']} trades, both at
  the same tick on {rc['trades_where_both_have_one_at_the_same_tick']}, differing on {rc['trades_where_the_ticks_differ_or_only_one_has_one']}; CX05 ({rc['rules_with_no_such_piece_of_their_own_and_their_trades'].get('CX05')} trades) and CX06 ({rc['rules_with_no_such_piece_of_their_own_and_their_trades'].get('CX06')}) have no such piece of their own; every "with others" count of
  these names holds the other name of the same reading. (e) "FELL SILENT AGAIN" means at least one later call was not a close, not that the piece stopped for good.
  (f) 155 trades have a first close on their first hold call and 21 have one hold call only (reviewer 1042). (g) THE SECONDS to a first close are counted from the
  trade's first hold call, not from its opening. (h) THE ROW OF A TRADE SHOWS THE BOOK BEFORE THAT TRADE TOOK FROM IT: of the 410 ticks the tables name, 65 are trade
  or fill rows, and on 37 of those the next other row shows a different quote (reviewer 1042). (i) ONE HALF HOUR of one trade day.
  (j) THE GIVE-BACK RESTS ON A FILL, NOT ON THE QUOTE. `give_back` and `give_back_also_before_profit` read their open profit as the paper venue's cash plus what is
  held at the quote (the platform's `paper_execution.py`), so WHICH TICK is their first close rests on the venue's opening fill. Reviewer 1042 took the implied
  opening price back from each first close: on 612 of the 739 trades it is the far side of the quote at the fill's nanosecond; on 127 it is not (107 stand 1 or 2
  steps worse for the trade, 20 stand 1 to 4 steps better; why is not shown: the venue's code was not read for it). NO FEE IS IN ANY FIGURE: every such profit is a
  whole number of price steps, and the kept run's maker and taker fee are 0. No other of the 58 names carries a fill. A give-back counted from the quote at the
  trade's first tick, as its own piece beside these two, is his call (his open question: which figure a paper result is read by).
  THE WHOLE PER-PIECE COUNTS (all 58 names, both sides, the bid's and the ask's change each its own, every reason of "no reading") are in THE FULL COUNT TABLES,
  section F.
"""
F = ("### F. The exits from the kept journal: every piece name's counts as the receipt holds them (entry PT-02; the half hour 18:30 to 19:00 Eastern of trade day 2023-10-02)\n\n"
     "From `EXITS-AT-THE-QUOTE.json`. A change is in whole price steps from the trade's first hold call to the piece's first close, WITH THE TRADE AS PLUS, written steps:trades.\n\n```\n"
     + "\n".join(whole) + "\n```\n\n")
p = U / "ALL_RESEARCH_IN_ONE_PLACE.md"
t = p.read_text()
assert "- PT-02 (" not in t
i = t.index("- BS-01 (START, DIRECTION, EXIT; THE BIGGER SWINGS)")
t = t[:i] + E + t[i:]
k = t.index("## OWED (what is still to be copied into this file")
t = t[:k] + F + t[k:]
p.write_text(t)
print("entry", len(E), "section F", len(F), "said", len(said), "never", len(never))
