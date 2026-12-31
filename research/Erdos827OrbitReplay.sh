#!/bin/sh
set -eu
cd "$(dirname "$0")"
py="$1"
d=$(mktemp -d)
trap 'rm -rf "$d"' EXIT
"$py" -c 'import flint; assert __debug__; print("python-flint",flint.__version__)'
export PAIR827="$d/pairs"
c++ -std=c++17 -Wall -Wextra -O3 -UNDEBUG Erdos827OrbitPairs.cpp -o "$PAIR827"
"$py" Erdos827OrbitField.py
nice -n 18 "$py" Erdos827OrbitReplay.py > "$d/first"
nice -n 18 "$py" Erdos827OrbitReplay.py --second > "$d/second"
# An extra scalar vanishing mod p can add edges. Only the asserted bounds matter.
for f in "$d/first" "$d/second"; do
    awk 'NR>=3 && NR<=30 { print $1, $NF }' "$f" > "$d/a"
    awk 'NR>=3 && NR<=30 { print $1, $NF }' Erdos827OrbitReplay.txt > "$d/b"
    cmp "$d/a" "$d/b"
    tail -4 "$f"
done
echo 'Both projection checks passed.'
