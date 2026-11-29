# Challenge brief for claim:reg-5ec722f37bd7 (revision 2)

You are the independent reviewer. You were not given the proposer's mechanism, alternatives, falsifiers or reasons, and you are not to look for them. Below are the claim, its plain-language hypothesis, where it applies, the artifact it is about and the evidence admitted for it, in full.

## The hypothesis, in plain words

For the same six rules, a trade made while the 60-second dipole line at the signal's own tick stands on the other side of zero is entering with the dipole against it; the platform's own rule text says such runs took a second step less often, so the decider should skip it. No number is carried.

## The exact claim

decider_v2 skips, with the reason tag [dipole-against], an opening signal of CL01, CL03, CL06, CL13, CL15 and CL16 when the 60-second line (state:dipole, width_s 60, value not empty) is below zero for a buy or above zero for a sell. No threshold: the smallest nonzero value counts; zero and an empty line do not. dipole_before is not read. Its rests_on names the id of the line it read and only if that line is in the packet; a value read from the packet's own field (flow_lines or state.book) is named in the why by its field and not in rests_on.

## Scope and boundaries

Scope: Opening signals of CL01, CL03, CL06, CL13, CL15 and CL16 when the packet carries the state at the signal's own tick. No trade days or dates are named: the decider was written with 'these trade days' already studied.
Boundaries: CL11's sentence is about a run's first step and carries a count of cells that is not carried here; CX01 and CX02 are other rules whose entries need the dipole on their own side. Does not apply to CL10 (which enters with the dipole on the other side by design), nor to a packet with no state, nor when the line is empty or not 60 seconds wide. Depends on inferences 7a, 7b, 7c. Nothing about outcomes is claimed.

The proposer states that an outcome had been seen before registration; the reviewer is not given what was seen.

## The artifact the claim is about

- repository: Markets
- path: tools/decider/programs/decider_v2.py
- code commit: 4522869446261e2a35c4468670d992c22f718212
- sha256: adf3198d354ed3a57aeaf8f43dd51f3ac2b81f05c772c385c61aa85cee449fc4

