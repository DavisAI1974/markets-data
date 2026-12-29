#!/bin/bash
# Fifty-first session: the byte copies reviewer run 1115 reads, every one made by `git show <commit>:<path>` (never from the working tree; auditor run 1118).
# usage: make_review_copies.sh <tip>
export GIT_OPTIONAL_LOCKS=0
set -eu
TIP=$1; BASE=4c37c5e; M=/home/user/Markets; R=/home/user/out/s51/review-1115
rm -rf $R; mkdir -p $R/tip $R/before $R/stored
git -C $M diff $BASE $TIP > $R/diff-$BASE-to-tip.diff
git -C $M diff --name-status $BASE $TIP > $R/files-changed.txt
while read -r status path; do
  mkdir -p $R/tip/$(dirname $path); git -C $M show $TIP:$path > $R/tip/$path
  if [ "$status" != A ]; then mkdir -p $R/before/$(dirname $path); git -C $M show $BASE:$path > $R/before/$path; fi
done < $R/files-changed.txt
# the package whole at the tip, unchanged files too
for path in $(git -C $M ls-tree -r --name-only $TIP root_real_time tests/root_real_time); do
  mkdir -p $R/tip/$(dirname $path); git -C $M show $TIP:$path > $R/tip/$path
done
for path in $(git -C $M ls-tree -r --name-only $TIP root crypto_ng | grep '\.py$') tools/decider/stack_trader.py tools/decider/feed_rows.py tools/decider/stack_compare.py tools/decider/stack_layers.py; do
  git -C $M cat-file -e $TIP:$path 2>/dev/null || continue
  mkdir -p $R/stored/$(dirname $path); git -C $M show $TIP:$path > $R/stored/$path
done
git -C $M diff --stat 697d49e $TIP -- root crypto_ng tests/root tools/decider/stack_trader.py tools/decider/feed_rows.py tools/decider/stack_compare.py > $R/unchanged-since-697d49e.txt
echo "tip=$(git -C $M rev-parse $TIP)" > $R/README.txt
echo "files changed $BASE..tip: $(wc -l < $R/files-changed.txt); diff lines: $(wc -l < $R/diff-$BASE-to-tip.diff); tip files: $(find $R/tip -type f | wc -l); before files: $(find $R/before -type f | wc -l); stored files: $(find $R/stored -type f | wc -l); lines of git diff --stat 697d49e..tip over root/, crypto_ng/, tests/root/ and the three stored programs of tools/decider/ (0 = unchanged): $(wc -l < $R/unchanged-since-697d49e.txt)" >> $R/README.txt
cat $R/README.txt; cat $R/files-changed.txt; wc -l $R/tip/root_real_time/*.py $R/tip/tools/decider/*.py | tail -20
# CLAUDE.md is in the diff; a file of that name in a folder attaches itself to every Read under it, so it is not left in the copies (its text at the tip: /home/user/out/s51/CLAUDE-at-aef7d72.md)
rm -f $R/tip/CLAUDE.md $R/before/CLAUDE.md
