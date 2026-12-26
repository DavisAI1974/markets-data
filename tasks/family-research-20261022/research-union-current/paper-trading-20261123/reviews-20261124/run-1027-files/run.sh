#!/bin/sh
# usage: run.sh name lock(1|2) script args
n=$1; l=$2; shift 2
cd /home/user/out/r1027/src
export GIT_OPTIONAL_LOCKS=0 MARKETS_DATA=/home/user/markets-data MARKETS_PLANES_GIT=/home/user/planes.git ROOT_ROWS=/home/user/out/rows PLATFORM_DIR=/home/user/wt/p1019 PYTHONDONTWRITEBYTECODE=1
if [ $l = 2 ]; then L="flock /home/user/tmp-pytest/heavy.lock flock /home/user/tmp-pytest/research.lock"; else L="flock /home/user/tmp-pytest/heavy.lock"; fi
$L /home/user/out/bin/peak python3 "$@" > /home/user/out/r1027/$n.txt 2>&1; echo "EXIT $?" >> /home/user/out/r1027/$n.txt
