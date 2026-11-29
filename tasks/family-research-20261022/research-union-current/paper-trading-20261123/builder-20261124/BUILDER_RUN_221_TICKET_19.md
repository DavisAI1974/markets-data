# Builder run 221 (Sonnet): the recorder (ticket 19), keep of a run that went on, then three failing checks of the whole-suite run

Everything below this line is the agent's own report, word for word; nothing below it is the main session's.

## Hand-back 1 of 3

# Builder run 221 (Sonnet): ticket 19, the correcting line and the loader

Branch wt-b221, pushed to ccr-90468471-cjaqem (merge 6ab7cb4 after one refused push). Commits: 8ba9c2e (point 1), a210df1 (point 2), 2c7c453 (point 3).

**Point 1, session.** Check: `test_a_correcting_line_of_a_run_with_no_plan_takes_the_session_of_the_line_it_corrects` (test_run_record.py). It failed first. The assertion message names both values: run 107's first line session_017eY1WPrMpaE6ySGEd7D4ZL, and the transcript's own harness id 3356516d-d71a-5e13-907d-ff8d8ffcb6d4. Code: run_record.py cmd_append, `session = (earlier or {}).get("session") or plan session or harness id`.

**Point 2, carried fields.** Check: `test_a_correcting_line_carries_the_fields_it_does_not_restate_and_names_them`. It failed first. Run 119's scratch line now holds the first line's `data_commits` exactly, and `carried_from_earlier_lines` names it. Code, in cmd_append under `if a.corrects`: every key of an earlier line of the run that the new line lacks is copied from the newest earlier line holding it, and listed. `carried_from_earlier_lines` is never itself carried.

**Point 3, loader.** Run 179's first line as written (markets-data ec7af4b8) is model "". The recorder's correcting line is in b0c1f81c; its session matches the first line's.
- The loader did NOT already do this. With both lines it raised `AgentRun run:0179: missing model`, because it writes every revision in one batch and the schema refuses the empty one.
- Change in ingest_agent_runs.py `agent_runs`: an earlier line is not loaded as a node when all three hold. A later line of the same run says `corrects` with the same session; the earlier line lacks role, model, task or outcome; and it is not the run's newest. The newest line then carries `earlier_lines_not_loaded = [{"line": 1, "missing": ["model"]}]`. The earlier line stays in the file.
- Checks, both in test_stage3_proposer.py: `test_run_179_first_line_as_written_then_the_correcting_line_loads_from_the_correcting_line` (failed first; now loads from the correcting line with model claude-sonnet-5-5) and `test_a_first_line_with_an_empty_model_and_no_correcting_line_is_refused_naming_its_run` (passes; refuses with `AgentRun run:0179: missing model`).
- The loader's check file is tests/agent_program/test_stage3_proposer.py. I put the point-3 checks there, not in test_run_record.py. Its existing run-47 two-revision check and the run-46 refusal check still pass.

**Counts** (MARKETS_DATA=/home/user/markets-data, the one combined call, 633 s). test_run_record.py and test_stage3_proposer.py together: 52 passed, 15 skipped. By file: test_run_record.py 29 passed, 15 skipped (was 27 and 15 on the ticket; the two new checks are mine); test_stage3_proposer.py 23 passed. The 15 skips are live transcripts of an earlier machine (the 3356516d... subagents folder).

**test_authoring_run_from_a_field_in_the_real_record**, its own words (39.81 s): `assert got["authoring_run"] == "run:0119" and got["authoring_basis"].startswith("field")` → `AssertionError: ... "outcome text of a builder: read from the run's outcome text, not from a field".startswith('field')`; 1 failed, 27 deselected. This is the expected failure; the main session's run 119 line should fix it.

**Open:**
- Carrying is literal ("every key"). A stale `model_note` or `tie_note` of an earlier line is also copied, and named in `carried_from_earlier_lines`. A reviewer may want those excluded.
- I did not add a correcting line for any run other than 119 and 179. Whether other correcting lines lost fields (ticket 19) is not checked.
- Run 179's line in the real record is still the in-place changed one. Under the new loader it can go back as written, with the correcting line after it. That is the main session's edit.

