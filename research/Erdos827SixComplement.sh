#!/bin/sh
set -eu
cd "$(dirname "$0")"
dir=$(mktemp -d)
trap 'rm -rf "$dir"' EXIT
nice -n 15 "${CXX:-c++}" -O2 -std=c++20 Erdos827SixComplement.cpp -o "$dir/six"
nice -n 15 "$dir/six" >"$dir/run"
cat "$dir/run"
nice -n 15 node Erdos827SixComplement.mjs "$dir/run"
