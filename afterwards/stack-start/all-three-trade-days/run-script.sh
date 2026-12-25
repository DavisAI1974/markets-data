#!/bin/bash
# The stacking for the job START, made once from Markets d7fe0a7 (the mend and reviewer 920's points A to D), in an empty folder.
# Each heavy step alone under both locks; stops at the first step that does not exit 0.
cd /home/user/Markets || exit 9
export MARKETS_PLANES_GIT=/home/user/planes.git MARKETS_DATA=/home/user/markets-data PYTHONPATH=/home/user/Markets
L="flock /home/user/tmp-pytest/heavy.lock flock /home/user/tmp-pytest/research.lock"
j=start
echo "commit $(git rev-parse HEAD) began $(date -u +%FT%TZ)"
for k in "trade leg" "run of the best bid" "run of the best ask"; do
  for d in 20231002 20231003 20231017; do
    s=$(date +%s)
    $L python3 -m tools.decider.research_layers_stack --stack-heavy --t1 /home/user/out/start/T1 --out /home/user/out/start/STACK --days $d --kinds "$k" --job $j; e=$?
    echo "HEAVY job=$j kind='$k' day=$d exit=$e seconds=$(( $(date +%s)-s )) at $(date -u +%FT%TZ)"
    [ $e -ne 0 ] && { echo "STOPPED at the first step that did not exit 0"; exit $e; }
  done
  s=$(date +%s)
  $L python3 -m tools.decider.research_layers_stack --stack-merge --out /home/user/out/start/STACK --kinds "$k" --job $j; e=$?
  echo "MERGE job=$j kind='$k' exit=$e seconds=$(( $(date +%s)-s )) at $(date -u +%FT%TZ)"
  [ $e -ne 0 ] && { echo "STOPPED at the first step that did not exit 0"; exit $e; }
done
echo "ALL STEPS OF THE JOB START EXIT 0 ended $(date -u +%FT%TZ)"; du -sh /home/user/out/start/STACK; df -h /home/user | tail -1
