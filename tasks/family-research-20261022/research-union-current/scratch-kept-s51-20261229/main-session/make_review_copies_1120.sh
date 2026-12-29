#!/bin/bash
# Fifty-first session: the byte copies reviewer run 1120 reads, every one made by `git show <commit>:<path>` (never from the working tree).
# usage: make_review_copies_1120.sh <tip>
export GIT_OPTIONAL_LOCKS=0
set -eu
TIP=$1; BASE=a186b1e; M=/home/user/Markets; R=/home/user/out/s51/review-1120
rm -rf $R; mkdir -p $R/tip $R/before $R/stored
git -C $M diff $BASE $TIP > $R/diff-$BASE-to-tip.diff
git -C $M diff --name-status $BASE $TIP > $R/files-changed.txt
# the package, its checks, the two programs and their checks, whole, at the tip and as they stood before
for path in $(git -C $M ls-tree -r --name-only $TIP root_real_time tests/root_real_time) tools/decider/real_time_feed.py tools/decider/real_time_compare.py \
            tests/agent_program/test_real_time_feed.py tests/agent_program/test_real_time_cut_tape.py; do
  mkdir -p $R/tip/$(dirname $path); git -C $M show $TIP:$path > $R/tip/$path
  if git -C $M cat-file -e $BASE:$path 2>/dev/null; then mkdir -p $R/before/$(dirname $path); git -C $M show $BASE:$path > $R/before/$path; fi
done
# the stored programs (unchanged by the widening and by the mends)
for path in $(git -C $M ls-tree -r --name-only $TIP root crypto_ng | grep '\.py$') tools/decider/stack_trader.py tools/decider/feed_rows.py tools/decider/stack_compare.py; do
  mkdir -p $R/stored/$(dirname $path); git -C $M show $TIP:$path > $R/stored/$path
done
git -C $M diff --stat 697d49e $TIP -- root crypto_ng tests/root tools/decider/stack_trader.py tools/decider/feed_rows.py tools/decider/stack_compare.py > $R/unchanged-since-697d49e.txt
git -C $M show $TIP:CLAUDE.md > /home/user/out/s51/his-standing-rules-at-the-mends-tip.md
{ echo "tip=$(git -C $M rev-parse $TIP) base=$BASE"
  echo "files changed: $(wc -l < $R/files-changed.txt); diff lines: $(wc -l < $R/diff-$BASE-to-tip.diff)"
  echo "tip files: $(find $R/tip -type f | wc -l); before files: $(find $R/before -type f | wc -l); stored files: $(find $R/stored -type f | wc -l)"
  echo "lines of git diff --stat 697d49e..tip over root/, crypto_ng/, tests/root/ and the three stored programs of tools/decider/ (0 = unchanged): $(wc -l < $R/unchanged-since-697d49e.txt)"; } > $R/README.txt
cat $R/README.txt; cat $R/files-changed.txt
wc -l $R/stored/root/swing_candidates.py $R/stored/root/crypto_ng_tick.py $R/stored/root/tape.py $R/stored/root/swing_lows.py $R/stored/tools/decider/stack_trader.py $R/tip/root_real_time/*.py $R/tip/tools/decider/*.py $R/tip/tests/agent_program/*.py
