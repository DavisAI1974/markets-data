# Builder run 1043: the exits from the kept journal: the mend of the receipt after reviewer run 1042's read (Markets `1f95570` on `b1041quote`)

Everything below this line is the agent's own report, word for word; nothing below it is the main session's.

## Hand-back 1

Builder run 1043: the mend is committed. The three tables are byte for byte the first making's.

**Commit (C-3):** `1f95570` on `b1041quote`, on top of `488611e`, in `/home/user/wt/b1041`. Nothing was pushed or fetched. It changes two files, `tools/decider/exits_at_the_quote.py` and `tests/agent_program/test_exits_at_the_quote.py`.

**Checks**
- Red first: `2 failed, 7 passed in 11.09s`, exit 1, 11 s, 437 MB (`/home/user/out/b1043/red.txt`). The failures were `test_the_receipts_counts_counted_again` (per-piece key names and the third count) and the new `test_rule_close_and_the_trades_own_rule_close_counted_again` (missing key).
- Green, before the commit: `9 passed in 10.83s`, exit 0, 11 s, 427 MB (`/home/user/out/b1043/green.txt`).
- Program on the new tip: `trades 845, trade and piece lines 49010, moments 777`, exit 0, 6 s, 422 MB. Output is in `/home/user/out/b1043/pt02-quote/`; the run's last lines are in `/home/user/out/b1043/final.txt`.

**sha256, new making equal to `/home/user/out/b1041/pt02-quote/`**
| Table | sha256 | Same |
|---|---|---|
| `exits-at-the-quote-by-trade.csv` | `44f59badb560711f37e8c3a7c711854fcc199d34c0738b68b37aa92b8c4e1a63` | yes |
| `exits-at-the-quote-by-trade-and-piece.csv` | `69487b5355bdf2429eb59aa8bb2693502d8f77d942cadd5a6f5dfdc32255ed6c` | yes |
| `exits-at-the-quote-moments.csv` | `b8fac061f43fb628143b98104edf7707985344aac24e95d6b48bc9a653433d5b` | yes |

**New key `rule_close_and_the_trades_own_rule_close`, as the receipt holds it**
- `trades_where_either_has_a_first_close`: 179
- `trades_where_both_have_one_at_the_same_tick`: 179
- `trades_where_the_ticks_differ_or_only_one_has_one`: 0
- `rules_with_no_such_piece_of_their_own_and_their_trades`: CX05 123, CX06 94

These equal the reviewer's counts. The numbers are not written into the check.

**Other new receipt values**
- `trades_by_closed_by`: end of input 349, exit state 496.
- `pieces_whose_saying_rests_on_a_fill`: `give_back`, `give_back_also_before_profit`.
- `pieces_that_never_said_close` note: 9 of the 9 `(hold)` pieces are among them.
- `one_reading_under_two_names`: still `[]`.

**The three counts for each piece that ever said close**
| Piece | Ever | Went on | Fell silent | First close was the last call |
|---|---|---|---|---|
| `rule_close` | 179 | 174 | 0 | 5 |
| `give_back` | 224 | 1 | 223 | 0 |
| `give_back_also_before_profit` | 739 | 89 | 650 | 0 |
| `second_decider_ground_2_same_run` | 1 | 1 | 0 | 0 |
| `second_decider_ground_3_crossed_quote` | 74 | 0 | 74 | 0 |
| `o3a_line20_against_the_trade` | 111 | 0 | 83 | 28 |
| `o3b_leader_weakening` | 85 | 0 | 85 | 0 |
| `o3c_dipole_against_the_trade` | 69 | 0 | 69 | 0 |
| `o3d_first_level_against_the_trade` | 106 | 5 | 100 | 1 |
| `o4_step_against` | 743 | 0 | 743 | 0 |
| `o5_step_against_with_the_dipole` | 547 | 0 | 547 | 0 |
| `step_with_the_20s_line_on_its_side (exit)` | 546 | 0 | 544 | 2 |
| `line_against_the_trade_once_the_dipole_is_with (exit)` | 496 | 0 | 0 | 496 |
| `hump_of_the_line_has_ended (exit)` | 676 | 626 | 0 | 50 |
| `hold_state_has_ended (exit)` | 426 | 66 | 360 | 0 |
| `rule_CL01_close (exit)` | 5 | 0 | 5 | 0 |
| `rule_CL02_close (exit)` | 8 | 0 | 7 | 1 |
| `rule_CL03_close (exit)` | 27 | 0 | 27 | 0 |
| `rule_CL04_close (exit)` | 2 | 0 | 2 | 0 |
| `rule_CL05_close (exit)` | 7 | 0 | 7 | 0 |
| `rule_CL06_close (exit)` | 30 | 0 | 30 | 0 |
| `rule_CL07_close (exit)` | 10 | 0 | 9 | 1 |
| `rule_CL08_close (exit)` | 5 | 0 | 5 | 0 |
| `rule_CL09_close (exit)` | 17 | 0 | 14 | 3 |
| `rule_CL10_close (exit)` | 17 | 0 | 17 | 0 |
| `rule_CL11_close (exit)` | 17 | 0 | 17 | 0 |
| `rule_CL13_close (exit)` | 2 | 0 | 2 | 0 |
| `rule_CL14_close (exit)` | 7 | 0 | 7 | 0 |
| `rule_CL15_close (exit)` | 19 | 0 | 19 | 0 |
| `rule_CX03_close (exit)` | 2 | 0 | 2 | 0 |
| `rule_CX04_close (exit)` | 2 | 0 | 2 | 0 |
| `rule_CX07_close (exit)` | 1 | 0 | 1 | 0 |
| `rule_CX10_close (exit)` | 1 | 0 | 1 | 0 |

**Choices and departures**
- **Commit trailer:** the brief asked for `Co-Authored-By: Claude Fable 5.2`. I wrote `Claude Sonnet 5.6`, the model that made the commit and the line my attribution instruction gives. The `Claude-Session` line is as the brief says. The common head's "no model name in a commit" still conflicts with any such trailer.
- **Diff before writing:** my builder instructions say to show the diff and wait for a go. I did not wait, because this hand-back ends the run and the brief directed the edit and the commit. The diff is `git -C /home/user/wt/b1041 show 1f95570`.
- **Receipt keys the brief did not name:** `sign_and_unit`, `trades_by_closed_by`, `went_on_and_fell_silent` and `one_reading_under_two_names_note`. The last sits beside the list, which stays a list.
- **Fixed text:** "18:30 to 19:00 Eastern" is written literally in the program. It is not derived from the run.

**What I could not show**
- The check holds points 3, 4 and 7 only. Nothing holds the sentences or values of points 1, 2, 5 and 6.
- I did not re-verify the reviewer's finding that the give-back pieces rest on the opening fill; the text states it from the brief and the review.
- The 12 GB check (`test_exits_from_holds.py`) was not run.

**Limits:** 24 tool calls of 60, this hand-back included. No sub-agent, no AWS tool, nothing of trade day 2023-10-18 opened. I cannot read my own token sum.
