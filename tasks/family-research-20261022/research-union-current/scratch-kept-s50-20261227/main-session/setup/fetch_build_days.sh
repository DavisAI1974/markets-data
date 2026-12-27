#!/bin/bash
# Fiftieth session: the daily files of the two BUILD trade days, each fetched by its branch's name and unpacked. Trade day 2023-10-02 is not fetched (the test day, unseen by the build); 2023-10-18 and 2023-10-16 never.
export GIT_OPTIONAL_LOCKS=0
set -u
cd /home/user/planes.git || exit 1
for d in 2023-10-03 2023-10-17; do
  n=${d//-/}
  git fetch -q origin root-rows-$n:refs/heads/root-rows-$n 2>&1
  echo "fetch $n rc=$? branch=$(git rev-parse --short root-rows-$n 2>/dev/null) $(date -u +%FT%TZ)"
  mkdir -p /home/user/out/rows/$d && ln -sfn $d /home/user/out/rows/$n
  git archive root-rows-$n | tar -x -C /home/user/out/rows/$d
  echo "unpack $d rc=$? files=$(find /home/user/out/rows/$d -type f | wc -l) $(date -u +%FT%TZ)"
done
df -h /home/user | tail -1
echo "EXIT=0 $(date -u +%FT%TZ)"
