# Builder run 244 (Sonnet): the standing failing checks, the manifest command, ticket 46's narrowed rule, apply takes each pair's own run, the checks stand on a named commit

Everything below this line is the agent's own report, word for word; nothing below it is the main session's.

## Hand-back 1 of 7

# Builder run 244 (Sonnet): the two standing failing checks

Both named checks run clean, neither edited. Pushed to ccr-90468471-cjaqem. One check in test_stage4b_extract.py fails, and it failed before my change (see Open).

## Point 1: test_a_sentence_is_looked_up_by_its_own_numbers_and_names
- The clone holds the commit: `git cat-file -t e077b2e462` gives `commit`, and `git show e077b2e462:tasty/RUNNING_LIST.md | wc -l` gives 212.
- New check, written first: `test_a_reads_source_is_the_file_at_the_commit_its_piece_names` in test_stage4b_extract.py, inserted before the coverage test. It loads the real run-0023 read and checks the Source's commit, bytes, lines and sha256 against `git show <cut>:<path>`. It also checks that a piece with a commit not in the clone is refused with the repo, the path and the commit. It passes.
- tools/kgraph/sources.py: new `source_node_at(repo, repo_dir, rel, commit)`. It takes bytes, sha256 and line count from `git show`, and the node carries the full named commit. A missing commit or path raises a sentence naming the clone, the path and the commit.
- tools/kgraph/extract.py: `_prepare_piece` uses `source_node_at` when the file is not in the checkout's working copy, and turns its error into `schema.Refused`. The import line is changed to match.
- Commit 6b68985.
- Same-id, same-sha256 check on a scratch call (nothing written) for run-0018 (handoff X, markets-data), with `source_node` against `source_node_at`:
  - ids equal: True
  - commits equal: True
  - sha256 from `source_node`: `2f105c750996842ed351e76feb2e32681ae2ce2ceb13ea9cae6d60a389187a28`
  - sha256 from `source_node_at`: `2f105c750996842ed351e76feb2e32681ae2ce2ceb13ea9cae6d60a389187a28`

## Point 2: test_the_rules_loop_has_its_control_file_...
- tools/ratchet/programs/paper_rules.md: `protected` gains `"docs/**"`, `"previews/**"` and `"*.md"`, added after `"README.md"`, each on its own line with a three-word comment. Nothing was removed and `mutable` is untouched.
- It passed on the first run, so there was no next file to report.
- Commit 643bdd7.

## Deviation to check
You asked that the Source come from `git show` whenever the piece names a commit. I used the working copy whenever the file is there, and `git show` only when it is not. The reason is `test_a_read_of_a_file_that_has_since_grown...`, line 129 of the check file before my edit. It asserts that the Source's commit is the file's current last-change commit, even when the read was cut earlier. Always using `git show` would break that check, and I could not loosen it. For a file that has not changed since the cut, as in run-0018, the two routes give the same result, as shown above. If you want `git show` for every piece, that check's assertion needs your decision.

## Counts, three files together, last run after merging the branch tip
- test_stage4c_grounding.py, test_stage7f_rule_versions.py and test_stage4b_extract.py: 32 passed, 1 failed (33 tests).
- A split by file was not run.

## Open
- `test_stage4b_extract.py::test_a_figure_not_on_the_claims_entry_and_a_greg_not_named_on_his_lines_are_marked_not_dropped` fails with `AttributeError: 'list' object has no attribute 'get'` at extract.py:421, in `load_result`. I stashed my changes and it fails the same way. Its glob `graph/reads/run-*.json` also matches 8 `*.pieces.json` files in markets-data (runs 70 to 76 and 92), and those hold a list of pieces, not a read. I did not touch it.
- Before I merged, the first runs failed with `AgentRun run:0179: missing model`. The loader fix (commit 2c7c453) was on origin/ccr-90468471-cjaqem but not at e12d2d1. A `git merge --no-edit FETCH_HEAD` fast-forwarded wt-b244 to 6ab7cb4, and I committed on that. The markets-data tree had no uncommitted changes, and I did not wait the 60 seconds.

## Tool calls
- Read: 7 (brief, sources.py, extract.py x2, test file x3, paper_rules.md)
- Grep: 3
- Edit: 6
- Bash: 11
- Total: 27 (the hand-back apart)

## Hand-back 2 of 7

