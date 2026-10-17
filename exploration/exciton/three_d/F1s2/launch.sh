#!/bin/bash
# F1s2 (PREREG.md): waits for F1s to finish (shares its cores), then runs; resumable.
cd "$(dirname "$0")"; mkdir -p logs
until [ -f ../F1s/logs/done.txt ] && grep -q ALLDONE ../F1s/logs/done.txt; do sleep 120; done
export OMP_NUM_THREADS=1
../../../../.venv/bin/python -u run_F1s2.py --seeds 0:50 --procs 4 >> logs/run.log 2>&1
echo ALLDONE >> logs/done.txt
