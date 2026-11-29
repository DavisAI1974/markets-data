# Performance auditor run 389

Everything below this line is the agent's own report, word for word; nothing below it is the main session's.

## Hand-back 1 of 1

# Performance auditor run 389

## Run 388
Scout, claude-haiku-5-5, ticket 48, locating only. It ended with a hand-back. SubagentHandback returned `success: true`.

**(1) The eight limits against the figures reached**
- **max_model_calls 35:** 11 model replies, counted once per `message.id`. The transcript has 89 lines.
- **max_sub_agents 0:** 0. The transcript has no Agent or Task call.
- **max_concurrent_workers 1:** 1. I read no overlapping worker in the transcript.
- **max_tool_calls 35:** 26 by name, not counting the hand-back. That is Read 11, Grep 14, Glob 1, plus 1 SubagentHandback.
  - The harness says 26 tool uses.
  - The line says 26.
  - The report says "26 (Read 11, Grep 14, Glob 1)".
  - All four agree.
- **max_tokens 250,000:** the harness total is 122,047. The transcript's four figures, kept separate:
  - fresh input: 22
  - cache written: 114,677
  - cache read: 723,512
  - output: 16,584
- **max_wall_clock_s 1200:** the transcript runs 15:31:17.364Z to 15:32:32.071Z, which is 74.707 s. The harness says 74,735 ms.
- **max_retries 0:** no tool call repeats an earlier call's pattern with the same inputs.
- **max_graph_writes 0:** 0. There was no writing tool.
- **Plan in git:** `run-0388.json` was added in commit 43a6196a at 15:31:09Z. The first timestamp is 15:31:17Z, so the plan was in git 8 s earlier.

**(2) The line against the transcript**
- The newest line for run 388 is the third one. It carries `tokens_reported` 122047.
- Everything else matches the transcript:
  - input_tokens 838,211, which is 22 + 114,677 + 723,512
  - output_tokens 16,584
  - model_replies 11
  - tool_calls 26
  - wall_clock_ms 74,707
  - hand_backs 1
  - sub_agent_calls 0
  - the start and end times
- The only wording difference is that `tokens_note` still reads "the harness's total was not given", although the figure is now filled in.
- The transcript holds a hand-back.

**(3) Where the spend went**
- **Calls per reply:** 26 calls over 11 replies. Cache read was 723,512 tokens, so about 65,774 per reply.
- **Empty searches:** 4 returned "No matches found".
  - `crypto-ng-tick` in `MANIFEST.json`
  - the calcs grep for the stored lines
  - the four-day-name pattern in `MANIFEST.json`
  - the counts pattern in `RESEARCH_PAPER_20261123.md`
  - None was narrowed and repeated. The `MANIFEST.json` search was run twice, once with `/home/user/markets-data` and once with `/home/user/rec/markets-data`.
- **"Saved to a file":** 1, the counts grep over the strategy folder (23.8 KB). It then did one Read of the whole saved file.
- **"Omitted long line":** 0. My only match for that text was the scout's own brief.
- **Largest result:** the Read of the saved grep file, 24,880 characters. The largest direct search result was the Grep for `crypto-ng-tick` in `*.md`, 17,742 characters.
- **Wrote or ran anything:** no. It used only Read, Grep and Glob.

**Six spot checks, one per file**
1. `/home/user/Markets/crypto_ng/tick.py:77` holds `def reads(received, is_buy, size, span_ns, until_ns) -> dict:`. This is what the report says.
2. `/home/user/Markets/root/tape.py:209` holds `def for_calculations(week, built=BUILT_TRADE_DAYS):`, and `:201` holds `calculation_eligible(exchange_ns, built=...)`. This is what the report says.
3. `/home/user/Markets/root/part2.py:179` writes `CALC-{name}-{day}.json` with `write_text`. This is what the report says.
4. `/home/user/Markets/odcore/leakage.py:23` holds `assert_no_leakage(signal_at, ts, p, bv, sv, idxs, reps=3, seed=0)`. This is what the report says.
5. `VERSIONS.md:68` in `strategy-20261123-claude` holds "SIDE: BUY for the best offer up. SELL for the best bid down." This is what the report says.
6. `ROOT_GAMEPLAN_DECISIONS.md:4898` holds the figures "71,220; 78,454; 61,425; 56,021 reads over 35,897; 39,540; 31,056; 28,331 trades with a side". This is what the report says. The line does not give the day order, and the report says that too.

Two more pointers I checked:
- `research/kalshi/lag_join.py:354` holds an `assert_no_leakage` call.
- `EVIDENCE.md:12` holds the `crypto-ng-tick/CRYPTO-NG-TICK-<trade day>.json` receipt path.

**My own tool calls:** Bash 6. I wrote no file. This hand-back is the 7th call.
