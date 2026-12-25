# Builder run 1008 (Sonnet), ticket 28: the program marks only the claims of trade day 2023-10-18

Its plan and brief: `run-plans/run-1008.json`, `run-plans/briefs-s41-20261225/run-1008.md`. Working copy `/home/user/wt/b1008`, branch `b1008marks`, tip `b812754` (local commits, nothing pushed). The hand-back, word for word:

# Builder run 1008 (Sonnet): ticket 28, only the claims of trade day 2023-10-18 are marked

**Is the tree ready for the reviewer: YES.** Tip `b812754` in `/home/user/wt/b1008` (branch `b1008marks`), local commits only, tree clean, nothing pushed. Two check files are red, both on ticket 44's known list. `mark` was never run on the real graph.

**Read this before `mark` is run:**
1. **Standing decisions drop out of session text.** 48 of the kept-out claims are not measurements (14 decision, 26 state, 4 rule, 2 plan, 2 definition), and 15 kept-out claims name Greg. Several are standing decisions about the 30-minute stretch: their figures are times of day, not results. This follows "every claim that carries a figure" literally, and it ends the old rule that his words are never marked. It is for you or Greg to confirm.
2. **`test_ingest_artifacts.py:408` will likely go red once marks are real** (reviewer 1006's point; builder 1009's file). The exact change: replace `and not r["not_reached"]` with `and sorted(r["not_reached"]) == sorted(r["kept_in_the_one_file"])`. I did not run it against a marked graph, so other lines of that check may also need changes.

## Points and commits

| Point | Commit | What it does |
|---|---|---|
| 1 | `c69fa69` (already in the tree) | `_place_of` named in `BREAKS`; its entry goes again in `fd08b64` with the function |
| 2 | `3a64bf9` | the figure rule is removed; no result mark is written |
| 3 | `e27cb14` | table rows under a head naming the day, reviewer 1000's `TEST_DAY_WHY`, "the 18th" |
| 4 | `fd08b64` | every claim is asked; names the day and holds a figure: kept out; holds none: stays. The two document rules are removed |
| 5 | `f1704ee` | "are kept out of this text" (the assertion that could not fail went in `3a64bf9`) |
| 6 | `8bc8a48` | `mark` and `list` count standing marks no longer due; a new `withdraw` verb takes them back |
| extra | `b812754` | a leak I found in my own `fd08b64` (below) |
| 7 | `ad2d881`, unchanged | already holds the check of who reads the mark; it passed in the last whole run |

**The leak.** My first exclusion list read "in lines: a, b, c, d" (counts of lines, one per trade day) as line numbers, which left 36 claims in text that should be kept out. The day list could also swallow a small count written after a day. Both now have checks seen red first.

**Changed checks.** The builder 995 checks of the removed machinery (quote placing, passed-over documents, outside ranges, the kinds, "his words are never marked") are replaced by checks of the new rule, not loosened. The reviewer should read those replacements.

## How "holds a figure" is told
A figure is any run of digits, one digit included, left in the claim's text and quote. A time of day or a number with commas counts once. These are taken out first:
- **In your brief:** dates and trade-day lists, run numbers, ticket numbers, line numbers, commit and claim ids.
- **Added on my own judgment, please check:** the years 2023 and 2026; day ordinals; the trade-day boundaries 5 pm, 6 pm, 17:00 and 18:00; session, table and item numbers; names holding digits (CL07, D-01, pod ids).

A number written in words is not counted. Real claims of each kind are in `test_holds_a_figure_is_told_from_real_claims_of_each_kind`.

## What `mark` would write (scratch copy, at the tip)
On the copy as it stands `mark` **refuses**: the one file is not read into the graph at its current commit (`6276845c1d`). I kept that refusal, because a mark is a link to that file's node, and reworded its message. With the refusal lifted on the scratch copy only:

- 786 new `MEMBER_OF` links (667 to 1,453), no node changed.
- `due` afterwards: 786 marks, 210 stay, 0 standing marks no longer due. A second `mark` writes nothing.

| Kept out, by group | Claims |
|---|---:|
| 1. marked by the program before this work | 586 |
| 2. table row under a head that names the day | 77 |
| 3. named the day, stayed in text before, holds a figure | 123 |

