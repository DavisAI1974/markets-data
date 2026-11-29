# Performance auditor run 280 (Sonnet): the audit of reviewer run 279

Everything below this line is the agent's own report, word for word; nothing below it is the main session's.

## Hand-back 1 of 1

# Performance auditor run 280 (Sonnet): the audit of reviewer run 279

## Run 279
I audit run 279 only. Builder runs 244 and 252 went to auditor run 285. Reviewer, Opus (claude-opus-5-5), ticket 04. It ended by handing back: "done-line not met". I checked it against its transcript (83 lines, `transcripts/run-0279.jsonl.gz`), not from the record alone.

**1. Limits against measured (plan `run-plans/run-0279.json`)**
- max_model_calls 40: 22 unique message ids, 18 under. The line says 22, which matches.
- max_tool_calls 40: 24, 16 under. That is 19 Bash, 5 Read, plus the hand-back call (SubagentHandback) if it is counted. The line says 24, which matches.
- max_tokens 350,000: harness total 102,939, which is 247,061 under. The first line wrote 0 and the second corrects it. The transcript's four figures stay apart: fresh input 44, cache written 265,901, cache read 1,398,362, output 21,755. Those sum to 1,686,062, about 4.8 times the cap. The plan defines the cap as the harness total, so the run is under it. I cannot reconcile 102,939 with the transcript sum.
- max_wall_clock_s 3000: 1,292.7 s (03:43:57.535 to 04:05:30.219), 1,707 s under. The line's wall_clock_ms is 1,292,684.
- max_sub_agents 0: 0. max_graph_writes 0: none seen; the tool calls were Read and Bash only. max_retries 0: not measured. max_concurrent_workers 1: it used `run_in_background` once, but only to wait on its own script.

**2. Record**
- The plan was committed in 3ab14ac3 at 03:42:17Z, 100 s before the first transcript line at 03:43:57Z.
- The report is committed in e1b09cab at 04:05:58Z, 28 s after the run ended.
- The report file equals the hand-back word for word. It adds a 4-line header, and the hand-back has no final newline. Nothing else differs.

**3. Where the time went**
- The transcript records the three pytest sets (459 s, 160 s, 89 s by the run's own report) as one background script, `r279.sh`. Their durations are not separate call times. I did not check the three figures against the transcript.
- The call durations are the waits on that output, plus one Read of the result file that returned in 0 s.
  - 476 s: wait on `r279-out.txt`.
  - 356 s: second wait on `r279-out.txt`.
  - 155 s: wait on `r279-base4.txt`.
  - 82 s: wait on `r279-order.txt`.
- Those four waits total 1,069 s, which is 83% of the run. The largest single cost is the 476 s wait.
- Every other tool call returned in 1 s or less.
- No `pgrep`, `pkill` or kill appears in the transcript. The only text matches are CLAUDE.md's wording. I found no sign of another agent's heavy check running beside it, but I did not look at the host's process list.

**4. One measurable improvement**
Put the checks on a matching-failure basis. Of the 1,292.7 s, 1,069 s was spent waiting on pytest output. The run first ran the full put-back sequence (459 s). It then re-ran the failing `test_outcome.py` set as a 4-check baseline (160 s) and an order check (89 s). The 4-check subset would have named the three failing proposer-channel checks first. It cost 160 s, against 459 s for the first sequence. Running it first would remove the 476 s and 356 s waits that came before the cause of the failures was known. I put the saving at up to about 800 s of wall clock. This rests on the transcript waits only, and the gain depends on how the baseline and the put-backs overlap.

**Foot: run 280 against run-0280.json**
- Tool calls: 4 against 12.
- Model calls: 4 against 12, counting each call as one reply.
- Tokens: not visible to me; well under 120,000 on the size of the reads.
- Wall clock: well under 900 s.
- Writes: none to any repository. I wrote one scratch file under the session scratchpad.
