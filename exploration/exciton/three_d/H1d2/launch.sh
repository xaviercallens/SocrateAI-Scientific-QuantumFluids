#!/bin/bash
# H1d2 runs (PREREG.md). Safe to relaunch after a kill: run_h1d2.py skips (case, alpha, s, m) whose record exists.
cd "$(dirname "$0")"; mkdir -p logs
export OMP_NUM_THREADS=1
{
  for a in 0.5 8; do for g in "2 8" "4 32" "8 128"; do echo "V1 $a $g"; done; done
  for a in 0.5 0.7 1 1.2 1.5 2.5 3.5 5 6; do for g in "4 24" "5 30" "6 36" "5 40" "6 48"; do echo "D3 $a $g"; done; done
  for a in 5 6; do echo "D3 $a 8 48"; done
} | xargs -P 2 -L 1 bash -c '../../../../.venv/bin/python -u run_h1d2.py $0 $1 $2 $3 >> logs/$0_a$1.log 2>&1; echo "DONE $0 a$1 s$2 m$3" >> logs/done.txt'
echo ALLDONE >> logs/done.txt
