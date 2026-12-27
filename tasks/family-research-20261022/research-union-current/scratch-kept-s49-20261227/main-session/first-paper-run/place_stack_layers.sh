#!/bin/bash
# Places the three layers a stack reads at a start (stack-lines, stack-calls, stack-closes) and their receipt of one research trade day
# BESIDE THE ROWS (the top of the trade day's daily files), with FILES.md brought up to date, as ONE new commit on its
# root-rows-<trade day> branch. Never trade day 2023-10-18 or 2023-10-16. Nothing is pushed here: the push is its own command, after
# this one ended well. argv: the trade day (yyyymmdd), the Markets commit whose root/stack_layers.py made the layers.
export GIT_OPTIONAL_LOCKS=0
set -eu
N="$1"; C="$2"
case "$N" in 20231002|20231003|20231017) ;; *) echo "refused: $N is not one of the three research trade days"; exit 2;; esac
D="${N:0:4}-${N:4:2}-${N:6:2}"
SRC=/home/user/out/stack-layers/$D
LOG=/home/user/out/stack-layers/check-$N.out
WT=/home/user/wt/place-sl-$N
HERE="$(cd "$(dirname "$0")" && pwd)"
R="$SRC/STACK-LAYERS-$N.json"
test -s "$R" && test "$(ls "$SRC" | wc -l)" = 4
# the receipt names the program's committed text; the check of this trade day ended green on these very files, after they were made
test "$(python3 -c "import json,sys; print(json.load(open(sys.argv[1]))['the_program']['sha256'])" "$R")" = "$(git -C /home/user/Markets show $C:root/stack_layers.py | sha256sum | cut -d' ' -f1)" || { echo "the receipt does not name the committed program"; exit 5; }
grep -q "^10 passed" "$LOG" && grep -q "^EXIT=0" "$LOG" || { echo "no green check of this trade day"; exit 6; }
test "$LOG" -nt "$R" || { echo "the check is older than the layers"; exit 6; }
for f in "$SRC"/*; do test "$(stat -c %s "$f")" -lt 95000000 || { echo "over 95 MB: $f"; exit 7; }; done
python3 - "$R" "$SRC" <<'PY'
import json, sys, hashlib
from pathlib import Path
r = json.load(open(sys.argv[1]))
for name, f in r["files"].items():
    b = (Path(sys.argv[2]) / name).read_bytes()
    assert hashlib.sha256(b).hexdigest() == f["sha256"] and len(b) == f["bytes"], name
print("the three files are the receipt's:", sorted(r["files"]))
PY
cd /home/user/planes.git
git fetch -q origin root-rows-$N
test "$(git rev-parse FETCH_HEAD)" = "$(git rev-parse root-rows-$N)" || { echo "the branch moved on the remote"; exit 3; }
test -z "$(git ls-tree --name-only root-rows-$N | grep -i '^stack-' || true)" || { echo "the layers are already on the branch"; exit 4; }
mkdir -p /home/user/wt
git worktree add -q --no-checkout "$WT" root-rows-$N
cd "$WT"
git sparse-checkout set --no-cone '/FILES.md' '/stack-*' '/STACK-LAYERS-*'
git checkout -q root-rows-$N
test -s FILES.md
cp "$SRC"/stack-lines-$N.parquet "$SRC"/stack-calls-$N.parquet "$SRC"/stack-closes-$N.parquet "$R" .
python3 "$HERE/files_md_stack_layers.py" "$N" "$C" "$R" FILES.md
! grep -q "@" FILES.md
git add --sparse FILES.md stack-lines-$N.parquet stack-calls-$N.parquet stack-closes-$N.parquet STACK-LAYERS-$N.json
git status --short
git commit -q -m "data(root-rows-$N): the three layers a stack reads at a start, beside the rows of trade day $D (stack-lines, stack-calls, stack-closes; every row placed at the time it is known; no run) [skip ci]

Made by root.stack_layers (Markets $C) from the placed join table, the fitting's two tables, the counts of the fitting and the gated
stored rows of this trade day: one row for every line a stack can be offered, placed at the line's origin, with what the walk reads of
it there; one row for every call of the two stored lines, placed at the call's tick; one row each time one of the ten ways out closes
a line, placed at the closing tick (no result, no quote; that a way out never closes is in no row). Their receipt holds every column's
source and the word for when it is known. The feed hands a row at the first tick at or after it, and only to a run that asks for these
layers. Their check, 10 tests, passed on these files before placing; the program, the made files on the stored rows and the known-at
entries were read by reviewer run 1070 before placing (nothing in the layers to mend). They were made afterwards from the whole trade
day's tables and are only placed at the time each row is known: no program makes them at the tick from the tape alone yet. Research
tables for a paper run; nothing ranked, pooled or costed; gross, provisional. FILES.md is brought up to date.

Co-Authored-By: Claude Fable 5.2 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_017eY1WSZAYd7FFKt9vMC25L"
echo "sig=$(git cat-file -p HEAD | grep -c '^gpgsig') parent=$(git rev-parse --short HEAD~1) head=$(git rev-parse --short HEAD)"
git diff --stat HEAD~1 HEAD | tail -8
