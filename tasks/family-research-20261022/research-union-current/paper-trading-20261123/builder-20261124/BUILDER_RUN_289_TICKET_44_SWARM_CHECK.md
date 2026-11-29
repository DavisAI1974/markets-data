# Builder run 289 (Sonnet): ticket 44, the swarm check that stood on a growing record

Everything below this line is the agent's own report, word for word; nothing below it is the main session's.

## Hand-back 1 of 1

# Builder run 289 (Sonnet): ticket 44, the swarm check that stood on a growing record

**Point: `test_a_run_over_files_holds_its_budget_and_records_each_call`** (tests/agent_program/test_stage6_swarm.py)
- Failed first, as the ticket said. The set of roles held 'scout', 'builder', 'reviewer' and 'frankie-performance-auditor' besides the swarm's two. The filter was `attrs.get("plan")`, and the real agents' runs in the record now carry a plan too.
- Changed lines: about 645 to 647. The filter is now `attrs.get("plan") == "check-run"`, the check's own plan name, with a two-line comment saying why.
- Every other assertion is unchanged: roles equal {swarm worker, swarm refuter}, exactly 2 runs, outcome, model, tokens, budget_used, and the stop on max_model_calls and on max_wall_clock_s.
- No record was read at a named commit. The check asserts only on what it writes into its own scratch graph, which stays true as the record grows.
- Commit: 6efadcd, pushed to ccr-c5bddb47-56g29o. The worktree is /home/user/wt/b289 (branch b289), cut from tip 64b07f5.

**Count of tests/agent_program/test_stage6_swarm.py on my tip:** 19 passed, 3 skipped, 0 failed. The command was `MARKETS_DATA=/home/user/markets-data python3 -m pytest tests/agent_program/test_stage6_swarm.py -q -rs -p no:cacheprovider --basetemp=/home/user/tmp-pytest/b289`. The run took 39.6 s and the scratch folder was deleted afterwards. The 3 skips, with the reasons the file gives:
- line 474: no real worker answer on record carries a label or a statistic, so there is no real record for the refusal of one.
- line 531: the one real refute answer on record contradicts nothing, so there is no real record for the CONTRADICTS path.
- line 575: no real refute answer names a document claim (a claim without `about`), so there is no real record for the refusal.

**Open:** nothing for this check.

**Beyond the ticket:** the line `len(sc.nodes("Evaluation")) == len(refute_read["checks"])` in the same check also counts over the whole record's Evaluation nodes. It passes today. It would break if the record gains Evaluation nodes in the scratch copy, and I did not change it.

**Tool calls, by name** (the hand-back apart): Read 2, Bash 4, Edit 0, Grep 0, Glob 0, Write 0. That is 6, under the 30 allowed. There were no sub-agents and no writes to markets-data. No swarm was run and no model was called.
