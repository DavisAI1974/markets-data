"""What the three stored stack layers of a build day hold that the real-time ROOT does not make (columns, kinds, ways): names and counts of rows only."""
import collections, json, sys
import pyarrow.parquet as pq
day = sys.argv[1]; n = day.replace("-", "")
S = f"/home/user/out/rows/{day}"; R = f"/home/user/markets-data/tasks/family-research-20261022/research-union-current/scratch-kept-s50-20261227/main-session/checks-and-runs/builder-1101/facts-{n}"
out = {}
for layer in ("stack-lines", "stack-calls", "stack-closes"):
    s = pq.read_schema(f"{S}/{layer}-{n}.parquet").names
    r = pq.read_schema(f"{R}/real-time-{layer}-{n}.parquet").names
    out[layer] = dict(stored=len(s), made=[c for c in r if c in s], made_only=[c for c in r if c not in s], not_made=[c for c in s if c not in r])
L = pq.read_table(f"{S}/stack-lines-{n}.parquet", columns=["table", "kind", "apart"]).to_pydict()
out["lines by table and kind"] = dict(sorted(collections.Counter(f"{t} | {k}" for t, k in zip(L["table"], L["kind"])).items()))
out["lines not apart by table and kind"] = dict(sorted(collections.Counter(f"{t} | {k}" for t, k, a in zip(L["table"], L["kind"], L["apart"]) if not a).items()))
C = pq.read_table(f"{S}/stack-closes-{n}.parquet", columns=["table", "way"]).to_pydict()
out["closes by table and way"] = dict(sorted(collections.Counter(f"{t} | {w}" for t, w in zip(C["table"], C["way"])).items()))
K = pq.read_table(f"{S}/stack-calls-{n}.parquet", columns=["line", "way", "is_a_flip"]).to_pydict()
out["calls by line, way, flip"] = dict(sorted(collections.Counter(f"{l} | {w} | {f}" for l, w, f in zip(K["line"], K["way"], K["is_a_flip"])).items()))
json.dump(out, open(f"inventory-{n}.json", "w"), indent=1)
for layer in ("stack-lines", "stack-calls", "stack-closes"):
    o = out[layer]; print(layer, "stored", o["stored"], "made", len(o["made"]), "made only", o["made_only"], "not made", len(o["not_made"]))
nm = out["stack-lines"]["not_made"]; print("lines not made, not m__:", [c for c in nm if not c.startswith("m__")])
fam = collections.Counter(c.split("__")[1].rsplit("_", 1)[0] if c.count("__") == 1 else c.split("__")[1] for c in nm if c.startswith("m__"))
print("member families (name without its last word):", len(fam)); print(json.dumps(dict(fam.most_common()))[:6000])
print("calls not made:", out["stack-calls"]["not_made"])
for k in ("lines by table and kind", "lines not apart by table and kind", "closes by table and way", "calls by line, way, flip"): print(k, json.dumps(out[k]))
