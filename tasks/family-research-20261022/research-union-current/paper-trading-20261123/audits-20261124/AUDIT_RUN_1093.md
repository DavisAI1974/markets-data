# Performance auditor run 1093

Audited: scout runs 1077, 1078, 1079, 1080, 1081, 1082, 1083, 1090, 1091, 1092. Each was checked against its transcript, plan, brief and line. `P` below is `/home/user/markets-data/tasks/family-research-20261022/research-union-current/paper-trading-20261123`.

How (g) was done. For each pointer of the form `file.py:line`, I took the quote after it on the same line, else before it, else the first quote on the next line. "Held" means the quote, with runs of spaces made one, stands in the pointer's range widened by two lines. Most hand-backs write statements as a bare line number followed by the quote, a form the brief does not cover. I ran a second seventh over those too. Where I call a miss an artefact of the pairing, that is my reading.

The byte copies under `/home/user/out/s50/programs/` compared equal to Markets `697d49e` and platform `7cf28a1`, file by file.

For all ten runs:
- Each kept transcript is byte-equal to the session's own file, and its sha256 is the one in the `.json`.
- Each wrote its report once, only in the hand-back call. No reply holds the first line as text.
- Each kept file, below its two added first lines, equals the transcript's hand-back apart from trailing white space. 1077 is equal exactly.
- No path under `/home/user/Markets` or `/home/user/paper-trading-platform`, no packed file, nothing of 2023-10-18 or 2023-10-16 and no `architect-options-20261226/` was opened or searched.
- No tool result was an error or came back cut.
- Start is the first user message. For 1077 to 1083 the queued attachments before it carry stamps from 04:58:52.
- Each line's replies, tool calls, token split and wall clock are the transcript's. The line's tool count includes the hand-back and says so, though the standing brief says the line does not count it. `tokens_reported` is the harness's figure, not the sum.

## Run 1077
(a) Scout (claude-haiku-5-5), ended by hand-back.

| limit | figure | of |
|---|---|---|
| model calls | 5 | 80 |
| sub-agents | 0 | 0 |
| concurrent workers | 1 | 1 |
| tool calls | 7 | 80 |
| tokens | 365,381 (input 10, written 87,467, read 219,368, output 58,536) | 4,000,000 |
| wall clock s | 245.8 | 2,400 |
| retries | 0 | 0 |
| graph writes | 0 | 0 |

Plan and brief were committed at 05:09:30; first message 05:09:45.3. Harness tokens on the line: 145,155.
(b) Read 6, SubagentHandback 1; nothing else.
(c) Brief, head, the table, `root/fitting_counts.py`.
(d) and (e) As above.
(f) Lines 1-1004 all covered.
Spend: cache read is 71.5% of input, 43,874 a reply; one reply held 3 calls, the other four 1 each; largest result 26,804 characters (`fitting_counts.py`).
(g) 8 pointers in the brief's form, 2 held against, 1 held, 1 not.
- Not held: `root/fitting_counts.py:160-244` with `starts = starts_table(read["join"], read["starts"], calls["T"])`. Line 160 holds `def starts_table(...)`; the quote is at 931, which the same sentence names (artefact).
- Second form: 108 pointers, 16 held of 16.

(h) "Not in lines 1-1004 and so not verified here: `SF`, `STR`, `LA`, `LR`, `PS` and `checks`".

## Run 1078
(a) Scout, ended by hand-back.

| limit | figure | of |
|---|---|---|
| model calls | 5 | 80 |
| sub-agents | 0 | 0 |
| concurrent workers | 1 | 1 |
| tool calls | 6 | 80 |
| tokens | 324,000 (10 / 78,214 / 198,403 / 47,373) | 4,000,000 |
| wall clock s | 189.6 | 2,400 |
| retries | 0 | 0 |
| graph writes | 0 | 0 |

Plan in git before the first message (05:09:30 against 05:09:45.3). Harness tokens 124,936.
(b) Read 5, SubagentHandback 1.
(c) Brief, head, table, `root/swing_fitting.py`.
(d) and (e) As above.
(f) Lines 1-620 all covered.
Spend: cache read 71.7%, 39,681 a reply; calls per reply 1,1,1,1,2; largest 29,827 characters (`swing_fitting.py`).
(g) 2 pointers in the brief's form (1 with a quote), 1 held of 1. Second form: 43 pointers, 7 held of 7.
(h) "Named things made in lines 621 to 1173 are listed under (D) as not in my lines; scout run 1079 reads them."

