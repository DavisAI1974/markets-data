# Reviewer run 913 (Opus): tickets 42 and 50 and the sandbox's removal, the one read

Everything below this line is the agent's own report, word for word; nothing below it is the main session's.

## Hand-back 1 of 1

# Reviewer run 913 (Opus): tickets 42 and 50 and the sandbox's removal, the one read

All 18 commits on my list have their lines below. I ran nothing: no pytest, no program, no put-back. I edited nothing. Both working copies are removed.

**Where I read it.** Markets was read at FETCH_HEAD `e8f407a`, which is a merge into b910 and newer than `bdb2c55`, as the message said. The platform was read at `d7a4ea1`. I did not read anything that builders 910 and 916 pushed; no message about it reached me.

**What I did not get.** The main session's results for test_outcome.py, test_stage3_proposer.py and the five check files run 560 did not run never reached me. Every point below about checks comes from reading the code, not from a run.

## Commits an earlier reviewer read (one line each)
- **579f9a9** (ticket 23 P1 P2): reviewer 476 read it at db837ed, which contains this commit. It ran a ready check on extraction_prompt_v1.md: REVIEW_RUN_476_TICKETS_23_42_THE_ONE_READ.md:17-24.
- **f640a2f** (ticket 42 P3): reviewer 476 read test_paced_gate.py and ran its 7 paced checks at db837ed, which contains this commit: REVIEW_RUN_476:26-35.
- **b3ff2aa** (ticket 42 P5 P6, ticket 23 P8): its P5 line is read at REVIEW_RUN_476:135 ("R6: met. test_paced_gate.py:22 defaults to the link"). The P6 check and the two P8 notes are not named in any report, so I read them below.
- **14b4723** (ticket 24 workflow, by_name.py): read whole by REVIEW_RUN_465_TICKETS_48_50_..._TWO_BUILDERS.md:195-198, at 0e30928, which contains this commit.
- **2d5776c** (P3 on tickets 24 and 36): no reviewer report reads it. It is not in 0e30928 and no report names it. Its subject answers reviewer 465's open points (REVIEW_RUN_465:232-236).
- **23eb515** (platform, ticket 50 P5a-c): read at REVIEW_RUN_465:169-171. No existing key in the 17 CL rule files changed; 9 keys were added.

## Ticket 42 (done-line: "the gate in a paced run and a path that carries an answer from a session to a run on a runner")

**b3ff2aa, P6:** test_mailbox_git.py `test_what_stands_on_the_branch_is_each_files_own_bytes_under_its_own_name` reads `git show BRANCH:q-N/question.json` and `answer.json` from the bare remote. It compares each with the side that wrote it. Reviewer 476's PB3 put-back (answer bytes pushed under the name question.json) would make the branch's question.json differ from the runner's. Read, not run. The P8 notes at extraction_prompt_v1.md:70-73 record 476's two ticket-23 points.

**42fc869 (S1 to S3)**
- **The workflow** (`.github/workflows/paced_run_decider_mailbox.yml:101-118`) does two new things:
  - It makes a system user `paced-run` and gives it the shared folders.
  - `:164` starts the run as `sudo -u paced-run env -i PATH HOME LANG`.
  - The header (`:21-34`) lists what is not shown. Nothing has run on a hosted runner. The runner user still has passwordless sudo. Whether paper_platform.run works as another user is unknown.
  - Trigger: workflow_dispatch only. No secret is named (`github.token` is not a secret).
- **The check** (`tests/agent_program/test_paced_mailbox_workflow.py:147`, `run_user_violations`) passes any sudo line that starts with `sudo chown`, `sudo chmod`, `sudo find` or `sudo setfacl`, and any line that starts with `while`.
  - Case: `sudo chmod 4755 /usr/bin/python3` passes it.
  - Case: `while :; do sudo cp /bin/bash /tmp/x; break; done` passes it.
  - Only the words sudoers, NOPASSWD and visudo and a group add to sudo, wheel, adm, docker or root are caught.
- **`mailbox_git.py:169-198`, `closed_by_the_journal`** marks a question closed when the journal has a line of kind `answer`, action `none`, by `mailbox`. That matches what the platform writes: session.py:716 writes kind "answer" with `by`, and answers.py:97 returns by "mailbox".
- **`test_gate_on_rows.py:134`** (test_S3_after_a_failed_write…) builds that journal line itself instead of reading one a Session wrote. The comment says it holds "the fields session.py gives"; session.py:399-406 adds run, market, sequence and recorded_ns. It sits outside a separated `# change:` section.
- **Against the done-line:** the gate is shown on 12 real rows through Session (8475e44, read by 476). It is not shown through run.py's own paced path, and nothing has been dispatched to a runner.

