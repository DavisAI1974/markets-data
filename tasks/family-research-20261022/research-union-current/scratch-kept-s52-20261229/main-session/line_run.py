"""Writes one agent run's line of agent-runs.jsonl from the figures keep_run.py printed and a small JSON of the fields only the main session knows
(stage, role, task, outcome, the harness's own figures, code commit, tickets, audits). Run once a run; with `--commit <id>` it sets the audit report's commit
on the line already written. usage: line_run.py <run> <figures.json> <fields.json> | line_run.py <run> --commit <id>"""
import json, sys
from pathlib import Path
PAPER = Path("/home/user/markets-data/tasks/family-research-20261022/research-union-current/paper-trading-20261123")
runs = PAPER / "agent-runs.jsonl"
lines = runs.read_text().split("\n")
assert lines[-1] == ""
run = int(sys.argv[1])
if sys.argv[2] == "--commit":
    at = [i for i, l in enumerate(lines) if l and json.loads(l)["run"] == run]
    assert len(at) == 1
    d = json.loads(lines[at[0]])
    d["audit_report"]["commit"] = sys.argv[3]
    lines[at[0]] = json.dumps(d, ensure_ascii=False)
    runs.write_text("\n".join(lines))
    sys.exit(0)
assert all(json.loads(l)["run"] != run for l in lines if l), "the run has a line already"
f, more = json.load(open(sys.argv[2])), json.load(open(sys.argv[3]))
d = {"run": run, "agent_id": more.pop("agent_id"), "session": "session_017eY1WQ5JgQKWMArit1PVAr", "stage": more.pop("stage"), "role": more.pop("role"), "model": f["model"],
     "task": more.pop("task"), "plan": f"run-plans/run-{run}.json", "tokens_reported": more.pop("tokens_reported"),
     "tokens_note": "the harness's figure when the run ended (by auditor run 1061's finding: the last reply's usage figures, not the run's sum)",
     "input_tokens": f["input_tokens"], "input_tokens_fresh": f["input_tokens_fresh"], "input_tokens_cache_written": f["input_tokens_cache_written"],
     "input_tokens_cache_read": f["input_tokens_cache_read"], "output_tokens": f["output_tokens"],
     "token_split_note": "read from the run's own transcript: the sum of every model reply's usage record, each reply counted once",
     "model_replies": f["model_replies"], "tool_calls": f["tool_calls"], "wall_clock_ms": f["wall_clock_ms"], "started_at": f["started_at"], "ended_at": f["ended_at"],
     "start_taken_from": "the first user message", "hand_backs": 1, "sub_agent_calls": 0}
d.update(more)
runs.write_text("\n".join(lines[:-1] + [json.dumps(d, ensure_ascii=False), ""]))
print("line written; tokens by the transcript:", f["input_tokens"] + f["output_tokens"], "; hand-back equals the transcript's:", f.get("hand_back_in_the_main_sessions_record_equals_the_transcripts"))