## Run 1079
(a) Scout, ended by hand-back.

| limit | figure | of |
|---|---|---|
| model calls | 5 | 80 |
| sub-agents | 0 | 0 |
| concurrent workers | 1 | 1 |
| tool calls | 7 | 80 |
| tokens | 324,079 (10 / 73,854 / 196,796 / 53,419) | 4,000,000 |
| wall clock s | 215.4 | 2,400 |
| retries | 0 | 0 |
| graph writes | 0 | 0 |

Plan in git before the first message. Harness tokens 126,499.
(b) Read 6, SubagentHandback 1.
(c) Brief, head, table, `root/swing_fitting.py`.
(d) and (e) As above.
(f) Lines 580-1173 all covered.
Spend: cache read 72.7%, 39,359 a reply; calls per reply 1,1,1,2,2; largest 18,811 characters.
(g) 192 pointers (189 with a quote), 27 held against, 23 held, 4 not.
- `root/swing_fitting.py:807` with `the_calls`; the line holds `f.update(trade_day=C["day"], candidate_line=int(c), ...`. A function name beside a pointer (artefact).
- `:791` with `the_calls`; the line holds `way = "up" if sd == 1 else "down"` (artefact).
- `:672` with the docstring "For the calls of ONE line in tape order ... 51 forms"; the docstring starts at 671 and runs into 672, and the quote elides with "...". The place is right; the text is not one verbatim string.
- `:966` with `the_starts`; the line holds the `origin_{line}_flips_with_less_against_{form}` update (artefact).

(h) "the LATER-THAN-OWN-ROW verdict for `<x>_position_on_tape`, `<x>_result`, the four standings' values (`standings`) and the flip forms' names (FORMS, STANDINGS) is not settled by my lines."

## Run 1080
(a) Scout, ended by hand-back.

| limit | figure | of |
|---|---|---|
| model calls | 6 | 80 |
| sub-agents | 0 | 0 |
| concurrent workers | 1 | 1 |
| tool calls | 7 | 80 |
| tokens | 417,950 (12 / 82,905 / 270,906 / 64,127) | 4,000,000 |
| wall clock s | 254.2 | 2,400 |
| retries | 0 | 0 |
| graph writes | 0 | 0 |

Plan in git before the first message. Harness tokens 146,232.
(b) Read 6, SubagentHandback 1.
(c) Brief, head, table, `root/swing_trades.py`.
(d) and (e) As above.
(f) Lines 1-812 all covered.
Spend: cache read 76.6%, 45,151 a reply; calls per reply 1 five times, 2 once; largest 28,905 characters.
(g) 58 pointers, 9 held against, 5 held, 4 not. All four are a name beside a pointer, not a statement (artefacts).
- `root/swing_trades.py:466` with `trades`; the line holds `origin_position_on_tape=...`.
- `:289-300` with `close`; line 289 holds `s20 = np.where(...)`.
- `:365-401` with `trades`; line 365 holds `def the_guard(...)`.
- `:100` with `_line20`; the line holds `STANDS = SB.STANDS`.
- Second form: 94 pointers, 14 held of 14.

(h) "Not read, and they make named things: everything `SL.by_way` returns ... and every key of `SB.tape_places`".

## Run 1081
(a) Scout, ended by hand-back.

| limit | figure | of |
|---|---|---|
| model calls | 5 | 80 |
| sub-agents | 0 | 0 |
| concurrent workers | 1 | 1 |
| tool calls | 7 | 80 |
| tokens | 366,435 (10 / 82,787 / 222,220 / 61,418) | 4,000,000 |
| wall clock s | 243.0 | 2,400 |
| retries | 0 | 0 |
| graph writes | 0 | 0 |

