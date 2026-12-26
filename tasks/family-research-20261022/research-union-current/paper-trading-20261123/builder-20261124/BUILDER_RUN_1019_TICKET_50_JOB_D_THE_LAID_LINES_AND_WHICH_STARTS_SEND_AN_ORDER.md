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


## Hand-back 3 (D1 to D4 committed, the size change, job A's twelve commits under it; tip `237392e`; one check red, stopped on the second-failure rule; platform commit `7cf28a1` in `/home/user/wt/p1019`)

BUILDER RUN 1019, final hand-back. D1 to D4 are built and committed. The tip is NOT fully green: one check in `test_decider_carried.py` fails, and I stopped there on the second-failure rule. Do not start the half hour before reading the SIZE section, because my size change made the gzip files larger.

WHERE (nothing pushed or fetched)
- Markets: `/home/user/wt/b1019`, branch `b1019wiringD`, tip `237392e682b8307634689a9f31e4e8aa76c8e6c9`, tree clean.
- Platform: `/home/user/wt/p1019`, branch `p1019journal`, one commit `7cf28a1ed1f281948c68856ee19d770f384cb728`.

COMMITS since `1d58a5c`
- D4 `598aff5`, D2 `ef0911d`, D3 `325a17f`, D1 `b96bcf0` (committed by you).
- Builder 1015's eight mends (`a989247` to `201cfce`) and its four further ones (`af5ed5a`, `5702ce2`, `b6196fa`, `237392e`). No conflicts.
- `fa9b7d4`: size (S1 to S3), D-d, D-e, D-f, item 4, E-a and E-b. This is one commit, not one a point.
- `a818d0c`: `gate_last` initialised where a bare driver starts.

