#!/bin/bash
cd /tmp/claude-0/s/479490131189/scratchpad/evalrun/e2
python3 run_readers.py C1 sonnet 6 > run_C1.out 2>&1
python3 run_readers.py AB sonnet,opus 8 > run_AB.out 2>&1
python3 run_readers.py C2 sonnet,opus 8 > run_C2.out 2>&1
# 失敗した分をもう1回
python3 run_readers.py AB sonnet,opus 6 >> run_AB.out 2>&1
python3 run_readers.py C2 sonnet,opus 6 >> run_C2.out 2>&1
echo done > run_all.done
