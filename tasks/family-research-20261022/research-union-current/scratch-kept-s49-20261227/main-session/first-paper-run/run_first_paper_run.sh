#!/bin/bash
# THE FIRST PAPER RUN: the 86 stacks traded at the tick by the feed alone over the whole of trade day 2023-10-02, under Greg's go
# ("Yes go", 2026-12-27; the go file below: ONE run). Started by the main session ONLY after reviewer run 1072 handed back that
# nothing must be mended. It makes no order and no fill and asks no decider. Then, each with its own output and EXIT line: the count
# of what the feed hands of the three stack layers beside the files' own counts, and the compare of the run with the walk.
# A run folder that exists is refused: the go allows one run; a run made again after a mend is put to him first.
export GIT_OPTIONAL_LOCKS=0 PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=/home/user/Markets
OUT=/home/user/out/first-paper-run; RUN=$OUT/run-1
ROWS=/home/user/out/rows/2023-10-02
K=/home/user/markets-data/tasks/family-research-20261022/research-union-current/scratch-kept-s49-20261227/main-session/first-paper-run
GO=/home/user/markets-data/paper-trading/go/go-20261227-first-paper-run-the-stacks-by-the-feed-alone.json
FROM=1696197600000000000; TO=1696280400000000000
LOCKS="flock /home/user/tmp-pytest/heavy.lock flock /home/user/tmp-pytest/research.lock /home/user/out/bin/peak"
mkdir -p $OUT
if [ -e $RUN ]; then echo "refused: $RUN exists: the go allows one run" | tee -a $OUT/refused.txt; exit 2; fi
cd /home/user/Markets
echo "Markets $(git rev-parse HEAD) $(git status --short | tr '\n' ' '); started $(date -u +%FT%TZ)" > $OUT/trader.out
$LOCKS python3 -m tools.decider.stack_trader --rows $ROWS --platform /home/user/paper-trading-platform --trade-day 2023-10-02 \
  --from-ns $FROM --to-ns $TO --expect-rows 819783 --stacks $K/first-paper-run-stacks.json --go $GO --out $RUN >> $OUT/trader.out 2>&1
rc=$?; echo "EXIT=$rc $(date -u +%FT%TZ)" >> $OUT/trader.out
if [ $rc -eq 0 ]; then
  $LOCKS python3 -m tools.decider.feed_counts --rows $ROWS --trade-day 2023-10-02 --from-ns $FROM --to-ns $TO \
    --only-layers stack-lines stack-calls stack-closes --out $OUT/feed-counts.json > $OUT/feed-counts.out 2>&1
  echo "EXIT=$? $(date -u +%FT%TZ)" >> $OUT/feed-counts.out
  $LOCKS python3 -m tools.decider.stack_compare --rows $ROWS --trade-day 2023-10-02 --run $RUN --out $OUT/compare.json > $OUT/compare.out 2>&1
  echo "EXIT=$? $(date -u +%FT%TZ)" >> $OUT/compare.out
fi
echo "ALL DONE $(date -u +%FT%TZ)" > $OUT/all-done.txt
