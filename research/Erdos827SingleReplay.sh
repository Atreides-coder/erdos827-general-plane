#!/bin/sh
set -eu
cd "$(dirname "$0")"
py="$1"
d=$(mktemp -d)
trap 'rm -rf "$d"' EXIT
"$py" -c 'import flint; assert __debug__; print("python-flint",flint.__version__)'
export PAIR827="$d/pairs"
c++ -std=c++17 -Wall -Wextra -O3 -UNDEBUG Erdos827OrbitPairs.cpp -o "$PAIR827"
nice -n 18 "$py" Erdos827SingleReplay.py > "$d/first"
nice -n 18 "$py" Erdos827SingleReplay.py --second > "$d/second"
for f in "$d/first" "$d/second"; do
    grep -q '^one-mark tests passed$' "$f"
    tail -3 "$f"
done
echo 'Both one-mark projections passed.'
