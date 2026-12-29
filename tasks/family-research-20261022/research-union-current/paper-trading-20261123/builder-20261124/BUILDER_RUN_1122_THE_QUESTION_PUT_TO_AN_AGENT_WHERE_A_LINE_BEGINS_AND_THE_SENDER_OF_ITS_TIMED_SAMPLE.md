Kept word for word by the main session from builder run 1122's hand-back (fifty-second session, 2026-12-29 UTC); the report begins on the next line.

# Builder run 1122

My context was not compacted. The `CLAUDE.md` it carried is the current one and holds his rule of 2026-12-27, "EVERY PIECE IS ON OFFER, THE AGENTS CHOOSE, AND THE LINE IS USE".

Both programs are built and committed at `b385bf5` in `/home/user/Markets` (parent `87dca37`, not pushed). All three check files ended `EXIT=0` on both build days. Nothing was sent to a model, no client was made, no trader was run.

**Read first, before any send:** the fixed part cannot tell an agent what the ten ways out do. `part_words` returns only the names `b1 bq b2 b3 x1 x2 x3p x3q j1 j2`. The 51 forms, the five standings and the members are likewise given by name only. I invented no meanings. An agent would be choosing `out` without knowing what each way closes on.

## What the programs do

`/home/user/Markets/tools/decider/agent_question.py`
- **State and calls:** `Questions` 68-192. `call` 83-113 keeps the question's own full state for every key, by the trader's statements. A `Trader` is held beside it and fed calls only.
- **(a) lines:** `tick` 115-137. Each row carries every `LINE_COLUMNS` value.
- **(b) calls:** `_calls` 139-143. This tick's calls, each table-1 line's own call, last call and last flip by line and way.
- **(c) state:** `_state` 145-169. Count signs, kept sides, empty cells, last flip to each way, at-or-above for 90 keys, came-over at the line's own call (51 forms by 2 readings on that call's line).
- **(d) stacks:** `_stacks` 171-192. `Trader.read` plus apart, quote missing and closed at origin.
- **(e) closes and (f) tick:** 126-137. Closes collect until the next question.
- **Two ways:** `_pack`/`_unpack` 214-272, `write`/`read` 275-289.
- **Fixed part:** `fixed_part` 299-377.
- **Reader:** 382-476.

`/home/user/Markets/tools/decider/agent_sample.py`
- **Walk:** `Walker` 56-78. It clears the feed's kept rows after each tick.
- **Request:** `request_args` 84-90, with the no-fallback comment. `make_client` 93-95 (`max_retries=0`).
- **Prices and charge:** 36-44 and 98-103.
- **One request and sending:** 106-120 and 163-189. Records are flushed one at a time. An error keeps only its class name and status. An answer whose stop reason is not `end_turn` is never counted readable.
- **Projection:** `model_summary` 129-160.
- **Refusals:** `_refuse` 192-219. The key and the base URL are looked at by name only, before any walk.
- **Run and header:** `main` 222 on.

## Checks
Outputs are in `/home/user/out/r1122/outputs/`, named `<check>-<day>.txt`.

| Check file | 2023-10-03 | 2023-10-17 |
|---|---|---|
| `test_agent_question` (Q-1 to 6, Q-9), 7 passed | 223.5 s, 3,010 MB | 210.2 s, 2,860 MB |
| `test_agent_question_cut_tape` (Q-7), 5 passed | 578.1 s, 3,161 MB | 539.8 s, 3,097 MB |
| `test_agent_sample` (Q-8), 3 passed | 183.4 s, 1,805 MB | 175.0 s, 1,780 MB |

| Check | 2023-10-03 | 2023-10-17 |
|---|---|---|
| Q-1 questions; lines | 14,565; 30,659 | 13,345; 28,593 |
| Q-3 unmatched; differences | 0; 0 | 0; 0 |
| Q-4 stack-on-line readings held; passing; differences | 671,637; 202,939; 0 | 637,484; 180,956; 0 |
| Q-5 closes in questions; after the last | 273,052; 13 | 253,846; 0 |
| Q-5 closes a question, least / middle / most | 0 / 5 / 650 | 0 / 6 / 349 |
| Q-7 questions at each of the five cuts, all the same bytes | 5,070; 8,035; 7,889; 10,783; 13,109 | 4,601; 7,221; 7,839; 9,901; 11,965 |
| Q-8 sample questions | 203 | 186 |

