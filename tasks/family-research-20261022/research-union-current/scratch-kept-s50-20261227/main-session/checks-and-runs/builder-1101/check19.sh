export GIT_OPTIONAL_LOCKS=0 PYTHONDONTWRITEBYTECODE=1
cd /home/user/Markets
O=/home/user/out/r1101/outputs
for pair in "2023-10-03 878671" "2023-10-17 845246"; do
  set -- $pair; d=$1; n=${d//-/}; rows=$2
  read from to <<< "$(/home/user/out/bin/peak python3 -c 'import sys; from root.calendar import parse_trade_day, trade_day_bounds; print(*trade_day_bounds(parse_trade_day(sys.argv[1])))' $n 2>/dev/null)"
  for mode in the-book-alone facts-only; do
    if [ $mode = facts-only ]; then out=$O/facts-$n; else out=$O/book-$n; fi
    log=$O/run-$mode-$n.txt
    flock /home/user/tmp-pytest/heavy.lock /home/user/out/bin/peak python3 -m tools.decider.real_time_feed --rows /home/user/out/r1101/wall/$n --trade-day $d --from-ns $from --to-ns $to --expect-rows $rows --mode $mode --out $out > $log 2>&1
    echo "EXIT=$? $(date -u +%FT%TZ)" >> $log
  done
  log=$O/compare-$n.txt
  flock /home/user/tmp-pytest/heavy.lock /home/user/out/bin/peak python3 -m tools.decider.real_time_compare --run $O/facts-$n --stored /home/user/out/rows/$d --out $O/compare-$n > $log 2>&1
  echo "EXIT=$? $(date -u +%FT%TZ)" >> $log
done
grep -H . $O/run-*.txt $O/compare-*.txt | cut -c1-900
