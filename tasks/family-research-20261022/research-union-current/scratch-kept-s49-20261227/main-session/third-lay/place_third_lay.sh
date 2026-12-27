#!/bin/bash
# Places the third lay of the walk of one research trade day (the files root.fitting_walk wrote for it, their receipt) beside the earlier lays in
# afterwards/swing-fitting/, with READ-FIRST.txt brought up to date, as ONE new commit on its root-rows-<trade day> branch. Never trade day 2023-10-18.
# Nothing is pushed here: the push is its own command, after this one ended well. argv: the trade day (yyyymmdd), the Markets commit, the READ-FIRST to place.
export GIT_OPTIONAL_LOCKS=0
set -eu
N="$1"; C="$2"; RF="$3"
case "$N" in 20231002|20231003|20231017) ;; *) echo "refused: $N is not one of the three research trade days"; exit 2;; esac
D="${N:0:4}-${N:4:2}-${N:6:2}"
SRC=/home/user/out/s49/third-lay-$N
WT=/home/user/wt/place-tl-$N
test -s "$RF" && test -s "$SRC/FITTING-WALK-third-lay-$N.json"
! grep -q "@" "$RF"
test "$(python3 -c "import json,sys; print(json.load(open(sys.argv[1]))['the_program']['sha256'])" "$SRC/FITTING-WALK-third-lay-$N.json")" = "$(git -C /home/user/Markets show $C:root/fitting_walk.py | sha256sum | cut -d' ' -f1)" || { echo "the receipt does not name the committed program"; exit 5; }
test "$(ls "$SRC" | wc -l)" = 3
for f in "$SRC"/*; do test "$(stat -c %s "$f")" -lt 95000000 || { echo "over 95 MB: $f"; exit 7; }; done
cd /home/user/planes.git
git fetch -q origin root-rows-$N
test "$(git rev-parse FETCH_HEAD)" = "$(git rev-parse root-rows-$N)" || { echo "the branch moved on the remote"; exit 3; }
test -z "$(git ls-tree --name-only root-rows-$N afterwards/swing-fitting/ | grep third-lay || true)" || { echo "the third lay is already on the branch"; exit 4; }
mkdir -p /home/user/wt
git worktree add -q --no-checkout "$WT" root-rows-$N
cd "$WT"
git sparse-checkout set --no-cone '/afterwards/swing-fitting/'
git checkout -q root-rows-$N
test -s afterwards/swing-fitting/research-fitting-walk-stacks-second-lay-$N.parquet
cp "$SRC"/* afterwards/swing-fitting/
cp "$RF" afterwards/swing-fitting/READ-FIRST.txt
git add --sparse afterwards/swing-fitting
git status --short
git commit -q -m "data(root-rows-$N): the third lay of the walk of the fitting of trade day $D in afterwards/swing-fitting/ (18,225 stacks walked one trade at a time; research tables, no run) [skip ci]

One line for every stack walked and one for every trade it takes, with their receipt, made by root.fitting_walk (Markets $C) from its file of
stacks, the placed join table, the fitting's two tables and the gated stored rows of this trade day. The stacks were said in words in the
tenth note of the fitting's page before they were walked: the next big flip against the trade joined to the way out, big measured by each
standing; our starts added to the architect's flips; and, on nineteen bases, one more layer, each alone (every member a layer can read at the
origin, every named reading of the last flip, a big push at every standing and tenth, his other layers, the rule prove). Chosen after the
first and the second lays' sums were seen, and a search of about 900 layers a base: a stack of it far from its base or from zero has been
fitted. A trade day's sum is a stack's record, never a gate; two readings of a trade, neither named its result; every sum over the closed
trades and with the open trade's mark; nothing ranked, pooled or costed; gross, provisional. READ-FIRST.txt is brought up to date.

Co-Authored-By: Claude Fable 5.2 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_017eY1WSZAYd7FFKt9vMC25L"
echo "sig=$(git cat-file -p HEAD | grep -c '^gpgsig') parent=$(git rev-parse --short HEAD~1) head=$(git rev-parse --short HEAD)"
git diff --stat HEAD~1 HEAD | tail -8
