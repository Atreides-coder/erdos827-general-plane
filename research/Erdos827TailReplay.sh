#!/bin/sh
set -eu
PY="$1"
nice -n 18 "$PY" -c 'import flint; print("python-flint",flint.__version__); assert __debug__'
nice -n 18 "$PY" Erdos827TailAudit.py coverage
nice -n 18 "$PY" Erdos827TailAudit.py all
echo 'RANK-TWO CENTRE COMPLETE'
