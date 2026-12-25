# Builder run 1019 (Sonnet), ticket 50, job D of the wiring build plan: the laid lines, which starts send an order, the size among a kind's own starts, the book in a question's state

Its plan and brief: `run-plans/run-1019.json`, `run-plans/briefs-s41-20261225/run-1019.md`; the messages sent to it: `run-plans/briefs-s41-20261225/run-1019-messages-as-sent.md`. Working copy `/home/user/wt/b1019`, branch `b1019wiringD`. Its hand-backs, word for word.

## Hand-back 1: D4, D2 and D3 committed; D1 built, uncommitted, stopped on the second failure of one check

BUILDER RUN 1019, ticket 50 job D. D4 built and green: YES. D2: YES. D3: YES. D1: built, NOT green and NOT committed (stopped on the second-failure rule). Your five D-a to D-f items: NOT done (D-b already holds for laid trades).

WHERE: /home/user/wt/b1019, branch b1019wiringD. Nothing pushed, fetched or pulled.
- D4 `598aff5fe0012ba006b1c190972fdeeeb9dfd81a`
- D2 `ef0911d36a176a1c63afffc52ed0c50bf962c1eb`
- D3 `325a17f063b1f02cf93cda72dc748bbd353f9ae4` (tip)
- D1 is uncommitted in the working copy (row_deciders.py, paper_from_rows.py, test_wiring_job_d.py, new test_wiring_job_d_laid.py). Copies: /home/user/out/b1019/d1-uncommitted.diff and d1-test_wiring_job_d_laid.py.
Trailers are the common head's two lines (Claude Fable 5.2), not the system reminder's Sonnet line.

WHAT THE CODE DOES NOW
- D4: the rows feed exposes `book`, so a question's state holds every level behind the platform's guard. The D4 check also holds job C's state hash equal to the platform's with the book in state.
- D2: `--order-rules`, `--program`, `--picking`, `--picked-exit`, all validated before a row is read and written in the header. Default is every rule and decider_v2. With a list, every other name (managers included) goes into `answers_off`. New `programs/decider_take_where_readable.py` skips only what it cannot read; the seven conditions are journaled beside each start. Its claim is data in the file, not registered.
- D3: each start's size (`flow_bought_20s + flow_sold_20s`) is placed few/middle/many among its own kind and direction "so far in this run"; "no reading" with the count when fewer than three.
- D1 (uncommitted): all the listed start kinds are laid beside 43 exits, one paper result line per start and exit, "open at the end of the stretch" where none closes. Stored program starts are not laid, and the header says so. Each laid start now carries `laid_number`, because several humps can begin at one tick (7750 and 7757), and the stored lines hold them all too.

CHECKS (each under /home/user/out/bin/peak; outputs in /home/user/out/b1019/)
On the D3 commit, or a working copy whose checked file is unchanged by D1:
| check | last line | peak MB |
|---|---|---|
| test_wiring_job_d.py (D3 state) | 8 passed, EXIT 0 | 4161 |
| test_row_feed_run.py | 32 passed, 1 skipped, EXIT 0 | 4133 |
| test_closing_options.py | 34 passed, EXIT 0 | 4505 |
| test_gate_on_rows.py | 16 passed, EXIT 0 | 487 |
| test_cl_rules_files.py | 12 passed, EXIT 0 | 478 |
| test_decider_carried.py | 15 passed, EXIT 0 | 4246 |
| test_paced_gate.py | 7 passed, EXIT 0 | 478 |
| test_feed_rows.py (working copy) | 50 passed, 11 skipped, EXIT 0 | 3974 |
| test_row_feed_seat.py (working copy) | 17 passed, EXIT 0 | 391 |
| test_closing_pieces_register_claims.py (working copy) | 5 passed, EXIT 0 | 657 |
| test_wiring_job_d.py -k d1 (with D1 code) | 1 passed, EXIT 0 | 3164 |

- The last three ran in the working copy because in my git-less export they fail or skip on git calls (1 failure in feed_rows, 3 in register_claims).
- The 11 feed_rows skips say the platform at /home/user/wt/paper-trading-platform is 43bd591 and the checks stand on de2d342.
- The row_feed_run skip is a kept record that is not on this machine.
- D4 was red before the change ("the feed exposes no book") and green after.
- Never run: test_decider.py and test_research_steps.py. The latter names `feed_rows`, a file I did not change. test_no_figure_cuts... was not run.

