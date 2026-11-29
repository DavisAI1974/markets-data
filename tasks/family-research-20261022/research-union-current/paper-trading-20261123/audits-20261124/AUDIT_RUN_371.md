# Performance auditor run 371

Everything below this line is the agent's own report, word for word; nothing below it is the main session's.

## Hand-back 1 of 1

# Performance auditor run 371

## Run 370
Scout, Haiku. The plan is `run-plans/run-0370.json`.

**(1) The eight limits against the figures reached**
- **Model calls:** the limit is 35. The transcript holds 7 replies, counting each `message.id` once (33 assistant lines). The line also says 7.
- **Sub-agents:** the limit is 0. The transcript holds 0 and the line says 0.
- **Concurrent workers:** the limit is 1. I did not measure this. The transcript holds 79 lines.
- **Tool calls:** the limit is 35. The transcript holds 25 plus 1 `SubagentHandback`: 9 Read, 15 Grep, 1 Glob. The harness says 25. The run's own tally says "25 of 35 (9 Read, 15 Grep, 1 Glob)".
- **Tokens:** the limit is 250,000. The harness total is 95,353.
  - Transcript, fresh input: 14.
  - Transcript, cache written: 83,053.
  - Transcript, cache read: 290,309.
  - Transcript, output: 23,235.
- **Wall clock:** the limit is 1,200 s. The transcript runs from 15:22:28.551 to 15:24:11.180, which is 102,629 ms. The harness says 102,649 ms.
- **Retries:** the limit is 0. I counted none in the transcript.
- **Graph writes:** the limit is 0. It made no writes.
- **Plan in git:** the plan was added at 15:22:20 and the first timestamp is 15:22:28.551, so the plan came first.

**(2) The line against the transcript**
- The NEWEST line for run 370 matches the transcript on every figure above.
- The line's `input_tokens` of 373,376 equals 14 + 83,053 + 290,309.
- The line's `tokens_reported` is 95,353 and it adds a `corrects` note. The only difference is 20 ms: the line has `wall_clock_ms` 102,629 and the harness 102,649.
- The transcript holds one hand-back (`SubagentHandback`, delivered).

**(3) Where the spend went**
- **Per reply:** 7 replies, an average of about 3.6 tool calls each. The cache read was 290,309 tokens, or 41,473 per reply.
- **By kind:** 9 Read, 15 Grep, 1 Glob.
- **Empty searches:** 2 returned "No matches found".
  - The first was `operator|coefficient|\bod\b` on `signal_packet.py`. It was not repeated.
  - The second was `row for row|guard|state beside|size of a real|real question` on the tickets folder. A later Grep on the platform `docs/` used a different pattern.
- **"Saved to a file":** 1. It was the `decider|answers|question` Grep on `paper_platform/`. The next Greps were narrowed to `run.py`, `answers.py`, `serve.py` and `programs/`.
- **"Omitted long line":** 1, at `paper_platform/README.md:103`. The report names two more omitted docs lines and says they were not opened. None of the three was opened.
- **Largest tool results:**
  - Read of `NEXT_SESSION_START_20261129AH.md`: 20,160 characters.
  - The saved Grep: the full output was 22.2 KB, and the transcript keeps 1,858 characters.
- **Writes and runs:** it wrote and ran nothing.

**Six spot checks**
- **`purchased_mbo_paper.yml`:** `:81` holds the `if` with `greg_go`, actor and `run_attempt == 1`. `:82` holds `ubuntu-latest`. `:83` holds `timeout-minutes: 365`. `:257` holds `paper_platform.run` with `--go`. This is what the report says.
- **`answers.py`:** `:100` is `class MailboxDecider`. `:365-366` is the `allows["answers"]` check. This is what the report says.
- **`serve.py`:** `:490` holds `--program`. `:498` holds `Server(... program=a.program`. This is what the report says.
- **`session.py`:** `:673` is `_state_at`, `:766` `_conditions_state`, `:874` `_mbo_window_state`, `:900` `_rules_state` and `:944` `_paper_state`. This is what the report says.
- **`ROOT_GAMEPLAN_DECISIONS.md`:** `:8243-8247` holds "THE LIMITS TOLD TO HIM": one run, 2023-10-02, 18:30 to 18:35, no decider and no answers. `:8680` holds the Codex branch `codex/strategy-trades-and-mbo-capture` (`47fa1c5`). This is what the report says.
- **`BUILD_NOTES_ANSWERS.md`:** `:13` holds the run 95 note on the book guard. It names the last message, `last_sequence` and the order id. This is what the report says.

**My own tool calls:** 6 in total, all Bash, in 4 replies.