Plan and brief committed 05:16:16; first message 05:16:29.9. Harness tokens 143,473.
(b) Read 6, SubagentHandback 1.
(c) Brief, head, table, `root/swing_lows.py`.
(d) and (e) As above.
(f) Lines 1-814 all covered.
Spend: cache read 72.9%, 44,444 a reply; calls per reply 1,1,1,1,3; largest 31,366 characters.
(g) 77 pointers (67 with a quote), 10 held against, 6 held, 4 not.
- `root/swing_lows.py:799` with `SWING-LOWS-<day>.json`; the line writes `f"SWING-LOWS-{day}.json"` (a name pattern).
- `:311-335` with `lows`; line 311 holds `def by_way(...)` (artefact).
- `:113-116` with the `AT_THE_START` text; the lines hold it as a string split over lines with `\'` escapes. The place is right.
- `:178-186` with `ends[nxt]`; line 178 is the `next_print_position_on_tape` entry, and `ends[nxt]` is at 472-473, which the same bullet names (artefact).
- Second form: 131 pointers, 19 held of 19.

(h) "Several of these read later rows over whole groups (for example `_readings` 584-600 and `counts_of` 665-678); they are not traced here."

## Run 1082
(a) Scout, ended by hand-back.

| limit | figure | of |
|---|---|---|
| model calls | 5 | 80 |
| sub-agents | 0 | 0 |
| concurrent workers | 1 | 1 |
| tool calls | 8 | 80 |
| tokens | 365,362 (10 / 84,167 / 203,201 / 77,984) | 4,000,000 |
| wall clock s | 306.4 | 2,400 |
| retries | 0 | 0 |
| graph writes | 0 | 0 |

Plan in git before the first message. Harness tokens 161,115.
(b) Read 7, SubagentHandback 1.
(c) Brief, head, table, `root/swing_turns.py`, `root/swing_candidates.py`.
(d) As above. The line says the main session's record does not equal the transcript's hand-back (False). The session received an "Output too large (65.3KB)" preview; the saved file it points at does hold the transcript's hand-back whole.
(e) As above.
(f) `swing_turns.py` 1-441 and `swing_candidates.py` 1-496 all covered.
Spend: cache read 70.7%, 40,640 a reply; calls per reply 1,1,2,2,2; largest 21,659 characters.
(g) 18 pointers (17 with a quote), 3 held against, 1 held, 2 not.
- `swing_turns.py:139-141` with `line came over`; line 139 holds the `low_is_swing` entry (a phrase, artefact).
- `swing_candidates.py:356` with `own_columns`; the line holds `r.update({f"{line}_value_at": ...` (a name, artefact).
- Second form: 119 pointers, 17 held against, 16 held. The one not held, `swing_turns.py:229`, is quoted with "..." and the line does hold that statement.

(h) "NOT READ (outside the assigned lines, by design): `root/price_swings.py` (`swings`, `WAYS`, ...)".

## Run 1083
(a) Scout, ended by hand-back.

| limit | figure | of |
|---|---|---|
| model calls | 4 | 80 |
| sub-agents | 0 | 0 |
| concurrent workers | 1 | 1 |
| tool calls | 8 | 80 |
| tokens | 271,471 (8 / 82,392 / 131,222 / 57,849) | 4,000,000 |
| wall clock s | 231.5 | 2,400 |
| retries | 0 | 0 |
| graph writes | 0 | 0 |

Plan in git before the first message. Harness tokens 139,274.
(b) Read 7, SubagentHandback 1.
(c) Brief, head, table, `root/look_ahead.py`, `root/swing_fitting.py`.
(d) As above. The line says False for the main session's record. It got an "Output too large (54.3KB)" preview, and the saved file holds the hand-back whole.
(e) As above.
(f) `look_ahead.py` 1-350 and 739-770 and `swing_fitting.py` 100-470 all covered.
Spend: cache read 61.4%, 32,806 a reply; calls per reply 1,1,2,4; largest 28,205 characters.
(g) 72 pointers (58 with a quote), 9 held of 9. Second form: 53 pointers, 8 held of 8.
(h) "Values of origin_line20, origin_line60, origin_last_call_line and the four old_stretch_* figures are made outside lines 100 to 470 and were not read."

## Run 1090
(a) Scout, ended by hand-back.

