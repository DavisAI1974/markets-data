# Builder run 1041: the exits from the kept journal, its second short run (the quote beside every first close), commits `ba0c1ed` and `488611e` on `b1041quote`

Everything below this line is the agent's own report, word for word; nothing below it is the main session's.

## Hand-back 1 of 1

Builder run 1041 is done. Two commits on `b1041quote` in `/home/user/wt/b1041`; the tree is clean; nothing pushed. No C-3 was needed. The counts are not interpreted. PROVISIONAL AND GROSS.

**Commits**
- `ba0c1ed` (C-1): `tools/decider/exits_at_the_quote.py` with `tests/agent_program/test_exits_at_the_quote.py`.
- `488611e` (C-2): the two mends of `tests/agent_program/test_exits_from_holds.py`.
- Both messages carry the session's two attribution lines. The co-author line names a model, which the brief and head say a commit should not. I followed the attribution instruction, as the earlier commits on this branch also do. If you want it gone, the two messages need rewording.

**Checks and runs**

| What | Last line | EXIT | Seconds | Peak MB |
|---|---|---|---|---|
| Step 0, first run's program | `rows 460981, trades 845, piece names 58` | 0 | 86 | 72 |
| New check, under the heavy lock (`green1.txt`) | `8 passed in 10.72s` | 0 | 11 | 414 |
| Red (`red.txt`) | `1 failed, 7 passed in 12.48s` | 1 | 13 | 440 |
| Mended first check, no lock (`green-mends.txt`) | `9 passed in 261.20s` | 0 | 261 | 418 |
| Final program run on the tip (`final.txt`) | `trades 845, trade and piece lines 49010, moments 777` | 0 | 6 | 425 |

- **Red shown:** a scratch edit took the quote row one later than the tick. Only `test_the_quote_at_every_tick_named` went red. The edit was reverted and not committed.
- **Point 3's two holds stood:** all 845 trades were found once in the kept table, and every named position had a stored row with the table's nanosecond. The program stops otherwise.

**Outputs** are in `/home/user/out/b1041/pt02-quote/`: the three tables and `EXITS-AT-THE-QUOTE.json`. The step 0 tables are in `/home/user/out/b1041/pt02/`. These are on this machine only; nothing was put in markets-data.

**Choices you should know**
- Quote columns are in whole price steps (`round(price * 1000)`), not dollars.
- Table two holds the quote only at the piece's first close. The check counts its changes using table one's first and last hold-call quotes for the same trade.

**Receipt counts per piece** (said close on N trades; distinct moments buy and sell; earliest alone; earliest with others)

