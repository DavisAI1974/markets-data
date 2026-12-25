export GIT_OPTIONAL_LOCKS=0; REL=tasks/family-research-20261022/research-union-current/paper-trading-20261123; R=/home/user/markets-data; O=/home/user/out/r1005
bash $O/mkscratch.sh; cp $O/scratch/$REL/agent-runs.jsonl $O/before.jsonl; cd /home/user/wt/b1003; git rev-parse HEAD; git -C $R log -1 --format='real at %h %cI'; wc -l $O/before.jsonl
L="python3 -B -m"
time $L tools.kgraph.run_record correct-start --data $R --dry-run > $O/dry.txt 2>&1; tail -1 $O/dry.txt
$L tools.kgraph.auditor_called --data $R > $O/aud-real.txt 2>&1; echo aud real rc $?
$L tools.kgraph.auditor_called --data $O/scratch > $O/aud-scr-before.txt 2>&1; echo aud scr before rc $?
$L tools.kgraph.run_record missing --data $O/scratch > $O/miss-before.txt 2>&1
$L tools.kgraph.run_record correct-start --data $O/scratch > $O/wet.txt 2>&1; echo rc $?; tail -1 $O/wet.txt
diff <(sed 's/^would append/appended/' $O/dry.txt) $O/wet.txt && echo wet equals dry
cp $O/scratch/$REL/agent-runs.jsonl $O/after.jsonl
$L tools.kgraph.run_record correct-start --data $O/scratch > $O/wet2.txt 2>&1; tail -1 $O/wet2.txt; cmp $O/after.jsonl $O/scratch/$REL/agent-runs.jsonl && echo second run same
$L tools.kgraph.run_record missing --data $O/scratch > $O/miss-after.txt 2>&1; echo missing rc $?; tail -1 $O/miss-before.txt; tail -1 $O/miss-after.txt; grep ^DIFFERS $O/miss-after.txt; grep '^NO LINE' $O/miss-after.txt
$L tools.kgraph.auditor_called --data $O/scratch > $O/aud-scr-after.txt 2>&1; echo aud scr after rc $?
diff <(tail -n +2 $O/aud-real.txt) <(tail -n +2 $O/aud-scr-before.txt) && echo same-real-scratch
diff <(sed 's/wall_clock_ms=[0-9]*//' $O/aud-scr-before.txt) <(sed 's/wall_clock_ms=[0-9]*//' $O/aud-scr-after.txt) && echo "same apart from wall clock"; diff $O/aud-scr-before.txt $O/aud-scr-after.txt | grep -c '^>'; tail -1 $O/aud-scr-after.txt; sed -n '/^(1)/,/^(2)/p' $O/aud-scr-after.txt | cut -c1-90; grep 'names no report' $O/aud-scr-after.txt | cut -c1-90
for r in 994 998 1003; do for d in $R $O/scratch; do echo "-- check $r"; $L tools.kgraph.run_plan check --data $d --run $r > $O/p.txt 2>&1; echo "rc $?"; grep -v '^max_tokens is\|^plan:' $O/p.txt | sed "s#$d#D#g"; done; done
sha256sum $R/$REL/agent-runs.jsonl; git -C $R log -1 --format='real at %h'
cd $O; python3 -B cmp.py
