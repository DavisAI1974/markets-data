# Performance auditor run 391

Everything below this line is the agent's own report, word for word; nothing below it is the main session's.

## Hand-back 1 of 1

# Performance auditor run 391

## Run 390
(1) Limits of run-0390.json against the figures reached:
- Model calls 30: 9 replies (distinct message ids).
- Tool calls 30: 12 Bash plus the SubagentHandback. Its own tally "Bash 12" matches.
- Tokens 400,000: the harness total is 72,755. The transcript's four figures are fresh input 20, cache written 70,346, cache read 394,637 and output 9,899. The three input figures sum to 465,003, and with output 474,902.
- Wall clock 2,700 s: 15:38:27.581 to 15:40:32.753 is 125,172 ms. The harness counted 125,189 ms.
- Sub-agents 0: none. Workers 1. Retries 0: I did not check this. Graph writes 0: no write seen.
- Plan in git: commit e0eeddf0 at 15:38:20, 7 s before the first timestamp.

The message sent to it while it worked is a `queued_command` attachment at 15:40:03.041. It sits after the 7th tool result, line 33 of 45, and before the next assistant line. That next call (15:40:07) was `tail -22` of the plan, which is the command the message gave. The report has a section headed "Added sections", so it read them.

(2) Line against transcript: the newest line (the correction line) matches on input tokens 465,003, replies 9, tool calls 12, wall 125,172 ms and hand-backs 1, which is what the transcript holds. The line's `tokens_reported` is 72,755. Its `tokens_note` still says the total "was not given". The report names the same tally, Bash 12. The brief asked for at most 600 words. The kept file is 4,819 characters, roughly 780 words.

(3) What it ran:
- No pytest, python or check file ran, and nothing ran on the tape. I searched all 12 commands for `pytest`, `python`, `>` and `tee` and found none.
- It wrote no file.
- Every file opened was by Bash; the characters are per call, matched by order. One call may hold several files; each line below is one call:
  1. cat /home/user/out/briefs/r390.txt, 6,323.
  2. The standing brief's sections, 24,140.
  3. A grep of /home/user/Markets/CLAUDE.md, 997.
  4. CLAUDE.md lines 133-255 plus crypto_ng/tick.py 60-175, 18,197.
  5. root/crypto_ng_tick.py, 7,017.
  6. root/calcs/quote_runs.py, 4,857.
  7. root/part2.py plus quote_peaks.py, 11,976.
  8. quote_peaks.py, quote_runs.py, tests/root/test_tape.py and odcore/leakage.py, 7,942.
  9. EVIDENCE_COUNTS.md grep, 1,480.
  10. EVIDENCE_COUNTS.md lines 17-93, 4,049.
  11. A grep of crypto_ng_tick.py and CLAUDE.md, 1,314.
  12. The tail of the plan, 1,798.
  The largest result is 24,140 characters (call 2). Cache read is about 43,849 per reply.

Spot checks:
- crypto_ng/tick.py:89 holds `leaves = None`. It sits under the line-88 condition `leaves >= until_ns`, with the comment "nothing is read past its end". The report says reads stop at `until_ns` (:89), and the file agrees.
- root/crypto_ng_tick.py:103 holds ('flow', 'THE LINE ... It holds this value until the next read.'). It is as quoted.
- root/calcs/quote_runs.py:144-147 holds `q.moved_at = received`, `values = ()`, `for q in self.quotes:` and `run = q.run`. That is a loop over the quotes. The lines do not show a step back or a run start on their own. The report says they show a step back and the next run's start falling on one tick, and I did not trace that further.
- tests/root/test_tape.py:120-131 is the test that bans `parquet`, `pyarrow` and `Path` and others in root/calcs. This is what the report says.

My own tool calls: Bash 6, plus this SubagentHandback. Replies: 4.