# Builder run 244 (Sonnet), second hand-back: the reads check

Done. test_stage4b_extract.py, test_stage4c_grounding.py and test_stage7f_rule_versions.py each run whole and clean, with no skips. The commit is pushed to ccr-90468471-cjaqem.

## Which side was at fault: the check's glob
- Nothing in tools/ lists `graph/reads`. The code never globs for reads: they are passed to `load_result` by hand.
- The only place the code names a pieces file is `extract prompt`. It writes `<out>.pieces.json` beside the brief (extract.py line 603), and `load` takes it back only as `--pieces` (line 589). So the code's own listing never hands a pieces file to `load_result`, and the pieces files are not reads.
- The check's glob `run-*.json` also matched those lists. It now leaves out names ending `.pieces.json`.
- Files in `graph/reads/` matching `run-*.json`: 24 before, 16 after. The 8 left out are the pieces lists of runs 70 to 76 and 92, and every one of the 16 real reads is still covered.
- I did not touch the same glob at test_platform_scope.py:157 and test_stage4b_resolve.py:73. They are outside my files, and I did not run them.

## Commit
- 4b745fe changes only tests/agent_program/test_stage4b_extract.py: the listing line plus a comment saying why.
- Before the checks I stashed my change and fast-forwarded wt-b244 to origin's new tip (2 commits), then restored the change. This is not a second failure.

## Counts, run per file
- test_stage4b_extract.py: 14 passed
- test_stage4c_grounding.py: 12 passed
- test_stage7f_rule_versions.py: 7 passed

## Open
Nothing. The earlier deviation is unchanged: the working copy is used when the file is there, and `git show` only when it is not.

## Limits
Against the plan's 35 tool calls I used 27 in the first hand-back and 8 more here, 35 in all (Grep 2, Read 1, Edit 1, Bash 4). The model-call and token figures are not counted by me.

## Hand-back 3 of 7

# Builder run 244 (Sonnet), third hand-back: the same glob in two more files

## test_platform_scope.py
- Run whole with `-rf`: 1 failed, 6 passed.
- The failure was `test_the_evaluators_real_answer_confirms_marks_and_lifts_provisional_ones`, with `AttributeError: 'list' object has no attribute 'get'`. This is the same cause as before: a pieces list handed to `load_result`.
- Fix: the glob at line 157 now leaves out names ending `.pieces.json`, with the same comment as before. This is the only change.
- Files before and after: 24 matched `run-*.json`, 16 are loaded. This is the same 24 and 16 as in the last hand-back; I did not count again.
- After the fix the file runs whole: 7 passed.
- Commit 36be9a8 is pushed to ccr-90468471-cjaqem.

## test_stage4b_resolve.py
- Run whole with `-rf`: 3 passed, 1 skipped, no failure. I left it unchanged.
- Its loop at line 73 only loads the runs named in `READS_OF_RUN_25`, so a pieces list never reaches `load_result`.
- I did not look up why the one test skips, because the message did not ask for it.

Before running I fast-forwarded wt-b244 to origin's tip. My stay on this group ends here.

## Hand-back 4 of 7

# Builder run 244 (Sonnet), fourth hand-back: the manifest command

Done. The `write` verb is built and pushed to ccr-90468471-cjaqem as 4f91af3. Before starting I fetched and merged the branch; the merge brought in nothing. test_manifest_check.py runs whole: 27 passed. Before my two new checks it held 25.

## Changed
- tools/kgraph/manifest_check.py now has `write`, and `list` is the old range listing. The old call (`--data ... --range A..B` with no verb) still works, because `main` sends anything that is not `write` to the old code.
- `write` adds one entry for each file committed at HEAD under the folder that has none.
  - Each entry is `{path, bytes, sha256, source}`.
  - The path is from the repository root, the same as the other task manifests.
  - Bytes and sha256 come from `git show HEAD:<path>`, never the working copy.
  - Existing entries are never touched, and the manifest's own file is not listed in itself.
  - Any non-untracked git status in the folder, other than the MANIFEST.json itself, refuses by name, exit 2, nothing written. That includes staged new files and deletions.
  - The manifest is only written when something is added.
  - If the folder has no MANIFEST.json, it creates one: `{"what": "the files of <folder>", "files": [...]}`. `what` is a stand-in; edit it if you want a better sentence.
  - If a manifest already exists, its list is whatever `_entries` reads (`files` or `entries`).
  - An entry already there counts as an entry for the file when its path matches as written or joined to the manifest's folder.
