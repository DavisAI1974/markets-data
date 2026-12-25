#!/bin/bash
cd /home/user/out/r1024
for d in 2023-10-02 2023-10-03 2023-10-17; do GIT_OPTIONAL_LOCKS=0 /home/user/out/bin/peak python3 sweep.py $d > sweep-$d.txt 2>&1; echo "EXIT $?" >> sweep-$d.txt; done
