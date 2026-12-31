#!/bin/sh
set -eu
cd "$(dirname "$0")"
tmp="$(mktemp -d)"
trap 'rm -rf "$tmp"' EXIT
sed -e 's/int main(){/vector<V> build(){/' -e '/const int N=pos.size();assert(N==284);/q' Erdos827TripleAttachment.cpp > "$tmp/attachment-prefix.h"
nice -n 15 clang++ -std=c++20 -O2 -I"$tmp" Erdos827SixClique.cpp -o "$tmp/check"
nice -n 15 "$tmp/check"