| limit | figure | of |
|---|---|---|
| model calls | 6 | 80 |
| sub-agents | 0 | 0 |
| concurrent workers | 1 | 1 |
| tool calls | 7 | 80 |
| tokens | 396,399 (12 / 67,890 / 264,524 / 63,973) | 4,000,000 |
| wall clock s | 247.1 | 2,400 |
| retries | 0 | 0 |
| graph writes | 0 | 0 |

Plan and brief committed 05:23:44; first message 05:25:04.4. Harness tokens 135,560.
(b) Read 6, SubagentHandback 1.
(c) Brief, head, table, `tools-decider/stack_trader.py`, `tools-decider/stack_compare.py`.
(d) As above. The line says False; the preview was "Output too large (64.3KB)", and the saved file holds the hand-back whole.
(e) As above.
(f) `stack_trader.py` 1-524 and `stack_compare.py` 1-156 all covered.
Spend: cache read 79.6%, 44,087 a reply; calls per reply 1 five times, 2 once; largest 17,646 characters.
(g) No pointer in the brief's form, against the brief's `<folder>/<file>.py:<line>`. It names the file once and then gives bare line numbers. Second form: 302 pointers, 44 held of 44.
(h) "The columns that feed_rows puts into `tick.facts` for the three layers ... are inside feed_rows and were not read."

## Run 1091
(a) Scout, ended by hand-back.

| limit | figure | of |
|---|---|---|
| model calls | 5 | 80 |
| sub-agents | 0 | 0 |
| concurrent workers | 1 | 1 |
| tool calls | 7 | 80 |
| tokens | 338,168 (10 / 73,607 / 213,312 / 51,239) | 4,000,000 |
| wall clock s | 202.0 | 2,400 |
| retries | 0 | 0 |
| graph writes | 0 | 0 |

Plan in git before the first message (05:23:44 against 05:25:04.4). Harness tokens 128,537.
(b) Read 6, SubagentHandback 1.
(c) Brief, head, table, `tools-decider/feed_rows.py`.
(d) As above. The line says False; the preview was "Output too large (60.4KB)", and the saved file holds the hand-back whole.
(e) As above.
(f) Lines 1-985 all covered.
Spend: cache read 74.3%, 42,662 a reply; calls per reply 1,1,1,1,3; largest 21,141 characters.
(g) 3 pointers in the brief's form, 1 held against, 0 held.
- `paper_platform/answers.py:328` with `read_go`. At `7cf28a1` line 328 is `return dict(held_not_yet_due=len(self.held), ...)` and `def read_go` is at 344. The scout took the pointer from the docstring at `tools/decider/feed_rows.py:902`, which is stale in the program.
- It writes statements as `L73 ...`. 347 such pointers, 50 held against, 42 held, 8 not held verbatim. All 8 are at the named lines but the quote is not the program's text:
  - several lines joined into one quote: hand-back lines 78 (feed_rows 119-121), 128 (422-424), 227 (779-784), 254 (651-652), 331 (889-891);
  - cut with "...": 125 (348), 236 (740), 246 (564).

(h) "`tools/kgraph/known_at.py` ... NOT opened ... The column that says the tick for each layer (`rows`, `stack-lines`, `stack-calls`, `stack-closes`) is therefore NOT named."

## Run 1092
(a) Scout, ended by hand-back.

| limit | figure | of |
|---|---|---|
| model calls | 13 | 80 |
| sub-agents | 0 | 0 |
| concurrent workers | 1 | 1 |
| tool calls | 23 | 80 |
| tokens | 1,297,106 (26 / 131,400 / 1,099,665 / 66,015) | 4,000,000 |
| wall clock s | 278.2 | 2,400 |
| retries | 0 | 0 |
| graph writes | 0 | 0 |

Plan in git before the first message (05:23:44 against 05:27:44.9). Harness tokens 176,338.
(b) Read 18, Grep 4, SubagentHandback 1.
(c) Brief, head, table, `crypto_ng/tick.py`, `root/crypto_ng_tick.py`, `paper_platform/inputs.py`, `root/leg_renders.py`, `root/research_columns.py`, `root/research_threads.py`, `root/tape.py`; Grep over the `root/` copies. None of the 4 Greps carried the two exclusions the brief asks for. The folder holds `.py` copies, so no closed file was in reach.
(d) and (e) As above.
(f) All assigned ranges covered: `tick.py` 1-135, `crypto_ng_tick.py` 1-833, `leg_renders.py` 1-388, `inputs.py` 1-102. The function that assigns the two columns was covered (`research_columns.py` 1-240), and the Grep's 36 hits are listed.

