# Builder run 489 (Sonnet): ticket 50, every research piece an entry of the options register

Everything below this line is the agent's own report, word for word; nothing below it is the main session's.

## Hand-back 1 of 1

# Builder run 489 (Sonnet): ticket 50, every research piece an entry of the options register

Pushed to `ccr-e06e2ba0-esr681`; tip is merge `5562c1f`. Two commits of mine: `1838d8b` (kinds, 12 pieces, 64 rule entries, table, picking check, claims) and `6fc6e95` (rule-claim quote fix). Both merged with others' pushes.

## What is in
- `tools/decider/closing_options.py`:
  - `Option` gains `kind`, `kind_note`, `saying`, `columns_made_by` and `says_as`. `register` refuses a kind outside entry/hold/exit.
  - `AtTick` gains `opened_tick`, `opened_before_tick`, `ticks_held`, `signals_now` and `side`.
  - The 13 get their inventory kinds. `REGISTER` still holds the 13; `read_all` and `picking_as_run_9c738b13` are untouched in behaviour.
- `tools/decider/closing_pieces.py` (new):
  - `PIECES` has 12 entries: pieces 12, 13, 14 (two), 15, 16 (two), 17, 19, 21, 22 and 23.
  - Piece 15 is the only two-kind entry: entry says up/down, exit says close/stay.
  - `register_rules(platform)` makes 64 entries from the rule files and `research_rules_pieces.pieces_table`. Counts: 26 entry, 2 hold, 32 exit, 4 not said (CX13 and CX14 openings, CX05 and CX06 closes). The not-said four carry `kind_note`.
  - `read_pieces` and `read_by_kind` read them. `TABLE` has one line per piece 12 to 28 and per further-research item 1 to 20. `claims()` builds the claims.

## Table: pieces without an entry
- 18: a classification made afterwards.
- 20: no column known at its tick holds it; needs the line's first ten reads carried, and the calm/middle/moving cut has no figure on record.
- 27: a classification made afterwards.
- 28: a measure, not a piece.
- FRL 13 has an entry (piece 23). The other FRL items are questions with no reading on record.
- Pieces 24 to 26 map to the rule entries.

## Checks
`tests/agent_program/test_closing_options.py`, with `PLATFORM_DIR=/home/user/wt/paper-trading-platform`:
- Old tests: 11 passed in 63 s (the fixture runs the existing 50-row run program, as before). Note: this is over the 60 s light line, by 3 s.
- New tests: 12 (p7 to p12). The fast five (p7, p10, p12, p9_the_32) pass in 0.26 s. The walk-based ones (p8 x4, p9_each) passed together in 20 s. p11 passed in 42 s.
- p11 holds the picking to 232 real hold calls of the first 50 rows: same action, same picked name, the 13 dispositions byte for byte, and `not picked` on every added entry.
- On those 50 ticks three pieces never spoke: step_with_the_20s_line_on_its_side, line_with_the_trade_while_the_dipole_is_against and line_has_crossed_zero_since_the_start. They said "no reading" every time, and each saying was still laid against the stored values tick by tick, so the coverage check passes by design, not because all 12 pieces spoke. The second-depth sizes of piece 12 are not read; only the first depth is.
- Rule entries on these ticks:
  - The rule-entry check builds each tick's `signals_now` from the stored rules-say table words (a real record rewritten as journal signal rows; separated and labelled `# change:` in the file).
  - On the 50 ticks, CL09 and CX01 opening said up once and CL10 said down once.
  - Every close said "no reading", except CL11's, which said "stay" on all 50 ticks.
- Trade day 2023-10-18 was not opened. No engine, stretch or decider was run by me beyond that existing fixture.

## Claims (point 7)
- 76 claims (12 pieces + 64 rules), all registered on a scratch copy of the graph, 0 refused. Claim files are at `/home/user/out/b489/claims-ticket50-run489.json`, with per-claim files in `/home/user/out/b489/claim-files/`.
- The tool's output is `/home/user/out/b489/register-output.jsonl`.
- The scratch graph is `/home/user/tmp-pytest/b489-graph`, with a scratch-only `run:0489` node. The claims point at code commit `6fc6e95`, whose `closing_pieces.py` sha256 is `520bae56c4052ef87d786a6de8da30333e74a093e6493664d6f60bb92165b3af`; the platform commit is `2a287d7`.
- The main session writes into the real graph, which needs the real `run:0489` node first. If the platform moves on, the rule claims should be re-registered at its new commit.

## Open, for the main session or Greg
1. The pieces need the run program to carry `opened_tick`, `opened_before_tick`, `ticks_held` and `signals_now`. It does not yet; until it does, those pieces say "no reading, not carried". That is a change to the run program, not made here.
2. Eleven of the 12 piece claims declare `outcome_seen: true`, because the research counts are cited. The exception is `ticks_held_since_the_start`, which makes no claim about outcome beyond its cited count. The 64 rule claims declare `false`. Say if you want the declaration different.
3. The exit-kind openings (CX05, CX06) say "close" when the rule fires on the trade's side. That follows builder 470's "on its side" reading; Greg may read it otherwise.
4. Piece 23's code reading (pre-birth moments 2 to 4, reviewer 471) was not re-checked.

Tool calls by name: Bash 33, Read 12, Write 1, Edit 0, Grep 0, Glob 0; about 46 in all, counted by hand, so approximate (limit 130).
