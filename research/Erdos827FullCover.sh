#!/bin/sh
set -eu
cd "$(dirname "$0")"
tmp="$(mktemp -d)"
trap 'rm -rf "$tmp"' EXIT
ulimit -c 0
node Erdos827TwoTriangles.mjs
sh Erdos827SixClique.sh
prefix="${FLINT_PREFIX:-/opt/homebrew}"
nice -n 15 clang++ -std=c++20 -O2 -I"$prefix/include" -L"$prefix/lib" Erdos827CenterExact.cpp -lflint -o "$tmp/check"
nice -n 15 "$tmp/check"
if [ "${1:-}" = "--repeat" ]; then
  echo "Second check: maximal representatives, new slopes and specialization"
  sed -e 's/0,67,149,233/0,271,373,443/' -e 's/1+3\*s,2+7\*s/1+4*s,2+11*s/' -e 's/W best={9,9,9,9}/W best={0,0,0,0}/' -e 's/best=min(best,y)/best=max(best,y)/' Erdos827CenterExact.cpp > "$tmp/repeat.cpp"
  nice -n 15 clang++ -std=c++20 -O2 -I"$prefix/include" -L"$prefix/lib" "$tmp/repeat.cpp" -lflint -o "$tmp/repeat"
  nice -n 15 "$tmp/repeat"
fi
