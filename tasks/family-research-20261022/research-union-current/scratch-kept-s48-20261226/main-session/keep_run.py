"""Keeps one agent run of this session: its transcript (gzip, byte for byte) with its small record beside, and its hand-back word for
word from the main session's own record under one added first line; prints the run's figures as JSON for its line of agent-runs.jsonl.
usage: keep_run.py <run number> <agent id> <the hand-back's own first line> <review or audit file to write> <the added first line>"""
import gzip, hashlib, json, subprocess, sys
from pathlib import Path
run, agent, first, out, added = sys.argv[1:6]
SESSION = Path("/root/.claude/projects/-home-user/ea2cbea0-5a70-5785-a7c8-713388fff1aa")
PAPER = Path("/home/user/markets-data/tasks/family-research-20261022/research-union-current/paper-trading-20261123")
KEPT = Path("/home/user/markets-data/tasks/family-research-20261022/research-union-current")
src = SESSION / "subagents" / f"agent-{agent}.jsonl"
raw = src.read_bytes()
with open(PAPER / "transcripts" / f"run-{run}.jsonl.gz", "wb") as f:
    with gzip.GzipFile(fileobj=f, mode="wb", mtime=0) as g:
        g.write(raw)
assert gzip.open(PAPER / "transcripts" / f"run-{run}.jsonl.gz").read() == raw
(PAPER / "transcripts" / f"run-{run}.json").write_text(json.dumps(dict(run=int(run), agent_id=agent, session="session_017eY1WQVDMkvr8E5imSUqXX", bytes=len(raw),
    lines=raw.count(b"\n"), sha256=hashlib.sha256(raw).hexdigest(), kept_from="the session's own sub-agent transcript folder; the gzip holds the file byte for byte"), indent=1) + "\n")
tmp = Path(f"/home/user/out/s48/handback-{run}.txt")
print(subprocess.run([sys.executable, str(KEPT / "scratch-kept-s46-20261226/main-session/handback.py"), str(SESSION.with_suffix(".jsonl")), first, str(tmp)], capture_output=True, text=True, check=True).stdout.strip(), file=sys.stderr)
from_transcript = Path(f"/home/user/out/s48/handback-{run}-from-transcript.txt")
figs = json.loads(subprocess.run([sys.executable, str(KEPT / "scratch-kept-s45-20261226/main-session/run_record.py"), str(src), str(from_transcript)], capture_output=True, text=True, check=True).stdout)
a, b = tmp.read_text(), from_transcript.read_text()
figs["hand_back_in_the_main_sessions_record_equals_the_transcripts"] = (a == b)
if a != b:
    la, lb = a.split("\n"), b.split("\n")
    figs["differing_lines"] = sum(1 for x, y in zip(la, lb) if x != y) + abs(len(la) - len(lb))
(PAPER / out).write_text(b if added == "-" else added.rstrip("\n") + "\n\n" + b)   # "-": an audit is kept with no added line (its first line is its own heading)
print(json.dumps(figs))
