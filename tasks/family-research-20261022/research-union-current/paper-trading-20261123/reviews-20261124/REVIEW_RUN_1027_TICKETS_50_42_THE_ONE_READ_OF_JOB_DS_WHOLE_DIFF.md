# Reviewer run 1027 (Opus), tickets 50 and 42: the one read of job D's whole diff (builder 1019), job A's four further commits and the platform's commit `7cf28a1`

Its plan and brief: `run-plans/run-1027.json`, `run-plans/briefs-s41-20261225/run-1027.md`. Its reading scripts and their outputs: `run-1027-files/` beside this file. The hand-back, word for word:

# Reviewer run 1027 (Opus): ticket 50, the one read of job D's whole diff, job A's four further commits and the platform's `7cf28a1`

**Read to `237392e`** (the tip at my first command, 2026-12-26T02:03:40Z). The builder has since committed `c05d39c` (F-a), `1fec6c2` (F-b), `3ec307f` (F-c) and `299b6bc` (F-d). I saw parts of F-a to F-c in passing. None of the four is reviewed here.

**(I) MAY JOB D, WITH JOB A UNDER IT, BE BROUGHT IN: YES, once F-a's red check is mended.** `237392e` itself has one red check (E-b against A-d's check). The mend named in message 7 is the right one: E-b is right and the check was stale. I found nothing in the ten commits that must be undone.

**(II) MAY THE SHORT RUN BE STARTED FROM THAT TIP ONCE THE RED CHECK AND THE SIZE ARE MENDED: NO.** Three things change first:
- **(a) `b96bcf0`, `row_deciders.py:782`: six of the 41 kinds of start are never laid.** They are the managers' firings, CX05, CX06, CX11, CX12, CX13 and CX14 (point 4).
- **(b) The command carries `--first 50`.** It would run 50 rows, not the half hour (point 9).
- **(c) The planning count leaves out the managers' trades.** It is 868 trades and 470,840 trade-ticks, not 217 and 117,710. The size, the time and what Greg is told all rest on that count (point 9).

If the main session prefers to run without (a), the header must name the six kinds as not laid. Today it says only the stored program's starts are not. Whether that is acceptable is Greg's: his words are "every kind of start beside every exit" and no start only watched.

My scripts and outputs are in `/home/user/out/r1027/`: `laid`, `mutate`, `plan` and `hold_time` (`.py` and `.txt`), and `flush.py` (its output was not saved to a file).

## 1. D4 (`598aff5`)
- Yes, the book is as of the tick. `RowFeed` applies one row, then hands on its message. The generator stands still while the session works, so `feed.book` is the book just after that message.
- The guard (`session.py`, `_book_is_not_at`) compares place, received time, tape reference, exchange sequence and the message's own order. It also needs both best prices equal to the engine's.
- At a timer signal the state is refused whole, because the engine's last tick is not the signal's.
- I found no way for a later tick to reach the state. The builder's 50-row check asked 4 questions, all with the book.

## 2. D2 (`ef0911d`)
- All names are refused in `set_up`, after the test-day refusal and the go file, and before `count_rows`. Yes, before a row is read.
- `decider_take_where_readable` skips only on `decider_v2`'s cannot-read words. The quote, conditions and rule are taken off the signal line and no earlier lines are handed, so none of the seven grounds can be reached. The seven are read and journaled, and act on nothing.
- A start opened by a timer would be skipped as unreadable. The 6 timer rows of the half hour are all CL07 closes.
- `picking_one_named_exit` closes only on the named exit.
- **To know:** 49 names can be picked and 43 are laid. The six not laid are `second_decider_ground_1` to `_3`, `o3a`, `o3c` and `o3d`: entry or hold options by their kind, though the picking takes them.
- **The claim is not registered.**
  - Register `CLAIM` of `programs/decider_take_where_readable.py`, key `ticket50:decider:take_where_readable`, under `run:1019`, before the run. Load that run into the graph first, then fill in the code commit and sha256.
  - Its quote is at decisions line 11615 as cited.
  - Its first falsifier would be met wrongly by a question the driver's guard refuses: that answer is "none" from the driver, not the program.

## 3. D3 (`325a17f`)
- Only starts already seen are used, at the start's own tick. There is no later start, no whole-trade-day figure and no threshold.
- The kinds differ in where they begin. Humps and steps count from the trade day's first row. The rules' own starts count only from the stretch, because the session throws warm-up signals away. The header's "where the driver sees them" does not say this plainly.

