#!/bin/sh
set -eu
cd "$(dirname "$0")"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
ulimit -c 0
nice -n 10 python3 Erdos827SpreadCounts.py
nice -n 10 python3 Erdos827Dispersed.py "$tmp"
tar -xzf Erdos827Dispersed.rup.tar.gz -C "$tmp"
nice -n 10 "${CXX:-c++}" -std=c++17 -O2 Erdos827DispersedRup.cpp -o "$tmp/verify"
for file in "$tmp"/*.cnf; do
    printf '%s: ' "$(basename "$file" .cnf)"
    nice -n 10 "$tmp/verify" "$file" "${file%.cnf}.rup"
done