- **Q-2:** no `why` in either fixed part or in any distinct string of any question. None of the 86 whys has an inner sentence break, so "by sentences" added nothing to "whole". A one-off scan, not a check of record, split them into 66 clause fragments of 20 characters or more; none is in the fixed parts or sample questions.
- **Q-3:** 202 of 204 count keys and 89 of 90 at-or-above keys are ones no stack uses, and all were held.
- **Q-6:** both ways read back the same content on every question, and each fixed part was the same bytes at start and end.
- **Q-9, exactly what the check writes,** on one real question:
  - Readable forms: take `["b1"]`; take `["b1"-family second name "bq", ["flip against","line20","prints",5]]`; take `[["turning","line60","every_flip","above zero"]]`; take `["print across"]`; skip. Each has `rests_on [0,"line20"]` and `why "a form written by the check"`.
  - Faults: an unknown name in `rests_on`; an unknown way out; `["b1","bq"]`; bare `"turning"`; take with no `out`; skip with `out`; a two-line `why`; empty `rests_on`; a line left out; a line not asked (the invented key `[1,-999999]`); a line answered twice; `not json`; `{}`; fenced JSON.
  - No price or result is made up. The reviewer should weigh the invented key and forms against his rule.
- **Q-7 does not hold:** anything after the last cut.
- **Q-4 does not hold:** the readings' `kind` word.
- **Q-8 does not hold:** any sending.
- **The failing first run** is `failing-first-20231003.txt` (`EXIT=2`, import error).
- **Unchanged files:** the old check files were not run. `git status` showed only my five new files, and the `stack_trader.py` sha256 is the pinned one.

## Sizes
Bytes equal characters throughout (all ASCII). Fixed part: **named 31,230; tables 35,277**, the same on both days. No tokens are guessed.

Each cell is sum / least / middle / most.

**2023-10-03**

| Part | named | tables |
|---|---|---|
| tick | 1,335,819 / 91 / 92 / 92 | 607,569 / 41 / 42 / 42 |
| lines | 699,626,385 / 21,972 / 45,756 / 297,758 | 166,497,034 / 4,583 / 10,978 / 71,701 |
| calls | 408,868,955 / 6,355 / 25,986 / 83,993 | 64,189,325 / 847 / 4,170 / 13,127 |
| state | 166,310,482 / 9,707 / 9,969 / 37,089 | 23,624,725 / 1,279 / 1,541 / 3,593 |
| stacks | 118,216,679 / 28 / 8,712 / 72,713 | 22,659,149 / 12 / 1,644 / 13,972 |
| closes | 68,790,548 / 2 / 1,216 / 164,173 | 22,098,656 / 2 / 380 / 53,023 |
| whole question | 1,463,964,508 / 62,991 / 91,370 / 482,577 | 300,492,098 / 9,788 / 18,627 / 114,663 |

**2023-10-17**

| Part | named | tables |
|---|---|---|
| tick | 1,226,543 / 91 / 92 / 92 | 559,293 / 41 / 42 / 42 |
| lines | 653,072,557 / 22,162 / 45,792 / 343,658 | 155,868,880 / 4,773 / 11,014 / 82,823 |
| calls | 376,042,567 / 6,357 / 26,166 / 78,680 | 61,092,843 / 849 / 4,346 / 13,264 |
| state | 152,465,356 / 9,544 / 10,015 / 34,197 | 22,131,950 / 1,116 / 1,586 / 3,482 |
| stacks | 112,723,333 / 28 / 8,763 / 73,951 | 22,042,796 / 12 / 1,693 / 14,334 |
| closes | 64,042,790 / 2 / 1,482 / 87,387 | 20,635,124 / 2 / 462 / 28,054 |
| whole question | 1,360,320,466 / 43,469 / 92,164 / 462,604 | 283,078,206 / 8,711 / 19,025 / 105,873 |

The dry runs are in `/home/user/out/r1122/outputs/q/dry-20231003/` and `.../dry-20231017/`: `header.json`, `sizes.jsonl`, `fixed-part-{named,tables}.txt`, `sample-{named,tables}.jsonl`.