## 4. D1 (`b96bcf0`)
**The figures are right for what is laid.** I made every line of the half hour again another way:

| What I counted again | Differences |
|---|---|
| Each side exit read at every tick, then the first close after the origin | 0 |
| Each rule's own closes, read straight from the signal rows | 0 |
| The leader-weakening exit, each trade on its own signal line | 0 of 506 |
| All 506 origins against `ends_exchange_event` | 0 |
| Bid and ask changes of those closed lines, except leader-weakening's 90 | 0 |

- That covers 40 of the 43 exits with the exit state. The hump end and the hold-state end rest on the builder's own check against the stored lines. Give-back and stop can never close.
- 506 starts and 21,758 result lines, as the builder says. A result is the quote's own and gross. Duplicates at one tick keep their own lines.

**What falls away: the managers' firings.**
- `_signal` returns unless the action is "open". Managers journal "exit", "hold" or "suspend additions".
- **Concrete case:** the walk's engine journaled CX13 "suspend additions", buy, at place 8811. The stored table holds that start. It is not laid.
- The check prints for it "a session clears its open ideas at every warming row". That reason is false here: the engine did fire it. `_reason` in the check gives one reason to every CX rule, so it hides this.
- N-20's stored starts of these six:

| Trade day | CX05 | CX06 | CX11 | CX12 | CX13 | CX14 |
|---|---|---|---|---|---|---|
| 2023-10-02 | 21 | 21 | 247 | 245 | 611 | 514 |
| 2023-10-03 | 15 | 46 | 272 | 254 | 568 | 651 |
| 2023-10-17 | 30 | 27 | 298 | 227 | 339 | 564 |

**The builder's CX reading.**
- For CX03, CX04 and CX07 (laid only) it fits the code. The laid ones are right for a run of a stretch, and the stored ones for a whole trade day.
- For the other 3 CX13 and the 2 CX14, the walk's engine did not fire. Cleared ideas are the likely cause; I did not trace each.
- For all six managers, the code would not have laid them even if fired.

**The check itself.**
- The main session's line 154 is right: a place is `(received_ns, position)`.
- **It can fail:** with the exit state made never to close, 257 ends differ.
- **It holds less than it should.** I changed one thing in memory at a time, and all three of its assertion tests still passed with each of:
  - `o4_step_against` never closing;
  - `step_with_the_20s_line_on_its_side (exit)` never closing;
  - CL09's own closes lost.
- The plan's [m9] names only three ends, so this is not less than the plan asked. But the other exits' ticks are held by no committed check. `laid.py` can be made into one.
- `origin >= start - 1` has a slack of one that nothing needs.

**A difference between laid and ordered trades, to be said in the header.** A laid trade reads a rule's signal at its own tick k. An order's trade reads it at the next hold call, k+1. So the journal-read exits (`rule_close`, `rule_X_close`, `rule_CX05_opening`, `rule_CX06_opening`) can stand one tick apart.

## 5. The size commit (`fa9b7d4`) and `a818d0c`
- **Entries:** rebuilt from the texts file they are whole, by reading. All the platform's refusal keys are kept.
- **One gap: `read_events` joins only "hold call" rows.**
  - A close's "paper order" row also carries `options`, now without their fixed text.
  - Its `hold_call_read` is now always `[]`, because the platform copies `chosen["read"]`.
  - It can be recovered through the texts file, but the reader does not do it. A refused hold call's `answer` is the same.
- **`Driver.rows`:** nothing I read needs the dropped kinds. `build_packet` filters to the same three. `after_stretch` streams the journal, and `build_lines` reads signals, answers and the trades' own orders and fills.
- **The receipt lists sha256 figures of the driver's files while they are still open.** After the run closes them, eight will not match (four before this commit). The journal's own digest is right.
- **E-a:** every difference is written whole.
- **E-b:** the place taken is a tick already passed, never a later one. A hold call reads the row as known at that tick, and `snaps` still holds it.
- **D-d, D-e, D-f and item 4** are as asked, with one missing: the starts' differing counts in the header (F-c).

