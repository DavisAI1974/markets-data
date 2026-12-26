#!/bin/bash
# Places the counts of the fitting of one research trade day (the files root.fitting_counts wrote, their receipt) beside the two
# tables in afterwards/swing-fitting/, with READ-FIRST.txt brought up to date, as ONE new commit on its root-rows-<trade day>
# branch. Never trade day 2023-10-18. Nothing is pushed here: the push is its own command, after this one ended well.
# argv: the trade day (yyyymmdd), the Markets commit whose root/fitting_counts.py made the counts, the READ-FIRST to place.
export GIT_OPTIONAL_LOCKS=0
set -eu
N="$1"; C="$2"; RF="$3"
case "$N" in 20231002|20231003|20231017) ;; *) echo "refused: $N is not one of the three research trade days"; exit 2;; esac
D="${N:0:4}-${N:4:2}-${N:6:2}"
SRC=/home/user/out/s47/counts/$N
WT=/home/user/wt/place-fc-$N
test -s "$RF" && test -s "$SRC/FITTING-COUNTS-$N.json"
! grep -q "@" "$RF"
# the receipt names the program's committed text, and the check of this trade day ended green on these very files
test "$(python3 -c "import json,sys; print(json.load(open(sys.argv[1]))['the_program']['sha256'])" "$SRC/FITTING-COUNTS-$N.json")" = "$(git -C /home/user/Markets show $C:root/fitting_counts.py | sha256sum | cut -d' ' -f1)" || { echo "the receipt does not name the committed program"; exit 5; }
grep -q "^6 passed" /home/user/out/s47/logs/check-counts-$N.txt && grep -q "^EXIT=0" /home/user/out/s47/logs/check-counts-$N.txt || { echo "no green check of this trade day"; exit 6; }
test /home/user/out/s47/logs/check-counts-$N.txt -nt "$SRC/FITTING-COUNTS-$N.json" || { echo "the check is older than the counts"; exit 6; }
for f in "$SRC"/*; do test "$(stat -c %s "$f")" -lt 95000000 || { echo "over 95 MB: $f"; exit 7; }; done
cd /home/user/planes.git
git fetch -q origin root-rows-$N
test "$(git rev-parse FETCH_HEAD)" = "$(git rev-parse root-rows-$N)" || { echo "the branch moved on the remote"; exit 3; }
test -z "$(git ls-tree --name-only root-rows-$N afterwards/swing-fitting/ | grep fitting-counts || true)" || { echo "counts are already on the branch"; exit 4; }
git worktree add -q --no-checkout "$WT" root-rows-$N
cd "$WT"
git sparse-checkout set --no-cone '/afterwards/swing-fitting/'
git checkout -q root-rows-$N
test -s afterwards/swing-fitting/research-fitting-starts-$N.parquet
cp "$SRC"/* afterwards/swing-fitting/
cp "$RF" afterwards/swing-fitting/READ-FIRST.txt
git add --sparse afterwards/swing-fitting
git status --short
git commit -q -m "data(root-rows-$N): the counts of the fitting of trade day $D in afterwards/swing-fitting/ (every member laid in groups, each group counted under each way out, with the slid counts; research tables, no run) [skip ci]

The groups, the first lays (A: every member alone; B: each stack's sets of two; C: each stack's claim sets), the profile of every set of a stack
and their receipt, made by root.fitting_counts (Markets $C) from the placed join table and the fitting's two tables of this trade day; its check,
6 tests by a second method, passed on these files before placing. The six musts of reviewer run 1058 are mended in it and the mends were read by
reviewer run 1060. A count is a piece's record, never a gate; nothing ranked, pooled or costed; gross, provisional, each trade day its own.
READ-FIRST.txt is brought up to date: what the files are, how a row is read, and where the side beside the slid counts is not read.

Co-Authored-By: Claude Fable 5.2 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_017eY1WRJB88PCBu2WVzhVF7"
echo "sig=$(git cat-file -p HEAD | grep -c '^gpgsig') parent=$(git rev-parse --short HEAD~1) head=$(git rev-parse --short HEAD)"
git diff --stat HEAD~1 HEAD | tail -16
