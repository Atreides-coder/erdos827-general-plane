#!/bin/sh
set -eu
PY="$1"
run() { nice -n 18 "$PY" "$@"; }
run -c 'import flint;print("python-flint",flint.__version__);assert __debug__'
run Erdos827RingCross.py
run Erdos827RingFinish.py
run Erdos827TailRingCap.py
run Erdos827TailRing.py
echo 'RING TESTS COMPLETE'