## 6. The platform's commit (`7cf28a1`)
- By reading, the default path is unchanged: same file, same open mode, same receipt keys. The gzip digest is of the unpacked rows. `replay_comparison` and `restore_view` read both forms, and publication refuses gzip.
- **The six files not run touch nothing it changed.** None builds a session or reads a journal. `causal_gate`'s check only imports a constant from `session.py`. The files that do touch it were among the six the builder ran. They need not run before the commit goes to the platform's branch.
- **What is missing:** I found no platform check that writes a gzip journal and reads it back through `replay_comparison`, `restore_view`, the receipt digest and the publication refusal.
- `Session.write` flushes after every row. On the kept run's 5,666 small rows that made the gzip 338,055 bytes against 238,193 without it. A size measured by packing a finished plain journal therefore reads low.

## 7. Job A's four commits

| Rule | Its firing | Its own ending |
|---|---|---|
| CX05, CX06 | `exit` | none: the file states no close, so the close entry says "no reading" |
| CX11, CX12 | `hold` | `exit` |
| CX13, CX14 | `suspend additions` (speaks for nothing) | `exit`; `release warning` is not an ending |

- This is what `engine.manage` and `rulebook.management` journal at `43bd591`.
- **B-a:** `rule_CX11_close` to `rule_CX14_close` can now close a manager's own order trade.
  - **In the laid lines they never can,** because no manager start is laid. Message 6's "can close" does not hold until (a) is in.
  - CX05 and CX06 do not close a trade through their close entry.
  - `rule_CX05_opening (exit)` closes any open trade on that side, not only the parent it fired on. That is its registered saying, and older than this commit.
- **B-b:** all 534 firings (21, 21, 247, 245), each with four actions. The builder's changed copy made it fail, so it can fail.
- **B-c:** as asked. The proposer is the run's own number, and an unknown name is refused before the folder is made.
- **B-d:** as asked.
- **The commit order left nothing unproved.** The checks were green afterwards on the tip that holds the same files. The one red is E-b's, not theirs.

## 8. Across the whole diff
- I found nothing handed before it is known, and nothing read from `afterwards/` by a run program.
- I found no fee or cost, no fixed count as a start, hold or exit, no ranking, and no text cut.
- **Outside the diff:** `feed_rows.py:578` still keeps only the first 20 line differences.

## 9. The short run
**The command.** Rows, trade day, both nanoseconds, 2,271, plan, program and picking are right. `--first 50` must go. The go file must be a real go (not "a check"), with no `rows_at_most`.

**Refusals** (by reading): no go, a go for another program, trade day or stretch, and 2023-10-18 by its parsed date before anything is loaded.

**What it writes:** `<data>/paper-trading/<run>/`, which would be inside `/home/user/markets-data`. It holds the journal, eight gzip record files, `afterwards.jsonl`, `start.json`, `receipt.json` and the headers. GitHub refuses a file over 100 MB, so the journal may have to be split.

**The count for planning.** 217 starts, 117,710 and 93 are right for the rules' own trades only. The plan opens three managers' trades beside every start (CX05, CX11, CX13 up; CX06, CX12, CX14 down), and each is asked its own hold call. The kept run shows it: 139 takes sent 556 opening orders.

| | Builder's | With the managers' trades |
|---|---|---|
| Trades | 217 | **868** |
| Trade-ticks | 117,710 | **470,840** |
| Most open at once | 93 (walk only) | **404** (372 without CL01, CL02) |

This assumes every start is filled at its own tick.

**Size, as arithmetic:**
- At this tip's 12,300 bytes a call: 5.8 GB (the builder's 1.45 GB, times four).
- At F-b's printed 1,214 and 500 bytes: 0.8 GB, plus the row-flush cost above. That journal figure was not measured on the platform's gzip journal.

**Time: a cost nobody has measured.**
- For a rule's own trade, each hold call rebuilds and reparses every earlier signal, order and fill row. On the kept run's rows, `build_packet` plus the three whole-packet asks took:

| Earlier rows | ms a call |
|---|---|
| 50 | 2 |
| 400 | 14 |
| 2,607 | 105 |

- The builder's 2.8 ms a hold call was measured at the very start, with few rows.
- At a mean of about 1,300 earlier rows (my assumption), 117,710 calls come to about 1.7 hours. This does not hold the short run, but plan for hours, not minutes.

**A whole research trade day, as arithmetic** (819,783 ticks, 361 times the half hour):
- about 170 million trade-ticks;
- about 2.1 TB at this tip, or 0.3 TB at F-b's figures;
- about 130 hours at 2.8 ms a call, before the growth above.

