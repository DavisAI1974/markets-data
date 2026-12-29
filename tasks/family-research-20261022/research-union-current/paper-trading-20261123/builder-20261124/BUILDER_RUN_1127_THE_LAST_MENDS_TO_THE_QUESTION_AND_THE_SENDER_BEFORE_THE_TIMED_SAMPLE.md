Kept word for word by the main session from builder run 1127's hand-back (fifty-second session, 2026-12-29 UTC); the report begins on the next line.

# Builder run 1127

All checks are green on both build days. The one commit is `e47bb3a` in `/home/user/Markets`, not pushed. Nothing was sent to a model.

My context was not compacted. The `CLAUDE.md` it carried holds his rule of 2026-12-27.

## Commit
`e47bb3a PROPOSED, NOT YET READ BY THE REVIEWER: the last mends to the question and the sender before its timed sample (...; nothing sent) [skip ci]`

It changes four files (291 insertions, 32 deletions). `test_agent_question_cut_tape.py` needed no change.
- `/home/user/Markets/tools/decider/agent_question.py`
- `/home/user/Markets/tools/decider/agent_sample.py`
- `/home/user/Markets/tests/agent_program/test_agent_question.py`
- `/home/user/Markets/tests/agent_program/test_agent_sample.py`

The diff against `10e3690` is `/home/user/out/r1127/outputs/diff-against-10e3690.diff`. It was not shown before writing, since a run that ends at its hand-back cannot wait for a go. The working copy is clean. `stack_trader.py` is still `59adbf49...`.

## A-1 (held by `test_a1`)
The fixed part now says:

> "A take whose way out holds one of the ten is recorded with its reason and not laid where the line's `apart` is true; a take whose way out holds none of the ten is recorded and not laid where the line's `apart_free` is true; a take is likewise not laid where the line is closed at the origin for the way out you name, or a quote is missing at the origin. On a line that is `apart` none of the ten is read at the origin and no close of the ten comes; its row still carries its quotes, its dipole's word and its members."

The stored lines beside it:
- `root/fitting_walk.py:123` `way out that holds one of the ten. `apart_free`: no start under a way out that holds none of them`
- `root/fitting_walk.py:345` `cat[U["apart"] if uses_ten else U["apart_free"]] = APART`
- `tools/decider/stack_trader.py:269` `if line["apart" if ten else "apart_free"]:`

The old "for an apart line nothing is read..." sentence is gone.

The call's bail level is now the whole stored `_CALL["low_price"]`, ending "; empty: no low: step 2 holds no low for this hump (no print stood before its first read)".

**A thing to note:** there are two `NO_LOW` constants. The clause at `root/swing_fitting.py` 247 uses that file's own (line 86). `root/swing_lows.py` 106 has different words, which `m__why_no_low_line`'s family uses. The fixed part holds `swing_fitting`'s, as the brief names line 247. My first check compared against the wrong one.

## B-1 to B-5
- **B-1:** added "in last_call, no call of that line to that way has been handed".
- **B-2:** the two tables word exactly four members differently, each now "table 0: ...; table 1: ...":
  - `start_steps_from_the_bail_level`
  - `origin_own_quote_steps_from_the_bail_level`
  - `start_steps_above_the_trade_days_low_so_far`
  - `start_place_in_the_trade_days_range_so_far`
