#!/bin/bash
# The whole suite, file by file, one process at a time (ticket 44). $1: the lane's name; $2: the lock command prefix; the files are read from stdin.
# Each file: its exit code, its seconds, its peak memory and pytest's last line; the tail of a file that did not exit 0 is kept beside the summary.
cd /home/user/Markets || exit 1
OUT=/home/user/out/suite-s40; S=$OUT/SUMMARY-$1.txt
echo "Markets $(git rev-parse --short HEAD); markets-data $(git -C /home/user/markets-data rev-parse --short HEAD) at the start; lane $1; started $(date -u +%FT%TZ)" > $S
while read f; do
  n=$(basename $f .py); t0=$(date +%s)
  $2 env MARKETS_DATA=/home/user/markets-data MARKETS_PLANES_GIT=/home/user/planes.git timeout 2400 /home/user/out/bin/peak python3 -m pytest $f -q -rs -p no:cacheprovider --basetemp=/home/user/tmp-pytest/suite-s40-$1 > $OUT/$n.out 2>&1
  code=$?; t1=$(date +%s)
  last=$(grep -v '^PEAK' $OUT/$n.out | grep -E 'passed|failed|error|skipped|no tests' | tail -1)
  pk=$(grep '^PEAK' $OUT/$n.out | tail -1 | sed 's/.*peak resident memory \([0-9]* MB\).*/\1/')
  echo "$n | exit $code | $((t1-t0)) s | peak $pk | $last" >> $S
  if [ $code -ne 0 ]; then tail -60 $OUT/$n.out > $OUT/$n.tail.txt; fi
  rm -rf /home/user/tmp-pytest/suite-s40-$1
done
echo "ended $(date -u +%FT%TZ)" >> $S; echo ALLDONE >> $S
