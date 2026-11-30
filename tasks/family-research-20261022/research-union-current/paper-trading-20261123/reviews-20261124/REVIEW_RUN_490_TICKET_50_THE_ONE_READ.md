# Reviewer run 490 (Opus): ticket 50, the one read of builder 489's entries

Everything below this line is the agent's own report, word for word; nothing below it is the main session's.

## Hand-back 1 of 1

# Reviewer run 490 (Opus): ticket 50, the one read of builder 489's entries

Read at Markets 1838d8b and 6fc6e95. I ran no checks, put no lines back and changed nothing.

**1. Known at its tick.** None of the 12 pieces or 64 rule entries reads `after.`, `afterwards/`, a trade's end or length, or a count over the trade day.
- Piece 19 (`closing_pieces.py:241-251`) reads the 20-second line at `opened_tick`.
- Piece 21 (`:280-292`) compares the line's sign at `opened_tick` with its sign now. That is not "crossed since the start". Case: start +0.3, then -0.1, now +0.2. The trade has outlasted its hump, but the entry says "no reading".
- Nothing checks that `opened_tick` and `opened_before_tick` come before `tick` (`closing_options.py` AtTick additions).

**2. Invented figures.** I found no cut-off. Two sayings go wider than the record:
- Piece 14 (`:149-150`) says "down", and reads no exhaustion-line base. The record at decisions:11307 says the words stand "FOR THE UPS UNDER THE EXHAUSTION-LINE BASE ONLY"; for the downs they "move nothing".
- Piece 22 (`:254-264`) needs the line and the dipole both against. The record at 11004 says "what stays is THE DIPOLE'S SIDE ... the line adds little". The entry's own `predicts` (`:367`) names the dipole alone. Case: dipole against, line with. The record leans long; the entry says "no reading".

**3. Picking.** `picking_as_run_9c738b13` (`closing_options.py:397-414`) is untouched by the diff. `row_deciders.py:334` hands it only `_read`, which is the 13. Nothing in `closing_pieces` is imported anywhere else, so no new saying reaches the run's picking. p11 (`test:545-568`) uses real hold calls. In it every rule entry and the five start-based pieces say "no reading", because `signals_now` and `opened_tick` are not carried. It never sets a new entry to "close" against a give-back "stay".

**4. Rule entries.** They are made from `research_rules_pieces.pieces_table` (`:66-93`), not typed one by one. CX05 and CX06 have `"direction": "buy"/"sell"` and `"when_confirmed": "exit"`; their titles read "Exit an upward / a downward position". "close on the trade's side" (`:418-419`) matches those words. The four "not said" are CX13 and CX14 openings and CX05 and CX06 closes; each carries `kind_note` and "not said in its file" (`:454,468`).

**5. Table.** It has a line for each of pieces 12 to 28 and FRL 1 to 20. The reasons for 18, 20 and 27 agree with inventory lines 35, 37 and 44. Piece 23's second lead, "dipole on their side and rule `not` ends sooner, ups 24|29|45", is in no line.

**6. Claims.** There are 76: 12 pieces with `outcome_seen=True` (not eleven; piece 17's claim is included) and 64 rules with `outcome_seen=False` (`:609`). The research did count rules on the three trade days: CX03/CX04 at 11309-11310, CX11/CX12 at 11386-11390, and the whole list at 11264-11272. The rule claims' mechanisms do not carry "CX03 DOES NOT STAND AS TOLD" or "CX13/CX14 WITHDRAWN". Piece 23 keeps "a lead" in its label and mechanism.

**7. Checks.**
- p8 (`test:345-389`) compares the module with a copy of its own logic in the test. Its last assert only needs fewer than six silent pieces, and the start pieces are tested with one opening (`ticks[1]`).
- p10 (`:528-542`) compares the table with a list the builder also wrote. It checks only that each reason starts with a set phrase, not that the reason is true.
- Piece 17 (`:224-230`) says "stay" on every carried tick. It never changes, so its falsifier cannot be seen in its saying.

**8. Carry list.** All four fields are known at or before their tick. Piece 21 needs one more: whether the line crossed zero since the opening, or the hump at the opening against the hump now.

## Open after this read
For the builder:
- `closing_pieces.py:280-292`: read "since", not two signs; add the field piece 21 needs to `AtTick`.
- `closing_options.py` AtTick: refuse an `opened_tick` or `opened_before_tick` later than `tick`.
- `closing_pieces.py:149-150`, `:315-326`: keep piece 14's saying to what 11307 states, or name the widening in its saying and claim.
- `closing_pieces.py:254-264`, `:363-368`: make piece 22's saying and `predicts` agree with 11004.
- `closing_pieces.py:604-611`: set `outcome_seen` and cite lines for the rule entries the research counted; carry CX03's and CX13/CX14's status into the mechanism.
- `closing_pieces.py:547`: add piece 23's second lead to its table line.
- `test:545`: add a case where a new entry says "close" while the give-back says "stay".

For the main session: piece 17's constant "stay".

Beyond the ticket (speculation): p9 builds `signals_now` from `afterwards/rules-say`; why that table lives in `afterwards/` I did not read.

Tool calls: Read 6, Bash 7, Grep 1.