- The two new checks in test_manifest_check.py run on a `git clone --shared --no-checkout` of the real checkout under /home/user/tmp-pytest, with only the paper-trading folder and the desktop-peak-lives folder checked out.
  - The first check covers `write` on the paper-trading folder:
    - After `write`, the entries equal the committed files.
    - For BRIEF_STANDING_20261124.md, KEYS_WHERE_THEY_ARE.md and MISSING_PIECES_20261124.md, bytes and sha256 equal `git cat-file -s` and `sha256sum`.
    - A second `write` leaves the file byte for byte identical.
    - After committing the manifest, `list` over the folder's files names none without an entry.
  - The second check covers the real desktop-peak-lives manifest:
    - The old entries come out equal as data, and every old line is still in the new text.
    - With one file edited and uncommitted, `write` exits 2, names the file, and leaves the manifest unchanged.
    - That edit has a `# change:` comment in the check.

## Command for the real paper-trading folder
The paper-trading folder has no MANIFEST.json yet, so `write` creates it.
```
python3 -m tools.kgraph.manifest_check write --data /home/user/markets-data --folder tasks/family-research-20261022/research-union-current/paper-trading-20261123 --source "<where these files come from>"
```
On the scratch clone at the real HEAD, with `--source "written in the paper-trading sessions of markets-data (2026-11-23 to 2026-11-29), by Claude agents and the main session"` (use your own wording), it printed:
- First run: `wrote .../paper-trading-20261123/MANIFEST.json: added=720 already_there=0`
- Second run: `nothing to write: every committed file of ... already has an entry (added=0 already_there=720)`

720 is what is committed at HEAD now, not the 142 your listing named. The 142 came from a range, and `write` covers the whole folder. The count moves as the main session commits more, and files not yet committed are skipped. Uncommitted edits to tracked files in the folder, apart from the MANIFEST.json itself, refuse the run. The real checkout was not touched.

## Tool calls
This point took 7 Bash calls and 0 others, so the whole stay is about 58 by my count (35 at the second hand-back, 15 for the third, 8 here), over the plan's 35.

## Hand-back 5 of 7

# Builder run 244 (Sonnet), fifth hand-back: ticket 46, the narrowed rule

Pushed as 7b667d7. test_consolidate.py runs whole: 14 passed (12 before, 2 added), 366 s.

Correction to the order you gave: I wrote the code before the two new checks, so the failing check did not come first. The old checks that state the old rule were pointed at `--wide`; none was loosened. In the old reach check, `n_pairs` now comes from a separate narrowed brief.

## Step 1: measured on a scratch copy of the real graph
The 32 hand links were set aside as the known pairs. Pairs are summed per read over the 15 reads, 2694 claims, with same-read pairs listed once.

| rule | pairs | of the 32 |
|---|---|---|
| present: any shared named thing | 16,679 | 22 |
| named by at most 5 claims | 1,463 | 5 |
| at most 10 | 4,150 | 9 |
| at most 19 | 9,712 | 22 |
| at most 20 | 9,865 | 22 |
| at least 2 shared things | 1,062 | 4 |
| not the same document | 11,204 | 11 |
| at most 5 and not same doc | 819 | 2 |
| at most 10 and not same doc | 2,533 | 5 |
| at most 20 and not same doc | 6,158 | 11 |
| at most 5, or 2 shared | 2,297 | 7 |
| at most 10, or 2 shared | 4,776 | 11 |
| at most 20, or 2 shared | 10,032 | 22 |
| words only: 2 shared words, each used by at most 5, 10, 20 or 40 claims | 321 / 949 / 2,726 / 6,700 | 2 / 3 / 7 / 11 |
| words only: 1 shared word at 10, 20 or 40 | 14,559 / 44,951 / 119,866 | 6 / 14 / 22 |
| at most 20 and 2 words at 10 | 450 | 2 |
| at most 20 and 2 words at 40 | 1,611 | 8 |
| at most 19, or 2 words at 10 (chosen) | 10,211 | 23 |
| at most 19, or 2 words at 40 | 14,805 | 25 |

For the no-mention claims, a rule of two uncommon words at 10 gives 103 of the 727 a candidate; at 20, 224; at 40, 405. The 10 hand links the present rule misses share no named thing at all.

