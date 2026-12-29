export GIT_OPTIONAL_LOCKS=0 PYTHONDONTWRITEBYTECODE=1
# Fifty-first session. ONE run of the calculations alone of the widened real-time ROOT (Markets a186b1e9dc2ade487dc746f0444c3517cd7c345e) on trade day 2023-10-02, then its compare.
# Over 4,000 MB measured on the build days: BOTH locks for the run; the compare (2,217 MB measured) under the heavy lock.
cd /home/user/Markets || exit 2
[ "$(git rev-parse HEAD)" = "a186b1e9dc2ade487dc746f0444c3517cd7c345e" ] || { echo "Markets is not at a186b1e9dc2ade487dc746f0444c3517cd7c345e"; exit 2; }
[ -z "$(git status --porcelain)" ] || { echo "Markets working copy is not clean"; exit 2; }
O=/home/user/out/s51/run-20231002; mkdir -p $O
GO=/home/user/markets-data/paper-trading/go/go-20261229-the-widened-real-time-root-the-calculations-alone-trade-day-20231002.json
L=/home/user/tmp-pytest; PEAK=/home/user/out/bin/peak
log=$O/run-facts-only.txt
flock $L/heavy.lock flock $L/research.lock $PEAK python3 -m tools.decider.real_time_feed --rows /home/user/out/s51/wall/20231002 --trade-day 2023-10-02 --from-ns 1696197600000000000 --to-ns 1696280400000000000 --expect-rows 819783 --mode facts-only --out $O/facts --go $GO --platform /home/user/paper-trading-platform > $log 2>&1
rc=$?; echo "EXIT=$rc $(date -u +%FT%TZ)" >> $log
[ $rc -ne 0 ] && { echo "the run stopped: EXIT=$rc"; exit 1; }
log=$O/compare.txt
flock $L/heavy.lock $PEAK python3 -m tools.decider.real_time_compare --run $O/facts --stored /home/user/out/rows/20231002 --out $O/compare > $log 2>&1
echo "EXIT=$? $(date -u +%FT%TZ)" >> $log
