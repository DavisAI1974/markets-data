# Builder run 367 (Sonnet): ticket 44's kind, the checks of test_ingest_artifacts.py that stood on a record that grew

Everything below this line is the agent's own report, word for word; nothing below it is the main session's.

## Hand-back 1 of 1

# Builder run 367 (Sonnet): ticket 44's kind, the checks of test_ingest_artifacts.py that stood on a record that grew

First whole run at 080e5d3 on /home/user/markets-data a4ce566b: 3 failed, 27 passed. It was not the four of ticket 30: test_the_same_snapshot_ingested_twice passed (the real graph is still behind the checkouts), and the platform-rule and working-branch checks passed. The three that failed:

1. test_a_builders_outcome_text_names_the_author.
   - Failed: `AssertionError: tools/ratchet/programs/platform_decider.md ... 'none: made outside the agent runs' == 'run:0088'`.
   - Why: the file's last commit is now 904506f (point 9 of ticket 39). Run 319's newest line names 1459049, not 904506f, and the ingest reads only a run's newest line.
   - Kind (b). run:0088 stays the check for loop_decider.py. For platform_decider.md the check now asserts the node's version is the last commit git gives. It also asserts `ingest_artifacts.authorship()` gives run:0088 for 131a9dc, the commit run 88 pushed.
   - Put-back: `"version": sha` became `sha[:7]` in the ingest. The check printed `assert '904506f' == '904506fa9ff2...b3f0dd4ccc60b'`.
   - Commit 21d8ac4.
2. test_every_listed_file_has_an_artifact_and_a_missing_one_is_named.
   - Failed: `assert 7 == 5` (line 137).
   - Kind (b), plus a fix. `len == 5` became "the first decider's five files are a subset of the folder". Every file in the folder must still have a node.
   - The old check did not catch an ingest that left a file out. The real graph already held the node, so a probe that skipped skip_all.py passed. The lookups now read `world["fresh"]`, the graph of f9c4212a, which holds no Artifact node before this ingest.
   - Put-back: line 55 of the ingest became `lambda n: n != "skip_all.py"`. The check printed `AssertionError: skip_all.py / assert None`. Before the `fresh` change the same fault passed.
   - Commit 9b02f80.
3. test_at_a_small_budget_the_branch_lines_stay_and_the_file_lines_go.
   - Failed: `assert False` on "9 control files and decider programs are not shown", because the folders now hold 11.
   - Kind (b). The expected count is the number of files in the two folders, counted in the check.
   - Put-back: `{hidden}` became `{hidden - 1}` in the ingest. The check printed `assert False`.
   - Commit db3bdc9.
4. test_the_same_snapshot_ingested_twice_writes_nothing_new.
   - Not failing now. It would fail after any real ingest_artifacts, so I fixed it ahead of the second write.
   - Kind (a). The first, second and third ingests now run on the graph of f9c4212a (the named commit the file already used for its "before" text). `store` still gets one ingest for the other checks.
   - Put-back: `if old and strip(...) == attrs:` became `if False:` in the ingest. The check printed `assert (0 == 0 and 311 == 0)`.
   - Commit 5e4d290.

Every ingest fault was undone with `git checkout -- tools/kgraph/ingest_artifacts.py`. Each put-back run used `-k` for its one check, and the clean `-k` run of the four passed.

Commits are 21d8ac4, db3bdc9, 5e4d290 and 9b02f80, all in 080e5d3..HEAD. The tip is 7be4a93. Two of the push attempts were refused, so I merged FETCH_HEAD (`git merge --no-edit`). The merge brought other builders' commits, including tools/kgraph/rule_ties.py. The push then went through, with no force and no rebase.

Whole file on the pushed tip 7be4a93, markets-data a4ce566b at that moment: last line `30 passed in 387.90s (0:06:27)`.

Open: none for this file.

What code cannot hold, speculation: `_field_tokens` and `authorship` read only a run's newest line. A later line of a run that dropped a commit name leaves that commit "made outside the agent runs", as 904506f is now. That is how the ingest is written, not a fault I can show. I left it alone.

Limits: tool calls about 24, under the 40 in the plan. Wall clock was probably over 3600 s. Run 358's copy was untouched, and my working copy and /home/user/tmp-pytest/367 are removed. Calls by name (Bash 21, SubagentHandback not counted):
- Bash 21
- no Read, Edit, Write, Grep or Glob calls
