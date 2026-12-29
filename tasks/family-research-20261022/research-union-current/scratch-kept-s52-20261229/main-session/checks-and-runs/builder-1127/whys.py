import sys
from pathlib import Path
sys.path.insert(0, "/home/user/Markets")
from tools.decider import stack_trader as st
loaded = st.load_stacks("/home/user/markets-data/tasks/family-research-20261022/research-union-current/scratch-kept-s49-20261227/main-session/first-paper-run/first-paper-run-stacks.json")
starts = [why[:30] for why, _ in loaded]
files = [p for p in Path(sys.argv[1]).rglob("*") if p.is_file() and p.suffix in (".txt", ".log", ".json", ".jsonl", ".diff")]
hits = [(str(p), n) for p in files for n, x in enumerate(starts) if x in p.read_text(errors="replace")]
print(f"{len(starts)} beginnings searched in {len(files)} text outputs: {len(hits)} hits; files hit: {sorted({h[0] for h in hits})}; stacks hit (by number): {sorted({h[1] for h in hits})}")
raise SystemExit(1 if hits else 0)
