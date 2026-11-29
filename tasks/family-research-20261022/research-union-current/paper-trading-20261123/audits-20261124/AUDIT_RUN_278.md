# Performance auditor run 278 (Sonnet): the audit of reviewer run 277

Everything below this line is the agent's own report, word for word; nothing below it is the main session's.

## Hand-back 1 of 1

# Performance auditor run 278 (Sonnet): the audit of reviewer run 277

## Run 277
Reviewer, model claude-opus-5-5, handed back once. Checked against its transcript (`transcripts/run-0277.jsonl.gz`, 52 lines, bytes and lines as in `transcripts/run-0277.json`). All paths are under `/home/user/markets-data/tasks/family-research-20261022/research-union-current/paper-trading-20261123/`.

**(1) The limits of `run-plans/run-0277.json` against what was measured**

| Limit | Plan | Reached | Over or under | Source |
|---|---|---|---|---|
| max_model_calls | 20 | 9 replies, counted once per message.id, all claude-opus-5-5 | under by 11 | transcript, `jq` group by message.id |
| max_tool_calls | 12 | 16, plus the hand-back not counted: Read 14, Grep 1, Bash 1 | over by 4 | transcript tool_use by name; the line says 16 |
| max_tokens | 200,000 | harness total 80,525 on the line | under by 119,475 | `agent-runs.jsonl` |
| max_wall_clock_s | 1200 | 190.388 s (03:34:58.626Z to 03:38:09.014Z) | under by 1,009.6 s | transcript timestamps; the line has wall_clock_ms 190388 |
| max_sub_agents | 0 | 0 | at the limit | line sub_agent_calls 0 |
| max_graph_writes | 0 | 0 | at the limit | no Write or Edit tool_use in the transcript |
| max_concurrent_workers | 1 | not measured | none | |
| max_retries | 0 | not measured | none | |

- **Transcript token figures, separately:** fresh input 18, cache written 72,507, cache read 341,092, output 19,169. The line carries the same four figures.
- **Harness total:** I cannot rebuild 80,525 from those four figures. Fresh input plus cache written plus output is 91,694, so the harness counts some other way. The 80,525 on the line stands.
- **Plan in git before the first line:** yes. The plan's commit is a371c4c, 2026-11-29T03:34:39+00:00 (`git log --format=%cI -1 -- <plan>`). The first transcript line is 03:34:58.626Z, which is 19.6 s later.
- **Writes by the run:** none. The transcript holds no Write or Edit call. Its one Bash call is the only way it could have written. I did not print that command, and `git status --short` on markets-data shows nothing changed.

**(2) The line against the transcript, and the report against the line**
- **Counts:** model_replies 9, tool_calls 16, hand_backs 1, sub_agent_calls 0 and the four token figures all equal the transcript. There is no difference to report.
- **Hand-back:** the transcript holds one SubagentHandback.
- **Report in git:** the file in git is `reviews-20261124/REVIEW_RUN_277_TICKET_46_THE_78_PAIRS.md`, committed 24daa9f at 03:39:24. Below its 6-line header (title, "word for word" note, "## Hand-back 1 of 1"), the body has 0 differing lines against the transcript's SubagentHandback message (`diff`). It is the hand-back word for word.
- **Counts the report states:** the line's outcome says A 56, B 21, C 1, which is 78. The report's own mark lines and its count of tool calls I did not re-add.
- **Length:** the brief's cap for a hand-back is 500 words. The hand-back is 2,029 words by `wc -w`, and the file is 2,067. This is a figure, not a verdict.

**(3) Where the spend went**
- **Cache:** cache read is 341,092 of 432,786 total tokens (cache read, cache written, fresh input and output together), which is 78.8%. That is 37,899 cache-read per reply on average. Per reply, cache-read grew from 0 to 71,424.
- **Tool calls per reply:** 2, 3, 1, 1, 1, 1, 6, 1, 1 (16 in all). Reply 7 held 6 Reads at once. The brief's 12 would have held with fewer, larger bundles.
- **Largest outputs:** the transcript has three Reads of `reviews-20261124/RETURNED_PAIRS_TICKET_46_20261129.md` of about 21,924, 21,788 and 19,124 characters. That file is 60,031 bytes, so the run read it in three paged Reads. The next largest result is 2,832 characters.
- **Read targets:** the 14 Reads are brief-0018-p1of2.txt (1), BRIEF_STANDING (3), RETURNED_PAIRS (3), ROOT_GAMEPLAN_DECISIONS (6) and NEXT_SESSION_HANDOFF_20261124Z.md (1). The other two calls are one Grep and one Bash.
- **Biggest output reply:** reply 9 wrote 8,016 output tokens. It is the hand-back.

**Measurable improvements for a read of this kind**
1. **ROOT_GAMEPLAN_DECISIONS.md was read 6 times and BRIEF_STANDING 3 times, 9 of the 16 calls.** Each was read in pieces. One Read with `allow_large`, or a Grep for the needed lines, would have saved up to 7 calls (6 down to 1, 3 down to 1). That alone would take it from 16 to 9, under the 12.
2. **The 60,031-byte returned-pairs file went in as three pages that stay in the cache.** Cache-read of 341,092 is 17.8 times the 19,169 output. A brief that hands the reviewer the pairs already cut to what it must judge (id, two claims, the one-line change), or the three pages in one reply, would cut the replay. The saving is not measurable from this transcript, and I do not state a number.

## Foot: my own figures against `run-plans/run-0278.json`
The plan figures are as the caller gave them (I did not open `run-0278.json`).
- **Tool calls:** 4 before the hand-back (1 Read, 3 Bash), against 8. Under by 4.
- **Model calls:** 5 replies including this hand-back, against 10. Under by 5.
- **Tokens:** not measured by me. The harness total is not visible to me, against 90,000.
- **Wall clock:** not measured by me, against 600 s.
- **Sub-agents:** 0.
- **Writes:** none in markets-data or any repo. I wrote one scratch file outside the repos, `/tmp/claude-0/-home-user/817e7d07-c01c-591f-88d1-fe3dfacc7632/scratchpad/hb277.txt` (a copy of the run's hand-back message for the diff).
- **Graph writes:** 0.
