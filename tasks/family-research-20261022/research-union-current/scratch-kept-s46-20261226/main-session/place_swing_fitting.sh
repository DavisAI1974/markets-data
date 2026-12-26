#!/bin/bash
# Places afterwards/swing-fitting/ (the fitting's two tables, their receipt and READ-FIRST) of one trade day as ONE new commit on
# its root-rows-<trade day> branch, made with `git commit` in a working tree that holds only that folder. Never trade day
# 2023-10-18. Nothing is pushed here: the push is its own command, after this one ended well.
export GIT_OPTIONAL_LOCKS=0
set -eu
N="$1"
case "$N" in 20231002|20231003|20231017) ;; *) echo "refused: $N is not one of the three research trade days"; exit 2;; esac
D="${N:0:4}-${N:4:2}-${N:6:2}"
SRC=/home/user/out/s46/fitting/$N
RF=/home/user/out/s46/placing/READ-FIRST.txt
WT=/home/user/wt/place-sf-$N
test -s "$RF" && test -s "$SRC/FITTING-$N.json" && test -s "$SRC/research-fitting-calls-$N.parquet" && test -s "$SRC/research-fitting-starts-$N.parquet"
! grep -q "@" "$RF"
# the receipt names the program's committed text
test "$(python3 -c "import json,sys; print(json.load(open(sys.argv[1]))['the_program']['sha256'])" "$SRC/FITTING-$N.json")" = "$(git -C /home/user/Markets show 558ff91:root/swing_fitting.py | sha256sum | cut -d' ' -f1)" || { echo "the receipt does not name the committed program"; exit 5; }
cd /home/user/planes.git
git fetch -q origin root-rows-$N
test "$(git rev-parse FETCH_HEAD)" = "$(git rev-parse root-rows-$N)" || { echo "the branch moved on the remote"; exit 3; }
test -z "$(git ls-tree --name-only root-rows-$N afterwards/swing-fitting/)" || { echo "afterwards/swing-fitting/ is already on the branch"; exit 4; }
git worktree add -q --no-checkout "$WT" root-rows-$N
cd "$WT"
git sparse-checkout set --no-cone '/afterwards/swing-fitting/'
git checkout -q root-rows-$N
mkdir -p afterwards/swing-fitting
cp "$RF" "$SRC/FITTING-$N.json" "$SRC/research-fitting-calls-$N.parquet" "$SRC/research-fitting-starts-$N.parquet" afterwards/swing-fitting/
git add --sparse afterwards/swing-fitting
git status --short
git commit -q -m "data(root-rows-$N): the bigger swings, the fitting, of trade day $D in afterwards/swing-fitting/ (the calls of the two stored lines, and the pieces laid as layers beside every start of the join table; research tables, no run) [skip ci]

Two tables and their receipt, made by root.swing_fitting (Markets 558ff91) from the placed files of this trade day and checked by 12 recounts by a
second method before placing; read by reviewer runs 1057 and 1058. Every column's meaning and when it is known is in the receipt. The counts of
the fitting are not here yet: they are made again after six things are mended in their program. Gross, provisional, each trade day its own;
nothing ranked. READ-FIRST.txt says what the files are and how they are read.

Co-Authored-By: Claude Fable 5.2 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_017eY1WQxtFWvPpJ9vpPLqec"
echo "sig=$(git cat-file -p HEAD | grep -c '^gpgsig') parent=$(git rev-parse --short HEAD~1) head=$(git rev-parse --short HEAD)"
git diff --stat HEAD~1 HEAD | tail -5