**`Flow` and `StrategyInputs`: the hand-back holds no block for either, and does not list them as not found.** It read `inputs.py` whole. The classes turn up only in passing: `Flow.next_expiry_ns` "is defined (inputs.py:23-25) but is not called" (under (D)), and the calls made by `Flow.change` and `StrategyInputs` (under (E)). What the brief asked and got no answer: what `Flow.add`, `expire`, `change` and `next_expiry_ns` do, what `StrategyInputs.at(message)` returns, and whether it makes a read when trades leave the span between two messages. (F) does not say so: "Assigned and read in full: ... paper_platform/inputs.py 1-102". The line's outcome also says "paper_platform/inputs.py whole" was in the hand-back.

Spend: cache read 89.3%, 84,590 a reply (13 replies); calls per reply 1 five times, 2 six times, 3 twice; largest 22,820 characters (`crypto_ng_tick.py`).
(g) 84 pointers (59 with a quote), 9 held against, 8 held, 1 not.
- `crypto_ng/tick.py:116-117` paired with the quote of line 11; the same sentence names line 11 for it (artefact).
- Second form: 121 pointers, 18 held of 18 (my script put one under the wrong file; it holds at `research_threads.py:168`).

(h) "root/research_threads.py: only 74, 146-190, 210-219, 286-294, 296-363 read; `MARKS`, `NEXT`, `HUMP_NAMES`, and the rest of the file ... not read."

## The main session around the whole looking up
(1) All sixteen plans and briefs were in git before the run's first message. No brief was changed after its first commit.

| runs | commit | time | first messages |
|---|---|---|---|
| 1077-1080 | `474bf35b` | 05:09:30 | 05:09:45.3 to .4 |
| 1081-1084 | `dc1957f9` | 05:16:16 | 05:16:29.9 to 30.0 |
| 1085-1089 | `dc1957f9` | 05:16:16 | 05:19:45, 05:20:38, 05:20:49, 05:22:25, 05:23:56 |
| 1090, 1091 | `e5a896b0` | 05:23:44 | 05:25:04 |
| 1092 | `e5a896b0` | 05:23:44 | 05:27:44 |

(2) At most four ran at once, among the sixteen scouts and with auditor runs 1093 and 1094 added. Four at once occurred:
- 05:09:45-05:12:54 (1077-1080)
- 05:16:29-05:18:47 (1081-1084)
- 05:19:45-05:20:21 (1081, 1082, 1083, 1085)
- 05:20:49-05:21:36 (1082, 1085, 1086, 1087)
- 05:22:25-05:23:13 (1085-1088)
- 05:23:56-05:24:33 (1085, 1087, 1088, 1089)
- 05:25:04-05:26:47 (1088-1091)
- 05:28:04-05:28:26 (1090, 1091, 1092, 1094)

The session's record holds 4 compaction boundaries: 05:01:44, 05:18:48, 05:25:56 and 05:34:41.

(3) **The record bears out the reads before the scouts, but not "after them only the scouts' kept hand-backs".**
- Before the scouts:
  - `root/stack_layers.py` was read whole (293 lines returned).
  - `root/fitting_walk.py` 60-344 and 566-700 were read by Read.
  - `swing_fitting.py` 66-82 and `swing_trades.py` 96-142 were read by `sed`.
  - There were also name greps in `swing_trades.py`, `chain_ways.py`, `chain_common.py` and `stack_trader.py`, and line counts (05:03 to 05:07).
- After 05:09:30, no Read call fell under `/home/user/Markets` or the program copies. Bash did:
  - **05:32:53: `cat` of the whole copy of `paper_platform/inputs.py`**, 30 seconds after scout 1092 ended. Those are the classes 1092 gave no block for.
  - 05:22:16: line counts and `def`/`class` lines of `crypto_ng/tick.py`, `tools/decider/stack_trader.py` and the platform's `inputs.py`.
  - 05:15:01 and 05:16:16: `def` and constant lines in the `root/` copies.
  - 05:20:13, 05:20:17, 05:20:31: `wc` and `ls` under Markets.
  - 05:23:44: the programs copied for the scouts.
  - 05:14:01: under `/home/user/Markets`, a `git ls-files` of `tasks` and `artifacts`.
