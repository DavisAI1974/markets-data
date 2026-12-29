Kept word for word by the main session from reviewer run 1120's hand-back (fifty-first session, 2026-12-29 UTC); the report begins on the next line.

# Reviewer run 1120

Fifty-first session, read only. No file changed; no program, check or test of ours run. No verdict on any piece, way out, member or stack, and none set over another. I approve no merge: that is Greg's.

**His rules in my context:** the `CLAUDE.md` whose date line is "# CLAUDE.md — DavisAI Markets / Kalshi (Updated 2026-07-14, Session 93)". It holds the standing rules through 2026-12-27 (fiftieth session) and the `crypto_ng` amendment of that date. The byte copy at the mends' tip has the same date line and the same fiftieth-session rule. I read its first line and lines 140-185 only and did not compare the two whole.

**Short names used below**
- C = `/home/user/out/s51/review-1120`
- FEED = C`/tip/tools/decider/real_time_feed.py`
- CMP = C`/tip/tools/decider/real_time_compare.py`
- DOOR = C`/tip/root_real_time/door.py`
- TRADER = C`/stored/tools/decider/stack_trader.py`
- WALK = C`/stored/root/fitting_walk.py`
- CHECK = C`/tip/tests/agent_program/test_real_time_feed.py`
- RU = `/home/user/markets-data/tasks/family-research-20261022/research-union-current`
- PLAN = RU`/the-agents-choose-s51/PLAN_THE_QUESTION_AT_A_LINE_AND_THE_TIMED_SAMPLE_20261229.md`
- K = RU`/scratch-kept-s51-20261229/main-session/checks-and-runs/builder-1119`
- S3 = `/home/user/markets-data/paper-trading/the-stack-trader-on-the-real-time-root-trade-day-20231003-20261227`

## (A) MUST BE MENDED BEFORE THE QUESTION FOR THE AGENT IS BUILT ON THE PACKAGE OR A TRADER RUNS ON IT

**In the package, feed and compare as mended: none.** This rests on five things:
- the changed lines read whole;
- the package's `starts.py`, `lines.py` and `names.py`, and the gate, read against the three stored programs;
- both `compare.json` files read whole (0 differences, nothing not made);
- the file-by-file hold against run 1113;
- the package and program sha256 in both run headers equal to the tip's bytes (computed by me: 13 of 13 files and the feed, both trade days).

**In the plan: three.**

**A-1. The stacks' `why` texts carry results of whole trade days, the asked trade day among them, and sort the stacks by them.**
- Where: PLAN 37 ("with the stack's `why`") and PLAN 41 ("the file of stacks whole").
- What the text says: stacks 10 to 25 say "the rows the entry names (K.6, part A: **the positive numbers better**)". Stacks 26 to 72 say "(K.6, part B: **the negative numbers to level**; ...)". Read in S3`/header.json`, `stacks[n].why`; the walk loads it at WALK:856.
- S3`/README.md` says "The stacks are fitted to the three trade days". 2023-10-03 is one of them.
- Failing case: at the first question of 2023-10-03 the agent reads which stacks summed positive and which negative over trade days that include all the hours still ahead. This is a count over a trade day, which PLAN 42-43 says is not handed. It also ranks the options, against "There's no ranking".
- PLAN's prefix check cannot see it: the text is the same whatever tick the run stops at.
- Mend: hand each stack by its number and its own words (`words_of`, WALK:522-526), never `why` and never the file whole. Say once, for all stacks alike, that they were fitted on trade days that include this one. The builder's check holds that no `why` string stands in any question or in the fixed part.

**A-2. The trader's state does not hold what PLAN (c) says is handed.**
- PLAN 32-34 promises, for every line, standing and tenth, the last flip at or above it, and for every count whether it came over. PLAN 82-83 takes these from a `Trader`'s state.
- TRADER keeps `above` only for `above_keys` (94, 128-131) and `came` only for `came_counts` (92, 132-139). Both are collected from the run's own stacks.
- Failing case: a key no stack of the file uses is absent from `self.above`. `self.above.get(...)` gives `None`, which TRADER 181-182 reads as "none yet". The agent is told "none yet" where a flip stood: a wrong value handed silently. An untracked count makes `came over` raise (185-187) or be left out.
- Mend: the question keeps its own full state from the calls handed (2 lines, 5 standings, every tenth; 2 lines, 51 forms, both readings), by the same statements. A check holds each value against the walk's `last_flip_at_or_above` and `came_over` (WALK:260-281) on real lines, with keys outside the 86 stacks among them.

