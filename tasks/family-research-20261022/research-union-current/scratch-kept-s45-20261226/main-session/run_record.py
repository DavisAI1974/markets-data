"""Read one agent run's own transcript (JSONL) WITHOUT printing it: write its final hand-back word for word to a file and
print the run's figures (each model reply's usage record counted once, by message id)."""
import json, sys, datetime
path, out = sys.argv[1], sys.argv[2]
replies, tools, first_user, last, text, handback = {}, 0, None, None, None, None
for raw in open(path, encoding="utf-8"):
    raw = raw.strip()
    if not raw:
        continue
    d = json.loads(raw)
    ts = d.get("timestamp")
    m = d.get("message") or {}
    if d.get("type") == "user" and first_user is None and ts:
        first_user = ts
    if ts:
        last = ts
    if d.get("type") == "assistant":
        u = m.get("usage") or {}
        replies[m.get("id")] = u
        for c in m.get("content") or []:
            if c.get("type") == "tool_use":
                tools += 1
                if c.get("name") == "SubagentHandback":
                    handback = c.get("input")
            if c.get("type") == "text" and c.get("text", "").strip():
                text = c["text"]
            model = m.get("model")
body = None
if handback:
    body = next((v for v in handback.values() if isinstance(v, str) and len(v) > 200), None)
body = body or text
open(out, "w", encoding="utf-8").write(body.rstrip("\n") + "\n")
f = lambda k: sum(int(u.get(k) or 0) for u in replies.values())
t = lambda s: datetime.datetime.fromisoformat(s.replace("Z", "+00:00"))
fresh, written, read, outp = f("input_tokens"), f("cache_creation_input_tokens"), f("cache_read_input_tokens"), f("output_tokens")
print(json.dumps(dict(model=model, input_tokens=fresh + written + read, input_tokens_fresh=fresh, input_tokens_cache_written=written,
                      input_tokens_cache_read=read, output_tokens=outp, model_replies=len(replies), tool_calls=tools,
                      wall_clock_ms=int((t(last) - t(first_user)).total_seconds() * 1000), started_at=first_user, ended_at=last,
                      hand_back_chars=len(body), hand_back_lines=body.count("\n") + 1, hand_back_from="SubagentHandback" if handback else "last text")))
