#!/bin/bash
# THE SHORT RUN of the first paper test (Greg's go: "You have my go for paper test"), once, behind both locks.
cd /home/user/Markets || exit 9
O=/home/user/out/paper-short
echo "STARTED $(date -u +%Y-%m-%dT%H:%M:%SZ) markets $(git rev-parse HEAD) platform $(git -C /home/user/paper-trading-platform rev-parse HEAD) data $(git -C /home/user/wt/md-run rev-parse HEAD)" > $O/times.txt
flock /home/user/tmp-pytest/heavy.lock flock /home/user/tmp-pytest/research.lock env GIT_OPTIONAL_LOCKS=0 TMPDIR=/home/user/tmp-pytest/paper-short /home/user/out/bin/peak python3 -m tools.decider.paper_from_rows --rows /home/user/out/rows/20231002 --platform /home/user/paper-trading-platform --data /home/user/wt/md-run --trade-day 2023-10-02 --from-ns 1696199400000000000 --to-ns 1696201200000000000 --expect-rows 2271 --plan ngx3-12be6ea6e40347def5f574b1c2f36093bba99200-decidercall.json --go /home/user/markets-data/paper-trading/go/go-20261225-first-paper-test-short-run.json --program decider_take_where_readable --picking picking_exit_state_alone > $O/stdout.txt 2> $O/stderr.txt
echo "ENDED rc=$? $(date -u +%Y-%m-%dT%H:%M:%SZ)" >> $O/times.txt
