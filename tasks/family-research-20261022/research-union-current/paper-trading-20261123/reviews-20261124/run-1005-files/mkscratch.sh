set -e
S=/home/user/out/r1005/scratch; R=/home/user/markets-data; REL=tasks/family-research-20261022/research-union-current/paper-trading-20261123
rm -rf $S; mkdir -p $S/$REL
echo "gitdir: $R/.git" > $S/.git
link(){ for x in $R/$1/* $R/$1/.[!.]*; do b=$(basename "$x"); [ -e "$x" ] || continue; [ "$b" = "$2" ] || [ "$b" = .git ] || ln -s "$x" "$S/$1/$b"; done; }
link . tasks; link tasks family-research-20261022; link tasks/family-research-20261022 research-union-current
link tasks/family-research-20261022/research-union-current paper-trading-20261123; link $REL agent-runs.jsonl
cp $R/$REL/agent-runs.jsonl $S/$REL/agent-runs.jsonl
