# Reviewer run 307 (Opus): ticket 01, the ten challenges

Everything below this line is the agent's own report, word for word; nothing below it is the main session's.

## Hand-back 1 of 1

# Reviewer run 307 (Opus): ticket 01, the ten challenges

All ten files are written to `/home/user/briefs-01/challenge-<id>.json`. Each one loads as JSON and has exactly the nine keys. Each has 2 alternatives of my own and 2 or 3 falsifiers. `saw_proposer_reasoning` is false in all ten.

- **0a407e8e67f2**: The decider (`decider_v1.py:113-117`) uses the 20-second flow taken when an older dipole event was born, which `CLAUDE.md:189` calls the EXHAUSTION line. It puts the rule's side where the research has the price drift's sign. So the skip may be using the flow as a direction call, which `CLAUDE.md:386` warns against, rather than the S36 divergence read. The [figure deleted] and the 65% are crypto figures, and no ground speaks to natural gas. 4 objections.
- **1181790d9124**: CL10's trigger already requires the dipole to stand against the run, so condition 4 vetoes the very case CL10 exists to test. Also, `decider_v1.py:16` says rules that read the dipole themselves are left out, yet CL10 (which reads `dipole_60s`) is in the list at `:18`. 2 objections.
- **323056d84ffe**: CL06's clause is part of CL06's own trigger, so for CL06 the skip never changes anything. Also, `int()` at `:99` gives None for a decimal price such as `3.456`, and the condition then never fires. The program does not check that the signal is an opening. 2 objections.
- **35483ba837ea**: CX13 and CX14 warn about adding to their own open position. An opening by another rule is a separate trade, not an addition. `:76` also accepts a "suspend additions" row from any rule. 1 objection.
- **6d8dc1215509**: The CL03 and CL09 lines ("at the next run's start") only restate when those triggers can occur; they forbid nothing. The skip changes decisions only for CL13 and CL06, whose own texts allow a second opening on one run. 2 objections.
- **70bed7b1dcb9**: The program ends the warning when any newer row of the same trade appears (`:77-78`), not on CX13's release or exit conditions. It also checks neither "CX13 or CX14", "earlier" nor "this run". 3 objections.
- **745ef90b26ed**: Both quotes are about CL06's own subject (the second one is CL06's title), and nothing given reaches other rules. 1 objection.
- **7462ce3792e0**: `packet.py:81-82` record the flow at the end of the event's birth second. A 20-second figure from minutes earlier need not match the line at the signal. Also, `:113` picks the event made known last, which need not be the one born last. 1 objection.
- **848f86d33b38**: The rules that are tied to one start or one second step per run cannot signal twice on a run, so the skip only acts where the rule texts allow a repeat (CL13, CL06, CL15). 1 objection.
- **c10adfa966f0**: `CLAUDE.md:382-383` put the dipole's balance at 0.5, which suggests a 0-to-1 scale. If so, [figure deleted] on the research's scale would be -0.40 on (bought − sold)/(bought + sold), or would mean nothing on it. 1 objection.

What remains open across the claims: the formula, time span and scale of `imb_level` in S36; how bid and ask are written on the signal line; the side field and row kinds of CX rows; and the rule files that no brief admits (CL04, CL05, CL07, CL08, CL12, CL14, CL17, CX*).

**What I opened, in all:**
- From `BRIEF_STANDING_20261124.md`: the "Every agent" and "A reviewer" sections, plus the 2026-11-29 twenty-eighth-session section.
- `run-plans/run-0307.json`.
- The ten briefs.
- Markets `tools/decider/programs/decider_v1.py` at `04f4378`. The sha256 I measured matches the brief; the printed copy differs by one blank line.
- Markets `CLAUDE.md` at `b134dc4`, lines 183-195 and 377-390. Its sha256 matches the brief, which notes the graph's Source node holds a different one.
- Markets `tools/kgraph/packet.py` at `537749a`, lines 75-90.
- Twelve rule files at `28d4dbb` (CL01, CL02, CL03, CL06, CL09, CL10, CL11, CL13, CL15, CL16, CX13, CX14), only their SIDE, OPENS AGAIN, "Not while" and "Suspend additions" sentences.

I did not open any claim file, `decider_v1.md`, the README, a report, a Claim node, `defend show` or any record of a paper run.

**Tool calls, 10 by name:** Bash ×8, Read ×1, plus this SubagentHandback. A scratch script is in `/tmp/claude-0/-home-user/12f2ef02-27d9-5b3b-b967-cc8576ca5dd8/scratchpad/`.
