# Scout run 474 (Haiku): tickets 23 and 42, pointers for the builder

Everything below this line is the agent's own report, word for word; nothing below it is the main session's.

## Hand-back 1 of 1

# Scout run 474 (Haiku): tickets 23 and 42, pointers for the builder

Tool calls by name (35 of 40): Read 8, Grep 25, Glob 2. No edits, no runs.

**A. Harness (Markets, checked out at /home/user/Markets)**
- `tools/ratchet/by_name.py:25` control_file(name, folder); `:18` FOLDER; `:35` main. CLI: `python3 -m tools.ratchet.by_name --loop <name> [--folder tools/ratchet/programs]`.
- `tools/ratchet/ready.py:63` check(program_path, data, mailbox, scratch); `:233` main. CLI: `python3 -m tools.ratchet.ready --program <file> [--data DIR] [--mailbox DIR] [--scratch DIR]`. Exit 0 either way; it prints `ready` and `not_ready`.
- `tools/ratchet/loop.py:218` run_loop; `:494` go_needed; `:509` with_go; `:518` main. CLI: `python3 -m tools.ratchet.loop --program P (--replay <commits> | --mailbox DIR) --scratch DIR [--data DIR] [--go FILE]`.
- Control-file parser: `tools/ratchet/program.py:90` parse, `:177` load. Required fields: `:98` (loop, repo, mutable, protected, metric, figures, run, budget, ...); `:109` metric (name, direction); `:118` figure (name, parse); `:141` run (command, timeout_s; optional cwd, env); `:149` budget; `:152` crash (max_consecutive_crashes); `:157` stop; `:160` record (data_root, optional); `:161` proposer (kind, default plan). Template: `tools/ratchet/PROGRAM_TEMPLATE.md:7` (loop), `:43` (budget).
- Tests: `tests/agent_program/test_stage3_workflow.py:27` (FILE = the dispatch workflow), `:103` (ready runs before loop), `:122` (by_name), `:130` (ready on the control file the workflow points at). Other files matching `by_name|tools.ratchet`: test_stage5b_packet.py, test_stage7f_rule_versions.py, test_verify.py, test_outcome.py, test_stage3_proposer.py, test_stage3_ratchet.py, test_decider_loop.py, test_defend.py, test_feed_rows.py, test_ingest_artifacts.py (11 in total).

**B. Control files (4, matching the graph count)**
- `tools/ratchet/programs/packet_graph_v1.md` line 4 (`loop: packet-graph-v1`), budget line 34
- `tools/ratchet/programs/paper_rules.md` line 4 (`loop: paper-rules`), budget line 47
- `tools/ratchet/programs/platform_decider.md` line 6 (`loop: platform-decider`), budget line 86
- `tools/ratchet/programs/platform_exit.md` line 6 (`loop: platform-exit`), budget line 62
- None is an extraction-prompt or Granite control file. Ticket 23's two control files do not exist. The three platform-checkout loops fail the ready check on a runner (per the workflow's header, lines 14-17).

**C. Extraction prompt and Granite plan**
- Extraction prompt subcommand: `tools/kgraph/extract.py:575` main; `:583-584` `prompt --doc <repo>:<path> --out`; `:586` load; brief builder `:132` build_brief. The rules text itself was not located.
- The Granite plan `BOSS_GRANITE_STRUCTURED_OUTPUT_PLAN_V1` is named only at `research/kalshi/frankie_boss/CLAUDE_ARCH_PLAN_GRAPH_ENGINEERING_ADOPTION_20261123.md:81`, which also names the extraction prompt (paper section VII.A) at `:82`. Glob `**/*GRANITE*STRUCTURED*` under /home/user/markets-data returned nothing. The pattern `gold set` hits only `tests/agent_program/test_short_page.py:200`.

**D. Dispatch workflow `.github/workflows/ratchet_loop_dispatch.yml`**
- `:1` name; `:18-20` workflow_dispatch only; `:22` input `loop`; `:26` input `commits`.
- `:14` no secret named; `:47` anonymous markets-data clone (fails closed).
- `:56` by_name call; `:58` `python -m tools.ratchet.ready ... | tee ready.json`; `:59` exits on `ready`.
- `:78` `python -m tools.ratchet.loop --program "$PROGRAM" --replay ...`; `:79-86` upload-artifact `ratchet-trials`.

