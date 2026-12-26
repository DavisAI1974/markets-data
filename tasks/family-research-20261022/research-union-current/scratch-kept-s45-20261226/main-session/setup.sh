#!/bin/bash
export GIT_OPTIONAL_LOCKS=0
set -u
cd /home/user/planes.git || exit 1
for d in 2023-10-02 2023-10-03 2023-10-17; do
  n=${d//-/}
  git fetch -q origin root-rows-$n:refs/heads/root-rows-$n 2>&1 || git fetch -q origin root-rows-$n 2>&1
  echo "fetch $n rc=$? tip=$(git rev-parse --short FETCH_HEAD 2>/dev/null) branch=$(git rev-parse --short root-rows-$n)"
done