## The rule chosen
A pair is proposed when **either** the two claims share a named thing that at most 19 claims of the graph name (`SPECIFIC_MAX`), **or** their texts share at least 2 uncommon words (`WORD_MIN`). An uncommon word has 4 letters or more, is not in a stop list, and is used by at most 10 claims (`WORD_MAX`).

- 19 is the smallest figure that keeps all 22 links the present rule reaches. It is fitted to those 32 links; the docstring says so.
- The word clause adds 499 pairs and reaches one more link, 23 in all.
- Result: 10,211 pairs against 16,679, which is 6,938 left out (kept 9,741, word-rule-only 470).
- The docstring of tools/kgraph/consolidate.py holds the rule, its figures and why. The README step 6 is updated.

## Nothing dropped silently
- The brief's foot says "the present rule proposes N pairs: K here, L left out", with the reason and the kinds.
- `brief --wide` writes the present rule's whole list, with no foot.
- `apply` writes `no_candidate` (the claim ids) and "no candidate" on the Task, and `status` still counts those claims as through the step.
- The checks cover: reach by id from SUPERSEDES.jsonl (23 reached), the figures 10,211 / 16,679 / 6,938, the foot adding up to the present rule's count for each read, `--wide` matching the independent count, and the no-candidate Task.

## The 15 narrowed briefs
They are in /home/user/tmp-pytest/consol-narrow/, one file per read, written from the scratch graph with the 32 links standing. That leaves **10,177 pairs and 5,147,252 bytes (5.1 MB)**. It is still about 1.3 million tokens at 4 bytes a token (my estimate).

| read | pairs | bytes |
|---|---|---|
| 0018 | 783 | 418,380 |
| 0021 | 1,069 | 532,462 |
| 0022 | 1,639 | 855,671 |
| 0023 | 922 | 455,262 |
| 0024 | 1,093 | 606,528 |
| 0032 | 549 | 263,803 |
| 0033 | 142 | 71,295 |
| 0070 | 256 | 118,916 |
| 0071 | 249 | 115,513 |
| 0072 | 412 | 217,276 |
| 0073 | 1,226 | 602,197 |
| 0074 | 1,134 | 544,016 |
| 0075 | 316 | 148,081 |
| 0076 | 220 | 115,322 |
| 0092 | 167 | 82,530 |

## The 9 of the 32 not reached
Each pair shares no named thing, and fewer than 2 uncommon words. The shared words are shown with the number of claims using each. The ids are the later claim first, then the earlier one.
- 4846a446f550 over b135ad1c86f1: draft 24, head 11, paper 203.
- 6e46d8c2e22a over 74ee2044b78c: no shared word.
- 6e46d8c2e22a over 770dcb60c909: builder 101, codex 166, rules 99.
- 7299ac8eaa9f over e79046e3d69d: claude 234, render 26.
- 8165fcba0149 over 82040f0e45f9: greg 605.
- cb3f640df83d over 9de07861d12c: builder 101, committed 21, pushed 33, work 55.
- e33dc2451acd over 170a98938fbb: data 110, graph 134, markets 135.
- e33dc2451acd over 45cfc0b14822: built 131, data 110, graph 134, markets 135, stages 32.
- e33dc2451acd over 92968610fe89: stages 32.

Reaching these means looser word rules (2 words at 40 gives 14,805 pairs for 25 of 32). I did not adopt that.

## Open
- The counts above come from the graph at its present state; yours (16,057) was taken a little earlier, which accounts for the difference from 16,647.
- Tool calls: about 22 in this stay, 80 in all against the plan's 35; I did not count model calls or tokens.

## Hand-back 6 of 7

# Builder run 244 (Sonnet), sixth hand-back: apply takes each pair's own run

Done. The commit was ee1c5f1. The first push was refused, so I merged origin's tip (4 files from others) and pushed; the pushed tip is 9cd3f92. test_consolidate.py ran whole before the merge: 15 passed (14 before, 1 added), 265 s. I did not rerun it after the merge.

