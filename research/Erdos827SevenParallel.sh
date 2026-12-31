#!/bin/sh
# Execute from the project root.  Requires Python 3.10+, python-flint, Singular, c++17.
set -eu
work="$(mktemp -d)"
trap 'rm -rf "$work"' EXIT
python="${PYTHON:-.venv-827/bin/python}"
"$python" Erdos827AllMarkedRank.py
"$python" Erdos827SevenParallel.py "$work/labels"
c++ -std=c++17 -O3 -ftrapv Erdos827SevenParallel.cpp -o "$work/torus"
c++ -std=c++17 -O3 -ftrapv Erdos827SevenCompatibility.cpp -o "$work/filter"
"$work/torus" < "$work/labels" 2>&1 > "$work/phases"
"$work/filter" < "$work/phases" 2>&1 > "$work/survivors"
"$python" Erdos827SevenCompatibility.py "$work/survivors"
"$python" Erdos827SevenPairLink.py > "$work/pairs.sing"
Singular --no-rc -q "$work/pairs.sing" > "$work/pairs.out" 2>&1
printf '9\n648\n' | cmp - "$work/pairs.out"
echo 'Two linked parallelograms: 9 surviving individual tables, 648 unit ideals.'
