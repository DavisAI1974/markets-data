export GIT_OPTIONAL_LOCKS=0 PYTHONDONTWRITEBYTECODE=1
cd /home/user/Markets
T=/home/user/out/test-20231002; O=$T/out
GO=/home/user/markets-data/paper-trading/go/go-20261227-test-of-the-real-time-root-the-book-alone-and-the-calculations-blind.json
for mode in the-book-alone facts-only; do
  if [ $mode = facts-only ]; then out=$O/facts; else out=$O/book; fi
  log=$O/run-$mode.txt
  flock /home/user/tmp-pytest/heavy.lock /home/user/out/bin/peak python3 -m tools.decider.real_time_feed --rows $T/wall --trade-day 2023-10-02 --from-ns 1696197600000000000 --to-ns 1696280400000000000 --expect-rows 819783 --mode $mode --out $out --go $GO --platform /home/user/paper-trading-platform > $log 2>&1
  echo "EXIT=$? $(date -u +%FT%TZ)" >> $log
done
log=$O/compare.txt
flock /home/user/tmp-pytest/heavy.lock /home/user/out/bin/peak python3 -m tools.decider.real_time_compare --run $O/facts --stored $T/stored --out $O/compare > $log 2>&1
echo "EXIT=$? $(date -u +%FT%TZ)" >> $log
