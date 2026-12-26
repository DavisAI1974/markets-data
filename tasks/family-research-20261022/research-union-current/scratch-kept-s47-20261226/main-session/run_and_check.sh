#!/bin/bash
# The mended counts program and then its whole check on one research trade day, each under both locks, each with its own log and EXIT line.
export GIT_OPTIONAL_LOCKS=0
N="$1"
case "$N" in 20231002|20231003|20231017) ;; *) echo "refused: $N"; exit 2;; esac
cd /home/user/Markets || exit 1
L=/home/user/out/s47/logs; O=/home/user/out/s47/counts/$N
mkdir -p "$O"
flock /home/user/tmp-pytest/heavy.lock flock /home/user/tmp-pytest/research.lock /home/user/out/bin/peak python3 -m root.fitting_counts $N --rows /home/user/out/rows/$N --fitting /home/user/out/rows/$N/afterwards/swing-fitting --out "$O" > $L/run-counts-$N.txt 2>&1
rc=$?; echo "EXIT=$rc ended $(date -u +%FT%TZ)" >> $L/run-counts-$N.txt
[ $rc -eq 0 ] || exit $rc
RESEARCH_DAY=$N FITTING_COUNTS_MADE="$O" flock /home/user/tmp-pytest/heavy.lock flock /home/user/tmp-pytest/research.lock /home/user/out/bin/peak python3 -m pytest tests/root/test_fitting_counts.py -q -s -p no:cacheprovider > $L/check-counts-$N.txt 2>&1
rc=$?; echo "EXIT=$rc ended $(date -u +%FT%TZ)" >> $L/check-counts-$N.txt
exit $rc