FAULTS IN MY OWN CHECKS, FIXED ONCE (no assertion weakened)
- D2: the packet capture kept the last packet built for a signal (a later hold call's) instead of the one the decider was asked with. The D3 run queued before that fix showed the same failure again, from the old snapshot.
- D3: the stored-size sum broke on empty values outside the stretch.

WHY I STOPPED ON D1
`test_d1_every_start_is_beside_every_exit_and_a_laid_trade_says_what_it_cannot_read` failed twice.
1. Line 134, `504 == 506`: duplicate hump starts at one tick. Fixed with `laid_number`.
2. Line 152, `TypeError: '<=' not supported between instances of 'NoneType' and 'int'`: the check reads `x.get("position")` from journal signal rows, which carry no such key.

The untried fix is to build `closes` from `d.signal_log`, which holds (row, place). The output is d1-second.txt; the other 4 D1 checks passed there.

D1 STARTS AND ENDS against the stored lines (18:30-19:00, trade day 2023-10-02)
- Stored and laid agree for: ask-run first 96, second 29; bid-run first 37, second 15; hump no-trade 13, on-trade 30; leg first 20, second 8; CL03 36, CL04 2, CL05 8, CL06 36, CL07 10, CL08 5, CL09 30, CL10 17, CL11 17, CL13 2, CL14 7, CL15 22, CX01 1, CX10 1.
- Differ, each listed with its reason: CL01 5 and CL02 12 stored, 0 laid (cannot arm on the engine-alone walk the check uses). CX13 4 and CX14 2 stored, 0 laid; CX03 3, CX04 2 and CX07 1 laid, 0 stored (warm rows clear the session's open ideas).
- Other sides of CL06/CL15 laid: 58.
- Ends, compared at the same tick + open at the end, with no difference: exit state 257 + 185, hold state 290 + 152, hump end 356 + 0. Where the quote differs between the stored tick and the first tick after the moment, the result is listed rather than compared.
- A shorter stretch writes the same lines up to its end.

THE PAPER TEST COMMAND (do not start the full half hour yet, see SIZE)
```
python3 -m tools.decider.paper_from_rows --rows /home/user/out/rows/20231002 --platform <platform> --data <markets-data checkout> --trade-day 2023-10-02 --from-ns 1696199400000000000 --to-ns 1696201200000000000 --expect-rows 2271 --plan ngx3-12be6ea6e40347def5f574b1c2f36093bba99200-decidercall.json --go <go file> --first 50 --program decider_take_where_readable --picking picking_exit_state_alone
```
- For one named exit, replace the picking with `--picking picking_one_named_exit --picked-exit "<exit option name>"`.
- Without `--order-rules`, every rule's starts send an order.
- Without the decidercall plan there are no hold calls.
- A go whose `given_by` begins "a check" is honoured only with `rows_at_most` of 50 or fewer.

MEASURED
Run path on 50 rows of the stretch (with D1 code), file size divided by 50:

| file | bytes | a tick |
|---|---|---|
| events.jsonl (platform journal) | 13.4 MB | 268 KB |
| holds.jsonl | 11.5 MB | 230 KB |
| ticks.jsonl | 9.8 MB | 195 KB |
| laid.jsonl | 168 KB | 3.4 KB |
| signals.jsonl | 74 KB | 1.5 KB |
| starts.jsonl | 47 KB | 0.9 KB |

- Time: whole tick mean 6.6 ms; laid step mean 0.12 ms, most 2.7 ms. Max RSS 3.2 GB.
- Engine-only walk over all 2,271 ticks: 506 starts, 21,758 result lines, 8.46 MB of laid lines (3.7 KB a tick); laid step mean 0.64 ms, most 3.4 ms.
- Job A's opening records at the end of the half hour: 200 open signals keep 281 ticks, 16.0 MB. Nothing is pruned.
- A crude linear projection to the trade day's 820,670 rows gives about 5.8 GB of opening records and 3.1 GB of laid lines. It is a projection, not a measurement.

YOUR MESSAGE (msg-1019-1)
- The second-failure rule was already tripped, so I made no edits after it arrived. I did not read reviewer 1022's file.
- SIZE (D-c): not done. Per-hold-call raw and gzip bytes are not measured. `Driver.holds` and `Driver.rows` still hold everything in memory and nothing is written gzip. The half hour must not be run until this is done.
- D-b: holds for laid trades in D1. They read exits only after the origin, and the exit-state ends matched with no difference.
- D-d: laid trades get their "open at the end" lines in D1. Order trades open at the end get no line, and the header words are not written.
- D-e and D-f: header and go-file words are not written.
- D-a: I did not edit 1015's lines. In original numbering my hunks are not on 524-525. One 4-line hunk sits at original line 470 of row_deciders.py, near the line-459 area, so bring those together by hand. Laid lines of `rule_CX05_opening (exit)`, `rule_CX06_opening (exit)` and rule entry readings are not results until the mend is in. Then rerun test_wiring_job_d.py, test_wiring_job_d_laid.py, test_decider_carried.py, test_closing_options.py and the register-claims check.

OTHER THINGS FOR YOU
- `after_stretch.py` line 67 writes by="decider_v2 from the stored rows" even when the other program ran.
- `closing_pieces.py` line 74 cites `row_deciders.py:314` for `run.origin_tick`, and my edits move that line.
- The new program's claim needs registering.
- Read in part only: I read ranges of the platform's session.py, signal_packet.py, row_deciders.py and closing_options.py.
- Tool calls: 108 before this hand-back (Bash 83, Read 17, Grep 3, Write 3, Edit 2), against 300. Tokens and wall clock were not measured.
- The environment notes mid-run named other working folders (b1013 and others). I ignored them and worked only in b1019.


## Hand-back 2: stopped again, the D1 check failed a third time (a fault in the check: a place is `(received_ns, position)`)

BUILDER RUN 1019, hand-back 2: I stopped again. The D1 check failed a third time, so D1 is still uncommitted, and nothing from your items 2 to 6 is done.

- D1 to D4: D4 green, yes (`598aff5`). D2, yes (`ef0911d`). D3, yes (`325a17f`, tip). D1, no.
- The D1 run: `test_wiring_job_d_laid.py` gave "1 failed, 4 passed in 23.08s", EXIT 1, peak 3821 MB (/home/user/out/b1019/d1-third.txt).
- The failure: `TypeError: '<=' not supported between instances of 'tuple' and 'int'`. The assertion line is the same as last time.
- The cause is in my check again. In `d.signal_log` the place is `(received_ns, position)` (`row_deciders.py` `_place`), not a position. I took it for a position without reading `_place`.
- The fix I did not apply: in `test_wiring_job_d_laid.py`, build `closes` with `None if place is None else place[1]`. The existing "a close signal with no place" assertion then stays as written.
- What the check has not yet reached: the line after it (no `rule_close` closes a laid start that has no rule) has never run. The other assertions before this one passed.
- The other 4 D1 checks passed, the ends compared with the stored lines among them.

The D1 code and check are in the working copy /home/user/wt/b1019 (branch b1019wiringD). Copies are /home/user/out/b1019/d1-uncommitted.diff and d1-test_wiring_job_d_laid.py. Nothing was pushed or fetched, and the platform was not changed.

What I looked at for D-c before stopping, as notes for whoever takes it (nothing edited):
- `Driver.holds` and `Driver.signals` are written only in `finish()`.
- `Driver.rows` keeps every journal event, hold calls included. `build_packet` reads only the row kinds in `sp.ROW_FIELDS` from it.
- The platform writes `events.jsonl` itself (`session.py:348`). Its receipt, publication and restore code read it by that name, so gzip of the journal needs a platform change. My brief names no platform working copy that is mine to edit.
- The option texts can be taken out of the hold calls on the driver's side, because the driver supplies both `offered` and the answer's `options`.
- Readers of the driver's own files: `after_stretch.py` (`events.jsonl`) and the checks `test_closing_options.py`, `test_row_feed_run.py` and `test_feed_rows.py` (the last reads `feed_rows`' own `ticks.jsonl`).
- Free disk now reads 19 GB.

I read reviewer 1022's hand-back whole this time. The half-hour run still must not be started, for the size reason in your D-c. My first hand-back's command, check table and measurements still stand. Since it I made about 10 more tool calls, roughly 120 of 300 in all.


### What the main session did on it (read from `date -u`: 2026-12-25T23:45:00Z)

The main session made the one-line change the builder named but did not apply, itself, in the working copy `/home/user/wt/b1019` (`tests/agent_program/test_wiring_job_d_laid.py`, the assertion at line 154: `c[2] <= ...` became `c[2][1] <= ...`, the position of the place; the assertion "a close signal with no place" stays as written), and ran the file once behind the heavy lock (output `/home/user/out/main/d1-fourth.txt`). The check that failed three times, and this change, are named to the reviewer of job D.
