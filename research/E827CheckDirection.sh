#!/bin/sh
# Run from anywhere, with the existing local Proof.Framework build.
set -eu
cd "$(dirname "$0")/E827Submission"
out=$(mktemp -d)
trap 'rm -r "$out"' EXIT
export LEAN_NUM_THREADS=1
export LEAN_PATH="$out:$(lake env printenv LEAN_PATH)"
lean_bin="$(lake env which lean)"
"$lean_bin" --version
"$lean_bin" -j1 -R .. -o "$out/E827Orthocentric.olean" ../E827Orthocentric.lean
"$lean_bin" -j1 -R .. -o "$out/E827Direction.olean" ../E827Direction.lean >"$out/axioms"
cat "$out/axioms"
diff -u ../E827DirectionAxioms.txt "$out/axioms"
