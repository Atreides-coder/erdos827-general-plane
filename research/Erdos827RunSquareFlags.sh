#!/bin/sh
# Requires python-sat, C++17 and CaDiCaL with ASCII LRAT support.
set -eu
base=$(cd "$(dirname "$0")" && pwd)
py="${PYTHON:-python3}"
cadical="${CADICAL:-cadical}"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
cd "$tmp"
"$py" "$base/Erdos827SquareKissat.py" ks4
c++ -std=c++17 -O3 -Wall -Wextra "$base/Erdos827SquareLRAT.cpp" -o square-check
for label in pure8 pure9 pure10 pure11 pure12 pure13 mixed5 mixed6 mixed7 mixed8 mixed9 mixed10 mixed11 mixed12 mixed13;do
 "$cadical" --lrat --no-binary "$label.cnf" "$label.lrat" >"$label.solve.log" || test "$?" = 20
 ./square-check "$label.cnf" "$label.lrat"
 rm "$label.lrat"
done