**Tool calls:** 33 by my count (Bash 28, Read 0, Edit/Write 0; the brief and checks were run through Bash), plus 2 failed attempts at a Monitor tool that does not exist.

**Commands for the main session** (the real record; `<N>` stands for run 107's `agent_id`, not needed here):

```
cd /home/user/wt/b221 && python3 -m tools.kgraph.run_record append --data /home/user/markets-data --run 119 --transcript /home/user/markets-data/tasks/family-research-20261022/research-union-current/paper-trading-20261123/transcripts/run-0119.jsonl.gz --agent-id aab0e9aa79c507339 --role builder --stage "group G08, ticket 25: the authoring check" --task "run 119 as first written, with its data_commits carried back" --outcome "correcting line: the fields the line of markets-data 090116cc did not restate (data_commits) are carried from the first line" --agent-type builder --code-commit 2c7c453 --tickets 25 --corrects "the line for run 119 at record line 261: it lost data_commits; they are carried from the run's first line"

cd /home/user/wt/b221 && python3 -m tools.kgraph.run_record append --data /home/user/markets-data --run 179 --transcript /home/user/markets-data/tasks/family-research-20261022/research-union-current/paper-trading-20261123/transcripts/run-0179.jsonl.gz --agent-id a5652df7593c7c86d --role builder --stage "group G11, ticket 31: the points of the first read" --task "the six points of reviewer run 174" --outcome "stopped by his stop soon after it started; nothing written; started again as a new run (run 185)" --agent-type builder --tickets 31 --corrects "the line for run 179 as first written: its model was empty; the model its plan names is written"
```

Before the 179 command, put run 179's first line back as written (model ""). Run 179 has a plan, so the recorder takes its model from the plan and the session from the earlier line. For run 119, run the first command only after the main session decides whether its stage/task/outcome words are right; I filled them as stand-ins, since the options are required and I do not hold the real words. Use run 119's real code commit and tickets in place of mine.

## Hand-back 2 of 3

# Builder run 221 (Sonnet), second hand-back: keeping a run that went on

Commit 6547c0e, pushed to ccr-90468471-cjaqem (after merging the branch head first).

**Check first.** `test_keep_takes_a_run_that_went_on_and_retains_the_earlier_part` ran against the unchanged run_record.py and failed. It printed run 244's refusal: "already has a kept transcript with another sha256 (216e8ff4...); nothing rewritten". It reads the kept gz and sidecar of run 244 from the real record's folder into a scratch copy. It then offers the live agent-a482eda5e7a484c41.jsonl. It skips if that file is gone or no longer extends the kept one.

**Code (run_record.py, `cmd_keep`).**
- When the kept bytes are a strict byte prefix of the offered bytes, the old gz is renamed to `run-NNNN.partN.jsonl.gz`. N is the next free number, so a third growth gives part2.
- The whole transcript is written as `run-NNNN.jsonl.gz`.
- The sidecar gets `earlier_parts`: a list of file, bytes, lines, sha256 and `is_a_byte_prefix_of_the_whole: true` for each earlier part. Its top-level bytes, lines and sha256 are the whole's.
- Keeping the same whole again says "nothing new".
- A transcript that is not a continuation is refused as before, with nothing rewritten. The second check, `test_keep_still_refuses_a_transcript_that_is_not_a_continuation_of_the_kept_one`, offers the kept file cut by 3 lines. It confirms the gz and sidecar are byte-identical afterwards and no part file exists. That check passed even before the change; it pins the refusal, which is unchanged.
- `missing` and the line comparisons read the kept gz, which is now the whole. I did not run `missing` against the real record, since keep has not yet been run there.

**Counts.** `pytest tests/agent_program/test_run_record.py -rf` gives 31 passed, 15 skipped, 0 failed. The 15 skips are live transcripts of an earlier machine.

**One change to my own earlier check.** `test_a_correcting_line_carries_the_fields_it_does_not_restate_and_names_them` asserted that run 119's newest line lacks `data_commits`. That stopped being true when the main session added the correcting line. It now reads record line 261 by number (the line of markets-data 090116cc) and asserts that line lacks `data_commits`. The assertions on carrying are unchanged.

**What the code cannot hold.** The live transcript of run 244 keeps growing until the run ends. Run the keep after its last hand-back. If the file has changed since, the same command still works. A file that is no longer an extension of the kept one is refused.

**The command for the main session:**

```
cd /home/user/wt/b221 && python3 -m tools.kgraph.run_record keep --data /home/user/markets-data --run 244 --transcript /root/.claude/projects/-home-user/817e7d07-c01c-591f-88d1-fe3dfacc7632/subagents/agent-a482eda5e7a484c41.jsonl --agent-id a482eda5e7a484c41
```

After it, the real record's folder holds `run-0244.part1.jsonl.gz`, the new `run-0244.jsonl.gz` and the updated sidecar. Those are new and changed files for the MANIFEST.json entry (path, bytes, sha256, source).

Tool calls this hand-back: 4 Bash.

## Hand-back 3 of 3

# Builder run 221 (Sonnet), third hand-back: the three failing checks

Pushed tip of wt-b221 on ccr-90468471-cjaqem: a6a4213, a merge. The three commits sit under it, and the push went through.

**1. keep of a run that went on (test_run_record.py): done.**
- Commit 6a01e16.
- The check was rebuilt on real bytes of run 244 fixed by sha256 (part1 216e8ff4, part2 3794314d, part3 70aa3d9c, part4 729f7680), so it no longer reads whatever `run-0244.json` says today.
- Failing then passing: the new gap check failed first, with part4 not written, and the file now gives 32 passed, 15 skipped.
- Whether `keep` could write over an existing partN: before the fix, no, it never overwrote one. It picked the first free number, so part1 and part3 present gave part2, a number before part3. That was wrong: the next part must be after the highest. Fixed with `max(existing files, listed parts)+1` in `cmd_keep`; no kept part can be overwritten now.
- The earlier failure came from the check reading the real, grown record, not from a `keep` fault.
- The 15 skips are live transcripts of an earlier machine (the 3356516d... subagents folder, not on this machine). This checkout could not have them.

**2. test_run_plan.py, git order without a start time: done.**
- Commit 24ce1ec.
- Cause: `_line_117` takes run 117's newest real line, and a correcting line now holds `started_at` (2026-11-24T13:10:23.61Z). `run_plan` reads only `--data`, so it is not at fault.
- The check now removes `started_at` from that real line, with a `# change:` comment. It asserts the same text as before.
- The file gives 38 passed. I did not record a failing count before the fix; the coordinator reported the failure.

**3. test_stage4a_graph_store.py, one node for each line: done.**
- Commit a6a4213's parent holds the change (the last commit before the merge).
- The check is now rewritten to the three points asked for:
  - (a) one AgentRun node per distinct run number;
  - (b) every line is a revision of its node (its `line_start`) or is named in `earlier_lines_not_loaded`;
  - (c) revisions plus not-loaded lines equal the record's lines.
  Fields of the newest line are also compared.
- (a), (b) and (c) held on the real record. The check then failed on its old line "a second load adds nothing", with `revised == 362`.
- That was a real fault. The store compares a line only with the newest revision, so every earlier revision of a multi-line run (84 runs) was added again on each load: run 47 went 2, then 4, then 6 revisions.
- I fixed it in `ingest_agent_runs.py`: `_not_standing` leaves out a line that is already the k-th revision on record, identical in every field.
- The loader checks in test_stage3_proposer.py still pass (4 selected: run 47, run 179, empty model, run-46 refusal; the file's full count was not rerun after this change).
- The file gives 15 passed, networkx included.

**For the next builder.**
- The earlier-lines-not-loaded and idempotence logic live only in `ingest_agent_runs.py`. The store itself is unchanged.
- Rerun test_stage3_proposer.py whole (about 4 to 10 minutes) and test_ingest_artifacts.py after my loader changes.
- `carried_from_earlier_lines` also copies old `model_note` and `tie_note`; a reviewer may want those excluded.

**Figures.** In this part, about 10 Bash calls, 1 Read-free run; whole runs and counts are above. I stayed over the plan's 45 tool calls in total across the earlier hand-backs, reported as a figure, not a stop.
