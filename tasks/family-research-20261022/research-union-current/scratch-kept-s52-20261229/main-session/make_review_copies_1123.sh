#!/bin/bash
# Fifty-second session: the byte copies reviewer run 1123 reads, every one made by `git show <commit>:<path>` (never from the working tree).
# usage: make_review_copies_1123.sh <tip>
export GIT_OPTIONAL_LOCKS=0
set -eu
TIP=$1; BASE=87dca37; M=/home/user/Markets; R=/home/user/out/s52/review-1123
rm -rf $R; mkdir -p $R/tip $R/stored
git -C $M diff $BASE $TIP > $R/diff-$BASE-to-tip.diff
git -C $M diff --name-status $BASE $TIP > $R/files-changed.txt
# what the builder wrote, whole, at its tip
for path in $(cut -f2 $R/files-changed.txt); do mkdir -p $R/tip/$(dirname $path); git -C $M show $TIP:$path > $R/tip/$path; done
# the stored programs the new files stand on (unchanged by the build: files-changed.txt shows it)
for path in $(git -C $M ls-tree -r --name-only $TIP root crypto_ng root_real_time | grep '\.py$') tools/decider/stack_trader.py tools/decider/real_time_feed.py \
            tools/decider/real_time_compare.py tools/decider/feed_rows.py tools/decider/stack_compare.py tests/agent_program/test_real_time_cut_tape.py tests/agent_program/test_real_time_feed.py; do
  mkdir -p $R/stored/$(dirname $path); git -C $M show $TIP:$path > $R/stored/$path
done
git -C $M show $TIP:CLAUDE.md > $R/his-standing-rules-at-the-tip.md
{ echo "tip=$(git -C $M rev-parse $TIP) base=$BASE"
  echo "files changed: $(wc -l < $R/files-changed.txt); diff lines: $(wc -l < $R/diff-$BASE-to-tip.diff)"
  echo "tip files: $(find $R/tip -type f | wc -l); stored files: $(find $R/stored -type f | wc -l)"
  echo "sha256 of stored/tools/decider/stack_trader.py: $(sha256sum $R/stored/tools/decider/stack_trader.py | cut -d' ' -f1)"; } > $R/README.txt
cat $R/README.txt; cat $R/files-changed.txt
wc -l $R/tip/tools/decider/*.py $R/tip/tests/agent_program/*.py $R/stored/tools/decider/*.py $R/stored/root/fitting_walk.py