**A-3. For the trader of PLAN section 4 (not for the question or the sample): closing by TRADER 210-245 and 303-324 alone can leave a take open that should not have been laid.** PLAN 50-51 names only those lines.
- **The conditions at the taking are missing** (TRADER 269, 277, 280).
  - A take with `b3` on a line marked apart has no close row, so it runs to the end of the trade day.
  - A take with `bq` or `x3q` on a line already closed at the origin has no close row either.
  - A missing quote leaves the trade without its own-side figure.
- **The ending is missing:** the mark (258-259) and `finish` (326-345) are not named.
- **A JSON list never fires.** TRADER 223 asks `isinstance(part, tuple)`. An answer's `["flip against", ...]` stays a list unless it goes through `out_of`/`spec` (WALK:466-474).
- **"Many open at once" does not fit the holder.** `self.open[n]` is one slot a stack (82, 284-286, 294).
- Mend: name 262-296, 258-259 and 326-345 too. Every answer goes through `spec` and `why_not_said` (WALK:529-566). A take on an apart line, a closed-at-the-origin line or a missing quote is recorded with its reason and is not laid. Each take has its own slot.

## (B) SHOULD BE MENDED

**B-1. PLAN 22: "the timed sample is the same 200 questions either way" is not so.** The 200 are every 72nd tick at which a line begins (PLAN 69). At 3,657 of the 5,788 ticks with a call on 2023-10-03 no line begins, and 12,434 of the 14,565 line ticks hold no call (14,565 less 2,131). Mend: strike the sentence. Tell him the sample already stands on the corrected place of asking.

**B-2. PLAN (b), line 31: the calls handed are only those made at this very tick.**
- At 3,643 | 3,290 of the ticks where a table 1 line begins, no call is made. The line's own call was at an earlier tick of its exchange event, so its numbers (51 forms, five standings) are never handed as numbers.
- The calls at the 3,657 | 3,303 ticks that begin no line never reach any question except through signs.
- Mend: hand each table 1 line its own call row, and hand the last call and the last flip of each line and way, each with its place.

**B-3. PLAN (d), line 36: "passes" from `Trader.read` is not "would be taken".** `read` (TRADER 147-191) does not know apart, a missing quote, closed at the origin, an open trade or `prove`. Mend: say so in the question, and give the first three beside `passes` for each stack.

**B-4. PLAN (a), line 28: "whole" but the list leaves out `origin_received_ns` and `origin_position_on_tape`.** Only `bq` and `x3q` of the ten `at_the_origin__` cells can be filled (TRADER 43). An empty cell of the other eight says nothing about a later close. Mend: name both columns and say that in the fixed part.

**B-5. PLAN 42: closes of EARLIER lines at or before this tick are known at the tick and are left out.** That is a narrowing, not the guard. Mend: say so in the plan, or put it to him.

**B-6. PLAN section 4.**
- (i) Answers sent side by side or as a batch have no lone-request seconds, yet those seconds set the second entry.
- (ii) The line may already have closed before the first tick after those seconds. The plan does not say what is then written.

**B-7. PLAN section 6's checks do not hold (b) and (c), and see passing readings only.**
- The kept records of the 86 stacks hold lines that were taken, so every reading there passed. A wrong reading on a line that did not pass is not caught. Mend: hold every reading, passing or not, against the walk.
- Two kept sets exist, and table 1 keys differ between them: S3`/stack-trades.jsonl.gz` carries the real-time keys, S3`/trades-keys-as-stored` the stored ones (730 of 14,412 records renamed). The builder must be told which goes with which source of questions.
- State at how many ticks the prefix check is made, and that it is made on the real-time ROOT over cut rows, not over the stored layers.

**B-8. FEED 362-367: `counts()` gives reads and reads after the last tick for line20 and line60 only.** The new flow300 file has no header count to reconcile its rows to. Mend: take the wide flow in with `real.lines`, as FEED 301 does.

