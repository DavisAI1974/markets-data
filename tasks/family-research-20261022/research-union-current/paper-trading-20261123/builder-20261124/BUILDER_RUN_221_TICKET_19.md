# Builder run 221 (Sonnet): ticket 19, the correcting line and the loader

Everything below this line is the agent's own report, word for word; nothing below it is the main session's.

## Hand-back 1 of 1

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
