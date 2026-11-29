# Performance auditor run 316

Everything below this line is the agent's own report, word for word; nothing below it is the main session's.

## Hand-back 1 of 1

# Performance auditor run 316

## Run 315
Scout, claude-haiku-5-5, ticket 20 (G06, "pointers for a plan"). Transcript: /root/.claude/projects/-home-user/38bf5851-8c58-5f97-a025-1fb659dd18eb/subagents/agent-ab2d4765e54ec205a.jsonl (91 lines). First timestamp 2026-11-29T12:00:58.376Z, last 12:02:43.462Z. All figures below come from jq over that file and from the plan and line named in the brief.

**(1) The eight limits in run-plans/run-0315.json against the figure reached**
- max_model_calls 14: the transcript holds 7 model replies (distinct `message.id`). All 7 are claude-haiku-5-5.
- max_sub_agents 0: 0. The line says `sub_agent_calls` 0, and the transcript has no Task or Agent tool_use.
- max_concurrent_workers 1: the transcript shows 1 agent thread. I did not measure concurrency separately.
- max_tool_calls 14: 31 tool calls (Glob 5, Grep 12, Read 14), not counting the hand-back. The plan's own note says "the limits are figures it reports against, not a stop".
- max_tokens 150000, the harness total: 106,007, the line's `tokens_reported`. The transcript's four figures, taking the last usage of each of the 7 replies:
  - fresh input 16
  - cache_creation 102,375
  - cache_read 286,244
  - output 25,208
  - The input sum is 388,635 (16 + 102,375 + 286,244). The transcript's total of all four is 413,843. Neither figure is the harness's 106,007, and I did not derive how the harness's number is formed.
- max_wall_clock_s 900: 105.086 s (12:00:58.376 to 12:02:43.462).
- max_retries 0: I did not count retries as such. 8 calls returned an error (listed in section 3), and 6 of them were Reads of the same brief path with the wrong prefix.
- max_graph_writes 0: the transcript shows no write tool. Its tools were Glob, Grep, Read and the hand-back.
- Plan in git before the first timestamp: `git log --diff-filter=A` gives `53fb5e65 2026-11-29T11:57:56+00:00` for run-plans/run-0315.json. That is 3 min 2 s before 12:00:58 UTC. The plan carries `written_before_the_run_started: true`.

**(2) The line against the transcript**
- The newest line for run 315 has `tokens_reported` 106007, and its `tokens_note` says "the harness's total was not given". Its `corrects` field says it replaces the earlier line, whose harness total came after that line was written.
- Line fields that match the transcript: input_tokens_fresh 16, cache_written 102,375, cache_read 286,244, output 25,208, input_tokens 388,635, model_replies 7, tool_calls 31, hand_backs 1, sub_agent_calls 0. `wall_clock_ms` 105086 equals the timestamp difference exactly, and started_at and ended_at match the first and last timestamps.
- Differences: none found among those fields. The line's `budget_tokens` is 150000 and its outcome text says "31 tool calls against 14". Both match the plan and the transcript.
- The transcript holds one `SubagentHandback` call. The result was `{"success":true,"message":"Report delivered to your caller."}`.
- The run's own report (scout-20261124/SCOUT_RUN_315_TICKET_20_THE_SIX_FACTS.md, line 91) states "31 total; Glob x5, Grep x12, Read x14". The transcript counts Glob 5, Grep 12, Read 14, which is 31. Line 9 of the report says it passed the limit of 14 and that several outputs were saved to files it did not open.

**(3) Where the spend went**
- Replies: 7. Tool calls per reply, in order: 8, 3, 7, 8, 5, 0, 1. The hand-back is the 1 in the last reply. The sixth reply has 0 tool calls and is the one that wrote the report text. That reply is the only one with 0 calls, so the 25,208 output tokens are not split by reply here.
- Cache-read share: 286,244 of 388,635 input tokens, which is 73.7%. Cache-read per reply, in order: 0, 21,588, 27,169, 27,778, 53,694, 64,641, 91,374. The mean is 40,892 per reply (286,244 / 7), and the range is 0 to 91,374. Cache creation is 102,375 across the 7 replies.
- Tool calls by kind: Glob 5, Grep 12, Read 14, SubagentHandback 1 (not counted).
- Largest tool result as returned to the run: Read of `.../paper-trading-20261123/item32-20261129/...` (the SHORT PAGE file, which the Read output begins with), 20,882 characters. The next largest are Read of the same short-page content at 15,338 and the item 32 questions file at 16,710.
- Three Grep outputs were too large and were saved to files. The stub in the transcript is about 2,000 characters each:
  - Grep of Claim.jsonl, regex `.{0,100}(shallow|phone page|not scored|run 47|run:0047).{0,100}`, 19.7 KB saved.
  - Grep of /home/user/Markets/tests for `def test_|short_page|kgraph\.context|...`, 93.9 KB saved.
  - Grep with the alternation `shallow|phone page|not scored|run 47|trial changes|loop_decider|the one file|who answers|keys page|KEYS_WHERE`, 253.2 KB saved. The target path was cut off in my print.
  - None of the three was opened afterwards. No Read in the transcript has a path under `.claude`.
- Errors: 8 calls returned `is_error`. Each is a wrong-path miss.
  - 1 Glob `**/*` in a path with a `PAPER/run-plans` segment ("Directory does not exist").
  - 1 Grep for "Every agent|AGAINST READ AFTER READ" on the path .../PAPER/BRIEF_STANDING_20261124.md ("Path does not exist").
  - 6 Reads ("File does not exist").
  - The wrong path in the Glob and the Grep is the literal `PAPER/` segment. Reads 2, 4, 5, 6 and 7 are the same kind of wrong-path miss. I confirmed the `PAPER/` prefix only for the Glob and the Grep, which is the same mistake the brief warns about.
  - These 8 came before the three successful Globs that found run-0315.json, BRIEF_STANDING_20261124.md and QUESTIONS_32_SESSION_START_20261129.md.
- Wrong-path misses: 8. Outputs saved to a file and not opened: 3. One Grep of `shallow` on Claim.jsonl returned "[Omitted long matching line]" text, 271 characters, so its matches could not be read as text. The same appears in the `phone` Grep (1,730 characters) and the `not scored` Grep (1,420 characters).

**Own tool calls (run 316):** Bash 6 (including this report's last Bash call), SubagentHandback 1 (not counted). Total 6 against a plan limit of 12. Model replies: 7 or fewer, against a plan limit of 12.