**B-9. FEED 506-520: the full-disk case that review 1115 named is still open.** The header's own write (520) is outside the `try`. On a full disk it fails too and a half-written parquet stays. FEED 523-524 prints only `stop`, never `stop_while_writing`. Mend: write each file under a temporary name and rename it, and print both.

**B-10. CMP 113, 121-122: for a difference that names no line, only the earliest counted case of ANY line is attached.** Failing case: a line20 case at place 100 and a flow300 case at place 200; a differing `m__origin_flow_300s_turn` at place 300 carries line20's only. The header has them all. Mend: attach the earliest of each line.

**B-11. CMP, the stored side: an expected column missing from a stored file is a traceback, not named.** On a kept file, `pq.read_table(columns=[..., "no_such_column"])` gave `ArrowInvalid`. It fails closed; the message is the only fault.

**B-12. What a non-check go is held to, his to know** (it follows the brief, so it is not a departure). FEED 117-133 takes any git work tree whose HEAD holds the bytes: a scratch `git init`, a clone or an unpushed local commit suffices. A clone without the `.runs.jsonl` starts its count at 0. The header records the work tree and HEAD. A later mend could hold the remote or the commit named in the go.

**B-13. FEED 540: the stacks file is loaded again without its hash being held again;** it is only recorded at 543. Mend: read the bytes once.

**B-14. No stop for a tick received before the open.** The stored run refuses one (`crypto_ng_tick.py`:384). The feed would hand it as a warm tick. It did not occur: warm ticks were 0 on both runs.

## (C) THE FIFTEEN ANSWERS

**1. Each mend**

| Mend | As asked | By | Held by | Open |
|---|---|---|---|---|
| B-1 | yes, as briefed | FEED 117-133, 161, 170-188; a check's go 155-160 | CHECK 168-173, 182-219; output line "(B-1, B-2)" on both trade days | (B) 12; a broken line in a runs record gives a traceback |
| B-2 | yes | FEED 162-166, before any row | CHECK 213-215, on `read_run_go` only | (B) 13; not through `main()` |
| B-3 | yes | DOOR 126-129, 237; FEED 301; CMP 559 | CHECK 430-431: the file exists and is named not compared | (B) 8; no counted case ever ran |
| B-4 | yes | CMP 98-125, 209-211, 410 | CHECK 402-426 | (B) 10 |
| B-5 | yes | CMP 277-292 | CHECK 428-429: the count of rows held | never shown finding a difference |
| B-6 | yes | CMP 41, 505, by TRADER 48-49 | reading only | never ran |
| B-7 | yes | CMP 132-140, 273, 334-336, 449-452 | CHECK 432-474, on real rows left out | (B) 11 |
| B-8 | in part: each layer's rows are let go after their file, and names are shared; every start's and call's words still stay to the end | FEED 355-357; DOOR 24-25, 187-188 | same-facts: every file "the same table True" | memory 4,199.6 to 2,043.5 MB and 3,940.2 to 1,971.1 MB |
| B-9 | the fault of types is closed; the full disk is not | FEED 506-517 | reading only | (B) 9 |
| B-11 | yes: the words come from the root names and equal what stood | `wide.py`, `names.py`, `forms.py`, DOOR, `calls.py` | `test_text.py` and the compare | none that changes a value |

B-1's pin:
- A non-check go does not run from outside a git work tree, untracked, from another folder, or changed after its commit.
- A copy in the same folder does not give more runs. A copy in another work tree does ((B) 12).
- A check's go opens only `the-book-alone` on a build day (156-160), so nothing more.

**2. Does any mend change a value or when it is handed?** No.
- B-8 drops only what has been written. The counts are taken before the writing (506). I followed the ways, the writing, the compare and the trader, and found no reader left without its value.
- B-3 adds a file. The order at a tick (calls, closes, lines: FEED 227-229) is unchanged.
- Nothing reads a later row.
- By files: 12 of 12 are the same table on both trade days; the header's `given`, `counts`, rows and `go` are the same.

**3. The evidence.** Every last step ends `EXIT=0`. The first pass's `test_real_time_feed` was `EXIT=1` on both trade days. The compare was then mended, and the compare and the steps that read it ran again.

