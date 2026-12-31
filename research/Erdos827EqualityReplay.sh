#!/bin/sh
set -eu
cd "$(dirname "$0")"
tempdir=$(mktemp -d)
trap 'rm -rf "$tempdir"' EXIT
for part in Supports Dedup Parity Nine Six
do
  "${CXX:-c++}" -std=c++17 -O3 "Erdos827Equality$part.cpp" -o "$tempdir/$part"
done
cd "$tempdir"
./Supports >raw 2>roots
tail -1 roots
./Dedup <raw >h9reps.txt 2>dedup.log
cat dedup.log
./Parity <h9reps.txt >rows 2>counts || { cat counts; exit 1; }
cat counts
./Nine <rows >nine.out 2>nine.log || { cat nine.log; exit 1; }
test ! -s nine.out
cat nine.log
./Six <rows >six.out 2>six.log || { cat six.log; exit 1; }
test ! -s six.out
cat six.log
cd - >/dev/null
cmp "$tempdir/rows" Erdos827EqualityParity.txt
cmp "$tempdir/counts" Erdos827EqualityParity.log
echo 'OK: no extension for either incidence profile'