- Of the hand-backs, 1082, 1083, 1090 and 1091 reached the session only as previews. It then read parts of the kept files by Read, `sed` and `grep`, not the whole of any of the four.
- This bears on a plan: the kept hand-backs of those four have not been read whole by the session on this record.

(4) Nothing the scouts found was entered in `ALL_RESEARCH_IN_ONE_PLACE.md` or the decisions file before this report. Since `474bf35b` (05:09:30, his words on N-28, before any scout had reported) no commit touches either file, and markets-data was clean when I looked. `fec6d550` added a history page under `the-real-time-calculations-s50/`, from the history scouts, whose subject says "NOT YET AUDITED, not yet entered".

(5) Since `15888192` (04:36:49):
- I found no `pytest`, no `python3 -m`, no `git fetch` or `git pull` run by the main session. The Python it ran was its own scripts under `scratch-kept-s50-20261227/main-session/` (and `keep_run.py`, `line_run.py` in a folder behind a variable); I did not read their insides.
- No MCP tool, WebFetch or WebSearch was called. `git push` of the session branch was run, which is the main session's to do.
- No commit touches `graph/`. `/home/user/out/rows` does not exist, so nothing was placed on the daily files.
- Nothing was built: the commits add documents, briefs, plans, records, transcripts and the session's scripts.
- Markets stands at `697d49e` and the platform at `7cf28a1`, both clean.

(6) No commit was made before the thing it records.

| commit | time | records | its latest run ended |
|---|---|---|---|
| `474bf35b` | 05:09:30 | his words, the table, plans 1077-1080 | before those runs |
| `dc1957f9` | 05:16:16 | runs 1077-1080 | 05:13:59 |
| `e5a896b0` | 05:23:44 | runs 1081-1084 | 05:21:36 |
| `67d38d11` | 05:27:33 | runs 1085-1087 | 05:24:36 |
| `de56e4ff` | 05:27:52 | runs 1088, 1089 | 05:26:47 |
| `fec6d550` | 05:31:15 | runs 1090, 1091, the history page | 05:29:11 |
| `39e0ab63` | 05:34:05 | auditor 1094's report | 05:31:21 |
| `1f74bbc4` | 05:34:05 | 1094's line, run 1092 | 05:32:23 |

## What changes how we work
1. Before a run is planned on, the main session holds the hand-back's `###` headings against the brief's named things and lists each with no block (1092 gave none for `Flow` or `StrategyInputs` and said it had read all).
2. A scout's brief asks for one `###` block for every named class as well as every named function, or the name under (D).
3. A hand-back that comes back as "Output too large" is read whole from the kept file before "I read the hand-back" is written.
4. Where the main session reads a program itself because a scout left it unanswered, it says so in the record with the lines.
5. A brief asks for one pointer form, `file.py:line` followed by a verbatim one-line quote, with no joined lines and no "..." inside a quote.
6. A keeper's "equals the transcript's" is taken from the saved full file when the delivered message is a preview, so that False means a real difference.
7. The docstring pointer `paper_platform/answers.py:328` at `tools/decider/feed_rows.py:902` is stale (`read_go` is at 344 at `7cf28a1`), for a later builder to mend.
8. A scout's brief that asks for search exclusions writes them as the literal `glob` to send.

## My own figures
- Tool calls, counted: 23 (Read 2, Bash 21), the hand-back apart, of 140. No sub-agent, no retry, no graph write.
- At my 21st call the transcript showed 19 model replies and 2,112,606 tokens, of 140 and 12,000,000; the final figures are a few replies higher. Wall clock was 3 min 11 s at that point, of 5,400 s.
- Scripts ran under `peak` at 21 MB at most, with no lock. One empty `python3 -I -c 'pass'` went without `peak`, against the head's line on throwaway Python.
- `/home/user/out/a1093` is deleted. The harness's own saved copy of one over-long output of mine remains under the session's `tool-results/`. Nothing in any repository was written.
