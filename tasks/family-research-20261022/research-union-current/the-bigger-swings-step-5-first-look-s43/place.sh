#!/bin/bash
# Places afterwards/swing-bails/ on each research trade day's daily files: one new signed commit a branch, pushed by name without force.
set -euo pipefail
export GIT_OPTIONAL_LOCKS=0
COMMIT=$1
for d in 20231002 20231003 20231017; do
  w=/home/user/wt/rows-$d
  git -C /home/user/planes.git worktree add -q --no-checkout $w root-rows-$d
  git -C $w sparse-checkout set --no-cone '/afterwards/swing-bails/'
  git -C $w checkout -q root-rows-$d
  mkdir -p $w/afterwards/swing-bails
  cp /home/user/out/main-s43/bails/$d/research-swing-bails-$d.parquet /home/user/out/main-s43/bails/$d/SWING-BAILS-$d.json $w/afterwards/swing-bails/
  cp /home/user/out/main-s43/place/READ-FIRST.txt $w/afterwards/swing-bails/READ-FIRST.txt
  git -C $w add --sparse afterwards/swing-bails
  git -C $w commit -q -m "data(root-rows-$d): the bigger swings, step 5, of trade day ${d:0:4}-${d:4:2}-${d:6:2} in afterwards/swing-bails/ (where each of the three bails would have closed every candidate's trade, what stood there and what came; Markets $COMMIT) [skip ci]

Co-Authored-By: Claude Fable 5.2 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_017eY1WSJPnegHWfLxSZZYKV"
  echo "$d $(git -C $w log --oneline -1 | cut -c1-60) files $(git -C $w ls-tree -r --name-only HEAD | wc -l) added $(git -C $w diff --stat HEAD~1 HEAD | tail -1)"
  git -C $w push -q origin root-rows-$d
  echo "$d pushed rc=$?"
done
