#!/bin/bash
# The third lay of the walk, one trade day after another under both locks (the program as it stands, Markets 4e9eb27). Outputs kept beside.
export GIT_OPTIONAL_LOCKS=0
M=/home/user/markets-data/tasks/family-research-20261022/research-union-current/scratch-kept-s49-20261227/main-session/third-lay
cd /home/user/Markets
for d in 2023-10-02 2023-10-03 2023-10-17; do
  n=${d//-/}
  mkdir -p /home/user/out/s49/third-lay-$n
  flock /home/user/tmp-pytest/heavy.lock flock /home/user/tmp-pytest/research.lock /home/user/out/bin/peak python3 -m root.fitting_walk $d --rows /home/user/out/rows/$d --out /home/user/out/s49/third-lay-$n --name third-lay --stacks $M/third-lay-stacks.json > $M/walk-third-lay-$n.txt 2>&1
  echo "EXIT=$? $(date -u +%FT%TZ)" >> $M/walk-third-lay-$n.txt
done