- **B-3:**
  - `m__origin_line60` now stands directly after `m__origin_line20`.
  - Brackets "(`<name>` is not handed)" follow `low_line`, `level_at_the_event_end`, `back_of_is`, the two `back_in_..._from_bail_2` columns and `root.look_ahead`. "(that file is not handed)" follows "that file".
  - `root.look_ahead` is my reading of "a column or a file"; the brief's examples do not name it.
  - `NOT_HERE` is now 'not on this table'.
  - "the very columns a decider is handed" is left out (`root/swing_trades.py` 19-20).
  - The tie rule is back as "(of several at one tick the one with the highest hump number)" (`root/swing_fitting.py` 309).
  - The doubled "THE BAIL LEVEL" and ".);" are set right.
  - Not bracketed: "the decider's column of that line" (it names no column by name), and `low_price` in the bail-level paragraph (not a member's words).
- **B-4:** the list as the fixed part now gives it:
  - a stack by number, or "stack N"
  - a member by column name, with or without `m__`
  - any other column of a line's row; a column of a call's row
  - a line, a form, a standing
  - a way out's part by name or by the text's words: `turning` / "the count turning", `print across` / "the print across the trade day's first print", `flip against` / "the next flip of <line> at or above 0.<tenth> in `<standing>`, against the trade", and the words a stack's own way out stands in
  - a piece of the state
  - a layer by its own words for a stack, or by its placeholder form, among them "the count is with the trade (line, `form`, read as: reading)"
  - "A layer no stack holds is named by its pieces (the member, the form, the line)."

  The `tables` text now names the `standing__<standing>` columns.
  - **Accepted in Q-9:** the five part names and words, the two placeholder forms, a member without `m__`, `life_at_the_quote`, `standing__prints`.
  - **Refused:** number-like keys, container words, `push`, `brought`, `member`, "sign after the last call", `turned`, "the count", "the print".
- **B-5:** `NOT_IN_THE_SUM` now says a broken stream's output is counted only as far as the stream reported it, so the true charge can be higher.

## B-6 and B-8
**B-6:** a new check runs `main()` to its end with a stand-in client: every question of the sample to each of the three models (203 | 186), then the end header's fields. It has nothing to mend, so it was not expected to be red.

**B-8:** the check holds 21 typed sentences and 11 typed words to their stored lines. The 13 it lists with no stored source:

| Sentence | Where it comes from |
|---|---|
| the count's sign | brief 1125 (B-9) |
| which reading's word is whose | the walk's two constants |
| the two A-1 sentences on `apart` | the code at the lines above |
| "several kinds of start are written joined by '; '" | the value's form |
| "THE TWO LINES: line20 ... line60 ..." | plan of the question |
| "`turning` closes a trade at the first call ..." | plan of the question |
| "`turning` can be named only on a count that is with the trade ..." | brief 1125 (A-3) |
| "A numeric member is handed as its sign" | a label |
| "side: 1 a buy, -1 a sell." | the row's coding |
| `dipole_at_the_origin` | states the door's code |
| `origin_own/other_quote_steps` | states the door's code |
| `at_the_origin__<way>` | states the door's and trader's code |

Two limits of this check:
- The question's own protocol paragraphs (what you are asked, frames, answer form, question's parts, closes, base stacks, the tables layout) are not in that list.
- It would not notice a new typed sentence that nobody adds to its table.

## Failing first, on 2023-10-03 over `10e3690`
The result was 9 failed, 15 passed (831.5 s, 3,059 MB), in `failing-first-20231003.txt`.

| Test | Red at |
|---|---|
| `a1` | the first A-1 sentence |
| `b1` | the last_call sentence |
| `b2` | the first of the four members |
| `b3` | the line20/line60 order |
| `b4` | "with or without the `m__`" |
| `b8` (review 1126) | "two lines" (the "very columns" clause) |
| `q9` | the newly accepted names refused |
| `b5` (review 1126) | the broken-stream words |
| `q8_without_dry` | **not from a mend:** the archived tree has no `.git`, so its "inside git" case is not refused |

A test stops at its first red assertion. So `red_each.py` ran all 32 new string assertions one by one: **32 red on the old program, 32 green on the new** (`red-each-old.txt`, `red-each-new.txt`).

## Checks, 2023-10-03 | 2023-10-17
Outputs are in `/home/user/out/r1127/outputs/<name>-<day>.txt`.

| Step | Passed | Seconds | MB |
|---|---|---|---|
| short first (B-8 and B-5, 2023-10-03 figure read) | 2 | 1.6 | not read |
| `test_agent_question` | 16 \| 16 | 272.0 \| 242.4 | 2,990 \| 2,854 |
| `test_agent_question_cut_tape` | 5 \| 5 | 618.7 \| 605.1 | 3,088 \| 3,061 |
| `test_agent_sample` | 8 \| 8 | 562.5 \| 515.3 | 1,852 \| 1,823 |