## Ticket 50 (done-line: a written hold rule… registered as a claim, challenged, then tried on his go against run 9c738b13)
None of these commits registers, challenges or runs anything. The done-line's later steps stay open.

**c871f46 (platform P1):** `paper_platform/test_decider_call_exit.py:134` adds a resting-offer message built by `_message`.
- It reuses `order_id=7` (`:102`), the same id as the bid at `:135`.
- It carries `source_sha256=_REF[0]` and `record_index=0`, a real file's reference, but with values the test chose. The comment calls it a "stand-in".
- It has no `# change:` comment naming what was changed.

**15f58c0 (platform P2):**
- The give-back arithmetic moved into `_give_back_state`. Read side by side, it is the same as before: peak is updated before the armed test, `armed = peak>0 or also_before_profit`, and the same close inequality.
- Under decider_call the question carries `rule_close` and `give_back` readings. `_refusal` requires an entry and a disposition for every offered option, and exactly one picked entry that says close.
- Every call is journaled as a "hold call" row: stay, close, refused, or not asked with its reason. No call is dropped.
- `rule_closes` (`paper_execution.py:471`) keeps the last close signal per (rule, trade_id) and is never cleared.

**0af2dc5 (rules_say.py, lay_cl_signals.py):**
- lay_cl_signals keeps every signal from either side, each with a match word (both, only_journal, only_file_driven or differ). Its counts are per rule and kind within one trade day.
- rules_say moves CX ideas to `unmonitored` while interrupted, and they keep blocking their rule. The engine does the same (engine.py:333, :373-379).
- The settlement-window close deferral is not done in the table, and the receipt's `closes_note` says so.
- The check file was run by 465 (REVIEW_RUN_465:129); its lines are not read in any report.

**af1e488:** `tools/decider/row_deciders.py:295` caches every entry's readings under the key (rule, trade_id, received).
- The driver's tick moves on every message (`:258-267`), and the platform asks hold calls for every message (paper_execution.py:303).
- Case: two in-session messages with the same ts_recv get the first message's readings, both in the question (`hold_readings`) and in the answer (`hold`).
- I did not count how many stored rows share a ts_recv.

