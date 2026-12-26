"""What the first run of root.swing_fitting wrote for 2023-10-02: the receipt's counts of lines (no result is in them)."""
import json, sys
r = json.load(open("/home/user/out/s46/fitting/20231002/FITTING-20231002.json"))
print({k: (v["lines"], v["columns"]) for k, v in r["files"].items()}, r["seconds"])
for k, v in r["counts"]["calls"].items():
    print(k, json.dumps(v)[:600])
for k, v in r["counts"]["starts"].items():
    print(k, json.dumps(v)[:420])