## Never exercised
- **The sending:** `one_request`, `send`, `model_summary`, streaming, seconds, records, stop-at-dollars, the first-request authentication stop, and `charge` inside a run.
- **Command-line paths:** the dry run was `main()` called inside the check, not a `python3 -m` run; only the refusals ran as subprocesses. `--layout named` or `tables` alone never ran.
- **Refusals:** wrong row count; bounds other than the trade day's; `--out` holding a run or inside the daily files; unknown model; `--every` below 1; `--layout both` without `--dry`; a stacks file that cannot be loaded.
- **Reader and content:** the `TypeError` branch for an unreadable part. "not handed" did not occur on any table-1 line. "the line was never seen to begin" is absent from the sample questions and was not counted over the whole day.

## Found wrong, or built differently
- **Way-out, form and member meanings:** see the top.
- **Origin words:** the stored tables have `at_the_origin__` columns only for `bq` and `x3q`. The check treats the other eight as empty.
- **Reading words:** a question's stack readings do not repeat the layer words. The fixed part gives them once, in `words_of` order.
- **Answer form:** the plan gives no place for the count of `turning` or the parts of a flip against. I used `["turning", line, form, reading]` and `["flip against", line, standing, tenth]` inside `out`.
- **Repeated call rows:** one call can appear up to four times in a question (this tick, own, last call, last flip). Each is written whole, as the brief says. Referencing it once would save bytes; not done.
- **Price band:** the 100,000-token band for haiku is in your brief; the reference pages I read give no band. A prompt above it is flagged in the header. The largest named question is 482,577 bytes.
- **Choices of mine:** `--layout` defaults to `tables`. I added `--layout both` for `--dry`. `--max-tokens` defaults to 64,000. I added a refusal unless `--from-ns` and `--to-ns` are the trade day's bounds. The day's charge projection is a ratio of totals, and says so.

## Files and departures
- **Unopened:** I opened every file the brief names.
- **Cut reads:**
  - My first command's print of the brief was truncated; I then read the brief whole with Read.
  - `run-1122.json` failed at the `briefs-s52` path and was read from `run-plans/`.
  - The review was read to line 130 of 286, which covers (A), (B) and part of (C).
  - I used `head` cuts on a listing, the key map and one `grep`, and `tail -15` on the failing-first output.
- **Read beyond the brief's ranges,** needed to build:
  - `real_time_feed.py`: its definition lines, 81-116, 186-218, 380-527.
  - `fitting_walk.py`: 121-191, 312-335, 641-700, plus a `grep` for names.
  - `stack_compare.py`: 36-99 and 116-156.
  - The key map, the stack-trader run's README, and a print of the modules' constants.
- **Edit and run chained:** twice in one command (the dipole-sentence edit with a fixed-part size print; a check edit with the smoke run).
- **`peak`:** one inline `python3` (the SDK version, 2.25.0) ran without it and without `PYTHONDONTWRITEBYTECODE`.
- **Extra smoke run:** before the chains, on the first 6% of 2023-10-03, `outputs/smoke-20231003.txt` (17.1 s, 3,377 MB). It found one fault in my check (`at_the_origin__b2`), mended before the chains. No step of the chains went red.
- **Scratch:** `/home/user/out/r1122/scratch` and my pytest folders are deleted.

## Commit
```
b385bf5 PROPOSED, NOT YET READ BY THE REVIEWER: the question put to an agent where a line begins, and the sender of its timed sample (nothing sent) [skip ci]
 tests/agent_program/test_agent_question.py          | 362 +
 tests/agent_program/test_agent_question_cut_tape.py |  59 +
 tests/agent_program/test_agent_sample.py            | 142 +
 tools/decider/agent_question.py                     | 476 +
 tools/decider/agent_sample.py                       | 333 +
 5 files changed, 1372 insertions(+)
```
The diff against `87dca37` is `/home/user/out/r1122/outputs/diff-against-87dca37.diff`. The run script is `/home/user/out/r1122/run-checks.sh`.

**Tool count, hand-back apart:** 43 (Bash 29, Read 9, Write 5).
