#!/bin/sh
# Pass paths to CaDiCaL and drat-trim, or put them on PATH.
set -eu
cd "$(dirname "$0")"
solver=${1:-cadical}
checker=${2:-drat-trim}
tmp=$(mktemp -d "${TMPDIR:-/tmp}/e827-common.XXXXXXXX")
trap 'rm -rf "$tmp"' EXIT
patterns=$(node Erdos827CommonMarks.mjs --list)
for p in $patterns; do
  node Erdos827CommonMarks.mjs "$p" > "$tmp/in.cnf"
  result=0
  "$solver" "$tmp/in.cnf" "$tmp/out.drat" > "$tmp/run.log" || result=$?
  test "$result" -eq 20
  grep -q '^s UNSATISFIABLE' "$tmp/run.log"
  "$checker" "$tmp/in.cnf" "$tmp/out.drat" > "$tmp/check.log"
  grep -q 's VERIFIED' "$tmp/check.log"
  awk -v p="$p" 'NR==1{print p,$3,$4,"UNSAT VERIFIED"}' "$tmp/in.cnf"
done