**E. The gate in a trial**
- Markets, `tools/decider/trial_with_decider.py`: `:47` commands; `:61` checks; `:108` decision_counts; `:116` mailbox_facts (`:120` counts `q-*/answer.json`); `:142` keep_mailbox; `:149` main; `:195` answered count.
- Platform, `paper_platform/trial.py`: `:264` --answers; `:266` --decider-mailbox; `:268` --decider-timeout-s (default 600); `:269` --decider-mbo-window-s; `:321` `MailboxDecider(args.decider_mailbox, args.decider_timeout_s)`.
- Platform, `paper_platform/answers.py`: `:96` no_answer; `:100` class MailboxDecider; `:109` init; `:118` question at `q-<sequence>/question.json`; `:124` poll of `answer.json` with sleep; `:132` unreadable answer; timeout returns a "none" answer. `:142` NoAnswers; `:152` FileAnswers; `:165` take; `:241` waiting; `:269` TimedAnswers; `:319` GoRefused; `:328` read_go.
- Platform, `paper_platform/session.py`: `:210` decider param; `:431` a rule's open asks the decider; `:583` `_take_answers` called per message; `:606` _take_answers; `:651` `_ask_decider`; `:1125` decider receipt.
- Markets side: `tools/decider/serve.py:251` (watches the mailbox); `:154` question_folders; `:187` decision.json text; `tools/decider/answer.py:16` --mailbox; `tools/decider/next.py:14` waiting; `tools/decider/BUILD_NOTES.md:8` folder life of a question.

**F. Paced and live entry points**
- Paced run: `paper_platform/run.py:219` main; `:251` --answers (a local file); `:270-272` paced_from from --start-after-minutes; `:311` a stored tape at live pace is a paper run; `:348-349` FileAnswers. run.py has no decider flag.
- Live run: `paper_platform/run_live.py:44` main; `:60` answers=False; `:16` imports read_go (the go file).
- Decider-driven paced session: `tools/decider/paper_from_rows.py:57` answers=True; `:106` build_session(decider=); `:233` session gets driver.decider.
- `tools/decider/feed_rows.py:619` answers=False.

**G. Anything carrying files or messages between a session and a runner**
- `Markets/.github/workflows/ratchet_loop_dispatch.yml:22,26` inputs in; `:79-86` artifact out. Nothing reads an answer file.
- `paper-trading-platform/.github/workflows/purchased_mbo_paper.yml:293` git push to markets-data `graph-follow/$RUN_ID`; `:298` upload-artifact.
- `paper-trading-platform/.github/workflows/verify_paper_platform.yml:77` push --dry-run to `paper-runs/verify-*`.
- `Markets/.github/workflows/frankie_deliver_readiness.yml:45-48` download-artifact by run-id input.
- `Markets/.github/workflows/frankie_host_restore_mapping_index.yml:53-56` download-artifact by mapping_run_id.
- `Markets/.github/workflows/frankie_host_record_principal_response.yml:74-80` input source_ref, then `git fetch origin "$SOURCE_REF"`.
- `Markets/.github/workflows/frankie_box_fetch_response.yml:182-188` branch fetch and push; `:195` upload-artifact.
- `Markets/.github/workflows/frankie_box_run.yml:57-64` inputs; `:137` upload-artifact.
- Nothing found that carries a decider answer from a session to a runner.

**Searches not found or narrowed**
- Granite plan file: Glob `**/*GRANITE*STRUCTURED*` under markets-data, none.
- Extraction-prompt rules text: not located (only the builder and subcommand above).
- Gate in paced or live runs: `paper_platform/run.py` has `--answers` only; the decider is wired in trial.py and paper_from_rows.py.
- Searches run: `ratchet|program.md|control file|ready` (Markets); `gate|mailbox|trial_with_decider|answer` (tools/decider); `gate|mailbox|paced|live` (paper_platform); `upload-artifact|download-artifact|inputs.|git push` (.github/workflows, both repos).
- Tool outputs were truncated (persisted files) for the decider and paper_platform greps; narrowed searches were used for those.
