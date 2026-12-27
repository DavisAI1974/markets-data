#!/bin/bash
# The second lay of the walk, one trade day after another under the heavy lock (the program as it stands, Markets 4e9eb27). Outputs kept beside.
export GIT_OPTIONAL_LOCKS=0
M=/home/user/markets-data/tasks/family-research-20261022/research-union-current/scratch-kept-s48-20261226/main-session/second-lay
cd /home/user/Markets
for d in 2023-10-02 2023-10-03 2023-10-17; do
  n=${d//-/}
  mkdir -p /home/user/out/s48/second-lay-$n
  flock /home/user/tmp-pytest/heavy.lock flock /home/user/tmp-pytest/research.lock /home/user/out/bin/peak python3 -m root.fitting_walk $d --rows /home/user/out/rows/$d --out /home/user/out/s48/second-lay-$n --name second-lay --stacks $M/second-lay-stacks.json > $M/walk-second-lay-$n.txt 2>&1
  echo "EXIT=$? $(date -u +%FT%TZ)" >> $M/walk-second-lay-$n.txt
done