**What must change first:** the earlier-row cost, the walk's memory (builder 1015's walk to 17:00 was killed at about 13 GB), the opening records (projected at 5.8 GB), and the size of a hold record.

# THE LIST: what is still open

**A builder, holding the short run**
1. `row_deciders.py:782`: lay the six managers' firings, each by its own action and side, as kind `rule-CXnn`. Correct `_reason` in the check so that a firing the engine journaled and the driver did not lay fails.
2. F-e's planning program must count the managers' trades. Message 7 tells it to assert 217 and 117,710, which is the wrong target: 868 and 470,840, with the own-trade figures beside them.
3. F-b's sizes measured on the platform's gzip journal (`/home/user/wt/p1019`).

**A builder, not holding it**

4. `read_events`: join the options of "paper order" rows and of refused answers, and give back `hold_call_read`.
5. A check on every laid exit's tick, not three of 43. Drop the `- 1`.
6. Header words: laid k against ordered k+1; the rules' starts counted from the stretch only; the six pickable names that are not laid.
7. The receipt's digests of the driver's open files: leave them out or make them after closing.
8. A platform check of the gzip journal's round trip and refusals.
9. Before a whole trade day: the earlier-row cost, the walk's memory, the opening records.

**The main session**

10. Bring job A and job D in once F-a is read. F-a to F-e are not read by me.
11. Take `--first 50` out and write the go file. Before the run, say 868 trades from 217 starts, plus the laid lines.
12. Decide where the journal goes, given the 100 MB limit.
13. Before the run, register the program's claim under `run:1019`, and the 82 entries (77 under `run:0489`, 5 under `run:1015`) at the final `closing_pieces.py`. Load runs 1015 and 1019 first.

**Greg**

14. Only if the run is to go before point 1: whether six kinds may be left unlaid in it.
15. The three managers' trades beside every start are as the platform runs them and as recorded from his words. The count he is told should say so.

# What I read, and my counts
- **Whole:** the brief, the head, the build plan, builder 1019's file, its seven messages, review 1025, builder 1015's hand-backs 3 and 4, the decisions' forty-first session, `row_deciders.py`, `paper_from_rows.py`, `row_feed.py`, both decider programs, job D's two check files, and the platform commit.
- **In part:** the standing brief (the named sections and two more); `closing_pieces.py` (from line 505, not all); `closing_options.py`; `feed_rows.py`; the platform's `session.py`, `paper_execution.py`, `engine.py` and `rulebook.py` (the parts these points rest on). Of `af5ed5a`, the body of `test_ba` was not shown to me and I did not go back to it.
- **Run by me:** no check file whole and no run. `mutate.py` called three of the laid check's test functions on the engine-alone walk. Peaks: laid 2,985 MB, mutate 4,780, plan 2,985, hold_time 71, flush 31. All were behind the locks except `flush.py`, which had never been measured.
- **Not as the brief asks:** three short inline `python3` readings were not under `peak`, many read commands were not either, and I used one 20-second `sleep`.
- Nothing of trade day 2023-10-18 was opened, no AWS tool was called, and nothing was edited, committed or fetched.
- **Against `run-1027.json`:** about 54 tool calls of 180 (about 47 Bash, 7 Read), this hand-back apart. Last clock reading 02:23:30Z, about 20 minutes of the 180. I cannot see my token total.

## The second part of the same run (2026-12-26, by message: the short read of the nine later commits `237392e..aec7496`), word for word

REVIEWER RUN 1027, PART 2 (tickets 50 and 42). Read to `aec7496` in /home/user/wt/b1019 (tree clean) and platform `7cf28a1` in /home/user/wt/p1019. First clock 2026-12-26T03:11:26Z, last 03:18:11Z.

## Two answers

**(I) May job D with job A under it be brought in: YES.**
- A trial three-way merge of `f343305` and `aec7496` gives one conflict, `tools/decider/paper_from_rows.py`, one hunk, the `build_session` signature. Keep `gzip_journal=False` in the signature and the `go is None` refusal under it.
- `tests/agent_program/test_feed_rows.py` and `tools/decider/feed_rows.py` merge by themselves.
- Markets changed `tools/kgraph/signal_packet.py` heavily since the split, but `row_line`, `_fmt` and `known_at`, which the shared lines rest on, hash the same on both sides.
- Markets also changed how `feed_rows.Walk` places fact rows (`placing_columns`, `_known`). No check has run on the two together, so the check files need one run on the merged tip.

