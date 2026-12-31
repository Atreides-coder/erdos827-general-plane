#!/bin/sh
set -eu
PY="$1"
run() { nice -n 18 "$PY" "$@"; }
run -c 'import flint;print("python-flint",flint.__version__);assert __debug__'
run Erdos827SixSupport.py
run Erdos827SixBlock.py
run Erdos827SixBoundary.py
run Erdos827SixTriplet.py
echo 'SIX SUPPORT TESTS COMPLETE'
