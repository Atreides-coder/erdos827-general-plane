#!/bin/sh
# sh Erdos827MixedWindows.sh [cadical] [drat-trim] [output-directory]
set -eu
solver=${1:-cadical}
verify=${2:-drat-trim}
dir=${3:-$(mktemp -d)}
mkdir -p "$dir"
echo "Proof directory $dir"
for v in 1 9 onlyA; do
  if test "$v" = onlyA; then
    base="$dir/onlyA"
    node "$(dirname "$0")/Erdos827MixedWindows.mjs" 1 "$base.cnf" onlyA
  else
    base="$dir/mixed$v"
    node "$(dirname "$0")/Erdos827MixedWindows.mjs" "$v" "$base.cnf"
  fi
  result=0
  nice -n 15 "$solver" -n "$base.cnf" "$base.drat" > "$base.solver" || result=$?
  test "$result" -eq 20
  grep '^s UNSATISFIABLE' "$base.solver"
  nice -n 15 "$verify" "$base.cnf" "$base.drat" > "$base.check"
  tr '\r' '\n' < "$base.check" | grep '^s VERIFIED' > "$base.result"
  cat "$base.result"
done