**(II) May the short run be made on that tip: NO.** Two things change first:
- **a. The parse of the earlier lines is kept (point 7).** By arithmetic the run as it stands takes about 2.1 to 2.5 hours, past the two hours at which a background command is stopped. With the parse kept it is about 0.5 to 0.8 hours.
- **b. The claim of `decider_take_where_readable` is registered before any outcome is seen.** The builder says it is not registered. A search of `/home/user/markets-data/graph` for its name found nothing.

With both done I have no other change to ask for. The options as you list them are right: no `--first`, no `rows_at_most`. It stays on Greg's go.

## The eight points

**1. G-1, the managers' firings.**
- *By reading, the path is right.* `_signal` lays the firing under (rule, trade_id). `_closes` (row_deciders.py:289) takes an `exit` under the same key, and `_evaluate` closes what waits on it. `trade_data: False` rows are left out. A manager that fires with `exit` (CX05, CX06) cannot be closed by its own firing: it gets "no written close" or `BEFORE_ORIGIN`.
- *One case to know.* `engine.manage` (engine.py:97-101) lets a manager fire again after a `release warning`, under the same trade_id. Two laid starts then wait on one key, and a later `exit` closes both, the released one too. It did not happen in this half hour.
- *On real rows.* I put 443 of the kept run 9c738b13's 449 signal rows through a fresh driver at their ticks (the other 6 have no tick of the stretch). CX13 at place 8811 is laid and stays open. Its journal rows are `suspend additions` 8811, then `release warning` and `price response unresolved` 8815. That journal holds no manager `exit` either, so the closing path is still unshown on real rows.
- *The replaced assertion.* It is exact in form, but only its "open" side runs on this data. If managers' closes were lost, it would still pass. The earlier assertion was never green, so nothing that held was given up.
- *`_reason`.* It is not a hole: `assert not unlaid` fails for any journaled firing or opening that is not laid.

**2. G-2 and F-e, the count.**
- 217 starts, 117,710 own trade-ticks, 868 trades, 470,840 trade-ticks, 404 most open at once, 89 starts open at the end: the same as my own count. CL01 and CL02 are 17 starts, 68 trades, 42,204 trade-ticks.
- The default plan is the give-back one, not the decider-call one. I compared them: the managers beside each start are the same in both.
- It opens the laid lines, the stored CL01 and CL02 ends, the received times through the rows gate, and the platform's rule and plan files. The stored ends are known only afterwards; that is right for planning, and no program of the run reads them.
- The refusal of 2023-10-18 is in `main` only. `count()` and `stretch_places()` called from Python do not refuse it.

**3. G-3, the shared earlier lines.**
- My own comparison: the kept journal's 2,607 rows arriving in uneven steps, with openings old and new asked in mixed order at random ticks. 568 packets, 0 differ.
- A later row cannot change an earlier line. A line is made from its own row alone, the list is only appended to, and a sequence that goes back raises `AlignmentError`. By reading, the session does not write to a row after handing it over, and the programs do not write to a line. I found no writer to a row's `conditions` in the engine, session or execution files.

**4. F-b and G-4, the readers.**
- `read_record("holds.jsonl")` and `read_events` give a hold call's `options` and `question.offered` back whole.
- **Two kinds of row do not come back whole from `read_events` (row_deciders.py:169-179):** the closing "paper order" row's `options` (one for each trade closed by a hold call), and a refused call's `answer.options`. Both still hold the small id. `hold_call_read` on that order row is an empty list. Nothing is lost, since `join_entry` restores the entries from the ids. This was my part 1 point; it does not hold the merge or the run.
- `iter_events` never joins, by design, and neither of the run program's uses of it reads the options.
- Sizes at 470,840 calls, from G-4's bytes a call: journal about 509 MB gzip (16.0 GB unpacked), `holds.jsonl.gz` about 238 MB (12.5 GB unpacked). The disk has 14 GB free. Both files are past GitHub's 100 MB a file, so they must be cut in parts to be kept.

**5. F-a, F-c, F-d: as written.**
- F-a checks the refusal on a driver that has seen no tick, and also asserts the real-ticks case; it asserts more than before.
- F-c: the count by kind comes from the laid starts themselves.
- F-d is a figure only; nothing is released.
- **Stale words after F-b:** paper_from_rows.py:224 (`record_files` in the header) and the comment at row_deciders.py:85 still say an entry names "the sha256 of its fixed text". It is now a small whole number, so the run's own header would say something untrue.

