#!/bin/sh
set -eu
cd "$(dirname "$0")"
sh Erdos827EqualityReplay.sh
tempdir=$(mktemp -d)
trap 'rm -rf "$tempdir"' EXIT
python3 Erdos827EqualityAudit.py > "$tempdir/audit"
cmp "$tempdir/audit" Erdos827EqualityAudit.txt
for part in Twelve 14
do
  "${CXX:-c++}" -std=c++17 -O3 "Erdos827Equality$part.cpp" -o "$tempdir/$part"
done
"$tempdir/Twelve" < Erdos827EqualityParity.txt > "$tempdir/twelve.txt" 2> "$tempdir/twelve.log"
cat "$tempdir/twelve.log"
python3 Erdos827EqualityWings.py Erdos827EqualityParity.txt "$tempdir/twelve.txt"
"$tempdir/14" < Erdos827EqualityParity.txt > "$tempdir/fourteen.txt" 2> "$tempdir/fourteen.log"
test ! -s "$tempdir/fourteen.txt"
cmp "$tempdir/fourteen.log" Erdos827Equality14.log
cat "$tempdir/fourteen.log"
echo 'OK: A=12 and A=14 excluded'