| Read | 2023-10-03 | 2023-10-17 |
|---|---|---|
| `differences` / `first_difference` / `the_run_stopped` | 0 / null / null | 0 / null / null |
| not-made columns and ways | all empty | all empty |
| `stack-lines`, made and stored | 30,659 | 28,593 |
| `stack-calls` | 7,158 | 6,413 |
| `stack-closes` | 273,065 | 253,846 |
| `when handed`, rows held | 310,882 | 288,852 |
| `stored_ticks_with_no_made_value`, both lines | [] | [] |
| `calls_whose_origin_was_not_made` | [] | [] |
| `columns_absent_from_a_row`, every section | {} | {} |
| `not_compared` | the flow300 reads | the flow300 reads |
| feed check / cut tape | 11 passed / 5 passed | 11 passed / 5 passed |

- `when handed` equals the sum of the three layers on both trade days.
- In the cut-tape check all 13 files, the flow300 file among them, are held to the whole run with 0 differences at five cuts on each trade day. Reads made after the cut's last tick are named "not held".

**4. The checks.**
- No assertion was removed. Changed old lines: `test_text.py`:21 (`NONE_YET` added), and `write_go`'s signature and `given_by`.
- Can pass empty: CHECK 418, since the run's own counted cases are 0. The handed case at 421-426 is what holds it (`assert unnamed`; 215,750 | 185,567 differences carried it).
- Seen red before the mends (`failing-first-20231003.txt`): B-1's two and the first difference (B-4). B-3, B-5 and B-7's assertions stand after that point and were not seen red.
- Exercised by no check:
  - a non-check go through `main()`;
  - the trader's mode and the compare's trades part;
  - a failed write;
  - a real (c) or (d) case;
  - a doubled b1 row or a wrong order;
  - `when handed` finding a difference;
  - a column missing on the stored side.

**5. The trader's mode.** By reading, the 86 stacks read the same: same keys, values and order handed. TRADER's sha256 is `59adbf49deac0315be65722293f76c47141aab7d3488f19c1d6e8f114f500062`, computed by me, equal to FEED 64 and to PLAN 7. The trader's last run under the feed is S3, on Markets `4c37c5e` (86 stacks equal, by its README), before the widening and before these mends. B-6's lines never ran.

**6. His standing rules in the changed lines.** I found no cost, fee, average, cap, sampling, crypto measurement, AWS dependency or made-up number. `crypto_ng` gives constants and the two line functions only. No limit drops a record.

**7. `starts.py`.** No differing statement found.
- `new_prices` (`swing_candidates.py`:233-237) equals the package's test of a new low.
- `the_starts` of `swing_lows.py` (338-362), for above, higher and back, equals `starts.py`:44-95.
- The number's order equals `swing_trades.py`:310-329.
- One guard differs: the stored program rounds price times 1,000; the package stops on a price that is no whole step.

What `swing_candidates` does that the package does not:
- the line states at each print, the four `over.` stretches, the `at.` columns;
- the candidate "a line came over", and what came after.

Stored tables that depend on it:
- `swing_lows` (families, 509-543);
- `swing_fitting` (762-792);
- `swing_trades` (`low_seconds_of_the_way_in` and `low_steps_of_the_way_in`, 480; the record of the holds, 638-665);
- `swing_bails` (274-302) and `swing_rides` (58, 129).

No column of the three stack layers is left unmade for it: the not-made lists are empty.

**8. `crypto_ng_tick.py`.**
- `names.py`:4 takes `BUY`, `SELL` and `TRADE`. CMP 37 and 300 take `CT.RECEIVED` and `CT.LEFT`. All are words, none a measurement.
- `lines.py` calls the same `tick.reads` and `tick.line` over the trades still inside the span. The value, the count left and the folding of leaving trades are the same, with the known (c) case apart.
- The 300-second line is `look_ahead`'s (`FLOW_SECONDS`, 82, 291), not this file's.
- Whole-day in the stored file: `humps_table` (273-305: ended, furthest), the program's turns, its trades and its half spread. None is imported.
- The rule for where a hump begins is the same.

