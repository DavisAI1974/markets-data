#!/bin/bash
# Builder run 1127. Usage: run-checks.sh [first step of chain 20231003] [first step of chain 20231017].
# TWO CHAINS SIDE BY SIDE, each under its own lock, each stopping at its own first red step.
export GIT_OPTIONAL_LOCKS=0 PYTHONDONTWRITEBYTECODE=1
export ROOT_ROWS=/home/user/out/rows MARKETS_DATA=/home/user/markets-data
cd /home/user/Markets || exit 2
R=/home/user/out/r1127; O=$R/outputs; PEAK=/home/user/out/bin/peak
mkdir -p $R/scratch $O/q $O/red-q /home/user/tmp-pytest/r1127
F3=${1:-1}; F17=${2:-1}

keep() { [ -e $1 ] && mv $1 $1.before-$(date -u +%H%M%S); return 0; }
[ ${1:-1} -le 0 ] && { keep $O/red-q; mkdir -p $O/red-q; }

red() {  # the new check files over the programs as they stand at 10e3690: EXPECTED RED, kept, and it stops nothing
  local old=$R/scratch/old out=$O/failing-first-20231003.txt
  rm -rf $old; mkdir -p $old
  git archive 10e3690 root crypto_ng odcore root_real_time tools tests $(git ls-tree --name-only 10e3690 | grep -x -e conftest.py -e pytest.ini -e pyproject.toml -e setup.cfg) | tar -x -C $old
  cp tests/agent_program/test_agent_question.py tests/agent_program/test_agent_question_cut_tape.py tests/agent_program/test_agent_sample.py $old/tests/agent_program/
  keep $out
  ( cd $old && AQ_OUT=$O/red-q AQ_SCRATCH=$R/scratch/red-walk flock /home/user/tmp-pytest/heavy-20231003.lock $PEAK python3 -m pytest tests/agent_program/test_agent_question.py tests/agent_program/test_agent_sample.py -s -q -rf --tb=short -p no:cacheprovider --basetemp=/home/user/tmp-pytest/r1127/red ) > $out 2>&1
  echo "EXIT=$? $(date -u +%Y-%m-%dT%H:%M:%SZ)" >> $out
  echo "failing-first ended $(tail -1 $out)"
}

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
  if [ $N = 20231003 ] && [ $FIRST -le 0 ]; then red; fi
  run short_first python3 -m pytest tests/agent_program/test_agent_question.py tests/agent_program/test_agent_sample.py -k "b8_of_review_1126 or b5_of_review_1126" -s -q -rf --tb=short -p no:cacheprovider --basetemp=/home/user/tmp-pytest/r1127/short-$N
  run test_agent_question python3 -m pytest tests/agent_program/test_agent_question.py -s -q -rf --tb=short -p no:cacheprovider --basetemp=/home/user/tmp-pytest/r1127/q-$N
  run test_agent_question_cut_tape python3 -m pytest tests/agent_program/test_agent_question_cut_tape.py -s -q -rf --tb=short -p no:cacheprovider --basetemp=/home/user/tmp-pytest/r1127/cut-$N
  keep $O/q/dry-$N; keep $O/q/interrupted-$N; keep $O/q/finished-$N
  run test_agent_sample python3 -m pytest tests/agent_program/test_agent_sample.py -s -q -rf --tb=short -p no:cacheprovider --basetemp=/home/user/tmp-pytest/r1127/sample-$N
  echo "chain $N ALL STEPS GREEN $(date -u +%Y-%m-%dT%H:%M:%SZ)"
}
( cd $R/scratch/old && flock /home/user/tmp-pytest/heavy.lock $PEAK python3 -B $R/red_each.py /home/user/markets-data/tasks/family-research-20261022/research-union-current/scratch-kept-s49-20261227/main-session/first-paper-run/first-paper-run-stacks.json ) > $O/red-each-old.txt 2>&1; echo "EXIT=$? $(date -u +%Y-%m-%dT%H:%M:%SZ)" >> $O/red-each-old.txt
flock /home/user/tmp-pytest/heavy.lock $PEAK python3 -B $R/red_each.py /home/user/markets-data/tasks/family-research-20261022/research-union-current/scratch-kept-s49-20261227/main-session/first-paper-run/first-paper-run-stacks.json > $O/red-each-new.txt 2>&1; echo "EXIT=$? $(date -u +%Y-%m-%dT%H:%M:%SZ)" >> $O/red-each-new.txt
keep $O/chain-20231003.txt; keep $O/chain-20231017.txt
( chain 20231003 $F3 ) > $O/chain-20231003.txt 2>&1 &
P3=$!
( chain 20231017 $F17 ) > $O/chain-20231017.txt 2>&1 &
P17=$!
wait $P3; R3=$?
wait $P17; R17=$?
cat $O/chain-20231003.txt $O/chain-20231017.txt
flock /home/user/tmp-pytest/heavy.lock $PEAK python3 -B $R/whys.py $O > $R/whys-search.txt 2>&1; echo "why search EXIT=$?"; cat $R/whys-search.txt
echo "chains ended: 20231003 rc=$R3, 20231017 rc=$R17, $(date -u +%Y-%m-%dT%H:%M:%SZ)"
[ $R3 = 0 ] && [ $R17 = 0 ]