**6. How long the short run takes.**
- *A correction to my part 1:* the earlier lines are cut at the trade's OPENING, so their count is fixed for a trade and does not grow while it is held. A manager's trade has no opening line and is not asked these at all.
- *The count of earlier rows* comes from the walk's 411 signals, plus 4 orders and 4 fills at each start and the same at each close, every start filled at its own tick. At an opening: least 1, middle 1,628, most 3,163. At the end: 3,171. The kept run journaled 449 signals, so this is slightly low.
- *Measured today*, ms for the three asks at one hold call:

| Earlier rows | Now | Parse kept | Only the lines that can speak |
|---|---|---|---|
| 50 | 1.7 | 0.14 | 0.11 |
| 400 | 12.7 | 0.63 | 0.39 |
| 800 | 27.2 | 1.5 | 0.85 |
| 1,600 | 60.4 | 4.5 | 1.5 |
| 2,600 | 97.3 | 7.2 | 1.9 |

- *Hours*, each trade at its own count of rows:

| Part | Hours |
|---|---|
| The asks, 117,710 own trade-ticks | 1.75 |
| The rest of a hold call, 470,840 at about 2.6 to 4.2 ms (the builder's 50-row timings) | 0.34 to 0.55 |
| The managers' search for an opening they do not have (725 million rows walked) | about 0.01 |
| The start, and two passes over the 16 GB journal at the end | about 0.05 to 0.2, an estimate, not measured |
| **All** | **about 2.1 to 2.5** |

- With the parse kept, the asks fall to about 0.13 hours and the whole to about 0.5 to 0.8.
- *Memory:* expect about 3.5 to 4.2 GB, so both locks. The kept run's high water was 3.4 GB and the 50-row check's 3.8 GB. What grows with the run is small beside the loaded day. This is an estimate.

**7. What makes the asks not grow, for a builder.**
- *Where the lines are parsed:*
  - `decider_v2._fields`, called for every signal, paper order and fill line in `_decide` (decider_v2.py:121).
  - It is reached from `closing_options.py` three times a call: `_g1` through `_ground(prior="all")`; `_g2` through `_ground(prior="not_suspend")`, where line 199 parses every line once and `decide` parses them again; and `compare_with_whole` through `whole_packet` (line 427).
  - The other grounds hand no earlier lines.
- *The mend:*
  - Keep one parse per journal line, keyed by the line's whole text, in `closing_options.py`. It holds only `journal#`, `porder:` and `pfill:` lines; state lines and the carried signal line change every tick and are not kept. Line 199 uses it.
  - `decide` is asked through one helper that has `decider_v2._fields` read the kept parse for that call and puts the plain one back in a `finally`. `decider_v2.py` stays byte for byte. By reading, `decide` only reads the mappings it gets.
- *Proof I ran:* at all 217 openings of the kept journal, each at another tick, the answers of `_g1`, `_g2`, `compare_with_whole` and `decide` on the whole packet. **0 differ.** The answers include `[same-run]`, `[crossed-quote]`, `[divergence-at-tick]`, `[dipole-against]` and `[book-against]`. **`[suspended-additions]` never says close on these rows**, so that branch was compared only on its "stay".
- *The check to write:*
  - That same comparison, byte for byte.
  - The packet's bytes unchanged after the asks, and `_fields` back to the plain one after a raise.
  - The kept parses no more than the journal rows.
  - The ms at 50, 400 and 2,607 rows printed, not asserted.
- *What a decider is handed does not change.* The faster way in the last column hands `decide` fewer lines. It gave the same answers too (0 of 217 differ), but it changes what the "whole packet" of the comparison holds, so I do not propose it.
- What growth remains with the parse kept is the walk over the lines, about 7 ms at 2,600 rows.

**8. Checks and rules.**
- No check asserts less, apart from the G-1 limit in point 1. `test_dc` moves from (name, sha256) to id and name, and the new read-back check compares every entry with the entry as made.
- As in part 1, a rule's lost close is not caught: with CL09's closes lost, the tests passed on `237392e`, and the new check covers managers only.
- I found nothing cut, ranked, pooled or costed, and no fixed count of ticks used as a start, a hold or an exit. The walk's figures pinned in `test_fe` are a check's expected counts. No AWS or new outside dependency.

## One list

**A builder's, before the run**
1. The parse kept per journal line in `closing_options.py`, with the check of point 7.
2. The stale words at paper_from_rows.py:224 and row_deciders.py:85.

**A builder's, not holding the merge or the run**

3. `read_events` joins the "paper order" rows' `options` and a refused call's `answer.options`.
4. `count()` and `stretch_places()` refuse 2023-10-18 themselves.
5. The line cited at closing_pieces.py:74 for `run.origin_tick` has moved.
6. A check of a manager's own `exit` closing a laid start, on a stretch where a real one is journaled; and what a released manager's first laid start should do when the same trade_id fires again.
7. A check that fails when a rule's own closes are lost.

**The main session's**

8. The merge as in (I), then each check file once on the merged tip, behind both locks.
9. Register the claim before the run.
10. The go file without `rows_at_most`, its `given_by` not beginning "a check"; no `--first`.
11. The run behind both locks. The journal and `holds.jsonl.gz` cut in parts to be kept.
12. The performance auditor's row for this run.

**Greg's**

13. The merge.
14. The go for the short run.

## What I read only in part, and my calls
- **Read whole:** the nine commits (tools and tests), hand-back 4, your message. **In part:** `row_deciders.py`, `closing_options.py`, `decider_v2.py`, `after_stretch.py`, `paper_from_rows.py`, and the platform's `engine.py`, `session.py`, `paper_execution.py`. **Of Markets since the split:** the whole diff of `feed_rows.py` and `paper_from_rows.py`; for `signal_packet.py` only its changed names and the hash of three functions.
- **Tool calls in part 2:** 22, and this hand-back. One script, `/home/user/out/r1027/part2.py`, run twice behind both locks: the first stopped on a fault of my own in sorting; the second ended 0 at 3,827 MB. Its output is `/home/user/out/r1027/part2.txt`. I ran no check file, no run and no order, and opened nothing of 2023-10-18.
- **One thing to disclose:** the trial merge (`git merge-tree --write-tree`) wrote loose objects into the Markets object store. No branch, index or file changed.
## The third part of the same run (2026-12-26, by message 2: the short read of builder 1033's four commits `0ce8605..6f16d0d`, the parse kept), word for word

REVIEWER RUN 1027, PART 3 (tickets 50 and 42). Read to `6f16d0d` in /home/user/wt/chk (tree clean). First clock 2026-12-26T03:55:26Z.

## The answer

**May the short run be made on `6f16d0d`: YES**, once the claims are registered from that tip as you say, and on Greg's go. The options stay as you wrote them. I would add only: no `--publish-url`. The page's feeder opens the plain `events.jsonl`, the platform's publication refuses the gzip journal, and unsent rows would be held in memory.

## The seven points

**1. The answers: byte for byte the same.**
- *The builder's check:* 217 openings, 0 differ. It was shown red once: 1 of 217 differed when the kept parse lost `conditions`.
- *My own:* 1,511 hold calls on the kept journal's own trades, asked in mixed order with one shared set of kept parses. For each trade I took the tick after its opening, the last two ticks of the half hour and four random ticks between. The most lines in one packet was 1,925. I compared all seven grounds and `compare_with_whole`: **0 differ, and 0 packets changed.**
- *Calls where a ground says close, among those:*

| Ground | Calls saying close |
|---|---|
| Same run | 7 |
| 20-second line against the trade | 171 |
| Leader weakening | 1 |
| Dipole against the trade | 192 |
| First level against the trade | 334 |
| Crossed quote | 0 |
| Suspended additions | 0 |

- *`[suspended-additions]` on its close branch,* which no one had compared. I took the real rows up to the real CX13 row and asked the 123 real buy openings as if each stood right after it. It says close on all 123, and **0 differ**. The rows are real; only the place of the opening is moved, for the check.
- *What a decider is handed does not change.* `decider_v2.py` has the same blob, `0b922715`, at `237392e`, `0ce8605` and `6f16d0d`. The program asked at an opening does not go through the new code.

**2. Stale or spoiled: no.**
- `_fields` reads the text and nothing else, so one text has one parse. All 2,607 journal rows also have different texts, since each carries its sequence.
- By reading, `decide` and `_ground` only read a kept parse. After all my calls, 1,918 were kept and 0 differed from a fresh parse.
- 1,918 is right: exactly 1,918 rows stand before the last opening, and later rows are never an earlier line.

**3. The swap.**
- *A raise:* the `finally` puts the plain one back. The step before the swap that fills the kept parses can raise only while the plain one is still in place.
- *A generator left half read:* there is none, because `decide` returns a finished mapping.
- *A second entry inside the first:* it does not happen, because `decide` never calls back into `closing_options`. If it did, each entry would restore what it found.
- *Two threads:* in the files I searched, the run's only other thread is the phone page's, made only with `--publish-url`. It posts rows and never asks a decider.

**4. Memory and time.**
- *Memory added:* 3.8 MB for 1,918 parses, so about 6 MB for the 3,171 journal rows I count for the half hour. The peak I expect is unchanged, about 3.5 to 4.2 GB. Both locks.
- *Time:*

| Part | Hours |
|---|---|
| The asks, 117,710 own trade-ticks, each at its trade's own count of earlier rows | 0.27 on my timings today; about 0.14 at the builder's |
| The rest of a hold call, 470,840 of them | 0.34 to 0.55 |
| The start, the search for an opening, and the journal read twice at the end (an estimate, not measured) | 0.05 to 0.2 |
| **All** | **about 0.5 to 1.0** |

- My asks took about twice the builder's time (15.7 ms at 2,600 rows against his 8.1 at 2,607), and I did not find out why. If everything ran at half his speed, the whole would be about 1.6 hours, still inside two.

**5. P-3: enough.**
- The refusal is the first statement of both functions. The check asks for its exact words on paths that do not exist. An earlier open would have raised `FileNotFoundError` and failed the check, and `stored_row_files` raises the same when it finds no files.
- One narrow gap: the test is `day == SEALED`, so a day given as text or as a datetime would pass it. `main` always gives a date. `feed_rows.refuse_the_test_day` already handles all three.

**6. P-2 and P-4: as written.**
- The header's words are now true.
- `row_deciders.py:843` is the line that sets the opening's origin from the stored flag.
- The citation goes only into `columns_made_by`, and `exact_claim` is made from the columns read, the saying and the prediction. No claim's words change. The file's sha256 does, so register from this tip.

**7. Checks and rules.**
- No check asserts less; the two changed files only add. I found nothing cut, ranked, pooled or costed, and no new outside dependency.
- `_PARSED` has no limit and drops nothing, which is right here.
- The final checks ran on `1a283ab`. It differs from `6f16d0d` only in `tests/root/test_research_steps.py`, so they hold for this tip.
- `test_feed_rows.py` and `test_gate_on_rows.py` are not in that list, and I did not find their results on the merged tree. This does not hold the run: the other check files that use the same walk are green on it.

## One list

**A builder's, none holding the run**
1. `count_for_planning` refuses through `feed_rows.refuse_the_test_day`, so a day given as text or a datetime is refused too.
2. The standing-suspension case of point 1 added to `test_parse_kept.py`.
3. Still open from my part 2, its list numbers 3, 6 and 7: `read_events` and the "paper order" rows; a manager's own `exit` on real rows, with the released manager that fires again; a check that fails when a rule's closes are lost.

**The main session's**

4. Register the claim of `decider_take_where_readable` and the 82 entries' claims from `6f16d0d`, before any outcome.
5. The go file without `rows_at_most`, its `given_by` not beginning "a check"; no `--first`, no `--publish-url`.
6. The run behind both locks, with the full two hours allowed.
7. `test_feed_rows.py` and `test_gate_on_rows.py` once on the merged tree, if that is not done.
8. The journal (about 509 MB) and `holds.jsonl.gz` (about 238 MB) cut in parts to be kept.
9. The performance auditor's row for this run and for builder run 1033.

**Greg's**

10. The merge.
11. The go for the short run.

## What I read only in part, and my calls
- **Read whole:** the four commits, the builder's hand-back, its `final.txt`, your message. **In part:** the commit map (its lines cut at 600 characters), `closing_pieces.py`, `paper_from_rows.py`, `session.py`, `root/tape.py`, and the tail of `red.txt`.
- **Checked myself:** the trees of `893e4d3` and `aec7496`, and of `990dcae` and `20b2bf2`, are the same.
- **Tool calls in this part:** 6, and this hand-back. One script, `/home/user/out/r1027/part3.py`, run once behind both locks: exit 0, 2,988 MB, output in `/home/user/out/r1027/part3.txt`. I ran no check file, no run and no order. Nothing of 2023-10-18 was opened, and I wrote only under `/home/user/out/r1027/`.