**9. The gate.** The feed's ticks come from `feed_rows.Walk`, which reads through `rows_for_calculations` (feed_rows.py:244), with the same `calculation_eligible` on exchange time. The full-day copy path uses the same function (feed_rows.py:138).
- Rows outside go to the book alone: 826 on 2023-10-03, and 878,671 + 826 = 879,497 rows in the files.
- DOOR decides nothing about eligibility.
- `BUILT_TRADE_DAYS` holds 2023-10-18. What bars it is the feed's own refusal, not the gate.

**10. Review 1115.**
- Its sentence that it held calls, starts, lines and door "against the stored programs" was not so when written, for `new_prices`, the names' constants and the gate. There it stood on the compares.
- This read finds nothing in them that changes its (A) or any of its twelve answers.
- Its B-9 is not fully closed ((B) 9).

**11. Knowing ahead in (a) to (e).**
- (a) known at the origin. The ten `at_the_origin__` words are too: only `bq` and `x3q` can hold a word, and it is read at the origin's own row.
- (b) and (c) known, with (A) 2 for the wrong value.
- (d) and (e) are not, through `why` and the file whole: (A) 1.
- Leaving out `stack-closes` is right for the new lines. For earlier lines it is a narrowing ((B) 5).
- Speculation: a model may remember October 2023 prices if the date or price level is shown. No check of ours can see that.

**12. PLAN's statements on TRADER.**
- 249: so, a line is held to its origin's place.
- 113-139: so for sign, last side and flips; not so for "each line, standing and tenth" and "every count" ((A) 2).
- 147-191: so.
- Closing by 210-245 and 303-324 with no new rule: not enough ((A) 3).
- One trade at a time: so for each stack (284-286), not across stacks.

**13. Do the questions depend on earlier answers or trades?** No. `read` uses `sign`, `kept`, `empty_cell`, `flip_to`, `above` and `came`, all made from calls. `open`, `last`, `ref` and `prove` are used only in `_offer`, `_close` and `finish`. The independence PLAN claims holds, as long as `_offer`'s outcome is not shown.

**14. His rules in the plan.**
- Every piece apart: so in intent, short by (A) 2 and (B) 2, 4 and 5.
- Stacks as options: so in words, undone by (A) 1.
- No fixed counts: so. The 72nd tick is only a way of sampling. Taking the first 200 of 203 leaves out the last three, the end of the trade day.
- Gross: so. The settlement window is left his: so.
- Ranking or verdict words: only through `why`.

Against the decisions file's entry (`ROOT_GAMEPLAN_DECISIONS.md`:11834):
- What he answered as (b) was "asked at every tick with a call", 5,777 and 5,213 questions. The plan changes that to where a line begins and says it is put to him. Until he answers, the new place of asking is not settled by his word, and PLAN 83 builds its check on it.
- The sample was told him as about 8 dollars. PLAN 75-76 now says about 10, with a stop at 25: to be told.
- That no paper run is given and the model is his: carried correctly.
- The page put to him says the stacks "were fitted on 2023-10-02". S3's README says "the three trade days". The two do not agree, and he should have the right one, since 2023-10-03 is the trade day asked.

PLAN's figures I could re-add do add:
- the five classes of ticks sum to 14,565 and 13,345;
- the starts and calls less both give the same totals;
- 14 + 47 + 25 = 86.

One small slip in PLAN 29: five tables of 51 are 255 cells, so "the other 67" counts five of them again.

**15. The checks of section 6.** The prefix check would catch a later row if made on the real-time ROOT over cut rows. Over the stored layers it shows only placement. It does not catch:
- `why` or anything in the fixed part;
- a whole-day count written into the brief;
- a model's memory;
- (b) and (c) over all keys;
- readings that did not pass;
- a wrong "none yet".

## (D) WHAT I COULD NOT DETERMINE AND WHY

- Whether "no start of table 0 begins at a tick at which a call is made" (PLAN 18) holds. The counts agree with it (2,131 line ticks hold a call, and 2,131 table 1 ticks do) but do not prove it: a table 0 line could share one. I did not open the program that counted.
- What a real (c) or (d) case does on any line: none occurred on either trade day.
- Whether the trader's mode gives the same trades after the mends: it was not run.
- The seconds and tokens of one question: that is the sample's work.
- The file of the 86 stacks itself: its folder is one I may not open. Its `why` texts were read from S3's header.
- The outputs of the seven package checks beyond their count lines: I read only their `passed` lines and exits.

