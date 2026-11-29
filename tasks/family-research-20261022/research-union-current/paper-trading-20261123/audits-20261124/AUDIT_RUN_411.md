# Performance auditor run 411

Everything below this line is the agent's own report, word for word; nothing below it is the main session's.

## Hand-back 1 of 1

# Performance auditor run 411

## Run 410
Scout, claude-haiku-5-5 in the transcript (the line and plan say the same), agent id a79e940e382eebc6e. It ended with a hand-back, 788 words in the report file. The brief allowed 900.

Sources: the plan run-plans/run-0410.json; the two lines for run 410 in agent-runs.jsonl; the transcript SUB/agent-a79e940e382eebc6e.jsonl (106 lines), counted with jq and not printed; the report file; the brief /home/user/out/briefs/brief-0410.txt. Commands used: jq, rg and git show.

### (1) The eight limits against the figures reached
| Limit | Plan | Reached |
|---|---|---|
| max_model_calls | 40 | 11 replies, counting each message.id once |
| max_sub_agents | 0 | 0. No Task or Agent tool_use is in the transcript. |
| max_concurrent_workers | 1 | 1. This is from the record alone: the transcript shows one thread and no sub-agents. |
| max_tool_calls | 40 | 34, hand-back not counted. |
| max_tokens | 300,000 | Harness total 120,128, from the newest line. The first line had null. The transcript's four figures are below. |
| max_wall_clock_s | 1800 | 95.3 s. First timestamp 17:39:34.829Z, last 17:41:10.129Z, so 95,300 ms. |
| max_retries | 0 | Not measured. I did not search the transcript for repeated identical calls. From the record alone. |
| max_graph_writes | 0 | 0. The tools used were only Read, Grep, Glob and the hand-back. |

Transcript token figures, each reply counted once:
- fresh input: 24
- cache written: 116,608
- cache read: 725,861
- output: 22,674

Their sum is 865,167. Against the 300,000 plan, the harness total is under it. The transcript's sum is over it because of cache reads. No limit was passed on tool calls, replies or wall clock.

Plan in git: run-plans/run-0410.json was added in markets-data commit 65b3c96a at 2026-11-29T17:39:28+00:00. The transcript's first timestamp is 17:39:34.829Z, so the plan was in git 6 seconds before it.

### (2) The line against the transcript
There are two lines for run 410. The newest one has a "corrects" field and fills in tokens_reported as 120128.

Each figure on the newest line against the transcript:

| Figure | Line | Transcript |
|---|---|---|
| input_tokens | 842,493 | 24 + 116,608 + 725,861 = 842,493 |
| fresh / cache written / cache read | 24 / 116,608 / 725,861 | the same |
| output_tokens | 22,674 | 22,674 |
| model_replies | 11 | 11 |
| tool_calls | 34 | 34 |
| hand_backs | 1 | 1 |
| sub_agent_calls | 0 | 0 |
| wall_clock_ms | 95,300 | 95,300 |
| started_at / ended_at | 17:39:34.829Z / 17:41:10.129Z | the same |

- The line gives tokens_reported as 120,128 and calls it the harness figure. I cannot check it from the transcript.
- The line's tokens_note still reads "the harness's total was not given". The "corrects" field says it came after the hand-back. I read this as a leftover wording difference, not a count difference.
- I found no difference in any count.

Hand-back: the transcript holds one, a SubagentHandback call, the last tool call.

Counts the run's own report states, against the transcript by name:
- The report says "34 total: Read 12, Grep 21, Glob 1".
- The transcript has Read 12, Grep 21, Glob 1, which is 34, plus 1 SubagentHandback.
- Every count matches.
- The report says "Harness total not reported by me".

### (3) Where the spend went
- Replies: 11. Cache read was 725,861 of 842,493 input-side tokens, 86.2%. That is about 65,987 cache-read tokens per reply.
- Tool calls per reply, hand-back included: 1, 3, 6, 5, 6, 4, 4, 4, 1, 0, 1. That is 35 tool_use items over 11 replies. Without the hand-back it is 34 over 10 replies with a call.
- By kind: Grep 21, Read 12, Glob 1, SubagentHandback 1.
- Largest tool results by characters:
  - Read of BRIEF_STANDING_20261124.md, 24,310 characters.
  - Grep over tools/kgraph/{signal_packet,packet}.py for budget and lines_in, 13,433 characters.
  - Read of tools/kgraph/known_at.py, offset 170, 11,163 characters.
- The brief asked for the standing brief to be read once. The transcript has one Read of it.
- Output was 22,674 tokens over 11 replies. The run was short in time: 95 s.
- I did not check the 21 Greg searches for misses, such as "saved to a file" results or paths with a literal PAPER/ in them.

### Six spot checks at /home/user/Markets 50b42f1
Each read with `git show 50b42f1:<file> | sed -n`. HEAD of /home/user/Markets is also 50b42f1.

1. root/tape.py:229 is `def rows_for_calculations(rows_folder: Path, trade_day: dt.date, columns, built=BUILT_TRADE_DAYS)`.
   - Its docstring says it is the one gate through which a calculation receives stored rows.
   - It yields (position on the tape, the row's values in `columns` order) for that trade day only.
   - Eligibility is decided by `calculation_eligible` on the row's exchange time.
   - The 5 pm to 6 pm rows and the Sunday start-up never come through.
   - It reads each stored file with pyarrow and raises ValueError if the positions are out of tape order.
2. root/sheet.py:16 is the usage line: `python3 -m root.sheet 20231002 --rows <stored rows folder> --out <file.xlsx> [--from-eastern 09:00 --count 20000]`.
3. tools/kgraph/signal_packet.py:1120 is `def build(journal_rows, sequence, budget, *, store, platform_dir=None, trials=None, question=None, planes=None) -> dict`.
   - It computes budget_chars as budget times dp.CHARS_PER_TOKEN.
   - It keeps only journal rows with a sequence below the given one.
   - It raises ValueError unless the journal row at that sequence is an opening signal.
   - So it is for a signal's tick only.
4. tools/kgraph/signal_packet.py:830 is `def plane_state(src: PlaneSource, day: str, moment: int, position: int | None = None)`.
   - It returns what the planes hold for one signal's tick: commit, layers, not_placed, receipts.
   - The docstring ends "Nothing here is a number made from rows".
5. tools/decider/replay_questions.py:1-15 opens "A decider over a finished run's real opening signals, with no engine."
   - Line 15 ends "No engine, no tape, no model, no network."
   - The words are there.
6. tools/decider/trial_with_decider.py:191 is `r = subprocess.run(trial_cmd, cwd=a.platform, capture_output=True, text=True)`.
   - The door is started on line 189 with Popen.
7. /home/user/paper-trading-platform paper_platform/answers.py:116 is `def ask(self, question)`.
   - It makes `<folder>/q-<sequence>/`, writes question.json.part with json.dump (sort_keys, indent 2), then os.replace to question.json.
   - It then goes on to the answer.json deadline wait.
   - The tree I read is the platform's current checkout. I did not check which commit it is on.

That is seven items. The brief's "six spot checks" list names seven pointers: signal_packet.py has two. All seven match the scout's pointers at the lines read.

### Not done
- I did not check whether report 410's other pointers are right. I did not read the report's items 1 to 5 in full.
- I did not check retries, or the 21 Grep calls for misses.
- I did not check whether the report file is in git. The git log query printed nothing.

### My own tool calls by name
Read 2, Bash 4, plus the SubagentHandback hand-back. That is 6 tool calls, hand-back not counted, over 6 model replies counting this one. No file was written. Nothing was run besides read-only commands.
