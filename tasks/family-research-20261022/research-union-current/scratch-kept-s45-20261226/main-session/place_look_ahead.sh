#!/bin/bash
# Places afterwards/look-ahead/ of one trade day as ONE new commit on its root-rows-<trade day> branch, made with `git commit`
# (signed) in a working tree that holds only that folder. Never trade day 2023-10-18. Nothing is pushed here: the push is its
# own command, after this one ended well.
export GIT_OPTIONAL_LOCKS=0
set -eu
N="$1"
case "$N" in 20231002|20231003|20231017) ;; *) echo "refused: $N is not one of the three research trade days"; exit 2;; esac
D="${N:0:4}-${N:4:2}-${N:6:2}"
SRC=/home/user/out/look-ahead/placing
WT=/home/user/wt/place-la-$N
cd /home/user/planes.git
git fetch -q origin root-rows-$N
test "$(git rev-parse FETCH_HEAD)" = "$(git rev-parse root-rows-$N)" || { echo "the branch moved on the remote: $(git rev-parse --short FETCH_HEAD) against $(git rev-parse --short root-rows-$N)"; exit 3; }
test -z "$(git ls-tree --name-only root-rows-$N afterwards/look-ahead/)" || { echo "afterwards/look-ahead/ is already on the branch"; exit 4; }
git worktree add -q --no-checkout "$WT" root-rows-$N
cd "$WT"
git sparse-checkout set --no-cone '/afterwards/look-ahead/'
git checkout -q root-rows-$N
mkdir -p afterwards/look-ahead
cp "$SRC/READ-FIRST.txt" "$SRC/$N/LOOK-AHEAD-$N.json" "$SRC/$N/research-look-ahead-moves-$N.parquet" "$SRC/$N/research-look-ahead-readings-$N.parquet" afterwards/look-ahead/
git add --sparse afterwards/look-ahead
git status --short
git commit -q -m "data(root-rows-$N): the natural gas look-ahead time, counted fresh, of trade day $D in afterwards/look-ahead/ (every move of price with where each reading stood before it and since when; every time a reading came over with what price did next and when; the counts at every distance beside their slid counts; entry N-24; Markets 9a114ad) [skip ci]

Co-Authored-By: Claude Fable 5.2 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_017eY1WQyB7zJ2tgwoxAVf2Y"
git show --stat --format='%h %G? %s' HEAD | cut -c1-200
git diff --stat HEAD~1 HEAD | tail -1
