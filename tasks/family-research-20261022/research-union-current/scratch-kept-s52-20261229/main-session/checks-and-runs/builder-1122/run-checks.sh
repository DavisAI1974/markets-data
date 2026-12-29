#!/bin/bash
# Builder run 1122. Usage: run-checks.sh [first step of chain 20231003] [first step of chain 20231017].
# TWO CHAINS SIDE BY SIDE, each under its own lock, each stopping at its own first red step.
export GIT_OPTIONAL_LOCKS=0 PYTHONDONTWRITEBYTECODE=1
export ROOT_ROWS=/home/user/out/rows MARKETS_DATA=/home/user/markets-data
cd /home/user/Markets || exit 2
R=/home/user/out/r1122; O=$R/outputs; PEAK=/home/user/out/bin/peak
mkdir -p $R/scratch $O/q /home/user/tmp-pytest/r1122
F3=${1:-1}; F17=${2:-1}

keep() { [ -e $1 ] && mv $1 $1.before-$(date -u +%H%M%S); return 0; }

chain() {  # trade day, first step
  local N=$1 FIRST=$2 STEP=0
  export RESEARCH_DAY=$N RESEARCH_ROWS=/home/user/out/rows AQ_WALL=/home/user/out/s52/wall AQ_OUT=$O/q AQ_SCRATCH=$R/scratch/walk-$N RT_SCRATCH=$R/scratch/cut-$N
  mkdir -p $RT_SCRATCH $AQ_SCRATCH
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
  run test_agent_question python3 -m pytest tests/agent_program/test_agent_question.py -s -q -p no:cacheprovider --basetemp=/home/user/tmp-pytest/r1122/q-$N
  run test_agent_question_cut_tape python3 -m pytest tests/agent_program/test_agent_question_cut_tape.py -s -q -p no:cacheprovider --basetemp=/home/user/tmp-pytest/r1122/cut-$N
  keep $O/q/dry-$N
  run test_agent_sample python3 -m pytest tests/agent_program/test_agent_sample.py -s -q -p no:cacheprovider --basetemp=/home/user/tmp-pytest/r1122/sample-$N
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
