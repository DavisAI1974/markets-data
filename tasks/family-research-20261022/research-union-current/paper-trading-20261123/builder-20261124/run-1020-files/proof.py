"""Proof by the program (builder run 1010, changed by run 1020 for the moved columns): the module's ENTRIES with the proposed ones, known_at.resolve over every column of every
layer of the three research trade days' daily files (headers from planes.git, whose trees are proved equal to the unpacked files),
placing_entry over every layer, the module against the proposed JSON, and the packet's own PlaneLayer built for every parquet layer
the proposal places in the packet (no rule, decider or research run: stored files read)."""
import collections, json, os, subprocess, sys
sys.path.insert(0, "/home/user/wt/b1020")
from tools.kgraph import known_at as ka, signal_packet as sp

cat = json.load(open("/home/user/out/b1010/layers-3days.json"))
union = set()
for day, d in cat.items():
    ymd, root = day.replace("-", ""), "/home/user/out/rows/" + day.replace("-", "")
    tree = subprocess.run(["git", "--git-dir=/home/user/planes.git", "ls-tree", "-r", d["commit"]], capture_output=True, text=True, check=True).stdout.split("\n")
    blobs = {l.split("\t")[1]: l.split()[2] for l in tree if l}
    disk = sorted(os.path.relpath(os.path.join(r, f), root) for r, _, fl in os.walk(root) for f in fl)
    assert not [p for p in disk if p not in blobs], day
    print(day, "files on the branch not unpacked under out/rows (headers are read from planes.git)", len(set(blobs) - set(disk)))
    got = subprocess.run(["git", "hash-object", "--stdin-paths"], input="".join(f"{root}/{p}\n" for p in disk), capture_output=True, text=True, check=True).stdout.split()
    differ = [p for p, h in zip(disk, got) if h != blobs[p]]
    by, errors, n = collections.Counter(), [], 0
    for layer, x in d["layers"].items():
        union.add(layer)
        try:
            out = ka.resolve(layer, x["columns"])
            ka.placing_entry(layer)
        except ka.KnownAtError as e:
            errors.append(str(e)[:200])
            continue
        assert len(out) == len(x["columns"]) == len(set(x["columns"])), layer
        n += len(out)
        by.update(e["kind"] for e in out.values())
    print(day, "commit", d["commit"][:8], "files", len(disk), "differ from the branch", len(differ), "layers", len(d["layers"]), "columns placed once", n, "errors", len(errors), dict(by))
    for e in errors[:20]:
        print("  ", e)
print("layers in the module", len(ka.layers()), "layers of the three days", len(union), "same set", set(ka.layers()) == union)
all_lines = json.load(open("/home/user/out/b1020/KNOWN_AT_TABLE_38_20261129.json"))["changes"]
dated = [c for c in all_lines if c["date"] == "2026-12-25"]
doc = [c for c in dated if c["replaces"] == "nothing: the layer had no entry"]
part = [c for c in dated if c not in doc]
said = collections.defaultdict(list)
for c in doc:
    said[c["layer"]].append("afterwards" if c["placed"].startswith("afterwards") else "packet")
bad = [l for l in said if sorted(said[l]) != sorted("afterwards" if e["kind"] == "afterwards" else "packet" for e in ka.entries_of(l))]
print("added lines", len(doc), "layers", len(said), "module and file disagree on", bad, "| replacing lines", len(part))
for c in part:
    head = "packet" if c["placed"].startswith("packet") else c["placed"].split(":")[0].replace("afterwards layer", "afterwards")
    names = c["columns"].split(" columns ", 1)[1].split(", ")
    hit = [e for e in ka.entries_of(c["layer"]) if e["columns"] != "ALL" and tuple(e["columns"].get("names", ())) == tuple(names)]
    print("  ", c["layer"], head, len(names), "entry kind", [e["kind"] for e in hit])
for day, d in cat.items():
    moved = [(l, k["price_step"]["kind"]) for l, x in d["layers"].items() if l.startswith("research-cases") and "price_step" in x["columns"]
             for k in [ka.resolve(l, x["columns"])]]
    print(day, "price_step by layer", moved)
    print(day, "columns out", {l: ka.split(l, x["columns"])["out"] for l, x in d["layers"].items() if ka.split(l, x["columns"])["out"]})
src = sp.PlaneSource("/home/user/planes.git")
for day in ("2023-10-02", "2023-10-03", "2023-10-17"):
    commit, groups, _ = sp.plane_catalog(src, day)
    for layer in sorted(set(said) | {c["layer"] for c in part}):
        if ka.placing_entry(layer) is None or layer not in groups:
            continue
        lay = sp.plane_layer(src, commit, layer, groups[layer])
        if lay is None:
            print(" ", day, layer, "in-packet entry on a file the packet does not read (not parquet)")
            continue
        print(" ", day, layer, "PlaneLayer rows", lay.n, "packet columns", len(lay.columns), "afterwards", len(lay.columns_afterwards),
              "no-time rows", lay.no_time_rows, "excluded rows", lay.excluded_rows)
        sp._PLANES.clear()
