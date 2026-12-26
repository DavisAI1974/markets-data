#!/bin/bash
export GIT_OPTIONAL_LOCKS=0
cd /home/user/out/rows || exit 1
for d in 2023-10-02 2023-10-03 2023-10-17; do
  n=${d//-/}
  mkdir -p $d && ln -sfn $d $n
  git -C /home/user/planes.git archive root-rows-$n | tar -x -C /home/user/out/rows/$d
  echo "unpack $d rc=$? files=$(find $d -type f | wc -l)"
done
df -h /home/user | tail -1
