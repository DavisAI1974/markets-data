export GIT_OPTIONAL_LOCKS=0 PYTHONDONTWRITEBYTECODE=1 ROOT_ROWS=/home/user/out/rows MARKETS_DATA=/home/user/markets-data
cd /home/user/Markets
O=/home/user/out/r1101/outputs
run() { log=$O/$1; day=$2; file=$3; RESEARCH_DAY=$day flock /home/user/tmp-pytest/heavy.lock /home/user/out/bin/peak python3 -m pytest $file -s -q -p no:cacheprovider --basetemp=/home/user/out/r1101/scratch/pt > $log 2>&1; echo "EXIT=$? $(date -u +%FT%TZ)" >> $log; }
for d in 20231003 20231017; do run feed-$d.txt $d tests/agent_program/test_real_time_feed.py; done
for d in 20231003 20231017; do run cut-$d.txt $d tests/agent_program/test_real_time_cut_tape.py; done
grep -H "passed\|failed\|EXIT=\|PEAK\|Error" $O/feed-*.txt $O/cut-*.txt | cut -c1-600