- **Walk:** 14,565 | 13,345 questions and 30,659 | 28,593 lines.
- **Q-3 and Q-4:** 0 unmatched, 0 differences.
- **Q-7:** green at all five cuts on both days.
- **Dry run (`--every 72`, both ways):** 203 | 186 questions taken, 180.7 s | 162.8 s, 1,788 | 1,768 MB.
- **`why` search:** the first 30 characters of each of the 86 texts, in 67 text outputs, failing-first included: 0 hits. The `.gz` files were not searched.

## Sizes (bytes)
- **Fixed parts:** `named` 60,805 (was 58,974), `tables` 65,319 (was 63,336). Both are the same on both days (sha256 `7d887d78490b0f29`, `d35511cb2d6b4252`).
- **`tables`, all questions:** 188,328,404 | 177,958,700, unchanged.
- **`named`, all questions:** 1,463,964,508 | 1,360,320,466, unchanged.

| `tables` part | 2023-10-03 sum / least / middle / most | 2023-10-17 |
|---|---|---|
| lines | 81,508,396 / 2,205 / 4,981 / 33,442 | 76,344,148 / 1,946 / 5,023 / 37,733 |
| calls | 37,014,269 / 847 / 2,578 / 5,950 | 35,498,069 / 849 / 2,692 / 5,903 |
| state | 23,624,725 / 1,279 / 1,541 / 3,593 | 22,131,950 / 1,116 / 1,586 / 3,482 |
| stacks | 22,659,149 / 12 / 1,644 / 13,972 | 22,042,796 / 12 / 1,693 / 14,334 |
| closes | 22,098,656 / 2 / 380 / 53,023 | 20,635,124 / 2 / 462 / 28,054 |
| whole question | 188,328,404 / 6,259 / 11,274 / 75,701 | 177,958,700 / 5,705 / 11,715 / 59,240 |

## Changed assertions of old checks
Removed lines in `test_agent_question.py`:
- `return sorted(x for x in out if x)`
- `loaded = st.load_stacks(STACKS)`
- `[dict(entry(lines[0]), rests_on=[FW.layer_words(first_layer), member, "came_over_at_own_call", "call_line"])]):` (more accepted cases added)
- `"life_at_the_quote", "sign after the last call"):` (`life_at_the_quote` is a member, so B-4 makes it a name)
- the "7 readable forms" print line (now 10)

Removed lines in `test_agent_sample.py`:
- the import line
- `whys = why_sentences(st.load_stacks(STACKS))`
- `loaded = st.load_stacks(STACKS)`

The stacks and `why` texts are now held in `Held`, whose `repr` shows only a count. My run script also uses `--tb=short`.

## Never exercised
- A real request.
- In `main()` with a stand-in: the cached-prefix branch, the stop at dollars, failed or stopped models, and the `named` way.
- `proved` failing inside `main`.
- A stack's own filled flip-against words as a name (only the placeholder form is tested).

## Departures
- **Red runs:** the chains were started three times.
  1. The short first step was red on both days because my new B-8 entry required the walk's sentence with its final period. I fixed the check.
  2. Step 2 was red on both days on `test_a1`, from the wrong `NO_LOW` in my check. I fixed the check.
  3. All green.

  No program was changed after the first launch, and each failing test failed once. Earlier outputs are kept as `*.before-*`.
- **Detached launch:** I once started the script with `& disown` in a foreground call. I killed that process group (32473, mine) and confirmed it was gone. I deleted its walk and cut scratch folders and relaunched it as a background task.
- **Inline python:** the one that built my run script from r1125's ran without `peak`.
- **Outside the script:** two short inline reads of our modules' word tables ran under `peak` and `heavy.lock` (46 MB) before the first launch. They were not checks.
- **Not opened or read in part:**
  - `test_agent_question_cut_tape.py` was not opened.
  - `agent_question.py` 161-214, `agent_sample.py` 1-39, 61-99 and 231-289, and `test_agent_question.py` 101-185 were not read.
  - Many prints were cut by my own `cut -c`.
  - `run-1125.md` was read whole.
- **Cleanup:** the scratch and base temp folders are deleted; the outputs are left.

**Tool count, counted from the calls:** 49 before this hand-back (5 Read, 44 Bash), 50 with it.
