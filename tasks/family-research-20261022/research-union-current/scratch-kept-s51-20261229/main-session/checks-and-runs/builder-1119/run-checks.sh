#!/bin/bash
# Builder run 1119. Usage: run-checks.sh [first step of chain 20231003] [first step of chain 20231017]; 0 skips test_text's chain.
# test_text once (only when both chains start at 1), then TWO CHAINS SIDE BY SIDE, each under its own lock, each stopping at its own first red step.
export GIT_OPTIONAL_LOCKS=0 PYTHONDONTWRITEBYTECODE=1
export ROOT_ROWS=/home/user/out/rows MARKETS_DATA=/home/user/markets-data MARKETS_PLANES_GIT=/home/user/planes.git
export RT_RUNS=/home/user/out/r1119/outputs
cd /home/user/Markets || exit 2
R=/home/user/out/r1119; O=$R/outputs; PEAK=/home/user/out/bin/peak
mkdir -p $R/scratch $O
F3=${1:-1}; F17=${2:-1}

keep() { [ -e $1 ] && mv $1 $1.before-$(date -u +%H%M%S); return 0; }

if [ $F3 = 1 ] && [ $F17 = 1 ]; then
  keep $O/test_text.txt
  flock /home/user/tmp-pytest/heavy-20231003.lock $PEAK python3 -m pytest tests/root_real_time/test_text.py -s -q -p no:cacheprovider --basetemp=$R/scratch/pt-text > $O/test_text.txt 2>&1
  rc=$?; echo "EXIT=$rc $(date -u +%Y-%m-%dT%H:%M:%SZ)" >> $O/test_text.txt
  echo "test_text EXIT=$rc"
  [ $rc -ne 0 ] && { echo "STOPPED AT test_text"; exit 1; }
fi

chain() {  # trade day, first step
  local N=$1 FIRST=$2 STEP=0 D A B C
  if [ $N = 20231003 ]; then D=2023-10-03; A=1696284000000000000; B=1696366800000000000; C=878671
  else D=2023-10-17; A=1697493600000000000; B=1697576400000000000; C=845246; fi
  export RESEARCH_DAY=$N RT_SCRATCH=$R/scratch/cut-$N
  mkdir -p $RT_SCRATCH
  run() {  # name, command...
    local name=$1; shift
    STEP=$((STEP+1))
    [ $STEP -lt $FIRST ] && return 0
    local out=$O/$name-$N.txt
    keep $out
    flock /home/user/tmp-pytest/heavy-$N.lock $PEAK "$@" > $out 2>&1
    local rc=$?
    echo "EXIT=$rc $(date -u +%Y-%m-%dT%H:%M:%SZ)" >> $out
    echo "chain $N step $STEP $name EXIT=$rc $(date -u +%Y-%m-%dT%H:%M:%SZ)"
    if [ $rc -ne 0 ]; then echo "chain $N STOPPED AT RED STEP $STEP ($name)"; exit 1; fi
  }
  run facts-run python3 -m tools.decider.real_time_feed --rows /home/user/out/s51/wall/$N --trade-day $D --from-ns $A --to-ns $B --expect-rows $C --mode facts-only --out $O/facts-$N
  run compare-run python3 -m tools.decider.real_time_compare --run $O/facts-$N --stored /home/user/out/rows/$N --out $O/compare-$N
  run not-made python3 -I $R/names_check.py $O/compare-$N/compare.json
  run same-facts python3 -I $R/same_facts.py $N
  for t in test_widening_1 test_widening_2 test_widening_3a test_widening_3b test_slices_1_2 test_slices_3_4 test_slice_5; do
    run $t python3 -m pytest tests/root_real_time/$t.py -s -q -p no:cacheprovider --basetemp=$R/scratch/pt-$N
  done
  for t in test_real_time_feed test_real_time_cut_tape; do
    run $t python3 -m pytest tests/agent_program/$t.py -s -q -p no:cacheprovider --basetemp=$R/scratch/pt-$N
  done
  echo "chain $N ALL STEPS GREEN $(date -u +%Y-%m-%dT%H:%M:%SZ)"
}
keep $O/chain-20231003.txt; keep $O/chain-20231017.txt
( chain 20231003 $F3 ) > $O/chain-20231003.txt 2>&1 &
P3=$!
( chain 20231017 $F17 ) > $O/chain-20231017.txt 2>&1 &
P17=$!
wait $P3; R3=$?
wait $P17; R17=$?
cat $O/chain-20231003.txt $O/chain-20231017.txt
echo "chains ended: 20231003 rc=$R3, 20231017 rc=$R17, $(date -u +%Y-%m-%dT%H:%M:%SZ)"
[ $R3 = 0 ] && [ $R17 = 0 ]
