#!/bin/sh
# From project root: sh Erdos827Audit28.sh
# Optional arg ordinary to replay only the last projection and seven-label test.
set -eu
d="$(mktemp -d "${TMPDIR:-/tmp}/erdos827audit.XXXXXXXX")"
echo "audit logs: $d"
p=${PYTHON:-python3}
f=${FLINT_PREFIX:-/opt/homebrew}
compile() { nice -n 15 c++ -std=c++17 -O3 "Erdos827$1.cpp" -o "$d/$1"; }
flint() { nice -n 15 c++ -std=c++20 -O3 -I"$f/include" -L"$f/lib" "Erdos827$1.cpp" -lflint -o "$d/$1"; }
run() {
 target=$1; shift
 nice -n 15 "$@" >"$d/$target.out" 2>"$d/$target.log"
 echo "finished $target"
}
compare() { cmp "$d/$1.out" "Erdos827$1.txt"; echo "$1 matched"; }
if [ "${1:-}" != ordinary ]; then
 compile SixPairs
 run SixPairs "$d/SixPairs"
 compare SixPairs
 compile SixMirror
 run SixMirror "$d/SixMirror" <"$d/SixPairs.out"
 compare SixMirror
 flint SixTest
 run SixRemaining "$d/SixTest"
 compare SixRemaining
 run SixMirrorRemaining "$d/SixTest" mirror
 compare SixMirrorRemaining
 run SixRank node Erdos827SixRank.mjs "$d/SixRemaining.out" "$d/SixMirrorRemaining.out"
 cat "$d/SixRank.out"
 grep -qx 'open 0' "$d/SixRank.out"
 for m in SevenGlue EightGlue FanoExtension FanoPacking OneMarkNine; do
   compile "$m"
   run "$m" "$d/$m"
 done
 run distinct "$d/FanoPacking" distinct
 grep -F ' Exhaustive' "$d/SevenGlue.log"
 grep ' hit nodes ' "$d/EightGlue.log"
 tail -1 "$d/FanoExtension.log"
 tail -1 "$d/FanoPacking.log"
 tail -1 "$d/distinct.log"
 tail -1 "$d/OneMarkNine.log"
 grep -q 'total 30409 remain 0,' "$d/OneMarkNine.log"
fi
flint OrdinaryChord
run chord0 "$d/OrdinaryChord"
run chord1 "$d/OrdinaryChord" neg
run chords "$p" -B Erdos827SingleTarget.py "$d/chord0.out" "$d/chord1.out"
cmp "$d/chords.log" Erdos827OrdinaryChord.txt
nice -n 15 c++ -std=c++20 -O3 Erdos827SingleTarget.cpp -o "$d/SingleTarget"
run SingleTarget "$d/SingleTarget" < "$d/chords.out"
compare SingleTarget
cat "$d/SingleTarget.out"
