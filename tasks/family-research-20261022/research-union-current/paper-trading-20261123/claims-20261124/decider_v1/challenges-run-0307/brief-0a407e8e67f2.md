# Challenge brief for claim:reg-0a407e8e67f2 (revision 1)

You are the independent reviewer. You were not given the proposer's mechanism, alternatives, falsifiers or reasons, and you are not to look for them. Below are the claim, its plain-language hypothesis, where it applies, the artifact it is about and the evidence admitted for it, in full.

## The hypothesis, in plain words

For the seven rules whose SIDE lines put the trade with the quote's step, a trade going against a strong divergence read (the 20-second flow of the newest known dipole event at [figure deleted] or worse against the trade's side) is entering where the dipole research says a reversal follows, so the decider should skip it.

## The exact claim

decider_v1 skips, with the reason tag [divergence], an opening signal of CL01, CL03, CL06, CL10, CL13, CL15 or CL16 (the page says their SIDE lines put the trade with the quote's step) when the 20-second flow carried on the newest dipole event known by then (bought minus sold over bought plus sold) runs against the trade's side at [figure deleted] or worse. The page rests it on the dipole research in CLAUDE.md (DIVERGENCE: aligned_flow = imb_level x sign(price_drift); strong divergence at or beyond [figure deleted], about 65% reversal). The page adds that it is the divergence read, not the flow as a direction call.

## Scope and boundaries

Scope: Opening signals of the seven named rules, on the buy or sell side, when a dipole event is known and bought plus sold is above zero. The page names no trade days and no dates; it says only that the decider was written with 'these trade days' already studied.
Boundaries: The [figure deleted] and the 65 per cent are crypto-era measurements (CLAUDE.md's dipole research, S36); whether they carry to this tape is not shown. The three inferences it needs (flow of the newest event stands for the line now; [figure deleted] is on the scale of the decider's figure; the seven are the with-the-move rules) are separate files (inference-4a, 4b, 4c). Does not apply to other rules, nor when no dipole event is known. No mirror for entries against the move. Nothing about outcomes is claimed.

The proposer states that an outcome had been seen before registration; the reviewer is not given what was seen.

## The artifact the claim is about

- repository: Markets
- path: tools/decider/programs/decider_v1.py
- code commit: 04f437861201ba5b8be0b411346a91eafdc531c6
- sha256: a36aaf9c822601362b65e7a3fd4867fd39d7fe134279c07ade705379160afbc0

The artifact as committed, printed in full as the thing claimed about (it is not the proposer's reasoning):

```
"""decider_v1: a written decider. One function, `decide(packet)`, take or skip, from the packet alone.

Pure: standard library only, no file, no clock, no store. It never raises. Taking is the default (the platform
today takes every signal); a skip always names its ground, one of four conditions below, each with what it rests
on written directly above it. The hold and the exit are not decided here. Nothing here was scored.
"""

import json
import re

TAKE_WHY = "no ground in the packet to skip; the rule's own signal stands"

# Rules whose SIDE text says "with" the move or the step the quote just made, so the price's drift has the
# trade's own sign. Each from its SIDE line: CL01 "BUY for the best offer up"; CL03 "BUY for the best offer up";
# CL06 "BUY when both stepped up"; CL10 "With the price"; CL13 "BUY when a buyer paid up"; CL15 "the ORIGINAL
# direction"; CL16 "with the step". Rules that read the dipole or exhaustion themselves (CL05, CL07, CL08) and
# rules that enter before a move or against it (CL02, CL04, CL09, CL11, CL12, CL14, CL17, CX*) are left out.
WITH_THE_MOVE = ("CL01", "CL03", "CL06", "CL10", "CL13", "CL15", "CL16")

# "strong divergence (<= [figure deleted])": Markets CLAUDE.md, "Dipole research (standing)", DIVERGENCE.
STRONG_DIVERGENCE = [figure deleted]

_FIELD = re.compile(r"(?:^|; )(\w+)=")


def _fields(text):
    """The `name=value` pairs of a packet line (after its first ' | ')."""
    body = text.split(" | ", 1)[1] if " | " in text else text
    marks = list(_FIELD.finditer(body))
    out = {}
    for i, m in enumerate(marks):
        end = marks[i + 1].start() if i + 1 < len(marks) else len(body)
        out[m.group(1)] = body[m.end():end].strip()
    return out


def _take(why_extra, packet_lines=()):
    why = TAKE_WHY + (f" ({why_extra})" if why_extra else "")
    ids = [l["source"] for l in packet_lines if isinstance(l, dict) and l.get("source")]
    return {"action": "take", "why": why, "rests_on": ids}


def _skip(why, ids):
    return {"action": "skip", "why": why, "rests_on": list(dict.fromkeys(ids))}


def _order(line):
    return (line.get("known_at_ns") or 0, line.get("sequence") or 0)


def decide(packet):
    try:
        return _decide(packet)
    except Exception as e:  # a packet this reader cannot read gives the plain take, with the reason said
        return {"action": "take", "why": f"{TAKE_WHY} (the packet could not be read: {type(e).__name__})",
                "rests_on": []}


def _decide(packet):
    lines = [l for l in packet.get("lines", []) if isinstance(l, dict) and l.get("text") and l.get("source")]
    sig = next((l for l in lines if l.get("section") == "signal"), None)
    if sig is None:
        return {"action": "take", "why": f"{TAKE_WHY} (the packet holds no signal line)", "rests_on": []}
    f = _fields(sig["text"])
    side = f.get("side")
    sig_id = sig["source"]
    rule = f.get("rule") or packet.get("rule")
    rows = [(l, _fields(l["text"])) for l in lines if l.get("row_kind") in ("signal", "paper order", "fill")]

    # CONDITION 1, a standing warning against adding on this side.
    # Rests on: CX13 "Suspend additions to the upward position" (released "if the bid first rises above q's
    # bid or exhaustion becomes nonnegative", ended by "an exit"); CX14 the same for the downward position.
    # A warning stands while the newest row of its trade_id is still its 'suspend additions' row. Applying it
    # to an opening signal of ANY rule on that side is an INFERENCE (the texts name the position they warn on).
    for ln, g in rows:
        if g.get("action") == "suspend additions" and g.get("side") == side and g.get("trade_id"):
            same = [l for l, h in rows if h.get("trade_id") == g["trade_id"]]
            if max(same, key=_order) is ln:
                return _skip(f"[suspended-additions] {g.get('rule')} suspended additions on the {side} side and "
                             "has not released or ended that warning.", [sig_id, ln["source"]])

    # CONDITION 2, a second opening of the same run of the quote by the same rule.
    # Rests on: CL16 "The same run of the quote never opens a second trade"; the rules' "OPENS AGAIN: at the
    # next run's start" (CL03, CL09) or "at the next run's second step" (CL01, CL02, CL10, CL11).
    # The run and quote come from the signal's journaled conditions.
    cond = _json(f.get("conditions"))
    if isinstance(cond, dict) and cond.get("run") is not None and cond.get("quote") is not None:
        for ln, g in rows:
            if ln.get("section") == "same_rule" and g.get("action") == "open" and g.get("rule") == rule:
                c2 = _json(g.get("conditions"))
                if isinstance(c2, dict) and c2.get("run") == cond["run"] and c2.get("quote") == cond["quote"]:
                    return _skip(f"[same-run] {rule} already opened a trade on run {cond['run']} of the "
                                 f"{cond['quote']}, and its text opens again only at the next run.",
                                 [sig_id, ln["source"]])

    # CONDITION 3, a quote that is crossed or locked at the signal.
    # Rests on: CL06 "Not while the best offer is at or below the best bid". Using it for every rule is an
    # INFERENCE (only CL06's text says it).
    bid, ask = _int(f.get("bid")), _int(f.get("ask"))
    if bid is not None and ask is not None and ask <= bid:
        return _skip(f"[crossed-quote] the best offer {ask} is at or below the best bid {bid} at the signal.",
                     [sig_id])

    # CONDITION 4, strong divergence on an entry made with the move.
    # Rests on: Markets CLAUDE.md "Dipole research (standing)": DIVERGENCE, "aligned_flow = imb_level x
    # sign(price_drift); strong divergence (<= [figure deleted]) -> ~65% reversal"; the rule's SIDE text puts the drift's
    # sign on the trade's side for the rules in WITH_THE_MOVE. INFERENCES: that the 20-second flow carried on
    # the newest known dipole event (bought - sold over bought + sold, the 2026-11-23 formula) stands for the
    # line now, and that [figure deleted] is on that scale (CLAUDE.md does not state the scale of imb_level).
    if rule in WITH_THE_MOVE and side in ("buy", "sell"):
        dip = [l for l in lines if l.get("section") == "dipoles"]
        if dip:
            newest = max(dip, key=lambda l: l.get("known_at_ns") or 0)
            d = _fields(newest["text"])
            bought, sold = _num(d.get("our_flow_bought_20s_after")), _num(d.get("our_flow_sold_20s_after"))
            if bought is not None and sold is not None and bought + sold > 0:
                aligned = (bought - sold) / (bought + sold) * (1 if side == "buy" else -1)
                if aligned <= STRONG_DIVERGENCE:
                    return _skip(f"[divergence] {rule} goes {side} with the move while the 20-second flow of the "
                                 f"newest known dipole event ({bought} bought, {sold} sold) runs against it "
                                 f"(aligned flow {aligned:.2f}).", [sig_id, newest["source"]])

    rule_line = next((l for l in lines if l.get("section") == "rule"), None)
    out = _take("", [sig] + ([rule_line] if rule_line else []))
    return out


def _json(s):
    try:
        return json.loads(s) if s else None
    except ValueError:
        return None


def _int(s):
    try:
        return int(s)
    except (TypeError, ValueError):
        return None


def _num(s):
    try:
        return float(s)
    except (TypeError, ValueError):
        return None

```

Do NOT open these companion files before your challenge is written (they may hold the proposer's reasoning): tools/decider/programs/decider_v1.md, tasks/family-research-20261022/research-union-current/paper-trading-20261123/claims-20261124/decider_v1/README.md, tasks/family-research-20261022/research-union-current/paper-trading-20261123/tickets-44-20261124/01.md

Do NOT run `defend show` on this claim before your challenge is written.

## The admissible evidence, in full

### 1. Quoted lines, Markets:CLAUDE.md lines 381-382 (commit b134dc45539d4c0b1b7641f1745a6025907e679b, sha256 130617d4cb21dbd32e22b2fcbabc600306bef91f3cdefe9095aac8ef0cc42cda); said by Markets CLAUDE.md as committed; line 379 labels the bullet 'The core read (S36, 2 factors, stack monotonically)'; the file names no speaker for these lines as the proposer states; code does not check who said it. The said_by name appears in the cited lines: false

  (1) **DIVERGENCE** — `aligned_flow = imb_level × sign(price_drift)`; strong divergence (≤ [figure deleted]) →
  ~65% reversal, temporally stable, consistent 6/7 cells. (2) **EXHAUSTION** — the dipole COLLAPSING

The graph's Source node src:Markets:CLAUDE.md holds sha256 8d85d7dc239247451d11e46290ea2921b921295a945838f92700f4e400f0fc6a, which differs from the sha256 130617d4cb21dbd32e22b2fcbabc600306bef91f3cdefe9095aac8ef0cc42cda of the file bytes (commit b134dc45539d4c0b1b7641f1745a6025907e679b) the quote was checked against.

### 2. Quoted lines, Markets:CLAUDE.md lines 386-386 (commit b134dc45539d4c0b1b7641f1745a6025907e679b, sha256 130617d4cb21dbd32e22b2fcbabc600306bef91f3cdefe9095aac8ef0cc42cda); said by Markets CLAUDE.md as committed; line 386 labels the bullet 'Discipline (load-bearing)'; the file names no speaker for these lines as the proposer states; code does not check who said it. The said_by name appears in the cited lines: false

- **Discipline (load-bearing):** the signed flow is NOT a direct direction predictor — apparent

The graph's Source node src:Markets:CLAUDE.md holds sha256 8d85d7dc239247451d11e46290ea2921b921295a945838f92700f4e400f0fc6a, which differs from the sha256 130617d4cb21dbd32e22b2fcbabc600306bef91f3cdefe9095aac8ef0cc42cda of the file bytes (commit b134dc45539d4c0b1b7641f1745a6025907e679b) the quote was checked against.

### 3. Rule CL01 at commit 28d4dbb080ff462e1318bd825f0fd858838b91ef (paper_platform/rules/CL01.json)

## CL01 (v2). The eaten level

- WHEN: a move is deciding whether to take another step.
- TRIGGER: a run of the best offer UP takes its second step, and every order that stood at its first level left by
  being FILLED. (Mirror: a run of the best bid DOWN, the same.)
- DECIDED AT: the end of the exchange event that holds the second step. No trade if the run has already stepped
  back by then.
- SIDE: BUY for the best offer up. SELL for the best bid down.
- CLOSES: at the run's first step back. RIGHT if the run took a third step first, in a later exchange event; WRONG
  if the step back came first.
- OPENS AGAIN: at the next run's second step.
- READS: `calc-quote_runs-facts`, `calc-resting-facts`.
- BEHIND IT: counted (the paper's finding 4).

The words relied on: SIDE: BUY for the best offer up. SELL for the best bid down.

### 4. Rule CL03 at commit 28d4dbb080ff462e1318bd825f0fd858838b91ef (paper_platform/rules/CL03.json)

## CL03 (v2). The first step made by a fill

- WHEN: the first step of a move.
- TRIGGER: the best offer steps UP (a run starts) because the order whose leaving moved it was FILLED, in an
  exchange event that holds a buy. (Mirror: the best bid steps DOWN on a fill by a sell.)
- DECIDED AT: the end of that exchange event. No trade if the run has already stepped back by then.
- SIDE: BUY for the best offer up. SELL for the best bid down.
- CLOSES: at the run's first step back. RIGHT if the run took a second step first, in a later exchange event; WRONG
  if the step back came first.
- OPENS AGAIN: at the next run's start.
- READS: the rows, `calc-sweeps-facts`, `calc-quote_runs-facts`.
- BEHIND IT: no count at the first step. Finding 4 carried one step earlier.

The words relied on: SIDE: BUY for the best offer up. SELL for the best bid down.

### 5. Rule CL06 at commit 28d4dbb080ff462e1318bd825f0fd858838b91ef (paper_platform/rules/CL06.json)

## CL06 (v2). Both quotes have stepped the same way

- WHEN: the middle of a move.
- TRIGGER: since the last tick at which either quote stepped DOWN, the best bid has stepped up and the best offer
  has stepped up. It begins at the tick the second of the two steps. (Mirror for down.) Not while the best offer
  is at or below the best bid.
- DECIDED AT: the end of the exchange event in which it begins. No trade if either quote has already stepped back
  by then.
- SIDE: BUY when both stepped up. SELL when both stepped down.
- CLOSES: at the first step the other way by either quote. RIGHT if either quote stepped further the same way
  first; WRONG if the step the other way came first.
- OPENS AGAIN: the next time the state begins.
- READS: the rows, `calc-quote_runs-facts`.
- BEHIND IT: no count.

The words relied on: SIDE: BUY when both stepped up. SELL when both stepped down.

### 6. Rule CL10 at commit 28d4dbb080ff462e1318bd825f0fd858838b91ef (paper_platform/rules/CL10.json)

## CL10 (v2). The price runs against the dipole: with the price

- WHEN: the middle of a move.
- TRIGGER: a run of the quote (either quote, either way) takes its second step while the dipole line stands on the
  OTHER side.
- DECIDED AT: the end of the exchange event that holds the second step. No trade if the run has already stepped
  back by then.
- SIDE: BUY for a run up. SELL for a run down. (With the price.)
- CLOSES: at the run's first step back. RIGHT if the run took a third step first; WRONG if the step back came
  first.
- OPENS AGAIN: at the next run's second step.
- READS: `calc-quote_runs-facts`, `calc-research_columns` (`dipole_60s`).
- BEHIND IT: one case by eye. No count at the second step.

The words relied on: SIDE: BUY for a run up. SELL for a run down. (With the price.)

### 7. Rule CL13 at commit 28d4dbb080ff462e1318bd825f0fd858838b91ef (paper_platform/rules/CL13.json)

## CL13 (v2). Paying up through more than one level

- WHEN: the middle of a move.
- TRIGGER: one exchange event holds a trade that fills through MORE THAN ONE price level, with one aggressor side.
- DECIDED AT: the tick with that event's end mark.
- SIDE: BUY when a buyer paid up. SELL when a seller did.
- CLOSES: at the first step back of the quote that was swept. RIGHT if that quote stepped further first, in a
  later exchange event; WRONG if the step back came first.
- OPENS AGAIN: at the next such event.
- READS: `calc-sweeps-facts`, `calc-quote_runs-facts`.
- BEHIND IT: no count.

The words relied on: SIDE: BUY when a buyer paid up. SELL when a seller did.

### 8. Rule CL15 at commit 28d4dbb080ff462e1318bd825f0fd858838b91ef (paper_platform/rules/CL15.json)

## CL15 (v2). The step back and the return

- WHEN: after a move.
- TRIGGER: a run of the quote (either quote, either way) made two steps or more and ended; the run back made ONE
  step and ended; so the quote has stepped the original way again.
- DECIDED AT: the end of the exchange event of that return step. No trade if the new run has already stepped back
  by then.
- SIDE: the ORIGINAL direction: BUY when the first run was up, SELL when it was down.
- CLOSES: at the new run's first step back. RIGHT if the new run took a second step first; WRONG if the step back
  came first.
- OPENS AGAIN: at the next such return.
- READS: `calc-quote_runs-facts`.
- BEHIND IT: no count. The first step back of a run is one tick nearly every time; whether the move then comes
  again has not been read.

The words relied on: SIDE: the ORIGINAL direction: BUY when the first run was up, SELL when it was down.

### 9. Rule CL16 at commit 28d4dbb080ff462e1318bd825f0fd858838b91ef (paper_platform/rules/CL16.json)

## CL16 (v1, added 2026-11-24). A step of the quote first shown by a print with no side

Added on Greg's word, 2026-11-24, twentieth session: "We need to create a strategy for that amd not just a code
fix"; "We can make a 31 trade strategy if needed. The 30 is a jumping off point, not the limit"; of CL16 and CL17:
"Both. If one doesn't cover it all, then 2 works". Rule 5 of "what holds for all fifteen" (a trade the tape gives no
side for neither opens nor closes anything) holds for CL01 to CL15 and NOT for CL16 and CL17: the print with no
side is what these two read. Rules 1 to 4 and 6 to 11 hold for them as for the fifteen.

- WHEN: unknown; that is what paper trading is to show.
- TRIGGER: a print with no side whose own quote shows a step of the best bid or of the best offer (that quote is
  not where it stood at the print before).
- DECIDED AT: that print.
- SIDE: with the step. BUY for a step up. SELL for a step down.
- CLOSES: at that quote's first step back. RIGHT if that quote stepped further the same way first; WRONG if the
  step back came first.
- OPENS AGAIN: at the next such step. The same run of the quote never opens a second trade.
- READS: the prints with no side, the quote at each print, `quote_runs`.
- BEHIND IT: no count. Seen on the tastytrade sandbox feed only (6 of 52 and 34 of 149 steps of the quote on the
  two recordings of 2026-11-23); what followed such a step has not been counted anywhere.

The words relied on: SIDE: with the step. BUY for a step up. SELL for a step down.

## What to hand back

One JSON object, nothing else, with these fields:

```json
{
  "alternatives": [
    "at least one competing explanation of what the evidence shows"
  ],
  "falsifiers": [
    {
      "observation": "at least one observation that would count against the claim",
      "record": "in which record it would be looked for"
    }
  ],
  "distinguishing_observation": "the exact observation that would tell the claim and the competing explanation apart",
  "what_was_checked": [
    "what you checked"
  ],
  "what_was_observed": [
    "what you observed"
  ],
  "what_remains_open": [
    "what remains open"
  ],
  "objections": [
    "every objection you have, each its own entry"
  ],
  "saw_proposer_reasoning": "true or false: did you see the proposer's reasoning before writing this",
  "what_i_opened": [
    "every file or record you opened"
  ]
}
```

No verdict word and no pass or fail framing anywhere in it: say what was checked, what was observed and what remains open. Do not average, rank or score anything.
