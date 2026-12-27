export GIT_OPTIONAL_LOCKS=0 PYTHONDONTWRITEBYTECODE=1
cd /home/user/Markets
RU=/home/user/markets-data/tasks/family-research-20261022/research-union-current
STACKS=$RU/scratch-kept-s49-20261227/main-session/first-paper-run/first-paper-run-stacks.json
for pair in "2023-10-03 878671" "2023-10-17 845246"; do
  set -- $pair; d=$1; n=${d//-/}; rows=$2; O=/home/user/out/runs-s50/$n; mkdir -p $O
  GO=/home/user/markets-data/paper-trading/go/go-20261227-the-stack-trader-on-the-real-time-root-trade-day-$n.json
  read from to <<< "$(python3 -c 'import json,sys; s=json.load(open(sys.argv[1]))["allows"]["stretch"]; print(s["from_ns"], s["to_ns"])' $GO)"
  log=$O/run-with-the-trader.txt
  flock /home/user/tmp-pytest/heavy.lock /home/user/out/bin/peak python3 -m tools.decider.real_time_feed --rows /home/user/out/r1101/wall/$n --trade-day $d --from-ns $from --to-ns $to --expect-rows $rows --mode with-the-trader --out $O/trader --go $GO --platform /home/user/paper-trading-platform --stacks $STACKS > $log 2>&1
  echo "EXIT=$? $(date -u +%FT%TZ)" >> $log
  log=$O/compare-the-facts.txt
  flock /home/user/tmp-pytest/heavy.lock /home/user/out/bin/peak python3 -m tools.decider.real_time_compare --run $O/trader --stored /home/user/out/rows/$d --out $O/compare-facts > $log 2>&1
  echo "EXIT=$? $(date -u +%FT%TZ)" >> $log
  mkdir -p $O/trades-keys-as-stored
  python3 - $O <<'PY' > $O/keys-as-stored.txt 2>&1
import gzip, json, shutil, sys
from pathlib import Path
O = Path(sys.argv[1])
keys = {int(k): v for k, v in json.loads((O / "compare-facts/key-map.json").read_text()).items()}
shutil.copy(O / "trader/header.json", O / "trades-keys-as-stored/header.json")
n = changed = unmatched = 0
with gzip.open(O / "trader/stack-trades.jsonl.gz", "rt", encoding="utf8") as f, gzip.open(O / "trades-keys-as-stored/stack-trades.jsonl.gz", "wt", encoding="utf8") as g:
    for text in f:
        r = json.loads(text); n += 1
        if r["table"] == 1:
            if r["key"] in keys:
                changed += r["key"] != keys[r["key"]]; r["key"] = keys[r["key"]]
            else:
                unmatched += 1
        g.write(json.dumps(r) + "\n")
print(json.dumps(dict(records=n, keys_renamed=changed, calls_with_no_stored_key=unmatched)))
PY
  log=$O/compare-with-the-walk.txt
  flock /home/user/tmp-pytest/heavy.lock /home/user/out/bin/peak python3 -m tools.decider.stack_compare --rows /home/user/out/rows/$d --trade-day $d --run $O/trades-keys-as-stored --out $O/compare-with-the-walk.json > $log 2>&1
  echo "EXIT=$? $(date -u +%FT%TZ)" >> $log
done
for n in 20231003 20231017; do O=/home/user/out/runs-s50/$n; for f in run-with-the-trader.txt compare-the-facts.txt keys-as-stored.txt compare-with-the-walk.txt; do echo "== $n $f"; tail -c 1800 $O/$f; done; done