THE ONE FAILURE
`test_ad_a_signal_row_with_no_place_on_the_tape_is_refused` (test_decider_carried.py:548, builder 1015's).
- First run: it was among 15 failures, `'Driver' object has no attribute 'gate_last'`. That was my fault, fixed in `a818d0c`.
- Second run: `signal_log[-1]` is `(row, (1696199400005347961, 7438))`, and the check expects `(row, None)`.
- Cause: E-b and this check contradict each other. The check builds "no tick in hand and none before it" after real ticks, and E-b now gives that row the last gate tick. The refusal can only fire for a row before any tick.
- Untried fix, in 1015's check: hand the placeless row to a driver that has seen no tick, then assert the refusal.

FINAL CHECKS on `237392e`, outputs `/home/user/out/b1019/{new,base}-*.txt`
"new" is the platform at `/home/user/wt/p1019`; "base" is the unchanged `/home/user/wt/b423-platform`.
| check | new | peak MB | base | peak MB |
|---|---|---|---|---|
| wiring_job_d | 14 passed | 4219 | 14 passed | 4227 |
| wiring_job_d_laid | 5 passed | 3829 | - | - |
| row_feed_run | 32 passed, 1 skipped | 4162 | 32 passed, 1 skipped | 4113 |
| closing_options | 34 passed | 4477 | 34 passed | 4443 |
| decider_carried | **1 failed, 20 passed** | 4315 | - | - |
| gate_on_rows | 16 passed | 474 | 16 passed | 482 |
| feed_rows | 50 passed, 11 skipped | 3942 | - | - |
| paced_gate | 7 passed | 259 | - | - |
| signal_packet_state_hash | 3 passed | 289 | 3 passed | not copied |
| no_figure_cuts_..._graph_tools | 3 passed | 46 | - | - |
| closing_pieces_register_claims | 7 passed | 1714 | - | - |
| row_feed_seat | 17 passed | 390 | - | - |
| cl_rules_files | 12 passed | 471 | - | - |

Platform's own checks (answers, follower, ledger, page_lines, session_source, decider_call_exit): 107 passed, 9 skipped, 1 failed. The unchanged platform gives the same, and the failure is a missing `MARKETS_DATA_TOKEN`. Not run: causal_gate, cl_observations, cx_observations, replay, viewer, workflow. `test_decider.py` and `test_research_steps.py` were not run.

WHAT THE SIZE CHANGE DOES
- Each hold entry carries `name`, `says`, `disposition`, `reason`, `reading`, `read: []` and `text`, the sha256 of its fixed text. The platform's refusal keys are all kept.
- Label, columns read, kind and picking words are written once a run in `option-texts.jsonl.gz`.
- The driver's ticks, signals, holds, starts, laid, open-at-end and differences files are written gzip as made. `afterwards.jsonl` and the headers stay plain.
- `Driver.rows` keeps only signal, paper order and fill rows. `after_stretch` streams the journal.
- Readers are `read_record`, `read_events` and `iter_events` in `row_deciders.py`. Other Markets tools that take `--journal events.jsonl` need it unpacked.
- The platform writes the journal gzip only when asked (`gzip_journal`). The receipt keeps the unpacked digest under `events.jsonl`, `replay_comparison` and `restore_view` read both forms, and publication refuses a gzip journal. The run program asks for gzip unless publishing.

SIZE, measured on the 50-row check (248 hold calls)
| per hold call, bytes | raw before | raw after | gzip on disk before | gzip on disk after |
|---|---|---|---|---|
| journal (file / 248) | 52,600 | 39,781 | 1,780 | **5,960** |
| holds (file / 248) | 46,400 | 32,381 | 3,310 | **6,340** |

- **Raw went down and gzip went UP.** A 64-character sha per entry (about 150 a call) does not compress once a record is longer than gzip's 32 KB window.
- The same holds records joined with compact separators compress to about 1,560 bytes a call, so record length against the window matters.
- Untried fix: a short id per text (the sha kept in the texts file) and compact separators.
- Tick line: 1,247 raw, 68 gzip (7,009 lines, warm rows included). My earlier "195 KB a tick" was a wrong division.
- Whole files (raw, gzip): events 10,212,464 / 1,477,609; holds 8,402,504 / 1,572,108; ticks 9,761,015 / 495,762; option-texts 50,539 / 8,527.

MEMORY AND TIME
- Peak RSS was 3.9 GB on 50 rows. Growth over the half hour was not measured.
- Mean wall time a tick was 13 to 22 ms across runs, against 6.6 ms before. The machine was shared, and I did not isolate the cause. A likely one is gzip plus `slim` serialising each fixed text at every call.
- Time a hold call was not measured; the "decider ns a hold call" line in the output is only the program's ask time.
- Job A's opening records are **not released**: 200 open signals keep 281 ticks, 16.0 MB at the end of the half hour. After a close or skip, a manager's trade `<id>/<manager>` can still read its parent's opening while the engine's idea is open, so the venue's position does not show that nothing will read it.

COUNT FOR PLANNING (from laid lines and stored lines, NOT a run)
- With every rule sending orders: 217 starts, being 200 rule starts on the engine-alone walk plus CL01 and CL02's 17 stored.
- Trade-ticks under `picking_exit_state_alone`: 117,710 (107,159 walk, 83 starts open at the end, most open at once 93; plus 10,551 for CL01/CL02).
- At the measured gzip bytes that is about 1.45 GB for journal plus holds, and about 8.5 GB raw. Free disk is 19 GB.

THE OTHER ITEMS
- D-b and E-d: laid trades call no picking and read exits only after the origin, and their exit-state ends match the stored ones. No code.
- D-d, D-e, D-f: header `notes`, and each order trade open at the end has its own line with no result figure.
- Item 4: `afterwards.jsonl` names the program that ran; checked.
- E-a: every difference is written to `differences.jsonl.gz`, checked with the comparison forced to differ.
- E-c: in, via your cherry-pick. I did not count the CX11 to CX14 closes.
- A row with no place: no check run raised, apart from the constructed one.
- Item 5, from the code only (50 rows cannot reach those starts):
  - CL01 and CL02 are armed by the platform session, so in a paper run they are laid and send orders. Their absence is the check's walk only.
  - The CX differences (6 stored only, 6 laid only) WILL be in a run, because the session clears open ideas at every warming row. The session's starts are what a decider gets when it starts at the stretch; the stored table assumes ideas carried from earlier in the trade day.
  - **These counts are not written into the run's header**; that part of item 5 is not done.
- `run.origin_tick` (cited as `row_deciders.py:314`) is now at line 759.
- The claim for `decider_take_where_readable` is still unregistered.

COMMAND FOR THE SHORT RUN (not to be started by me)
```
python3 -m tools.decider.paper_from_rows --rows /home/user/out/rows/20231002 --platform /home/user/wt/p1019 --data <markets-data checkout> --trade-day 2023-10-02 --from-ns 1696199400000000000 --to-ns 1696201200000000000 --expect-rows 2271 --plan ngx3-12be6ea6e40347def5f574b1c2f36093bba99200-decidercall.json --go <go file> --first 50 --program decider_take_where_readable --picking picking_exit_state_alone
```
For one named exit use `--picking picking_one_named_exit --picked-exit "<name>"`.

Tool calls: 175 before this one (Bash 148, Read 17, Grep 3, Write 3, Edit 2, two earlier hand-backs), against 300. Tokens and wall clock not measured. The environment notes mid-run named other working folders; I ignored them.


## Hand-back 4 (F-a to F-e and G-1 to G-4 committed, `c05d39c` to `aec7496`; the final checks on `aec7496`)

**F-a to F-e and G-1 to G-4 are all built, committed and green.** The final tip is `aec7496` in `/home/user/wt/b1019`; the tree is clean and nothing is pushed. No run of any kind, and nothing of trade day 2023-10-18. Three things fall short of what you might assume: G-3 does not shorten the programs' asks, G-1 is shown on one real firing only, and the figures up to G-4 were not measured on the gzip journal.

**Commits since `237392e`** (each after its own check ended green in an earlier call):
- F-a `c05d39c`: the placeless-row check now uses a driver that has seen no tick.
- F-b `1fec6c2`: small whole-number text ids and compact record files.
- F-c `3ec307f`: the header says ideas begin at the stretch and counts laid rule starts by kind.
- F-d `299b6bc`: the header gives the number of opening records and their bytes. Records of managers' trades that share their parent's opening are counted apart.
- F-e `d98b426`: `tools/decider/count_for_planning.py`.
- G-2 `6b0ebf8`: the count includes the managers' trades. It went in before G-1, because after G-1 the old count would have taken manager firings as ordering starts. It now needs `--platform`, and takes `--plan`.
- G-1 `04c8165`: manager firings are laid as `rule-CXnn`, and a journaled firing that is not laid now fails the check.
- G-3 `b212833`: the earlier lines of a packet are made once and extended as rows arrive.
- G-4 `aec7496`: the size check on the platform's gzip journal.

**Final checks, each once on `aec7496`**, with `PLATFORM_DIR=/home/user/wt/p1019`, behind both locks. All EXIT 0; output in `/home/user/out/b1019/final3.txt`.

| Check file | Last line | Peak MB |
|---|---|---|
| `test_wiring_job_d.py` | 18 passed | 4235 |
| `test_wiring_job_d_laid.py` | 8 passed | 3831 |
| `test_row_feed_run.py` | 32 passed, 1 skipped (last time's kept record is not on this machine) | 4106 |
| `test_closing_options.py` | 34 passed | 4475 |
| `test_decider_carried.py` | 21 passed | 4322 |
| `test_feed_rows.py` | 50 passed, 11 skipped | 3959 |
| `test_no_figure_cuts_a_message_in_the_graph_tools.py` | 3 passed | 46 |

The platform was not touched after `7cf28a1`, so its own checks were not rerun.

**Bytes a hold call (248 calls, raw / gzip)**

| Measured how | Journal | `holds.jsonl.gz` |
|---|---|---|
| Before F-b (plain journal, packed afterwards) | 39,781 / 5,960 | 32,381 / 6,340 |
| After F-b (plain journal, packed afterwards) | 33,887 / 1,214 | 26,542 / 500 |
| G-4: gzip journal as written, whole file | 33,887 / 1,082 | 26,542 / 506 |
| G-4: hold-call rows alone | 32,490 / 949 | |

- F-b's figures, and mine before G-4, came from the unchanged platform's plain journal. My lock script set no `PLATFORM_DIR`.
- The as-written file is not larger than the packed one here. The check confirms one flushed piece per row.

**Time and memory on the 50-row check**
- On `p1019` the mean whole hold call ran 3.3 to 4.6 ms and the mean tick 18.3 to 24.8 ms, at about 3.8 GB peak RSS.
- On the unchanged platform they ran 2.6 to 2.8 ms and 14.8 to 16 ms.
- The runs vary too much for me to say the gzip journal causes the gap. It was not isolated.

**G-3, ms a call** (kept run's real rows; handed lines and every program's answer identical byte for byte)

| Earlier rows | Building the packet, before | After | The three asks, unchanged |
|---|---|---|---|
| 50 | 0.21 | 0.006 | 1.6 |
| 400 | 1.67 | 0.011 | 12.6 |
| 2,607 | 13.1 | 0.026 | 98 |

**The asks still grow with the run.** `decider_v2` and `closing_options.py` parse every earlier line again at each call, and neither file is mine. So a hold call at 2,607 earlier rows still costs about 100 ms. Fixing that means editing those files, or caching the line parse from outside. Both are your call; I did neither.

**G-1 on the half hour**
- Only one manager fired: CX13 "suspend additions", buy, at place 8811. It is now laid.
- CX05, CX06, CX11, CX12 and CX14 did not fire in the engine walk, so no real firing of theirs has been through the code.
- CX13 was released 4 ticks later and journaled no `exit`. **A manager's own ending closing a laid start is therefore not shown by real rows.**
- My first G-1 check failed because it expected such a closed line. I replaced that assertion with an exact one: each laid manager start is closed where the journal holds its `exit`, and open where it does not.

**The count** (`picking_exit_state_alone`, every start assumed filled at its own tick)

| Figure | Count |
|---|---|
| Trades | **868** |
| Trade-ticks | **470,840** |
| Most open at once | **404** |
| Rules' own starts | 217 |
| Rules' own trade-ticks | 117,710 |

**Laid lines for the half hour** with the managers in: 22,308 (507 starts and 21,801 results). That is the engine-only walk, where CL01 and CL02 cannot arm; a session run adds theirs. Laid lines come only from a walk or a run, as there is no command that makes them alone.

**Still open for you**
- `closing_pieces.py:74` cites `row_deciders.py:314` for `run.origin_tick`, and the line has moved. That file is not mine.
- The claim for `decider_take_where_readable` is still not registered.
- Your reviewer's points on `--first 50`, the go file and the 100 MB journal limit are untouched.

About 225 tool calls of the 300 reported against.
