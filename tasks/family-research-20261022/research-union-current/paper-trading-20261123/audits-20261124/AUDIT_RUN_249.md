# Performance auditor run 249 (Sonnet): run 248, its own block

Everything below this line is the agent's own report, word for word; nothing below it is the main session's.

## Hand-back 1 of 1

# Performance auditor run 249

Audited: run 248 only. I made 4 tool calls, inside the 8 allowed. Everything below is read-only (jq, grep, awk, wc, git log).

## Run 248

Run 248 was the builder (claude-sonnet-5-5), used as the names resolver for G11, ticket 27. The transcript is SUB/agent-ab2b16b370e0882cd.jsonl (25 lines, 320,392 bytes), and the run's line is the newest one for run 248 in PAPER/agent-runs.jsonl.

### (1) The eight limits against the figures reached

| Limit | Plan | Reached |
|---|---|---|
| max_model_calls | 15 | 6 replies, counting each `message.id` once. All are claude-sonnet-5-5. |
| max_sub_agents | 0 | 0. The line says `sub_agent_calls` 0 and the transcript has no Agent or Task call. |
| max_concurrent_workers | 1 | 1. The replies are sequential, one tool call each. |
| max_tool_calls | 10 | 5 (4 Read and 1 Bash). The line says 5. The harness reported 5. The transcript holds a 6th `tool_use`, `SubagentHandback`, which the line does not count. |
| max_tokens | 150,000 | Harness total 94,884 (the line's `tokens_reported`). |
| max_wall_clock_s | 900 | 63.1 s. The harness said 63.1 s, the line says 63,079 ms, and the transcript runs 03:04:33.642Z to 03:05:36.721Z, which is 63.08 s. |
| max_retries | 0 | 0. No call is repeated, and the single Bash call ran once. |
| max_graph_writes | 0 | 0. The transcript shows no write into markets-data. Its only mentions of /home/user/markets-data are in the brief text and a read of run-0248.json. |

- **Token figures from the transcript, summed over the 6 replies:**
  - fresh input 12
  - cache-creation 86,683
  - cache-read 287,849
  - output 9,062
  - input and output together 95,757
  - all four together 383,606, with the line's input figure at 374,544 (12 + 86,683 + 287,849)
- **Harness total:** 94,884 differs from my 95,757 by 873. I cannot say why from the files.
- **Plan in git first:** yes. `git log --diff-filter=A` gives 78f421ae at 2026-11-29T03:03:59+00:00 for run-plans/run-0248.json. That is 34 s before the first transcript timestamp, 03:04:33.
- **Limits passed:** none.

### (2) The line against the transcript, and the report against the transcript

- **Line against transcript:** every figure on the line matches the transcript.
  - agent_id ab2b16b370e0882cd
  - 6 replies
  - 5 tool calls
  - 1 hand-back
  - 0 sub-agent calls
  - the 12 / 86,683 / 287,849 / 9,062 token split
  - started_at and ended_at
  - wall_clock_ms 63,079
- **Hand-back:** the transcript holds one, a `SubagentHandback` call.
- **Report PAPER/builder-20261124/BUILDER_RUN_248_TICKET_27_RESOLVER.md:**
  - "4 Read (brief.txt in four parts), 1 Bash": the transcript has exactly 4 Read and 1 Bash, so this matches.
  - "967 names (lines 14 to 980; I read all 981 lines)": the brief copy has 981 lines and 968 lines starting `entity:`.
    - Its 967 names differ from my 968 `entity:` lines by 1. I did not look for the cause.
  - "60 merges": matches the JSON (see the file checks).
- **Reads, by offset and limit:**
  1. no offset, limit 250: lines 1 to 250
  2. offset 251, limit 250: lines 251 to 500
  3. offset 501, limit 250: lines 501 to 750
  4. offset 751, limit 250: lines 751 to 1000, which the 981-line file clips to 751 to 981
  - Together they cover lines 1 to 981 with no gap and no overlap. The brief file it read is /home/user/tmp-pytest/resolve/brief.txt.
- **File checks** on claims-20261124/MERGES_RUN_248_TICKET_27.json and MERGES_BRIEF_RUN_248_TICKET_27.txt:

| Check | Result |
|---|---|
| Merges in the JSON | 60 (`.merges` holds an array) |
| Distinct `from` ids found at the start of a brief line (awk `index($0,id)==1`) | all of them, 0 missing |
| Distinct `to` ids found at the start of a brief line | all of them, 0 missing |
| Any `from` occurring twice | 0 |
| Any `to` occurring more than once | 5 `to` ids repeat. This is not forbidden by the report's checks (several froms into one target). |
| Any id that is both a `from` and a `to` | 0 |
| Any `from` equal to its own `to` | 0 |
| Lowest `confidence` | 0.75 |
| Highest `confidence` | 0.95 |
| `confidence` below 0.8 | 1 |

- **Written outside /home/user/tmp-pytest/resolve:** yes.
  - The Bash call ran `mkdir -p /tmp/claude-0/s` and wrote the script /tmp/claude-0/s/gen.py, then ran `python3 /tmp/claude-0/s/gen.py`.
  - Those are outside /home/user/tmp-pytest/resolve.
  - They are not in markets-data or paper-trading-platform, and the report does not mention them.
  - The one result file, /home/user/tmp-pytest/resolve/merges.json, is inside the folder.
  - I did not check whether that script file still exists.
- **"advisor":** no item of the transcript is named advisor, `tool_use` or `server_tool_use`. The count is 0.
  - The word appears on 8 lines, but only as the metadata field `advisorModel: claude-opus-5-5` and in the Supabase server text ("advisories").

### (3) Where the spend went

- **Replies:** 6, and 5 tool calls plus the hand-back. Replies 1 to 4 are the four Reads, reply 5 is the Bash, and reply 6 is the hand-back.
- **Tool calls per reply:** 1 each, so 5/6 = 0.83 counting only the 5 tool calls the line counts, or 1.0 counting the hand-back.
- **Output per reply (tokens):** 91, 113, 113, 113, 7,608 and 1,024.
  - Reply 5, which writes the whole script of 60 merges with evidence, accounts for 84% of the 9,062 output tokens.
- **Cache-read:** 287,849 of the 374,544 input tokens, which is 76.9%, and 47,975 per reply. The per-reply cache-read grows from 7,175 to 86,236 as the four brief parts accumulate.
- **Largest tool result:** Read of brief.txt, lines 251 to 500, 36,818 characters.
  - The other three Reads gave 32,773, 35,892 and 33,367 characters.
  - The Bash result was 13 characters, and the hand-back result 94.
- **Checks and commits:** the four checks (parse; ids on brief lines; no `from` twice; no id both a `from` and a `to`) ran in the same Bash call that wrote the file, not in an earlier call. There was no commit, and no git use.
- **Wall time:** 63.1 s. Reads took about 1 to 2 s each, from the timestamps 03:04:34.9, 36.2, 37.5 and 39.0. The Bash reply finished about 03:05:13.
  - The remaining time after that went to the hand-back reply, which ended 03:05:28.9, then the run's end at 03:05:36.7.

## Not changed by me

I wrote nothing and ran no application code. I stopped inspecting at 4 tool calls.