## (E) WHAT I READ

**Whole:**
- `run-1120.md` 61, `head.md` 77 (in two parts), `run-1120.json` 26, `run-1119.md` 87
- review 1115 370, audit 1116 179, builder 1119's hand-back 195
- PLAN 89 of 89 (twice)
- C`/README.txt`, `files-changed.txt`, the diff 860 of 860
- C`/tip/root_real_time/`, 13 files: door 240, names 19, starts 116, lines 119, prints 61, wide 320, calls 90, members 84, forms 49, book 115, errors 6, `__init__` 10, ways 275
- FEED 548, CMP 580, CHECK 478 (398-478 numbered; the rest of 401-478 first as the diff's added lines), `test_real_time_cut_tape.py` 178, `test_text.py` 110
- stored: `swing_candidates.py` 496, `crypto_ng_tick.py` 833, `tape.py` 263, `stack_trader.py` 524, `crypto_ng/tick.py` 240, `crypto_ng/__init__.py` 24
- K: both `compare.json`, both `same-facts`, both cut-tape outputs, `not-made-20231003`, `names_check.py`, `same_facts.py`, `run-checks.sh`

**In part, or cut:**
- `stack_layers.py` 292 lines, each cut at 900 characters
- `feed_rows.py` 125-170 and 222-397
- `swing_lows.py` 296-337 (cut at 500) and 338-448 (cut at 700)
- `fitting_walk.py` 210-345, 462-570, 849-862 (cut at 300), and a grep of its definitions (cut at 260)
- `swing_trades.py` 300-332 and 632-665 (cut at 600)
- `swing_turns.py` 130-215 (cut at 260)
- `calendar.py` 35-87
- greps, cut at 200 to 260, of `swing_fitting.py`, `swing_bails.py`, `swing_rides.py`, `look_ahead.py`, `fitting_counts.py`
- K: `run-again.sh` as a diff; `not-made-20231017` last three lines; headers of both facts folders by fields (2023-10-03 also its last 100 lines, cut at 600); `test_real_time_feed` outputs by grep, cut at 900; `failing-first` by grep; `EXIT=` and `passed` lines of the rest
- one parquet file of K's `facts-20231003` (b1): opened only to see how a missing column fails, no value read
- `ROOT_GAMEPLAN_DECISIONS.md` (under RU`/root-redesign-20261116/`, 11,834 lines): line 11834 whole; 11817-11834 in part, cut at 260
- `THE_THREE_QUESTIONS_PUT_TO_HIM_20261229.md`, first 9,000 bytes (it ended inside them); the two figure files, first 6,000 bytes
- S3: `README.md`; `header.json` by fields and all 86 `why` (cut at 420 characters with their number); one record of the trades; `stack-pieces.json`, first 900 characters
- his standing rules at the mends' tip: line 1 and 140-185, cut at 200

**Named by the brief or the launch message and not opened:**
- C`/before/` as files (compared byte for byte by `cmp` and seen through the diff)
- C`/stored/tools/decider/stack_compare.py`
- the other parquet files of K's facts folders (I was told I need not)
- `test_widening_1`, `_2`, `_3a`, `_3b`, `test_slices_1_2`, `test_slices_3_4`, `test_slice_5`, `stored_rows.py`: `cmp` says unchanged; some of their lines seen by grep
- the rest of his standing rules' byte copy

Nothing of trade days 2023-10-02, 2023-10-18 or 2023-10-16 was opened, nor `planes.git`, `/home/user/Markets` or `/home/user/paper-trading-platform`. No command was refused by the permission check.

**My context was summarized once.** After it I read again: PLAN whole; TRADER 1-350; FEED 115-192, 222-232, 286-306, 345-370 and 500-526; CMP 96-142, 205-213, 264-294, 328-338 and 440-470; CHECK 398-478. The other line numbers of FEED, CMP, DOOR and CHECK rest on the numbered reads made before it.

**Tool calls:** 60 Bash (41 before the summary, 19 after) and this hand-back: 61.