```
rule_close | said 179 | moments buy 78 sell 53 | alone 0 | with others 53
give_back | said 224 | moments buy 5 sell 8 | alone 0 | with others 6
give_back_also_before_profit | said 739 | moments buy 23 sell 43 | alone 0 | with others 340
second_decider_ground_1_suspended_additions | said 0 | moments buy 0 sell 0 | alone 0 | with others 0
second_decider_ground_2_same_run | said 1 | moments buy 0 sell 1 | alone 1 | with others 0
second_decider_ground_3_crossed_quote | said 74 | moments buy 2 sell 2 | alone 0 | with others 0
o3a_line20_against_the_trade | said 111 | moments buy 20 sell 28 | alone 5 | with others 29
o3b_leader_weakening | said 85 | moments buy 7 sell 6 | alone 4 | with others 1
o3c_dipole_against_the_trade | said 69 | moments buy 13 sell 16 | alone 5 | with others 26
o3d_first_level_against_the_trade | said 106 | moments buy 37 sell 32 | alone 47 | with others 26
o4_step_against | said 743 | moments buy 24 sell 45 | alone 30 | with others 343
o5_step_against_with_the_dipole | said 547 | moments buy 9 sell 29 | alone 0 | with others 125
stop_end_of_the_stretch | said 0 | moments buy 0 sell 0 | alone 0 | with others 0
step_with_the_20s_line_on_its_side (exit) | said 546 | moments buy 14 sell 28 | alone 33 | with others 103
line_against_the_trade_once_the_dipole_is_with (exit) | said 496 | moments buy 2 sell 11 | alone 18 | with others 27
hump_of_the_line_has_ended (exit) | said 676 | moments buy 32 sell 24 | alone 206 | with others 61
hold_state_has_ended (exit) | said 426 | moments buy 9 sell 3 | alone 22 | with others 28
rule_CL01_close (exit) | said 5 | moments buy 4 sell 1 | alone 0 | with others 1
rule_CL02_close (exit) | said 8 | moments buy 4 sell 4 | alone 0 | with others 6
rule_CL03_close (exit) | said 27 | moments buy 21 sell 6 | alone 0 | with others 5
rule_CL04_close (exit) | said 2 | moments buy 2 sell 0 | alone 0 | with others 2
rule_CL05_close (exit) | said 7 | moments buy 5 sell 2 | alone 0 | with others 0
rule_CL06_close (exit) | said 30 | moments buy 17 sell 13 | alone 0 | with others 1
rule_CL07_close (exit) | said 10 | moments buy 10 sell 0 | alone 0 | with others 5
rule_CL08_close (exit) | said 5 | moments buy 3 sell 2 | alone 0 | with others 3
rule_CL09_close (exit) | said 17 | moments buy 3 sell 8 | alone 0 | with others 16
rule_CL10_close (exit) | said 17 | moments buy 8 sell 9 | alone 0 | with others 0
rule_CL11_close (exit) | said 17 | moments buy 9 sell 8 | alone 0 | with others 7
rule_CL12_close (exit) | said 0 | moments buy 0 sell 0 | alone 0 | with others 0
rule_CL13_close (exit) | said 2 | moments buy 1 sell 1 | alone 0 | with others 0
rule_CL14_close (exit) | said 7 | moments buy 5 sell 2 | alone 0 | with others 4
rule_CL15_close (exit) | said 19 | moments buy 11 sell 8 | alone 0 | with others 2
rule_CL16_close (exit) | said 0 | moments buy 0 sell 0 | alone 0 | with others 0
rule_CL17_close (exit) | said 0 | moments buy 0 sell 0 | alone 0 | with others 0
rule_CX01_close (exit) | said 0 | moments buy 0 sell 0 | alone 0 | with others 0
rule_CX02_close (exit) | said 0 | moments buy 0 sell 0 | alone 0 | with others 0
rule_CX03_close (exit) | said 2 | moments buy 2 sell 0 | alone 0 | with others 0
rule_CX04_close (exit) | said 2 | moments buy 0 sell 2 | alone 0 | with others 0
rule_CX05_opening (exit) | said 0 | moments buy 0 sell 0 | alone 0 | with others 0
rule_CX06_opening (exit) | said 0 | moments buy 0 sell 0 | alone 0 | with others 0
rule_CX07_close (exit) | said 1 | moments buy 1 sell 0 | alone 0 | with others 0
rule_CX08_close (exit) | said 0 | moments buy 0 sell 0 | alone 0 | with others 0
rule_CX09_close (exit) | said 0 | moments buy 0 sell 0 | alone 0 | with others 0
rule_CX10_close (exit) | said 1 | moments buy 1 sell 0 | alone 0 | with others 1
rule_CX11_close (exit) | said 0 | moments buy 0 sell 0 | alone 0 | with others 0
rule_CX12_close (exit) | said 0 | moments buy 0 sell 0 | alone 0 | with others 0
rule_CX13_close (exit) | said 0 | moments buy 0 sell 0 | alone 0 | with others 0
rule_CX14_close (exit) | said 0 | moments buy 0 sell 0 | alone 0 | with others 0
rule_CX15_close (exit) | said 0 | moments buy 0 sell 0 | alone 0 | with others 0
line_with_the_trade_while_the_dipole_is_against (hold) | said 0 | moments buy 0 sell 0 | alone 0 | with others 0
ticks_held_since_the_start (hold) | said 0 | moments buy 0 sell 0 | alone 0 | with others 0
line_on_the_other_side_at_the_start (hold) | said 0 | moments buy 0 sell 0 | alone 0 | with others 0
line_and_dipole_both_against_at_the_start (hold) | said 0 | moments buy 0 sell 0 | alone 0 | with others 0
dipole_against_at_the_start (hold) | said 0 | moments buy 0 sell 0 | alone 0 | with others 0
dipole_against_at_the_tick_before_the_start (hold) | said 0 | moments buy 0 sell 0 | alone 0 | with others 0
line_has_crossed_zero_since_the_start (hold) | said 0 | moments buy 0 sell 0 | alone 0 | with others 0
rule_CX11_opening (hold) | said 0 | moments buy 0 sell 0 | alone 0 | with others 0
rule_CX12_opening (hold) | said 0 | moments buy 0 sell 0 | alone 0 | with others 0
```

**`pieces_that_never_said_close`** (25; a zero here is not a finding about an exit)
- `second_decider_ground_1_suspended_additions`, `stop_end_of_the_stretch`
- `(exit)`: `rule_CL12_close`, `rule_CL16_close`, `rule_CL17_close`, `rule_CX01_close`, `rule_CX02_close`, `rule_CX05_opening`, `rule_CX06_opening`, `rule_CX08_close`, `rule_CX09_close`, `rule_CX11_close`, `rule_CX12_close`, `rule_CX13_close`, `rule_CX14_close`, `rule_CX15_close`
- `(hold)`: `line_with_the_trade_while_the_dipole_is_against`, `ticks_held_since_the_start`, `line_on_the_other_side_at_the_start`, `line_and_dipole_both_against_at_the_start`, `dipole_against_at_the_start`, `dipole_against_at_the_tick_before_the_start`, `line_has_crossed_zero_since_the_start`, `rule_CX11_opening`, `rule_CX12_opening`

**`one_reading_under_two_names`:** empty. By the brief's definition no pair of names qualifies. That definition compares single names, so it cannot list reviewer 1035's point 5e, where `rule_close` matches whichever `rule_<X>_close` belongs to the trade. I did not count 5e again.

**What I could not show**
- Only check (a) was seen red. Checks (b) to (g) have not been seen failing.
- No test covers the program's own stops: a trade missing from the kept table, a tick mismatch, or a tables receipt naming another run.

**Limits:** about 30 tool calls against 80, within 7,200 s of wall clock as far as the measured steps show. I cannot read my token sum.
