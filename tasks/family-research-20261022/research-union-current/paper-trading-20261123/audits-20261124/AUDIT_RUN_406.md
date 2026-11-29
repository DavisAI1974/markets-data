# Performance auditor run 406

Everything below this line is the agent's own report, word for word; nothing below it is the main session's.

## Hand-back 1 of 1

# Performance auditor run 406

## Run 405
Reviewer, claude-opus-5-5 (all 35 assistant lines), ticket 48, handed back (1 SubagentHandback). Audited from its transcript agent-a460f79e1c3e2e73b.jsonl (69 lines), not from the record alone.

**1. Limits.** The plan run-plans/run-0405.json entered git at ab0a425b (2026-11-29T16:57:29Z), before the first transcript timestamp 19:15:10Z. Two sets of limits exist:
- Told to Greg (12 tool calls, 120,000 tokens, 15 min):
  - Tool calls: 21 against 12.
  - Tokens: the harness total 99,263 against 120,000.
  - Wall clock: 201,988 ms (3 min 22 s) against 15 min.
- The plan's eight limits:
  - max_model_calls 30: 20 replies (distinct message.id).
  - max_sub_agents 0: 0.
  - max_concurrent_workers 1: no concurrency seen.
  - max_tool_calls 30: 21 (Read 5, Bash 16, plus the hand-back).
  - max_tokens 400,000: the harness total 99,263. The transcript's figures, counted once per reply, are fresh 40, cache-written 97,303, cache-read 1,222,233 and output 14,478.
  - max_wall_clock_s 2700: 202 s.
  - max_retries 0: none seen.
  - max_graph_writes 0: none seen.
- The harness's 99,263 matches no sum of the transcript's figures. Fresh plus output is 14,518, and fresh plus cache-written plus output is 111,821.

**2. Line against transcript.**
- The newest line (the only one for run 405) states 20 model replies, 21 tool calls and 201,988 ms. All three match the transcript. The harness's 202,253 ms differs by 265 ms.
- The input figures sum exactly: 40 + 97,303 + 1,222,233 = 1,319,576.
- The hand-back is in the transcript.
- Its own count, "Read 4, Bash 16", is wrong for Read: the transcript has Read 5 and Bash 16.
- Hand-back length: 687 words by wc, against the 500 limit.
- Stored-row check: it read footers only (pyarrow `num_rows` and column names of four parquet files copied into scratch). No row was opened.
- Writes outside `/home/user/tmp-pytest/405`: none seen. That folder is gone (checked).
- Checks or calculations: none run. The footer read is the only Python. No test was run.
- File:line pointers checked against the files at Markets 3e21540:
  - `leg_peaks.py:118-127` holds. It is the leg branch: a print different from `stretch_price`, a FURTHER line if the direction is the same, otherwise an ENDED line with `step_back`.
  - `tape.py:243-248` holds. It has the out-of-tape-order ValueError and the calculation-eligible, trade-day filter that drops rows. Its claim that a per-tick file must be joined by position holds.
  - Also `research_columns.py:142-144` holds: `put(prefix, ..., first_step_position)` for each line.
  - `quote_runs.py:140-142` is close but loose. Line 140 is the STEP_BACK fact. The new run is made on the next line (143).
- The hand-back marks its 15 GB memory remark as speculation and says `odcore/leakage.py` was not read.

**3. Where the spend went.**
- 20 replies. Cache-read was 92.6% of input, which is 61,112 per reply.
- 1.1 tool calls per reply, 22 counting the hand-back.
- By kind: 5 Reads (briefs, plan and ticket); 16 Bash, mostly `nl -ba` slices of code, plus one footer read and one cleanup.
- Largest result: 27,508 characters, from a Read of a file in the paper folder (the target path was not recovered). Next largest: 18,621 characters from the Bash that printed the known-at table.
- It finished without stopping at a limit.

**Notes for the main session.** Two things are over: tool calls (21 against 12 told to Greg) and hand-back length (687 words against 500). Both are figures reported, not stops. During this audit I wrote a temporary copy of the hand-back text to `/home/user/tmp-hb406.txt` and deleted it. Nothing else was written.
