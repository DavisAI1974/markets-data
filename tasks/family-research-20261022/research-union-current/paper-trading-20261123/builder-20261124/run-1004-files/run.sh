#!/bin/bash
# usage: run.sh <label> <pytest path args...> ; suite's own way (brief run-1004)
label=$1; shift
cd /home/user/wt/b1004
flock /home/user/tmp-pytest/heavy.lock env MARKETS_DATA=/home/user/markets-data MARKETS_PLANES_GIT=/home/user/planes.git timeout 2400 /home/user/out/bin/peak python3 -m pytest "$@" -q -rs -p no:cacheprovider --basetemp=/home/user/tmp-pytest/b1004 > /home/user/out/b1004/$label.txt 2>&1
echo "EXIT $?" >> /home/user/out/b1004/$label.txt
rm -rf /home/user/tmp-pytest/b1004
