# Builder run 1004 (Sonnet): ticket 44, the failing checks of the whole suite's first lane, cause by cause

Everything below this line is the agent's own report, word for word; nothing below it is the main session's.

## Hand-back 1 of 1

# Builder run 1004, ticket 44: hand-back

## Answer first
- Five commits on branch `b1004suite` in `/home/user/wt/b1004` (tip `34b3363`, base `cb414ee`), nothing pushed: `a6fd4ef`, `940576e`, `aa9b969`, `6edd637`, `34b3363`. Working copy clean.
- **Still failing, for you:** the session-text guard (1), known-at entries (4 in test_known_at, 1 in test_live_platform), run 486's plan (1), stage-8 trigger (6 errors), and the Codex ref this checkout lacks (1).
- **New, not mine:** `test_no_figure_cuts_a_message_in_the_graph_tools::test_h13_every_slice_by_a_figure_is_named_here_with_its_class_and_none_that_is_not_named_stands` fails on `('run_record.py', 'users[1:]')` (`tools/kgraph/run_record.py:126`, added by `92e75fc` today at 14:04). The suite had it passing. I did not touch it (run_record is under review). Proposal: add `('run_record.py', 'users[1:]'): "parse"` to the check's ALLOWED list once the reviewer has read it.
- No early hand-back on the guard: no AFTERWARDS node is named.

## One line per failing check (all under tests/agent_program/)
| Check | Root | Kind | Result | Commit |
|---|---|---|---|---|
| test_ingest_artifacts::test_session_text_is_within_its_budget_with_the_block_counted | asserts a budget that `tools/kgraph/context.py` dropped at d4a0724 (check line 386) | K-CHECK | renamed `..._holds_every_claim_and_the_whole_block_at_any_budget`, passes | a6fd4ef |
| test_ingest_artifacts::test_the_block_is_counted_in_the_room_the_claims_are_chosen_from | same (line 402) | K-CHECK | renamed `test_the_block_takes_no_room_from_the_claims`, passes | a6fd4ef |
| test_ingest_decisions::test_nodes_of_either_type_of_ANOTHER_run_change_no_byte_of_the_packets_or_the_session_text_either | patches `context.now`, removed at d4a0724 | K-CHECK | patches `code_stamp`; assertions unchanged, passes | a6fd4ef |
| test_ingest_decisions::test_the_session_text_names_no_afterwards_node | line 412: `R0 not in t`; R0 stands inside claims' quoted words | K-MAIN | nothing | none |
| test_known_at, 8 errors at set-up | the set-up read every non-parquet file as gzipped JSON lines | K-CHECK | reads by kind; 5 pass, 4 fail for missing entries | 940576e |
| test_known_at::test_every_layer_of_the_branch_has_entries_and_no_other_layer_does | 205 layers, 63 have entries | K-MAIN | nothing (point 3 proposal) | none |
| test_known_at::test_every_column_of_every_layer_is_in_exactly_one_place_and_none_is_in_no_place; ::test_the_split_of_each_layer_and_the_three_totals_are_the_figures; ::test_the_program_columns_out_are_the_program_trades_only | `KnownAtError: RESEARCH-STEPS.json.gz: no entry names this layer` | K-MAIN | nothing; the SPLIT table of 63 layers will also need the new layers | none |
| test_live_platform::test_every_column_of_the_2023_10_02_daily_sheets_is_placed_in_one_of_three_places (read from the suite output; I did not rerun it) | `tools/kgraph/known_at.py:220`: `calc-research_together-found-on: no entry names this layer` | K-MAIN | nothing (that layer is "not placed", see point 3) | none |
| test_run_plan::test_every_real_plan_is_unchanged_since_it_was_added | run 477: plan changed by 9f97d0e4 before the run started | K-CHECK for 477 | 477 held exactly; still fails with `[486] == []` | aa9b969 |
| same check, run 486 | run 486's plan changed three times AFTER its run started | K-MAIN | nothing | none |
| test_run_plan::test_check_96_with_no_plan_still_counts_its_graph_writes | markets-data 9a224bdb deleted run 96's 32 SUPERSEDES edges | K-CHECK | passes (0 today, 32 before) | aa9b969 |
| test_stage3_proposer::test_one_value_is_applied_and_every_earlier_trial_is_in_the_next_brief | trial 1 crashed: `claim:e760a503259a is not a claim of the graph` (removed by markets-data 053e169e) | K-CHECK | names `claim:ab1825c63727`; file 23 passed | aa9b969 |
| test_stage4b_extract::test_a_figure_not_on_the_claims_entry_and_a_greg_not_named_on_his_lines_are_marked_not_dropped | hung on one wording of "commit not held" | K-CHECK and K-PROGRAM | 13 passed | 6edd637 |
| test_stage4b_resolve::test_the_resolvers_real_merges_are_checked_held_under_the_cutoff_and_can_be_undone | loads a read cut at a commit the platform checkout lacks | same | 4 passed, 1 skipped (that skip was there before) | 6edd637 |
| test_thrown_out::test_the_named_test_admits_only_a_quote_that_is_on_the_pieces_lines_word_for_word_and_loading_it_writes_new_claims_and_says_which_test | same; also a bare `except Exception` | same | 3 passed | 6edd637 |
| test_short_page (1 failed, 19 errors) | line 21 names a branch that none of the three sources holds | K-CHECK | 20 passed | 34b3363 |
| test_ingest_artifacts::test_codex_branch_artifact_from_the_remote_ref | the platform checkout holds no ref `origin/codex/strategy-trades-and-mbo-capture` | K-CHECK (message only) | still fails, now naming the ref | 34b3363 |
| test_ingest_artifacts::test_the_main_sessions_commits_and_those_outside_the_runs_hold_against_git | `ingest_artifacts.info()` looked the session up in a log listed before the heads were read | K-PROGRAM | passes; new check added | 34b3363 |
| test_stage8_trigger, 6 errors | see point 7 | K-MAIN | nothing | none |