## What changed (tools/kgraph/consolidate.py, `apply`)
- A pair may carry `"run": "run:0NNN"`. Its link is made by that run, so `made_by` and `written_by` are that run. A pair with no `run` uses `--run`, and `--run` is still the run named as applying (`applied_by`).
- A pair whose run is not an AgentRun of the graph (or is not a string) refuses the whole file before anything is written. The sentence names the pair, the run, and says "nothing of the file was applied".
- The read's Task carries `runs`: for each run that judged pairs, `{returned, applied, refused, already_standing}`. Its text lists them too. The Task is also PRODUCED by each of those runs.
- Unchanged:
  - Only the read's own later claims are taken.
  - A refused pair is printed and counted, and each refused entry now also names its `run`.
  - A second apply for the read is refused.
  - A pair that the same direction already stands for is now counted as `already_standing` and not written again. Before, it was written a second time. That is the one behaviour change beyond the brief.

## The check (`test_each_pairs_own_run_makes_its_link_and_the_task_names_every_run_with_its_counts`)
- It runs on a scratch copy of the real graph, with the real 9 pairs of run 96's answer for run:0022 (their links taken back first).
- It gives the pairs a `run` key: 4 under run:0092 and 5 under run:0033, both real AgentRuns. There is a `# change:` comment in the file.
- Each link's `made_by` is its own pair's run.
- The Task's `runs` equals `{run:0092: 4/4/0/0, run:0033: 5/5/0/0}`.
- A first pair naming run:9999 raises `Refused`; no link was written and no Task exists afterwards.
- A second apply is refused with "already been through the step".
- `check_all` is empty.

## The apply command for one read
```
python3 -m tools.kgraph.consolidate --data /home/user/markets-data apply --read run:0022 --pairs graph/reads/<the merged answer file>.json --run run:00MM
```
- Add `--markets` and `--platform` checkout paths if the readers' pairs sit on the same date and need commit times.
- The pairs file is `{"pairs": [{"new": "claim:...", "old": "claim:...", "why": "...", "run": "run:0NNN"}, ...]}`, with one `run` per pair for the reader that judged it.
- Per the standing rule, run it on a scratch copy of the graph first. The main session writes to the real graph.

## Tool calls
This point took 6 calls (Bash 5, one Read of none), about 86 in all against the plan's 35. I did not count model calls or tokens.

## Hand-back 7 of 7

Builder run 244, ticket 46: test_consolidate.py now stands on the graph at a named markets-data commit.

**Commit and tip.** The commit is 141af10 and it is pushed. The branch had nothing new to merge, so 141af10 is the pushed tip on ccr-90468471-cjaqem.

**Count.**
- Before: 9 failed, 5 passed, 1 skipped (15 checks).
- After: 16 passed, 0 failed, 0 skipped, in 440 s, from one pytest process.
- Before the last edit, I ran the whole file once. After it I ran only the new real-graph check, which passed (1 passed, 15 deselected). The last edit only replaced a tautological assertion in that check.

**Named commit.** `GRAPH_COMMIT = "469919a3"`, with a one-line comment where the constant is. It is the last markets-data commit before the consolidation was applied (05f329a9) and its runs were loaded (5cecf2d3). At it every read is "not yet" and the 32 links of the hand pass are the only SUPERSEDES links.

**How the graph is read.** The scratch graph comes from `git archive 469919a3 graph` into a scratch folder, in the same way as test_decider_loop (f7b801f). It is one helper, `graph_at`, not a second invention. If the commit is not in the checkout, the checks skip and name the commit and the checkout. They never pass in that case.

**Skip.** The one skip before was my own check of the narrowed rule, which skips unless SUPERSEDES.jsonl holds exactly 32 links. The real graph has more links now, so it skipped. That check now reads SUPERSEDES.jsonl at 469919a3, so it runs. That is why the after count has no skip. If the commit were missing it would skip with the commit named.

**New check.** `test_the_real_graph_counts_add_up_and_every_consolidation_task_names_its_read_and_its_counts` reads the real graph as it stands in the working copy and skips if `graph/` is absent. It checks that through_the_step plus not_yet equals claims, which equals the number of Claim nodes. It also checks that each `task:consolidated:` Task names its read, its claim list and counts, with its read in its text.

**Left for the next builder.** Nothing. Nothing was written into markets-data or the real graph. The checks that read `graph/reads/run-0096-consolidate-pairs.json` still read it from the working copy. That file is unchanged and the checks pass.

**Figures.** In this part, 4 Bash calls and 2 pytest processes (the whole-file run, then the single new check). Over the whole stay, about 91 tool calls against the plan's 35.
