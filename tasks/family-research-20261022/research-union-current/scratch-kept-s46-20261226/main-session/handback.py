"""Pull a sub-agent's hand-back, word for word, out of this session's own record (the main session's, never the agent's transcript).
usage: handback.py <session record .jsonl> <the hand-back's first line> <out file>"""
import json, sys
record, first, out = sys.argv[1:4]
found = []
for raw in open(record, encoding="utf-8"):
    if first not in raw:
        continue
    def texts(x):
        if isinstance(x, str):
            yield x
        elif isinstance(x, dict):
            for v in x.values():
                yield from texts(v)
        elif isinstance(x, list):
            for v in x:
                yield from texts(v)
    for t in texts(json.loads(raw)):
        if first in t and "The report follows:" in t:
            found.append(t)
assert found, "not found"
t = max(found, key=len)
body = t.split("The report follows:\n", 1)[1]
end = body.find("\n</agent-message>")
body = body[:end] if end >= 0 else body
lines = body.split("\n")
assert all(l.startswith("  ") or l == "" for l in lines), [l for l in lines if l and not l.startswith("  ")][:3]
text = "\n".join(l[2:] for l in lines).rstrip("\n") + "\n"
open(out, "w", encoding="utf-8").write(text)
print(len(found), "copies in the record;", len(text.split("\n")), "lines;", len(text), "characters; first:", text.split("\n")[0][:80], "| last:", text.rstrip().split("\n")[-1][:80])
