#!/bin/sh
set -eu
PY="$1"
nice -n 18 "$PY" -c 'import flint; print("python-flint",flint.__version__); assert __debug__'
nice -n 18 "$PY" Erdos827StarAudit.py cover
nice -n 18 "$PY" Erdos827StarLowAudit.py 11 4 5 3 1 0
nice -n 18 "$PY" Erdos827StarAudit.py 11 0 7 3 9 10 8 2 5 1 4 6
echo 'STAR COMPLETE'
