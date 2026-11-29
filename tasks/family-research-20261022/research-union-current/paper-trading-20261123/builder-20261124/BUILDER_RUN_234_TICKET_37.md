# Builder run 234 (Sonnet): ticket 37, the rule versions of both runners in the experiment record

Everything below this line is the agent's own report, word for word; nothing below it is the main session's.

## Hand-back 1 of 1

# Builder run 234 (Sonnet): ticket 37, the rule versions of both runners in the experiment record

Three commits, each pushed to ccr-90468471-cjaqem (a merge with FETCH_HEAD was needed once, after point 0). Test_stage7f is NOT clean: one test fails, from the checkout and not from my change (see "What is open").

## Points
- **Point 0** (60489fd, merged as 4f0903c). Files: `tools/kgraph/rule_versions.py` and the 7f test.
  - New constant `RULE_REF = "origin/claude/tasty-runner"` beside RULE_FILES.
  - The old walk is `git log --reverse --format=%H <RULE_REF> -- RULE_FILES`.
  - `load` raises RuntimeError "refused: the ref ... is not in the checkout" when the ref is missing. `main` prints it and exits 2.
  - Failing check first: 5 errors. That is run 229's 4, plus my new refusal test.
  - New test: `test_the_old_walk_refuses_when_its_branch_is_not_in_the_checkout`. Test line 40 now reads the ref and asserts exactly 5 commits.
  - After the change: 4 passed, 1 failed (the loop test).
- **Point 1** (commit title begins "ticket 37 point 1").
  - The walk `git log --reverse -- paper_platform/rules` on the checkout's head gives 1757145 (30 rule files) and 95400eb (2).
  - They are pushed as a separate chain after the old one: key `rule-version:<commit>`, status recorded, the commit subject as hypothesis, no metric, first parent None.
  - Environment: `platform` = "own paper platform", `rule_files_changed`, `files_changed`.
  - Report key `own_rule_versions`.
  - The old five trials are unchanged. Their test now takes the first 5 trials of that key, because the own two share the key prefix.
  - New test: `test_each_edit_of_the_own_platforms_rule_files_is_a_trial_after_the_old_chain`.
- **Point 2** (commit title begins "ticket 37 point 2").
  - Each own-platform Entity is tied by `git log -1 <entity commit> -- paper_platform/rules/<rule>.json`. The result must be one of the own commits.
  - Tied: the Entity id goes into that trial's `environment.graph_rule_versions` (sorted).
  - Not tied: Task node `task:rule-version-not-tied:<sha>`, with the Entity id in `rule_version`.
  - The report key `own_platform_rule_versions` prints `entities_of_the_own_platform`, `tied` and `named_in_a_task`.
  - Fixture: now also runs `ingest_platform.load_run` for the four run ids.
  - Count at old test line 76: 30 became 60 (the evaluations count too). Command named in the test comment: `len([e for e in store.nodes("Entity") if e["attrs"].get("entity_kind")=="rule version"])` on the scratch graph. A print gave 60 total, 30 of them own-platform.
  - New test: `test_each_graph_rule_version_of_the_own_platform_is_tied_to_its_record_node_or_named_in_a_task`.
  - The module docstring and README line 49 are edited.

## Counts (one call, three files)
`pytest test_stage7f_rule_versions.py test_stage7d_platform.py test_stage4c_grounding.py`: 22 passed, 2 failed, 1 skipped.
- 7f: 7 collected, 6 passed, 1 failed.
- 7d_platform: 6 collected, 5 passed, 1 skipped (line 181: the scratch copy of `ccr-144315dd-pta2ze` cannot be made, "Remote branch ccr-144315dd-pta2ze not found in upstream origin").
- 4c_grounding: 12 collected, 11 passed, 1 failed.

## What is open
- `test_stage7f::test_the_rules_loop_has_its_control_file_guards_the_right_files_and_waits_for_no_figure` fails.
  - It was hidden before by the fixture errors.
  - Cause: 8 tracked files outside `tasty/` match no `protected` glob in `tools/ratchet/programs/paper_rules.md`. They are `docs/platform/BUILD_NOTES_ANSWERS.md`, `HANDOFF.md`, `NAUTILUSTRADER_COVERAGE.md`, `OWN_PLATFORM_WISHLIST_20261123.md`, `README.md`, `RULES_ON_TASTY_FEED_20261123.md`, `RUNNER_PLAN_20261123.md` and `previews/ng-paper.html`.
  - The control file is outside my three files and I did not loosen the test. A `docs/**` entry in `protected` would fix it, if you decide so.
- `test_stage4c_grounding::test_a_sentence_is_looked_up_by_its_own_numbers_and_names` fails with `FileNotFoundError: /home/user/wt/paper-trading-platform/tasty/RUNNING_LIST.md`. That path is a checkout beside the worktree and is not in the platform checkout I was given. Not from my change; not touched.

## The command for the real record and graph
`cd <Markets at wt-b234 or after merge> && python3 -m tools.kgraph.rule_versions --data /home/user/markets-data --platform /home/user/paper-trading-platform load`
The platform checkout must hold `origin/claude/tasty-runner`; it does.

On a scratch copy of the real graph and experiments (calling `rule_versions.load` with scratch `graph_dir` and `exp_dir`) it printed:
- `"own_platform_rule_versions": {"entities_of_the_own_platform": 30, "tied": 30, "named_in_a_task": 0}`
- `runs_whose_commit_is_not_in_the_checkout`: []
- `written`: `{"trials_new_or_revised": 2, "graph": {"new": 0, "revised": 1, "unchanged": 36}}`

markets-data stayed clean.

## Tool calls
Bash 12, Read 0, Edit 0, Write 0. SubagentHandback not counted. Everything else was inside Bash.
