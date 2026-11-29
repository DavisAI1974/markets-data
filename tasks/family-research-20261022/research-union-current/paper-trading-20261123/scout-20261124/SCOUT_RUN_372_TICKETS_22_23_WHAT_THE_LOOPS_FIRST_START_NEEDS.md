# Scout run 372 (Haiku): tickets 22 and 23, what the loop's first start needs

Everything below this line is the agent's own report, word for word; nothing below it is the main session's.

## Hand-back 1 of 1

# Scout run 372 (Haiku): tickets 22 and 23, what the loop's first start needs

Tool calls: 24 by name (Read x14, Glob x2, Grep x8). The figure was 35, so I did not pass it. Every question is answered.

**1. Control files (/home/user/Markets/tools/ratchet/programs/, Glob returned exactly 4 files; no extraction-prompt or Granite file exists)**
- packet_graph_v1.md: metric tokens_estimated, direction null (line 16, "Greg has not chosen the figure"). Mutable: tools/kgraph/packet.py. Protected: tests/agent_program/test_stage5b_packet.py, tools/kgraph/store.py, tools/kgraph/schema.py, root/**, research/kalshi/frankie_boss/**. Budget: max_trials 5, wall 900 s, model_calls/sub_agents/tool_calls/tokens null (lines 35-41), workers 1, retries 0, graph_writes 20; timeout 120 (line 32). Run (line 30): `python3 -m tools.kgraph.packet --event dipole:dip-19632-1696206142 --budget 4000 --json`. Line 59-60: the figure is undecided.
- paper_rules.md: metric checks_passed, direction null (line 35); "Until Greg chooses a figure ... direction is null" (lines 72-74). Mutable: tasty/paper/rules_cl.py, rules_cx.py. Budget: 5 trials, 1800 s, workers 1, graph_writes 20 (lines 48-56); timeout 300 (line 45). Run (line 43): `python3 -m pytest tests/tasty_runner -q -p no:cacheprovider`. Repo is `../../../../paper-trading-platform` (line 5).
- platform_decider.md: metric trades_opened, direction null (line 42). Budget: 3 trials, 14400 s, model_calls 45, sub_agents 3, tokens 600000, workers 1 (lines 87-93); timeout 3600 (line 84). Run (line 82) is the platform trial_with_decider command with `--trade-day 2023-10-02`, needs `--go` (see Q3). Undecided figure: lines 111-112.
- platform_exit.md: metric trades_opened, direction null (line 28). Budget: 3 trials, 7200 s, model_calls 45, sub_agents 3, tokens 300000 (lines 63-69); timeout 1800 (line 60). Run (line 56): `python3 -m paper_platform.trial --data "$MARKETS_DATA" --trade-day 2023-10-02 ...`. Lines 91-95: the plan file `paper_platform/execution_plans/loop-trial.json` does not exist yet, so the first trial's plan must be committed before dispatch.
- Placeholders: none in the four files' metric or budget. PROGRAM_TEMPLATE.md (the example) keeps /path/to placeholders at lines 8 and 73.

**2. Greg's figure**
- 22.md line 3: "The loop has never run. Its figure is his to choose." Line 5: "Blocked by: Greg's go and Greg's figure."
- to-questionnaire-what-only-greg-can-say.md line 58-60: "### Ticket 22: the loop's first start, and the figure it is steered by?" The answer line is empty (">"). Line 176 states "STILL HIS" on the decider figure after the thirtieth session.
- The [figure deleted] figure for the first decider (decider_v1, "a strong divergence", from crypto): questionnaire lines 104-106; line 178 ("What is the number and how did we get it?"); line 184 ("STILL HIS after the thirtieth session").
- Ratchet code: ready.py line 31 NO_DIRECTION text; ready.py line 33 HAND_OFF "starting the loop needs Greg's go"; loop.py line 505-506 refusal text; file_proposer.py line 206 and proposer.py line 117 texts. No Greg-set figure exists anywhere in tools/ratchet/.
- Ticket 22 and 23 lines (22.md:3,5; 23.md:3,5,9) and the questionnaire show no answer to a figure or a threshold.

**3. Ready check and start**
- ready.py (`python3 -m tools.ratchet.ready --program <file> [--data] [--mailbox] [--scratch]`), docstring lines 1-10: reports only, exit code 0 always, never runs the run command, never opens a tape file; it runs `python3 -c "import <module>"` only.
- Conditions (entry names with their lines): control file loads (68-72); repository exists (77-80); repository complete, not shallow (81-84); repository HEAD (85-87); each mutable glob committed at HEAD (92-95) and its guard (96-98); guard reports a protected path (99-105); each run-command variable set (108-112); each path in the run command (113-143); each module imports (144-154); markets-data folder (157-159); stored tape of the trade day in the MANIFEST (160-193); mailbox folder free (197-202); budget (205-206); metric (207-211); engine runs allowed (212-219). `ready` = no entry not ready (227-228).
- Start: loop.py docstring lines 25-26: `python3 -m tools.ratchet.loop --program <file> --mailbox DIR --scratch DIR` (or `--replay <commit>`). main() lines 518-552. A decider command is refused without `--go <file>` (go_needed lines 494-506, with_go 509-515).
- A trial: the proposer changes the worktree (line 402); changed files are guarded (428-453); the run command runs with `shell=True` in the worktree (_run_once lines 192-208, Popen line 196); figures are parsed (parse_figures 166-189). The command is an engine run for the decider and paper-platform controls (platform_decider.md:116; platform_exit.md:97-98). The packet control only prints JSON (packet_graph_v1.md:30). No workflow is dispatched (loop.py docstring line 10).
- Record: each trial is pushed with dag.push (loop.py 271) to tools/exp_dag.py `ExpDag`; written to experiments/trials.jsonl (fields: status, hypothesis, written_at, loop, metrics, environment, parent, commit, runtime_s) and the git ref refs/ratchet/<loop>/trial-<n> (loop.py 234, 350).

**4. Extraction-prompt loop (ticket 23)**
- 23.md:3,9 and 29.md:3,5,9: needs a gold set for some documents, the readers' precision and recall, and the graph's trends over time. 29.md:5: "Blocked by: Greg's decision on who makes the gold set." Questionnaire lines 62-64: the same question, unanswered.
- /home/user/Markets/tools/kgraph/extract.py: BRIEF_HEAD prompt text lines 98-129 (the rules: quote 6-30 words line 111-113; statement_kind line 116; inference line 118; said_by line 120-122). build_brief lines 132-157. pieces() line 81. prompt subcommand lines 583-600 (usage line 16). check_claim line 230 (thrown-out reasons). load_result line 412 (counts thrown_out at 422, 503). coverage() line 533 (read or not read per document, line 13 and 19).
- Measures without a gold set: "thrown_out" counts (quote refused, not accuracy) and coverage (documents read). A grep for `precision|recall|gold set` in /home/user/Markets/tools/kgraph returned no match.

**5. What has run**
- /home/user/rec/markets-data/experiments/ holds: MANIFEST.json, frankie_exp_dag.sqlite (binary, not searched), trials.jsonl (17 lines).
- trials.jsonl: all 17 lines have "loop": null. Statuses are all "recorded". Dates: lines 1-15 written_at 2026-11-24T02:40:40Z to 10:27:57Z; lines 16-17 written_at 2026-11-29T03:50:03Z. None names a ratchet loop.
- Searched for packet-graph-v1, paper-rules, platform-decider, platform-exit, tasty-checks, `ratchet/` in experiments/: 0 matches.
- Tickets 22 and 23 say the loop "has never run" and "neither run". No ticket or control file records a trial.
- Searched: tickets-44-20261124/22.md, 23.md, 29.md; the questionnaire; ratchet programs; ratchet code.
- Not searched: markets-data tasks other than the paper-trading-20261123 folder; the sqlite file; Granite plan documents.
