#!/bin/sh
set -eu
entry="$(dirname "$0")/compute.py"
for computation in validate degrees energy caps
do
    nice -n 10 /Users/yangjinze/miniforge3/bin/python3 -B "$entry" "$computation"
done
