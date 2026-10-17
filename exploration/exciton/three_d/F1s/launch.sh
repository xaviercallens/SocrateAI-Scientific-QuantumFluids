#!/bin/bash
# F1s runs (PREREG.md). Safe to relaunch after a kill: run_F1s.py skips (target, start) pairs whose record exists.
cd "$(dirname "$0")"; mkdir -p logs
export OMP_NUM_THREADS=1
../../../../.venv/bin/python -u run_F1s.py --N 120 --targets 1,2,4 --seeds 0:50 --procs 4 >> logs/run.log 2>&1
echo ALLDONE >> logs/done.txt
