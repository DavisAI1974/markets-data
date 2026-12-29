#!/bin/bash
# Fifty-second session. The walls of the two build days: links to each trade day's row files and book picture files only.
export GIT_OPTIONAL_LOCKS=0
for n in 20231003 20231017; do
  W=/home/user/out/s52/wall/$n; mkdir -p $W
  for f in /home/user/out/rows/$n/rows-$n-part*.parquet /home/user/out/rows/$n/book-pictures-$n-part*.parquet; do ln -sfn $f $W/$(basename $f); done
  echo "wall $n links=$(ls $W | wc -l) rows=$(ls $W | grep -c '^rows-') pictures=$(ls $W | grep -c '^book-pictures-')"
done
