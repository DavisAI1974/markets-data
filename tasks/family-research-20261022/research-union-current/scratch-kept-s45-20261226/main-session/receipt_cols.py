import json, sys
d = json.load(open(sys.argv[1]))
print({k: (v if not isinstance(v, (dict, list)) else type(v).__name__) for k, v in d.items() if k not in ("columns",)}.__repr__()[:900])
for c in d["columns"]:
    print("-", c["name"], "|", c["what"][:230], "| KNOWN:", c["known"][:60])