## Per point

**1. `a6fd4ef`** (test_ingest_artifacts.py +/- 57 lines, test_ingest_decisions.py 2)
- Output: `test_ingest_decisions-1.txt`: `1 failed, 23 passed in 108.65s`, `EXIT 1` (the guard). `test_ingest_artifacts-1.txt`: `1 failed, 29 passed in 590.18s`, `EXIT 1` (Codex).
- Budget check, before: `assert "CURRENT VERSIONS" in r["text"]` and `assert len(r["text"]) <= budget * context.CHARS_PER_TOKEN, budget`.
- After, at each of the four budgets: `assert "\n".join(block) in r["text"]`, `assert r["reached"] and sorted(r["included"] + r["kept_in_the_one_file"]) == sorted(claims)`, `assert not r["cut"] and not r["folded"] and not r["not_reached"]`; each written claim: `assert f"{claims[c]} {tag(c)}" in r["text"]`, `assert len(lines.get(tag(c), [])) == 1`; later budgets: `assert r["text"] == first["text"] and r["parts"] == first["parts"]`. It holds the whole block and every claim, not one heading.
- Block check, before: `assert len(str(budget)) == len(str(budget - size))`, `assert with_block["included"] == without["included"]` (without-block built at `budget - size`).
- After (same budget for both): `included` equal; `sorted(included + kept) == everything`; `with_block["text"].count(joined) == 1 and with_block["text"].replace(joined, "") == without["text"]`; same number of parts and the same for each part. This is byte equality where it was one list.
- Guard detail: with task None, `afterwards:` and `Afterwards` occur on 0 lines; R0 `0f33fec49f8c4905b6c212912077d439` on text lines 471 (`claim:e89aaa1cfe0d`, NEXT_SESSION_HANDOFF_20261124AA.md:43), 474 (`claim:a651c006d104`, same file:50), 2365 (`claim:55d7d0d0358e`, ROOT_GAMEPLAN_DECISIONS.md:6995), 2430 (`claim:4dd84f4fd41f`, same:7036). With the decider task, 0 hits. Proposal (yours to decide): assert that no Afterwards or Decision node id is named, instead of the run id string.

