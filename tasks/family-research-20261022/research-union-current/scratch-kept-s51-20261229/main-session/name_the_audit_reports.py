"""Fifty-first session: each auditor run's line names the run it audited and its report's place in git (the commit that added the report),
so `tools.kgraph.auditor_called` can read the report. The four lines were written without it. Run once."""
import json, pathlib
PAPER = pathlib.Path(__file__).resolve().parents[2] / "paper-trading-20261123"
WHICH = {1112: ([1111], "57765deb"), 1114: ([1113], "a8880575"), 1116: ([1115], "b91ff0ae"), 1118: ([1117], "d319bc11")}
p = PAPER / "agent-runs.jsonl"; lines = p.read_text().split("\n"); n = 0
for i, l in enumerate(lines):
    if not l: continue
    d = json.loads(l)
    if d["run"] in WHICH and d.get("session") == "session_017eY1WQrRpDxbipCkWxqFjF":
        assert "audit_report" not in d
        d["audits"], commit = WHICH[d["run"]]
        d["audit_report"] = dict(repo="markets-data", path=f"tasks/family-research-20261022/research-union-current/paper-trading-20261123/audits-20261124/AUDIT_RUN_{d['run']}.md", commit=commit)
        lines[i] = json.dumps(d, ensure_ascii=False); n += 1
assert n == 4; p.write_text("\n".join(lines)); print("named", n)