**5b0c762 (reviewer 490's U1 to U8):**
- **U1, piece 21:** `_crossed_zero` now reads `line_signs_since_opening`. The run program does not carry that field yet (docstring at closing_pieces.py:24-27), so in a run this entry says "no reading".
- **U2:** `AtTick.__post_init__` refuses an opening tick later than the tick.
- **Piece 22: the entry `line_and_dipole_both_against_at_the_start` was renamed, and its saying replaced.** It is now `dipole_against_at_the_start` (closing_pieces.py:370), which needs the dipole only. The register no longer holds an entry that says stay when both are against.
  - Reviewer 490 asked for this (REVIEW_RUN_490:12, :39).
  - The standing rules are "none dropped" and "nothing replaced, only added".
  - Both are given here: the old saying is not kept as an option of its own.
- **Piece 23:** its second lead is written into the mechanism and the table line. No entry reads it.
- **Piece 17** now always says "no reading", with the count in its reading.
- **Rule claims:** all 64 now have `outcome_seen=True` and cite decisions 11264.
- **The hand-worked checks:** `tests/agent_program/test_closing_options.py:362-389` read named real ticks of trade 36 (a sell) and trade 1071.
  - `_state` (`:420`) builds the question as `dict(side=side, rule="CL11", trade_id="t")`. Rule and trade id are not from a stored hold call.
  - Case: `:381` and `:383` read the sell trade 36 as "long". This is outside a separated `# change:` section.
  - The p11 case (`:~427`) is separated, with its change named.

**3185b77 and b41a31b (register-claims):**
- Left without `--graph-dir`, the command writes the real graph (`closing_pieces.py:733`). The manual says so.
- It refuses a dirty Markets checkout only for the two code files (`:697`).
- It stamps the platform's HEAD (`:701`), while `_rule_quote` (`:608-613`) reads the rule files in the working tree. Case: an uncommitted edit to a platform rule file is quoted under a commit that does not hold it.
- The output name is fixed as `claims-ticket50-run489.json` whatever `--run` is (`:706`).

## The sandbox's removal (builder 560)
**d7a4ea1 (platform docs):** RULES_ON_TASTY_FEED_20261123.md is deleted whole. Besides the sandbox's results, it held three things that are not results:
- "Open, Claude's calls": the lines' code from crypto_ng/tick.py, and the 4:44 pm stop.
- Stand-in S7.
- Greg's "Only a real break" on gaps.

The README no longer links this file. It still links the archive commit 111e46b for the runner plan. No file under paper_platform/rules is touched.

**98dadce:** the manual's rows 4b, 7d and 7f now name ingest_platform. The usage it gives matches ingest_platform.py:273-277.

**f076875:**
- **platform_scope.py:53, `WORDS`:** narrowed to sandbox, tastytrade, thin feed or thin data, thinness, stand-in(s), and "this feed". Dropped: no-side, 900 seconds, feed-only, refused, server errors, dry runs, cancel requested, 5WY79188, /NGF7.
  - Existing marks stay: the graph holds 419 "its own words" marks and 2 "the running list" marks (MEMBER_OF.jsonl).
  - The 3 claims naming 5WY79188 are all marked.
  - Graph Order and Fill nodes: 8,517 and 8,362, all of the own paper platform, none of the sandbox.
- **Checks removed, not moved:**
  - `test_the_evaluators_real_answer…`. `platform_scope.apply` now has no check; the only other `.apply(store` call is in test_stage4b_resolve.py, which I did not read. The record it read, graph/evaluations/run-0036-tastytrade-platform.json, is still in markets-data.
  - `test_a_reads_source_is_the_file_at_the_commit_its_piece_names` (test_stage4b_extract), which checked extract's commit-pinned Source.
- **`tests/agent_program/test_stage2_exp_dag.py:55`, `_chain`,** re-parents the later real trials under the first one. It has no `# change:` label.
- **`test_no_sandbox_results.py:46`** scans tools/ and tests/ only. Case: research/kalshi/frankie_boss/CLAUDE_ARCH_PLAN_GRAPH_ENGINEERING_ADOPTION_20261123.md:179 has "sandbox fills at its own rounded quote mid", which no check sees.
- **The experiment record:** markets-data `experiments/trials.jsonl` still holds 3 trials keyed `paper-run:` (orders-, closeout-, feed-only-20261124…) and 5 old `rule-version:` trials. The code that wrote them is gone.

**68a05ac:**
- The outcome and verify checks moved onto the journal of kept run 89be2dcc, with `JOURNAL_AT 83ba287f`.
- The ratchet checks now replay real platform commits, with a git-counted figure (89, 90, 90, 91). Keep, revert and crash are still each tested.
- **`tools/ratchet/PROGRAM_TEMPLATE.md:13`** puts `.github/**` in the template's mutable list. The old paper_rules.md had it protected. Case: a loop copied from the template may change workflow files.
- The template's figure is now a count of tracked files (`git ls-files … | wc -l`).
- paper_rules.md, the loop control file of the old runner's rules, is deleted. No rule text of the 32 is touched in Markets.

## Speculation (labelled)
- Under `env -i` with HOME=/home/paced-run, packages pip-installed into the runner user's own site would not import for the run user (workflow :164).

## Figures against run-0913.json
- Tool calls: Read 4, Bash 48, SubagentHandback 1. That is 52 counted against max_tool_calls 50 (passed by 2) and max_model_calls 50 (passed by about 2).
- 0 sub-agents, 0 graph writes, 0 retries. Wall clock and tokens are not measured here.

## Open after this read
**For a builder:**
- row_deciders.py:295: the readings cache key leaves out the message's reference or position.
- test_paced_mailbox_workflow.py:147: the sudo allow-list passes any chown, chmod, find or setfacl line and any line starting with `while`.
- test_gate_on_rows.py:134: a journal line made by the test, outside a `# change:` section.
- test_decider_call_exit.py:102,134: the added message reuses order_id 7 and carries no `# change:` comment.
- test_closing_options.py:381,383,420: a sell trade read as long, and a question made up outside a separated section.
- test_stage2_exp_dag.py:55: `_chain` is not labelled.
- closing_pieces.py:697-701: no dirty check on the platform. `:706`: fixed output name.
- closing_pieces.py:370: the both-against saying is not kept as its own entry (only if the main session holds "nothing replaced").
- PROGRAM_TEMPLATE.md:13: `.github/**` is mutable.
- test_no_sandbox_results.py:46: the scan covers tools/ and tests/ only.
- No check of `platform_scope.apply` (removed in f076875).

**For the main session:**
- The results of test_outcome.py, test_stage3_proposer.py and the five unrun files never reached me.
- The experiment record's 3 sandbox paper-run trials and 5 old rule-version trials stay in markets-data/experiments.
- The non-result decisions inside the deleted RULES_ON_TASTY_FEED_20261123.md.
- research/kalshi/frankie_boss/…ADOPTION_20261123.md:179.
- Whether to keep a both-against entry (reviewer 490 against "nothing replaced").
- register-claims on the real graph, the challenge, and the run all wait on Greg's go.

**What code cannot hold:** separating the carrier from the run user on a runner where the runner user has passwordless sudo, and the first dispatch, which is Greg's.