**2. `940576e`** (test_known_at.py 32)
- `test_known_at-1.txt`: `4 failed, 5 passed in 12.17s`, `EXIT 1`. No assertion changed or removed; `parts of one layer hold different columns` stands.
- Files of trade day 2023-10-02 that are not parquet (130, each with its adding commit): `/home/user/out/b1004/nonpq-20231002.txt`. Kinds: CSV and CSV.gz tables, `.json.gz` single documents, `.jsonl.gz` lines, `.txt` notes. The file that tripped the old set-up is `afterwards/research-steps/RESEARCH-STEPS-20231002.json.gz` (added 729a449).
- `plane_catalog` groups every file but receipts and pictures; the key strips `.parquet`/`.jsonl.gz`, the part number and the date, so other kinds keep their extension. `plane_layer` does not read them. A READ-FIRST `.txt` is a layer with no columns in this check and still needs an entry.

**3. Known-at entries: proposed, nothing placed**

| Research trade day | Layers with no entry (of all) | afterwards / beside / mixed / not placed | Columns with no entry | afterwards / beside / not placed |
|---|---|---|---|---|
| 2023-10-02 | 142 (of 205) | 116 / 4 / 15 / 7 | 19,899 | 12,208 / 7,185 / 506 |
| 2023-10-03 | 141 (of 201) | 115 / 4 / 15 / 7 | 19,852 | 12,174 / 7,172 / 506 |
| 2023-10-17 | 251 (of 314) | 225 / 4 / 15 / 7 | 23,609 | 15,922 / 7,181 / 506 |

