#!/bin/bash
# Places afterwards/swing-trades/ of one trade day as ONE new commit on its root-rows-<trade day> branch, made with `git commit`
# (signed) in a working tree that holds only that folder. Never trade day 2023-10-18. Nothing is pushed here: the push is its
# own command, after this one ended well.
export GIT_OPTIONAL_LOCKS=0
set -eu
N="$1"
COMMIT="$2"
case "$N" in 20231002|20231003|20231017) ;; *) echo "refused: $N is not one of the three research trade days"; exit 2;; esac
D="${N:0:4}-${N:4:2}-${N:6:2}"
SRC=/home/user/out/swing-trades/placing
WT=/home/user/wt/place-st-$N
test -s "$SRC/READ-FIRST.txt" && test -s "$SRC/$N/SWING-TRADES-$N.json" && test -s "$SRC/$N/research-swing-trades-$N.parquet"
! grep -q "@COMMIT@" "$SRC/READ-FIRST.txt"
cd /home/user/planes.git
git fetch -q origin root-rows-$N
test "$(git rev-parse FETCH_HEAD)" = "$(git rev-parse root-rows-$N)" || { echo "the branch moved on the remote: $(git rev-parse --short FETCH_HEAD) against $(git rev-parse --short root-rows-$N)"; exit 3; }
test -z "$(git ls-tree --name-only root-rows-$N afterwards/swing-trades/)" || { echo "afterwards/swing-trades/ is already on the branch"; exit 4; }
git worktree add -q --no-checkout "$WT" root-rows-$N
cd "$WT"
git sparse-checkout set --no-cone '/afterwards/swing-trades/'
git checkout -q root-rows-$N
mkdir -p afterwards/swing-trades
cp "$SRC/READ-FIRST.txt" "$SRC/$N/SWING-TRADES-$N.json" "$SRC/$N/research-swing-trades-$N.parquet" afterwards/swing-trades/
git add --sparse afterwards/swing-trades
git status --short
git commit -q -m "data(root-rows-$N): the bigger swings, step 6, part 2, of trade day $D in afterwards/swing-trades/ (the join table: every distinct start on its own line with where each bail and each way out would first have closed it, read at ticks and at the settled quote, each an option; the record of the holds and the ride exit in the receipt; entry BS-07; Markets $COMMIT) [skip ci]

Co-Authored-By: Claude Fable 5.2 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_017eY1WQyB7zJ2tgwoxAVf2Y"
echo "sig=$(git cat-file -p HEAD | grep -c '^gpgsig') parent=$(git rev-parse --short HEAD~1) head=$(git rev-parse --short HEAD)"
git diff --stat HEAD~1 HEAD | tail -4
