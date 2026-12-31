#!/bin/sh
set -eu
cd "$(dirname "$0")"
dir=$(mktemp -d)
trap 'rm -rf "$dir"' EXIT
prefix=${FLINT_PREFIX:-/opt/homebrew}
nice -n 15 "${CXX:-c++}" -std=c++20 -O2 -I"$prefix/include" -L"$prefix/lib" Erdos827TwoSingles.cpp -lflint -lgmp -o "$dir/proof"
nice -n 15 "$dir/proof"
node Erdos827TwoSingles.mjs