- `/home/user/out/b1004/known-at-entries-proposed.json` (263 entries in the module's form, and the `not_placed` list)
- `/home/user/out/b1004/known-at-entries-proposed.csv` (layer, column, trade days, place, sentence with file and line)
- Every layer without an entry is stored under `afterwards/`.
- "Beside" means known at its line's own tick. For most of these the lines are keyed by a trade or move, so **placing them as packet columns is a decision**: the line itself may exist only because of what came later (a move is known at its first step).
- Main groups not placed: prebirth trades (286 columns), exhaustion arcs (43), the L1 book and MBO columns its table does not list, `calc-research_together-found-on` (29: known at tick and may sit beside only on his word, and some were found on a later trade day), the move whole-life tables, uncovered fires.
- `calc-rules_say` is proposed as `tick` but waits on his word.
- The rules that classified columns are mine (`/home/user/out/b1004/propose.py`). I did not run the proposals through `known_at.resolve`.

**4. `aa9b969`** (test_run_plan.py 66, test_stage3_proposer.py 4)
- `test_run_plan-2.txt`: `1 failed, 45 passed in 1000.50s`, `EXIT 1`. `test_stage3_proposer-1.txt`: `23 passed in 68.78s`, `EXIT 0`.
- Loop, before: `if n == CHANGED_BY_THE_DELETION: continue` then `assert "unchanged since it was added" in out, n`. After: 477 also goes to its own check, every other failing plan is collected, `assert changed == []`.
- 477's check asserts the program's "changed after it was written" line with both sha256, no "unchanged", the git order line, `rc == 1`, exactly two commits, the file equal to the later one, the change before the run's one start, and only the `task` wording plus one `amended_before_the_run_started` key changed. It has a `pytest.skip` for a missing commit, as the 403 check beside it does.
- **The program has no words for "changed after it was added, before the run started"** (`tools/kgraph/run_plan.py`, `_git_state`): that is yours.
- **486:** added e987663f (08:14:58); run started 08:55:32; changed after that by 88a30f2a (09:10:59), 8b509b9e (09:27:59), b23ae8f6 (09:55:55). Only `task`, `tickets` and `amended_*` keys differ from the added plan; no limit changed. A scan of all 814 plans finds only 403, 477 and 486 (`scan_plans.txt`). Proposal: hold 486 exactly, as "amended after start, no limit changed", on your word.
- Check 96, before: `assert "max_graph_writes: no plan, reached 32" in out`. After: `reached 0` on the record as it is, and `reached 32` on the graph at `9a224bdb^`, both with "no plan file" and `rc == 1`.
- Proposer: only the claim id changed; line 222 still requires decision "revise" with a reason.

**5. `6edd637`** (sources.py, extract.py, realrecords.py, three checks)
- `13 passed` / `4 passed, 1 skipped` / `3 passed in 82.21s`, each `EXIT 0`.
- The two wordings are now named once in `sources.py` with `says_commit_not_held`; the messages themselves are word for word as before.
- extract, before: `assert "does not have" in str(e) and <commit absent>`. After: `assert says_commit_not_held(str(e))`, and `[n for n, _ in left_out] == lacking`, where `lacking` is read from git; the old count bound stands.
- resolve, before: the load was bare. After: only that refusal is passed over, `left_out == lacking and loaded`; the later counts are unchanged.
- thrown_out, before: `except Exception: continue`, `assert checked > 0`, `assert all("does not have" in x["reason"] for x in skipped)`. After: only `schema.Refused` for an absent commit, `checked > 0 and checked + len(passed) == len(recs) - len(admitted)`, and each skipped piece's commit proven absent.
- Passed-over pieces are listed by `print`, which `-q` does not show in the output files. The one piece lacking its commit: run 23, `RUNNING_LIST`, paper-trading-platform `e077b2e462`.

**6. `34b3363`** (test_short_page.py, test_ingest_artifacts.py, ingest_artifacts.py)
- `test_short_page-1.txt`: `20 passed`, `EXIT 0`. `test_ingest_artifacts-2.txt`: `1 failed, 30 passed in 646.71s`, `EXIT 1`.
- Short page: only the set-up changed (`git init` with alternates and the shallow file, no pack copy); no assertion changed.
- Codex, before: `assert n["attrs"]["head"] == git(PLATFORM, "rev-parse", CODEX) and n["attrs"]["branch"] == CODEX`. After: `assert tip, "... holds no ref ..."`, then the same equality against `tip`. It needs the ref fetched.
- Session line: on the real history the old code reads `None` for a head commit the listed log lacks, and the new code reads its session. I did not prove the suite's own failure was this race; it fits it.

**7. Stage-8 trigger, read only**
- Budget: `CONTEXT_TOKENS = 3000` (test line 31), passed to `build_task` in `tools/token_test/trigger.py`, which shrinks `context.build`'s budget up to six times.
- On the check's graph (`a0609d36`) `context.build` returns 34 claims and 2,813 tokens at every budget from 2465 down to 2220, so the links push the text a little over 3000 and it raises "the subgraph could not be fitted to its token budget". On today's graph the same event's context is 73,554 tokens.
- Refused: every task (the event, birth, peak and exhaustion tasks, the afterwards check and the claims-not-checked check).
- Proposal under "no token budget applies to the build": drop the shrink loop and hold the whole context, in parts if needed. `tools/token_test/` is not mine.

## Read only in part
`catalog-20231002.txt` (preview), `headers-20231002.txt` (searched), the layers' column tables (summarized by program), `exhaustion-shapes/README.md` and `cases-20261225/README.md` (matching lines and the file list), writer programs (docstring lines).

## Runs, peaks and limits
- Peaks: ingest_decisions 2,787 MB (not small); ingest_artifacts 1,293; thrown_out 1,005; stage3 884; resolve 588; run_plan 270; known_at 224; extract 80; short_page 39; the three extra small checks 49.
- `test_ingest_decisions`, `test_known_at` and the stage3 file were not rerun after the later program changes (`sources.py`, `extract.py`, `ingest_artifacts.py`).
- thrown_out already held the lock when your message about small checks arrived, so I left it. After that I ran one unlocked command (three small checks in one pytest, own basetemp). My basetemp folders are removed.
- Tool calls: Read 38, Bash 121, SubagentHandback 1 = 160 of 220. Sub-agents 0, graph writes 0.
- Model calls about 125 of 220.
- Tokens from my transcript: cache write about 1.40M, output about 0.10M, cache read about 27.7M. Under 3,000,000 without cache reads, far over with them.
- Wall clock about 2 h 10 min of 4 h.
- Commit trailers carry your brief's "Claude Fable 5.2" line; a system reminder in my session suggested "Claude Sonnet 5.6", which is the model that ran.
- Nothing written to markets-data, the platform, planes.git or other working copies. Nothing of trade day 2023-10-18 was opened.
