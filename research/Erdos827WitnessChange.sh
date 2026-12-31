#!/bin/sh
set -eu
cd "$(dirname "$0")"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
ulimit -c 0
nice -n 12 python3 Erdos827ChangeCounts.py
nice -n 12 python3 Erdos827WitnessChange.py "$tmp"
gzip -dc Erdos827WitnessChange.rup.gz > "$tmp/change.rup"
nice -n 12 "${CXX:-c++}" -std=c++17 -O2 Erdos827DispersedRup.cpp -o "$tmp/verify"
nice -n 12 "$tmp/verify" "$tmp/change.cnf" "$tmp/change.rup"
