#!/bin/sh
set -eu
cd "$(dirname "$0")"
tempdir=$(mktemp -d)
trap 'rm -f "$tempdir/check" "$tempdir/result"; rmdir "$tempdir"' EXIT
for name in Erdos827SevenSpread Erdos827NineSpread Erdos827NineSpreadPure
do
  "${CXX:-c++}" -std=c++17 -O2 "$name.cpp" -o "$tempdir/check"
  "$tempdir/check" > "$tempdir/result"
  cmp "$name.txt" "$tempdir/result"
  printf 'OK %s\n' "$name"
done
python3 Erdos827ColorBudget.py > "$tempdir/result"
cmp Erdos827ColorBudget.txt "$tempdir/result"
printf 'OK Erdos827ColorBudget\n'
python3 Erdos827PathCluster.py
python3 Erdos827SevenRecords.py > "$tempdir/result"
cmp Erdos827SevenRecords.txt "$tempdir/result"
printf 'OK Erdos827SevenRecords\n'
