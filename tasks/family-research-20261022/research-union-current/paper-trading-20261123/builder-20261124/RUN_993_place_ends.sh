#!/bin/bash
# Places builder 993's reviewed outputs on the daily files: one new commit on each root-rows-<trade day> branch of /home/user/planes.git.
# usage: place_ends.sh <dry|write> <Markets commit of the program> <READ-FIRST file>
set -euo pipefail
MODE=$1; CODE=$2; RF=$3
G=/home/user/planes.git; E=/home/user/out/ends; DEST=afterwards/ends-20261225
for DAY in 20231002 20231003 20231017; do
  BR=root-rows-$DAY
  export GIT_DIR=$G GIT_INDEX_FILE=/home/user/out/main-s40/index-$DAY
  rm -f $GIT_INDEX_FILE
  git read-tree refs/heads/$BR
  n=0
  add() { local src=$1 dst=$2; local h; h=$(git hash-object -w "$src"); git update-index --add --cacheinfo 100644,$h,"$dst"; n=$((n+1)); }
  add "$RF" $DEST/READ-FIRST.txt
  for f in $E/starts/*; do b=$(basename $f); case "$b" in *-20231002.*|*-20231003.*|*-20231017.*) case "$b" in *-$DAY.*) add $f $DEST/starts/$b;; esac;; *) add $f $DEST/starts/$b;; esac; done
  for d in tables guard; do for f in $E/$d/*; do add $f $DEST/all-three-trade-days/$d/$(basename $f); done; done
  add $E/e1-two-readings.csv $DEST/all-three-trade-days/e1-two-readings.csv
  add $E/outputs-after-the-mend.sha256 $DEST/all-three-trade-days/outputs-after-the-mend.sha256
  TREE=$(git write-tree)
  echo "$BR: $n files; tree $TREE; under $DEST: $(git ls-tree -r --name-only $TREE -- $DEST/ | wc -l) files, $(git ls-tree -r -l $TREE -- $DEST/ | awk '{s+=$4} END {print s}') bytes; day 2023-10-18 named in paths: $(git ls-tree -r --name-only $TREE -- $DEST/ | grep -c 20231018 || true)"
  if [ "$MODE" = write ]; then
    C=$(git commit-tree $TREE -p refs/heads/$BR -m "data(root-rows-$DAY): N-20, every kind of start to ends the data gives (the starts of trade day ${DAY:0:4}-${DAY:4:2}-${DAY:6:2}; the tables and guard files of the three research trade days) placed in afterwards/ends-20261225/ (made from Markets $CODE; read by reviewer 1002, whose own count from the stored rows differs in no cell) [skip ci]

Co-Authored-By: Claude Fable 5.2 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_017eY1WPWdR2YNJdoTKdkycA")
    git update-ref refs/heads/$BR $C $(git rev-parse refs/heads/$BR)
    echo "$BR: commit $C"
  fi
  rm -f $GIT_INDEX_FILE
done
