#!/bin/bash
# Fifty-first session. Trade day 2023-10-02 alone, fetched by its branch's name, unpacked, and a wall of links to its row files and book pictures only.
export GIT_OPTIONAL_LOCKS=0
n=20231002; d=2023-10-02
cd /home/user/planes.git || exit 2
for i in 1 2 3 4; do git fetch -q origin root-rows-$n:refs/heads/root-rows-$n && break; sleep $((i*4)); done
echo "fetch $n rc=$? branch=$(git rev-parse --short root-rows-$n) $(date -u +%FT%TZ)"
mkdir -p /home/user/out/rows/$d && ln -sfn $d /home/user/out/rows/$n
git archive root-rows-$n | tar -x -C /home/user/out/rows/$d
echo "unpack $d rc=$? files=$(find /home/user/out/rows/$d -type f | wc -l) $(date -u +%FT%TZ)"
W=/home/user/out/s51/wall/$n; mkdir -p $W
for f in /home/user/out/rows/$n/rows-$n-part*.parquet /home/user/out/rows/$n/book-pictures-$n-part*.parquet; do ln -sfn $f $W/$(basename $f); done
echo "wall $n links=$(ls $W | wc -l) rows=$(ls $W | grep -c '^rows-') pictures=$(ls $W | grep -c '^book-pictures-')"
df -h /home/user | tail -1
