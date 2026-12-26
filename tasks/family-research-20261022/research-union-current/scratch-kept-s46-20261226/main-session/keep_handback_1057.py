"""Takes reviewer run 1057's hand-back, word for word, out of the main session's own record of messages (not the agent's
transcript) and writes it where the hand-backs are kept. The harness indents every line of the report by two spaces."""
import json, sys
from pathlib import Path
src = Path("/root/.claude/projects/-home-user/dbe4f043-481f-547b-967a-93133b0c30f4.jsonl")
head = "# Hand-back of reviewer run 1057"
found = []
def walk(x):
    if isinstance(x, str):
        if head in x and "The report follows:" in x and "[Subagent hand-back]" in x and "def walk" not in x:
            found.append(x)
    elif isinstance(x, dict):
        for v in x.values(): walk(v)
    elif isinstance(x, list):
        for v in x: walk(v)
for line in src.open():
    if head in line:
        try: walk(json.loads(line))
        except Exception: pass
assert found, "not found"
texts = set()
for x in found:
    body = x.split("The report follows:", 1)[1]
    body = body.split("</agent-message>", 1)[0]
    lines = body.split("\n")
    assert all(l.startswith("  ") or not l.strip() for l in lines), [l for l in lines if l.strip() and not l.startswith("  ")][:3]
    texts.add("\n".join(l[2:] if l.startswith("  ") else l for l in lines).strip("\n") + "\n")
assert len(texts) == 1, len(texts)
text = texts.pop()
assert text.startswith(head) and "nothing of trade day 2023-10-18 was opened." in text[-200:]
out = Path(sys.argv[1])
out.write_text(text)
print(len(text), len(text.split("\n")))
