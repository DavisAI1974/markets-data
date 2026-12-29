"""Searches files (gzip opened) for each of the 86 `why` texts of the file of stacks, WHOLE and by its first 30 characters, raw and as JSON writes them.
Prints counts only, never a text. usage: search_for_the_why_texts.py <file or folder> ..."""
import gzip, json, sys
from pathlib import Path
U = Path(__file__).resolve().parents[2]
whys = [s["why"] for s in json.loads((U / "scratch-kept-s49-20261227/main-session/first-paper-run/first-paper-run-stacks.json").read_text())]
assert len(whys) == 86
def forms(t): return {t, json.dumps(t)[1:-1], json.dumps(t, ensure_ascii=False)[1:-1], json.dumps(json.dumps(t)[1:-1])[1:-1]}
files = []
for a in sys.argv[1:]:
    p = Path(a); files += sorted(q for q in p.rglob("*") if q.is_file()) if p.is_dir() else [p]
tw = tb = 0
for f in files:
    b = f.read_bytes()
    if f.suffix == ".gz": b = gzip.decompress(b)
    s = b.decode("utf-8", "replace")
    w = sum(1 for t in whys if any(x in s for x in forms(t))); g = sum(1 for t in whys if any(x in s for x in forms(t[:30])))
    tw += w; tb += g
    if w or g: print(f"{f}: whole texts found {w}, beginnings found {g}")
print(f"files {len(files)}; whole texts found in all {tw}; beginnings found in all {tb}; shortest text {min(map(len, whys))} characters")
