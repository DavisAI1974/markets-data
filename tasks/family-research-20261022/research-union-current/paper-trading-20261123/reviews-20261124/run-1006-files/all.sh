#!/bin/bash
cd /home/user/out/r1006
( bash one.sh test_ingest_decisions lock; bash one.sh test_no_figure_cuts_a_message_in_the_graph_tools lock ) &
for n in test_run_plan test_known_at test_stage4b_extract test_short_page test_stage4b_resolve test_ingest_artifacts test_stage3_proposer test_thrown_out; do
  until [ "$(free -m | awk '/Mem/{print $7}')" -ge 6000 ]; do sleep 5; done
  bash one.sh $n &
  sleep 6
done
wait
tail -n 3 test_*.txt
