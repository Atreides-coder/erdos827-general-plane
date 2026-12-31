#!/bin/sh
set -eu
cd "$(dirname "$0")"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
ulimit -c 0
nice -n 12 "${CXX:-c++}" -std=c++17 -O2 Erdos827DispersedRup.cpp -o "$tmp/verify"
nice -n 12 python3 Erdos827RadiusOrder.py "$tmp"
