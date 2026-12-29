#!/bin/bash
# Builder run 1111. Usage: run-checks.sh [first step number to run]. Stops at its first red step.
export GIT_OPTIONAL_LOCKS=0 PYTHONDONTWRITEBYTECODE=1
export ROOT_ROWS=/home/user/out/rows MARKETS_DATA=/home/user/markets-data MARKETS_PLANES_GIT=/home/user/planes.git
export RT_RUNS=/home/user/out/r1111/outputs RT_SCRATCH=/home/user/out/r1111/scratch
cd /home/user/Markets || exit 2
R=/home/user/out/r1111; O=$R/outputs; PEAK=/home/user/out/bin/peak
HEAVY=/home/user/tmp-pytest/heavy.lock; RESEARCH=/home/user/tmp-pytest/research.lock
SPLIT=/home/user/markets-data/tasks/family-research-20261022/research-union-current/scratch-kept-s50-20261227/main-session/widening/members-split.json
mkdir -p $R/scratch $O
FIRST=${1:-1}; STEP=0
run() {  # name, locks (1 or 2), command...
  local name=$1 locks=$2; shift 2
  STEP=$((STEP+1))
  [ $STEP -lt $FIRST ] && return 0
  local out=$O/$name.txt
  [ -e $out ] && mv $out $out.before-$(date -u +%H%M%S)
  if [ $locks = 2 ]; then flock $HEAVY flock $RESEARCH $PEAK "$@" > $out 2>&1; else flock $HEAVY $PEAK "$@" > $out 2>&1; fi
  local rc=$?
  echo "EXIT=$rc $(date -u +%Y-%m-%dT%H:%M:%SZ)" >> $out
  echo "step $STEP $name EXIT=$rc $(date -u +%Y-%m-%dT%H:%M:%SZ)"
  if [ $rc -ne 0 ]; then echo "STOPPED AT RED STEP $STEP ($name)"; exit 1; fi
}
pt() { python3 -m pytest "$1" -s -q -p no:cacheprovider --basetemp=$R/scratch/pt-$N; }
run test_text 1 python3 -m pytest tests/root_real_time/test_text.py -s -q -p no:cacheprovider --basetemp=$R/scratch/pt-text
for N in 20231003 20231017; do
  export RESEARCH_DAY=$N
  if [ $N = 20231003 ]; then D=2023-10-03; A=1696284000000000000; B=1696366800000000000; C=878671
  else D=2023-10-17; A=1697493600000000000; B=1697576400000000000; C=845246; fi
  rm -rf $R/scratch/pt-$N-unused
  run facts-run-$N 1 python3 -m tools.decider.real_time_feed --rows /home/user/out/s51/wall/$N --trade-day $D --from-ns $A --to-ns $B --expect-rows $C --mode facts-only --out $O/facts-$N
  run compare-run-$N 1 python3 -m tools.decider.real_time_compare --run $O/facts-$N --stored /home/user/out/rows/$N --out $O/compare-$N
  run not-made-$N 1 python3 -I $R/names_check.py $O/compare-$N/compare.json $SPLIT
  for t in test_widening_1 test_widening_2 test_widening_3a test_slices_1_2 test_slices_3_4 test_slice_5; do
    run $t-$N 1 python3 -m pytest tests/root_real_time/$t.py -s -q -p no:cacheprovider --basetemp=$R/scratch/pt-$N
  done
  run test_real_time_feed-$N 2 python3 -m pytest tests/agent_program/test_real_time_feed.py -s -q -p no:cacheprovider --basetemp=$R/scratch/pt-$N
  run test_real_time_cut_tape-$N 1 python3 -m pytest tests/agent_program/test_real_time_cut_tape.py -s -q -p no:cacheprovider --basetemp=$R/scratch/pt-$N
done
echo "ALL STEPS GREEN $(date -u +%Y-%m-%dT%H:%M:%SZ)"