By the shape of their figures: 35 have one-digit figures only; 4 have only bare numbers of 7 or more digits (probably all-digit commit ids, not checked).

**Left in: 210 claims**, all naming the day and holding no figure:
- 206 name it in their own words, 4 only through a table head.
- 8 of them were marked before this work, and 18 name Greg.
- 48 write a number in words. Some state a reading of the test day that way, for example `claim:e1f9d339ff83` and `claim:f5d0936a1792`. Whether those stay is Greg's.

68 claims have a source that cannot be read here. They were asked by their own words only, not about a table head.

Lists by id are in `/home/user/out/b1008/lists/`: `kept_out.tsv`, `left_in.tsv` and `mark-list/research-home-marks-1.jsonl`.

## Check files on the tip
Outputs are `/home/user/out/b1008/final-<file>.txt`.

| File | Last line | EXIT | Peak MB |
|---|---|---:|---:|
| `test_research_home_marks` | `25 passed in 92.07s` | 0 | 2,272 |
| `test_no_figure_cuts_a_message_in_the_graph_tools` | `3 passed in 0.64s` | 0 | 46 |
| `test_context_differ_group_in_document_order` | `1 passed in 3.96s` | 0 | 657 |
| `test_context_parts_with_a_large_head` | `1 passed in 3.86s` | 0 | 740 |
| `test_grounding_document_order_and_context_words` | `3 passed in 9.91s` | 0 | 494 |
| `test_no_ranking` | `4 passed in 5.20s` | 0 | 500 |
| `test_platform_scope` | `6 passed in 17.00s` | 0 | 540 |
| `test_stage5a_context` | `19 passed in 100.36s` | 0 | 1,003 |
| `test_verify` | `52 passed in 1023.26s` | 0 | 1,575 |
| `test_stage8_trigger` | `5 passed, 6 errors in 4.29s` | 1 | 599 |
| `test_ingest_decisions` | `1 failed, 23 passed in 120.86s` | 1 | 2,788 |
| `test_ingest_artifacts` | `1 failed, 30 passed in 633.57s` | 1 | 1,296 |

- `test_stage8_trigger`: ticket 44 failure 4 (the trigger's token budget).
- `test_ingest_decisions`: failure 1 (`test_the_session_text_names_no_afterwards_node`).
- `test_ingest_artifacts`: failure 6 (`run-0993.json`, `'main' == 'outside'`). It ran at `8bc8a48`; `b812754` changed no file it stands on.
- `test_research_home_marks` now peaks over 2,000 MB, so it belongs under the heavy lock.
- **Full disk (18:23 to 18:25 UTC):** no output of mine shows a write error, and none of my checks was running then (the queue was waiting on the lock), so nothing was run again for it.

## From the uncommitted patch
I took `_table_head`, the check's `now` fixture and `_head_names_the_day` helper, and its table-row check, adjusted to the new rule. I did not keep `names_test_day` or `heads_unread` (both folded into `due`).

## Conduct and limits
- **Test-day figures in my own output:** pytest failure messages printed a claim's words, including figures of trade day 2023-10-18, at least twice on my screen. I have not repeated them. I deleted the output files that held claim words, but they remain in my transcript. No daily file of that day was opened. A failing check in this file can still print claim words through pytest's fixture display.
- **Commit trailer:** I used `Claude Sonnet 5.6`, as builder 995's commits do, not the `Fable 5.2` line in the common head.
- **No diff shown before writing:** I took your brief as the go, as the standing brief says.
- **Read in part:** `context.py` and the standing brief (the named sections only), and ticket 44's page (its last section and searches). Reviewer 1000's second hand-back and the patch were read whole.
- **Against my limits** (from my transcript, up to just before this hand-back):
  - 75 tool calls of 250 (Bash 71, Read 4), hand-back apart.
  - 6,596 s of 14,400.
  - 14,794,265 tokens summed over the transcript, cache reads included (93,871 of them output). That is past the 4,000,000 figure by about 10.8 million; the harness's own total may differ.
  - No sub-agents, no writes to the real graph.
