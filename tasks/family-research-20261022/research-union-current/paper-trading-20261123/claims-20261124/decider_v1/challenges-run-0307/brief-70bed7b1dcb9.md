# Challenge brief for claim:reg-70bed7b1dcb9 (revision 1)

You are the independent reviewer. You were not given the proposer's mechanism, alternatives, falsifiers or reasons, and you are not to look for them. Below are the claim, its plain-language hypothesis, where it applies, the artifact it is about and the evidence admitted for it, in full.

## The hypothesis, in plain words

While a CX13 or CX14 warning to suspend additions stands on one side in a run, a new opening signal on that same side is an addition the rule texts warn against, and the decider should skip it.

## The exact claim

decider_v1 skips an opening signal, with the reason tag [suspended-additions], when an earlier row of this run is a CX13 or CX14 row with action 'suspend additions' on the same side as the signal and that warning is still standing: the newest row of that trade is still the suspension (the page says a release, an 'unresolved' end or a close ends it). The page rests it on CX13: 'Suspend additions to the upward position', released 'if the bid first rises above q's bid or exhaustion becomes nonnegative', and CX14 the same downward.

## Scope and boundaries

Scope: Opening signals of any rule, on the side of a CX13 (upward) or CX14 (downward) suspension that is the newest row of its trade within the run, as the program matches side and trade_id. The page names no trade days and no dates; it says only that the decider was written with 'these trade days' already studied.
Boundaries: Does not apply when no suspension row is earlier in the run, when the newest row of that trade is a release or a close, or when the packet cannot be read (the decider then takes). The page's 'unresolved' end does not appear in CX13 or CX14 (they name a release and an exit); it is the decider's own addition and is not grounded here. Applying a warning that CX13/CX14 give about their own position to the signals of other rules is inference 1, a separate file. Nothing is claimed about whether skipping helps or hurts a trade: nothing was tried on the tape.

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

### 1. Rule CX13 at commit 28d4dbb080ff462e1318bd825f0fd858838b91ef (paper_platform/rules/CX13.json)

## CX13 · Question a rise that the bid does not follow

**Arm.** An upward paper position is open and dipole is negative. **At q.** A reported buyer prints above p while exhaustion is negative and the bid is flat or lower. Suspend additions to the upward position.

**Manage.** Release the warning if the bid first rises above q’s bid or exhaustion becomes nonnegative. If a later print first falls below q’s print, issue an exit.

**Why.** A buy can lift the print even while the trade balance leans toward selling. The bid shows whether another buyer has stepped up behind it.

The words relied on: Suspend additions to the upward position.

### 2. Rule CX13 at commit 28d4dbb080ff462e1318bd825f0fd858838b91ef (paper_platform/rules/CX13.json)

## CX13 · Question a rise that the bid does not follow

**Arm.** An upward paper position is open and dipole is negative. **At q.** A reported buyer prints above p while exhaustion is negative and the bid is flat or lower. Suspend additions to the upward position.

**Manage.** Release the warning if the bid first rises above q’s bid or exhaustion becomes nonnegative. If a later print first falls below q’s print, issue an exit.

**Why.** A buy can lift the print even while the trade balance leans toward selling. The bid shows whether another buyer has stepped up behind it.

The words relied on: Release the warning if the bid first rises above q’s bid or exhaustion becomes nonnegative.

### 3. Rule CX13 at commit 28d4dbb080ff462e1318bd825f0fd858838b91ef (paper_platform/rules/CX13.json)

## CX13 · Question a rise that the bid does not follow

**Arm.** An upward paper position is open and dipole is negative. **At q.** A reported buyer prints above p while exhaustion is negative and the bid is flat or lower. Suspend additions to the upward position.

**Manage.** Release the warning if the bid first rises above q’s bid or exhaustion becomes nonnegative. If a later print first falls below q’s print, issue an exit.

**Why.** A buy can lift the print even while the trade balance leans toward selling. The bid shows whether another buyer has stepped up behind it.

The words relied on: If a later print first falls below q’s print, issue an exit.

### 4. Rule CX14 at commit 28d4dbb080ff462e1318bd825f0fd858838b91ef (paper_platform/rules/CX14.json)

## CX14 · Question a decline that the offer does not follow

**Arm.** A downward paper position is open and dipole is positive. **At q.** A reported seller prints below p while exhaustion is positive and the offer is flat or higher. Suspend additions to the downward position.

**Manage.** Release the warning if the offer first falls below q’s offer or exhaustion becomes nonpositive. If a later print first rises above q’s print, issue an exit.

**Why.** A sale can mark the print down while buying pressure persists. The offer shows whether a seller has actually followed it down.

The words relied on: Suspend additions to the downward position.

### 5. Rule CX14 at commit 28d4dbb080ff462e1318bd825f0fd858838b91ef (paper_platform/rules/CX14.json)

## CX14 · Question a decline that the offer does not follow

**Arm.** A downward paper position is open and dipole is positive. **At q.** A reported seller prints below p while exhaustion is positive and the offer is flat or higher. Suspend additions to the downward position.

**Manage.** Release the warning if the offer first falls below q’s offer or exhaustion becomes nonpositive. If a later print first rises above q’s print, issue an exit.

**Why.** A sale can mark the print down while buying pressure persists. The offer shows whether a seller has actually followed it down.

The words relied on: Release the warning if the offer first falls below q’s offer or exhaustion becomes nonpositive.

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
