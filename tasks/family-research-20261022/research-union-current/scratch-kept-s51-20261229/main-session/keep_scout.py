"""Keeps one scout run of the fiftieth session after his words on N-28 and writes its line: keep_run.py, then the fields the main session knows
(the limits held against the run's own plan, by the transcript's figures), then line_run.py.
usage: keep_scout.py <run> <agent id> <NAME_FOR_THE_FILE> <stage> <what it found, one sentence> [harness tokens] [harness tool uses]"""
import json, subprocess, sys
from pathlib import Path
run, agent, name, stage, found = sys.argv[1:6]
harness = sys.argv[6:8]
HERE = Path(__file__).parent; PAPER = Path("paper-trading-20261123")
plan = json.loads((PAPER / f"run-plans/run-{run}.json").read_text())
out = f"scout-20261124/SCOUT_RUN_{run}_{name}.md"
added = f"# Scout run {run} (Haiku; 2026-12-29 UTC, fifty-first session): {plan['task'].split('; exact pointers')[0]}: its hand-back, word for word"
r = subprocess.run([sys.executable, str(HERE / "keep_run.py"), run, agent, f"# Scout run {run}: hand-back", out, added], capture_output=True, text=True)
print(r.stderr.strip()[-400:]); assert r.returncode == 0, r.stderr
figs = json.loads(r.stdout); Path(f"/home/user/out/s51/figures-{run}.json").write_text(r.stdout)
tokens = figs["input_tokens"] + figs["output_tokens"]
held = [("model replies", figs["model_replies"], plan["max_model_calls"]), ("tool calls", figs["tool_calls"], plan["max_tool_calls"]),
        ("tokens by the transcript", tokens, plan["max_tokens"]), ("seconds", round(figs["wall_clock_ms"] / 1000, 1), plan["max_wall_clock_s"])]
over = [f"{n} {v:,} of {m:,}" for n, v, m in held if v > m]
commit = subprocess.run(["git", "log", "-1", "--format=%h, committed %cI", "--", str(PAPER / f"run-plans/run-{run}.json")], capture_output=True, text=True).stdout.strip()
fields = {"agent_id": agent, "agent_type": "scout", "stage": stage, "role": "scout", "task": plan["task"],
          "tool_calls_note": "the transcript's count, the hand-back among them", "budget_tokens": plan["max_tokens"],
          "budget_note": f"limits written before it started in run-plans/run-{run}.json (markets-data {commit}; the run's first message {figs['started_at']})",
          "outcome": ("OVER: " + "; ".join(over) + ". " if over else "INSIDE ALL ITS LIMITS. ") + "; ".join(f"{n} {v:,} of {m:,}" for n, v, m in held)
                     + "; read only (Read, Grep, Glob); no sub-agent; no graph write. " + found + f" The hand-back in the main session's record equals the transcript's: {figs['hand_back_in_the_main_sessions_record_equals_the_transcripts']}.",
          "code_commit": "aef7d72 (byte copies of tools/decider/) and the platform 7cf28a1", "tickets": plan.get("tickets", [])}
if harness:
    fields["tokens_reported"] = int(harness[0])
    if len(harness) > 1: fields["tool_calls_note"] += f"; the harness reported {harness[1]} tool uses"
f = Path(f"/home/user/out/s51/fields-{run}.json"); f.write_text(json.dumps(fields, indent=1) + "\n")
r = subprocess.run([sys.executable, str(HERE / "line_run.py"), run, f"/home/user/out/s51/figures-{run}.json", str(f)], capture_output=True, text=True)
print(r.stdout.strip(), r.stderr.strip()[-300:]); assert r.returncode == 0
print(fields["outcome"][:330])
