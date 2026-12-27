"""Writes auditor run 1064's line of agent-runs.jsonl from the figures keep_run.py printed (run once; a second argument, a commit id, sets audit_report.commit)."""
import json, sys
from pathlib import Path
PAPER = Path("/home/user/markets-data/tasks/family-research-20261022/research-union-current/paper-trading-20261123")
runs = PAPER / "agent-runs.jsonl"
lines = runs.read_text().split("\n")
assert lines[-1] == ""
if len(sys.argv) > 1:
    d = json.loads(lines[-2]); assert d["run"] == 1064
    d["audit_report"]["commit"] = sys.argv[1]
    lines[-2] = json.dumps(d, ensure_ascii=False)
    runs.write_text("\n".join(lines)); sys.exit(0)
assert json.loads(lines[-2])["run"] == 1063
f = json.load(open("/home/user/out/s48/run1064-figures.json"))
d = {
 "run": 1064, "agent_id": "a7fcf45ddb696b493", "session": "session_017eY1WQVDMkvr8E5imSUqXX",
 "stage": "the forty-eighth session's first job: the audit saved from the forty-seventh session on Greg's word, of reviewer runs 1062 and 1063 and of the main session around them",
 "role": "frankie-performance-auditor", "model": f["model"],
 "task": "the forty-seventh session's closing audit, made at the start of the forty-eighth: reviewer run 1062 (the seventh note) and reviewer run 1063 (the walk program and its check), each in its own block against its own plan; then the main session around the two runs",
 "plan": "run-plans/run-1064.json",
 "tokens_reported": 150859,
 "tokens_note": "the harness's figure when the run ended (by auditor run 1061's finding: the last reply's usage figures, not the run's sum)",
 "input_tokens": f["input_tokens"], "input_tokens_fresh": f["input_tokens_fresh"], "input_tokens_cache_written": f["input_tokens_cache_written"],
 "input_tokens_cache_read": f["input_tokens_cache_read"], "output_tokens": f["output_tokens"],
 "token_split_note": "read from the run's own transcript: the sum of every model reply's usage record, each reply counted once",
 "model_replies": f["model_replies"], "tool_calls": f["tool_calls"],
 "tool_calls_note": "the transcript's count, the hand-back among them; the report counts 31; the harness reported 30 tool uses",
 "wall_clock_ms": f["wall_clock_ms"], "started_at": f["started_at"], "ended_at": f["ended_at"], "start_taken_from": "the first user message",
 "hand_backs": 1, "sub_agent_calls": 0, "budget_tokens": 8000000,
 "budget_note": "limits written before it started in run-plans/run-1064.json (markets-data 50cf53b4, committed 2026-12-26T23:43:49Z, in the forty-seventh session); the dated line its brief asks for on a new machine committed before it started (markets-data ad181672, 2026-12-26T23:54:10Z)",
 "outcome": "RUNS 1062 AND 1063 EACH INSIDE ALL EIGHT OF ITS LIMITS (1062: 9 model replies, 28 tool calls, 1,361,220 tokens by the transcript, 379.7 s; 1063: 11 replies, 33 tool calls, 1,772,952 tokens, 366.2 s); each run's plan and brief in git 13 s and 11 s before it started; each line agrees with its transcript; neither edited, committed, pushed, fetched or pulled, opened anything of 2023-10-18 or called an outside tool; no sleep or poll; the export first in every command; every script under peak. RUN 1062: its one refused call would have written and run a script reading the counts receipt and row values of three stored tables (member lists, counts of lines, the first eight flips' standings, tallies of the bq and x3q words); it was not written, not tried another way, and nothing kept shows the main session ran it; it did not delete its scratch folder (its brief did not ask). RUN 1063: no value of a forbidden column printed; its third walk imported root.swing_lows and root.price_swings to read the stored rows (the plan's note says 'no program of ours', the brief forbids only the check and the walk program: said openly in the hand-back); one script under the lock once (9.9 s, 1,101 MB) then twice without (1,181 MB at most); its folder deleted. BOTH hand-backs kept word for word; no cache written again. THE MAIN SESSION: the seventh note before run 1062, the eighth after it and before the walk's first run; the walk's commit 4e9eb27 13 s after the last of three green checks (8 passed, EXIT=0 each); all three receipts name the committed text of root/fitting_walk.py; the three checks overlapped (2,647 + 2,751 + 2,599 = 7,997 MB of about 15 GB), on Greg's recorded word; the three placed commits each one signed commit on its parent, the four files and no other, none over 95 MB, placed after run 1063 handed back; the placing script and outputs kept. OF THE MAIN SESSION'S SLIPS: the red check shown (first record false, 10 of 10 'caught' with no test run; made again 9 of 10); the early drop-in page supported; the close without an audit shown; the git ls-remote and the stopped sequential run can be neither shown nor refuted from git and the kept files; that the check's text changed between its runs cannot be shown from git (no earlier version committed). NOT SEEN on the new machine: /home/user/out/s47, /home/user/wt, the two reviewers' scratch folders. SEVEN LINES OF WHAT CHANGES HOW WE WORK, for the next briefs (the ledger's line of this run). Its own run: 31 tool calls of 100, scripts at 42 MB or less with no lock by the head's line, its scratch folder deleted; its own slips: one git log that asked for signature status, one unzip pattern that matched nothing, long lines cut at 200 to 700 characters by its scripts. Kept word for word in audits-20261124/AUDIT_RUN_1064.md",
 "agent_type": "frankie-performance-auditor", "code_commit": "4e9eb27", "tickets": ["03b", "48"], "audits": [1062, 1063],
 "audit_report": {"repo": "markets-data", "path": "tasks/family-research-20261022/research-union-current/paper-trading-20261123/audits-20261124/AUDIT_RUN_1064.md", "commit": "TO BE SET BY THE NEXT COMMIT"},
}
runs.write_text("\n".join(lines[:-1] + [json.dumps(d, ensure_ascii=False), ""]))
print("line written; tokens by the transcript:", f["input_tokens"] + f["output_tokens"])