The artifact as committed, printed in full as the thing claimed about (it is not the proposer's reasoning):

```
"""decider_v2: a written decider that reads the data at the signal's own tick. One function, `decide(packet)`.

Pure: standard library only, no file, no clock, no store (a program is run in a fresh interpreter with no Markets
code on its path, so the first decider's three conditions that need no state are carried here, read the same way).
It never raises. Every skip names its ground, one of seven conditions below, each with what it rests on written
directly above it. The hold and the exit are not decided here. Nothing here was scored, nothing was tried.

NO CRYPTO NUMBER IS A THRESHOLD HERE (Greg, 2026-11-23, Markets CLAUDE.md: "The crypto work gives the FORMULAS and
nothing else"). Neither the research's figure for a strong divergence nor its reversal share is carried. Each
condition below reads a SIGN or a DIRECTION OF MOVE. No number is invented.
"""

import json
import math
import re

# TAKE OR SKIP WHEN THE PACKET GIVES NO GROUND (Greg, 2026-11-29, asked "skip or take when a packet gives no ground":
# "If we don't have a good signal we should skip", then "Do what is best"; the main session's choice on those words).
# ONE RULE: the rule's own signal is the ground to take; the decider skips when something in the packet speaks against
# the signal, and says what; it SKIPS when the packet does not hold what it needs to read at the signal's tick (no signal
# line, no state at the tick): it cannot read, so it does not trade; with the state there and nothing against, the
# signal stands and the answer is take. So the "no ground" case is two named things, not one constant:
CANNOT_READ_ACTION = "skip"
STANDS_ACTION = "take"

# tools/kgraph/ingest_decisions.py line 63 ties a take to a claim by exactly these words: they must not change.
TAKE_WHY = "no ground in the packet to skip; the rule's own signal stands"
SKIP_WHY_CANNOT_READ = "the packet does not hold what is needed to read at the signal's tick; the rule's own signal is not taken"

# Rules whose SIDE text puts the trade WITH the move the quote just made (so the price drift's sign is the trade's own).
# v1's list (CL01 "BUY for the best offer up", CL03 the same, CL06 "BUY when both stepped up", CL13 "BUY when a buyer
# paid up", CL15 "the ORIGINAL direction", CL16 "with the step") and CL10, whose own SIDE line reads "BUY for a run up. SELL
# for a run down. (With the price.)" (platform rules/CL10.json at 28d4dbb). CL05, CL07, CL08 read the lines themselves
# and are left out as in v1.
WITH_THE_MOVE = ("CL01", "CL03", "CL06", "CL13", "CL15", "CL16", "CL10")
# CONDITION 7 does not read CL10: its own trigger is "the dipole line stands on the OTHER side" of the run, so a skip on the
# 60-second line against the trade would skip nearly all of it, which is what the first decider's challenge raised.
NOT_READ_ON_THE_DIPOLE = ("CL10",)

DIPOLE_WIDTH_S = "60"              # the identity of the dipole line (Markets CLAUDE.md: the DIPOLE line is the last 60 seconds)
EXHAUSTION_WIDTH_S = "20"          # the identity of the line (Markets CLAUDE.md: the EXHAUSTION line is the last 20 seconds)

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
    """A finite number from a line's text; None for 'empty', 'null', a word or a non-finite value."""
    try:
        v = float(s)
    except (TypeError, ValueError):
        return None
    return v if math.isfinite(v) else None


def _order(line):
    return (line.get("known_at_ns") or 0, line.get("sequence") or 0)


def _cannot_read(missing, ids):
    """The packet does not hold what is needed to read at the signal's tick: skip, saying exactly what was missing."""
    return {"action": CANNOT_READ_ACTION, "why": f"{SKIP_WHY_CANNOT_READ} ({missing})", "rests_on": list(dict.fromkeys(i for i in ids if i))}


def _via(*fields):
    """What a `why` says when a value was read from a field of the packet and not from a line: the field, by name. (`rests_on` takes
    only ids of lines that are in the packet, tools/decider/serve.py, so a field is named here and not there.)"""
    fields = [f for f in fields if f]
    return f" (read from the packet's own {' and '.join(fields)}, there being no such state line)" if fields else ""


def _stands(ids):
    """The state is there and no condition speaks against the signal: the rule's own signal stands."""
    return {"action": STANDS_ACTION, "why": TAKE_WHY, "rests_on": list(dict.fromkeys(i for i in ids if i))}


def _skip(why, ids):
    return {"action": "skip", "why": why, "rests_on": list(dict.fromkeys(i for i in ids if i))}


def decide(packet):
    try:
        return _decide(packet)
    except Exception as e:  # a packet this reader cannot read: it cannot read, so it skips, with the reason said
        return _cannot_read(f"the packet could not be read: {type(e).__name__}", [])


def _decide(packet):
    lines = [l for l in packet.get("lines", []) if isinstance(l, dict) and l.get("text") and l.get("source")]
    sig = next((l for l in lines if l.get("section") == "signal"), None)
    if sig is None:
        return _cannot_read("the packet holds no signal line", [])
    f = _fields(sig["text"])
    side = f.get("side")
    sig_id = sig["source"]
    rule = f.get("rule") or packet.get("rule")
    rows = [(l, _fields(l["text"])) for l in lines if l.get("row_kind") in ("signal", "paper order", "fill")]

    # CONDITIONS 1 to 3 are decider_v1's three conditions that read no number of a crypto market, carried as v1 reads
    # them (its page and its ten claims give their grounds; here they are not new claims but the same code).
    # CONDITION 1 (v1 1), a standing warning against adding on this side. Rests on CX13 "Suspend additions to the
    # upward position" and CX14 for the downward; applying it to any rule's opening signal is an INFERENCE.
    for ln, g in rows:
        if g.get("action") == "suspend additions" and g.get("side") == side and g.get("trade_id"):
            same = [l for l, h in rows if h.get("trade_id") == g["trade_id"]]
            if max(same, key=_order) is ln:
                return _skip(f"[suspended-additions] {g.get('rule')} suspended additions on the {side} side and "
                             "has not released or ended that warning.", [sig_id, ln["source"]])

    # CONDITION 2 (v1 2), a second opening of the same run of the quote by the same rule. Rests on CL16 "The same run
    # of the quote never opens a second trade".
    cond = _json(f.get("conditions"))
    if isinstance(cond, dict) and cond.get("run") is not None and cond.get("quote") is not None:
        for ln, g in rows:
            if ln.get("section") == "same_rule" and g.get("action") == "open" and g.get("rule") == rule:
                c2 = _json(g.get("conditions"))
                if isinstance(c2, dict) and c2.get("run") == cond["run"] and c2.get("quote") == cond["quote"]:
                    return _skip(f"[same-run] {rule} already opened a trade on run {cond['run']} of the "
                                 f"{cond['quote']}, and its text opens again only at the next run.",
                                 [sig_id, ln["source"]])

    # CONDITION 3 (v1 3), a quote that is crossed or locked at the signal. Rests on CL06 "Not while the best offer is
    # at or below the best bid"; using it for every rule is an INFERENCE.
    bid, ask = _int(f.get("bid")), _int(f.get("ask"))
    if bid is not None and ask is not None and ask <= bid:
        return _skip(f"[crossed-quote] the best offer {ask} is at or below the best bid {bid} at the signal.", [sig_id])

    # The data at the signal's own tick (ticket 38). With no `state:` line there is nothing of it to read: the answer
    # is the cannot-read skip (Greg, 2026-11-29), and v1's divergence skip (which carries a crypto figure) is not carried.
    by_id = {l["source"]: l for l in lines}
    if not any(i.startswith("state:") for i in by_id) and not packet.get("state"):
        return _cannot_read("the packet holds no state at the signal's tick",
                            [sig_id] + [l["source"] for l in lines if l.get("section") == "rule"][:1])

    # THE STATE'S OWN TIME IS THE SIGNAL'S TICK. A state line carries its time as `known_at_ns` (the state's own
    # `known_at_tape_ns`, tools/kgraph/signal_packet.py `state_lines`), and the packet's `state` carries it as `known_at_tape_ns`;
    # the signal line carries its tick as `known_at_ns`. A state whose time is not that tick is not the state at the tick: the
    # rule is that a decider skips when the packet does not hold what it needs to read AT THE SIGNAL'S TICK.
    tick = sig.get("known_at_ns")
    state_ids = [i for i in by_id if i.startswith("state:")]
    times = [(i, by_id[i].get("known_at_ns")) for i in state_ids]
    if isinstance(packet.get("state"), dict):
        times.append((None, packet["state"].get("known_at_tape_ns")))
    wrong = [(i, t) for i, t in times if type(t) is not int or t != tick]
    if type(tick) is not int or not times or wrong:
        what = ("the signal line holds no tick" if type(tick) is not int else
                "the state holds no time" if not times else
                "the state's time " + ", ".join(f"{t} ({i or 'the packet state'})" for i, t in wrong) + f" is not the signal's tick {tick}")
        return _cannot_read(what, [sig_id] + [i for i, _ in wrong if i])

    # A signal that names no buy or sell side cannot be read against a line's sign: the cannot-read skip, not a take.
    if side not in ("buy", "sell"):
        return _cannot_read(f"the signal line holds no buy or sell side (side={side})", [sig_id])

    read = [sig_id]
    sgn = 1 if side == "buy" else -1
    eligible = rule in WITH_THE_MOVE

    # The 20-second line at this tick: from its line, else from the packet's structure.
    now, now_id, now_field = _exhaustion_now(packet, by_id)
    if now_id:
        read.append(now_id)
    before, before_id = _exhaustion_before(packet, by_id, tick)
    if before_id:
        read.append(before_id)

    # CONDITION 4 (new), DIVERGENCE AT THE SIGNAL'S OWN TICK, by sign. Rests on Markets CLAUDE.md "Dipole research
    # (standing)": "DIVERGENCE -- aligned_flow = imb_level x sign(price_drift)", and "markets are follow-the-leader
    # (a trend = a flow) until the leader exhausts -> new leader, usually opposite". The rule's SIDE puts the drift's
    # sign on the trade's side for the rules in WITH_THE_MOVE. The research's number for "strong" is a crypto
    # measurement and is not carried: any aligned flow below zero is a divergence here. INFERENCES: that the line now
    # at the tick (the 20-second exhaustion line) is the flow the formula means, and that "any negative" stands for
    # "strong".
    if eligible and now is not None:
        aligned = now * sgn
        if aligned < 0:
            return _skip(f"[divergence-at-tick] {rule} goes {side} with the move while the 20-second line at this tick "
                         f"({now}) is on the other side (aligned flow {aligned:.4g}){_via(now_field)}.", [sig_id, now_id])

    # CONDITION 5 (new), THE LEADER WEAKENING. Rests on the same bullet: "EXHAUSTION -- the dipole COLLAPSING toward
    # 0.5 (leader weakening; the MOVE toward balance, NOT the discrete crossing, which is a coin flip)". A trade made
    # with the move, on the line's own side, while that line has moved toward balance since its earlier read (the
    # read just before this tick's trade) and has not crossed. INFERENCES: that "toward 0.5" on the research's scale
    # is "toward 0" on ours, and that the line just before this tick's trade is the earlier read.
    if eligible and now is not None and before is not None:
        a, b = now * sgn, before * sgn
        if b > 0 and 0 <= a < b:
            return _skip(f"[leader-weakening] {rule} goes {side} with the move on the 20-second line's own side, and "
                         f"that line moved toward balance from {before} to {now} since its earlier read{_via(now_field)}.",
                         [sig_id, now_id, before_id])

    # CONDITION 7 (new), THE 60-SECOND DIPOLE LINE STANDS AGAINST THE TRADE, by sign. Rests on CL11's text: "runs with the
    # dipole against them took a second step somewhat less often" (its figure of cells is not carried), and on CX01 and
    # CX02, whose entries need the dipole line on the trade's own side ("Both stay positive", "Both stay negative").
    # A buy with the 60-second line below zero, a sell with it above zero. INFERENCES: that the sentence about a run's
    # first step carries to the entry of these six rules, and that the line at the tick is the dipole line those texts
    # name. CL10, which enters by design while the dipole is on the other side, is in WITH_THE_MOVE but not read here.
    dip, dip_id, dip_field = _dipole_now(packet, by_id)
    if dip_id:
        read.append(dip_id)
    if eligible and rule not in NOT_READ_ON_THE_DIPOLE and dip is not None and dip * sgn < 0:
        return _skip(f"[dipole-against] {rule} goes {side} with the move while the 60-second dipole line at this tick "
                     f"({dip}) stands on the other side{_via(dip_field)}.", [sig_id, dip_id])

    # CONDITION 6 (new), THE BOOK LEANS AGAINST THE TRADE, by sign. Rests on Markets CLAUDE.md "The merged signal
    # architecture": "book imbalance + flow + exhaustion = direction + magnitude". The first level of each side is
    # read: a BUY with more size resting at the offer than at the bid, a SELL with more at the bid than at the offer.
    # INFERENCES: that the imbalance the sentence names is the first level's size of one side against the other, and
    # that its direction is a ground to set aside a trade the other way.
    if eligible:
        bsz, bid_id, bid_field = _book_size(packet, by_id, "bid")
        asz, ask_id, ask_field = _book_size(packet, by_id, "ask")
        if bid_id:
            read.append(bid_id)
        if ask_id:
            read.append(ask_id)
        if bsz is not None and asz is not None:
            against = asz > bsz if side == "buy" else bsz > asz
            if against:
                return _skip(f"[book-against] {rule} goes {side} while the first level holds {bsz} at the bid and "
                             f"{asz} at the offer, which leans against it{_via(bid_field, ask_field)}.", [sig_id, bid_id, ask_id])

    rule_line = next((l["source"] for l in lines if l.get("section") == "rule"), None)
    return _stands(read + ([rule_line] if rule_line else []))


def _exhaustion_now(packet, by_id):
    ln = by_id.get("state:exhaustion")
    if ln is not None:
        g = _fields(ln["text"])
        return (_num(g.get("value")) if g.get("width_s") == EXHAUSTION_WIDTH_S else None), "state:exhaustion", None
    fl = (packet.get("flow_lines") or {}).get("exhaustion")
    if isinstance(fl, dict) and str(fl.get("width_s")) == EXHAUSTION_WIDTH_S and isinstance(fl.get("value"), (int, float)) \
            and not isinstance(fl.get("value"), bool) and math.isfinite(fl["value"]):
        return float(fl["value"]), None, "flow_lines.exhaustion"
    return None, None, None


def _dipole_now(packet, by_id):
    ln = by_id.get("state:dipole")
    if ln is not None:
        g = _fields(ln["text"])
        return (_num(g.get("value")) if g.get("width_s") == DIPOLE_WIDTH_S else None), "state:dipole", None
    fl = (packet.get("flow_lines") or {}).get("dipole")
    if isinstance(fl, dict) and str(fl.get("width_s")) == DIPOLE_WIDTH_S and isinstance(fl.get("value"), (int, float)) \
            and not isinstance(fl.get("value"), bool) and math.isfinite(fl["value"]):
        return float(fl["value"]), None, "flow_lines.dipole"
    return None, None, None


def _exhaustion_before(packet, by_id, tick):
    """The value of `exhaustion_before` and the line it came from; (None, None), as when there is no earlier read at all, unless the
    read is of the 20-second line (every width the packet gives for the exhaustion flow says 20 seconds, and it gives at least one)
    and its time (the `state:before` line's own `known_at_ns`) is a time and not later than the signal's tick."""
    ln = by_id.get("state:before")
    if ln is None:
        return None, None
    t = ln.get("known_at_ns")
    if type(t) is not int or type(tick) is not int or t > tick:
        return None, None
    widths = []
    el = by_id.get("state:exhaustion")
    if el is not None:
        widths.append(_fields(el["text"]).get("width_s") == EXHAUSTION_WIDTH_S)
    fl = packet.get("flow_lines")
    fl = fl.get("exhaustion") if isinstance(fl, dict) else None
    if isinstance(fl, dict):
        widths.append(str(fl.get("width_s")) == EXHAUSTION_WIDTH_S)
    st = packet.get("state")
    si = ((st.get("inputs") or {}).get("strategy_inputs") or {}).get("exhaustion") if isinstance(st, dict) and isinstance(st.get("inputs"), dict) else None
    if isinstance(si, dict) and "width" in si:
        w = si["width"]
        widths.append(type(w) is int and w == int(EXHAUSTION_WIDTH_S) * int("1000000000"))
    if not widths or not all(widths):
        return None, None
    return _num(_fields(ln["text"]).get("exhaustion_before")), "state:before"


def _book_size(packet, by_id, side):
    sid = f"state:book:{side}:1"
    ln = by_id.get(sid)
    if ln is not None:
        return _num(_fields(ln["text"]).get("size")), sid, None
    book = (packet.get("state") or {}).get("book") if isinstance(packet.get("state"), dict) else None
    lv = book.get(side) if isinstance(book, dict) else None
    if isinstance(lv, list) and lv and isinstance(lv[0], dict):
        s = lv[0].get("size")
        if isinstance(s, (int, float)) and not isinstance(s, bool):
            return float(s), None, f"state.book.{side}[0].size"
    return None, None, None

```

Do NOT open these companion files before your challenge is written (they may hold the proposer's reasoning): tools/decider/programs/decider_v2.md, tasks/family-research-20261022/research-union-current/paper-trading-20261123/claims-20261124/decider_v2/README.md

Do NOT run `defend show` on this claim before your challenge is written.

## The admissible evidence, in full

### 1. Rule CL11 at commit 28d4dbb080ff462e1318bd825f0fd858838b91ef (paper_platform/rules/CL11.json)

## CL11 (v2). The price runs against the dipole: against the price

- WHEN: the same moment as CL10.
- TRIGGER: as CL10.
- DECIDED AT: as CL10. No trade if the run has already stepped back or taken a third step by then.
- SIDE: SELL for a run up. BUY for a run down. (Against the price: the other side of CL10.)
- CLOSES WHEN RIGHT: at the run's first step back.
- CLOSES WHEN WRONG: at the run's third step.
- OPENS AGAIN: at the next run's second step.
- READS: as CL10.
- BEHIND IT: no count at the second step. At the first step, runs with the dipole against them took a second step
  somewhat less often in twelve of sixteen cells.

The words relied on: runs with the dipole against them took a second step

### 2. Rule CX01 at commit 28d4dbb080ff462e1318bd825f0fd858838b91ef (paper_platform/rules/CX01.json)

## CX01 · Enter on buying that carries into a new event

**Arm.** Both lines are positive. **At q.** Both stay positive, the print and the bid rise, and q belongs to a different exchange event. Open an upward paper idea.

**Manage.** Keep it while the bid holds at or above q’s bid and both lines stay positive. Close at the first breach.

**Why.** A higher print can be another piece of the same exchange event. A fresh event with a higher bid gives an independent book observation.

The words relied on: Both stay positive, the print and the bid rise

### 3. Rule CX02 at commit 28d4dbb080ff462e1318bd825f0fd858838b91ef (paper_platform/rules/CX02.json)

## CX02 · Enter when selling moves the bid down

**Arm.** Both lines are negative. **At q.** Both stay negative. A reported seller prints below p in a different exchange event, with a lower bid. Open downward.

**Manage.** Close on the first bid above q’s bid or when either line reaches zero or turns positive.

**Why.** A lower print can occur without a new bid, and a print can have an unknown aggressor. Neither establishes this particular selling sequence.

The words relied on: Both stay negative. A reported seller prints below p

### 4. Quoted lines, Markets:CLAUDE.md lines 201-201 (commit 23444fd4d709850ba00942579e1e796f23f6d5a3, sha256 393af0f0d6f5f404942170eb55f76de3c6234c3037734991c8aea6c457c4e022); said by Markets CLAUDE.md as committed; the file names no speaker for these lines as the proposer states; code does not check who said it. The said_by name appears in the cited lines: false

  the DIPOLE line is that figure over the last 60 seconds (crypto: `_dipole_price_overlay.py` on the same commit,

The graph's Source node src:Markets:CLAUDE.md holds sha256 dd5d5e3d375914fefebfa280c5b310d6b9e46d8d040285232da3a774be7ce48b, which differs from the sha256 393af0f0d6f5f404942170eb55f76de3c6234c3037734991c8aea6c457c4e022 of the file bytes (commit 23444fd4d709850ba00942579e1e796f23f6d5a3) the quote was checked against.

### 5. Quoted lines, Markets:CLAUDE.md lines 401-401 (commit 23444fd4d709850ba00942579e1e796f23f6d5a3, sha256 393af0f0d6f5f404942170eb55f76de3c6234c3037734991c8aea6c457c4e022); said by Markets CLAUDE.md as committed; the file names no speaker for these lines as the proposer states; code does not check who said it. The said_by name appears in the cited lines: false

- **The architecture split:** DIPOLE = the FILTER (which turns are real) + fine-resolution

The graph's Source node src:Markets:CLAUDE.md holds sha256 dd5d5e3d375914fefebfa280c5b310d6b9e46d8d040285232da3a774be7ce48b, which differs from the sha256 393af0f0d6f5f404942170eb55f76de3c6234c3037734991c8aea6c457c4e022 of the file bytes (commit 23444fd4d709850ba00942579e1e796f23f6d5a3) the quote was checked against.

### 6. Rule CL01 at commit 28d4dbb080ff462e1318bd825f0fd858838b91ef (paper_platform/rules/CL01.json)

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

### 7. Rule CL03 at commit 28d4dbb080ff462e1318bd825f0fd858838b91ef (paper_platform/rules/CL03.json)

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

### 8. Rule CL06 at commit 28d4dbb080ff462e1318bd825f0fd858838b91ef (paper_platform/rules/CL06.json)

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

### 9. Rule CL13 at commit 28d4dbb080ff462e1318bd825f0fd858838b91ef (paper_platform/rules/CL13.json)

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

### 10. Rule CL15 at commit 28d4dbb080ff462e1318bd825f0fd858838b91ef (paper_platform/rules/CL15.json)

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

### 11. Rule CL16 at commit 28d4dbb080ff462e1318bd825f0fd858838b91ef (paper_platform/rules/CL16.json)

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
