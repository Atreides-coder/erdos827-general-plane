#!/bin/sh
set -eu
cd "$(dirname "$0")"
py="$1"
d=$(mktemp -d)
trap 'rm -rf "$d"' EXIT
"$py" -c 'import flint; assert __debug__; print("python-flint",flint.__version__)'
testone () {
    key="$1"
    shift
    echo "checking $key"
    nice -n 18 "$py" "Erdos827$key.py" "$@" > "$d/$key"
    cmp "$d/$key" "Erdos827$key.txt"
    tail -1 "$d/$key"
}
testone MovingProof eb
for key in RayReplay RayMinus RaySums RayDiags RayLevel RayCenters PoleCheck RayChord; do testone "$key"; done
n=0
while test "$n" -lt 33; do
    echo "checking finite limit $n"
    nice -n 18 "$py" Erdos827SameTest.py "$n" >> "$d/SameTest"
    n=$((n+1))
done
cmp "$d/SameTest" Erdos827SameTest.txt
for key in MirrorBase MirrorAux MirrorShifts MirrorCross MirrorTranslate MirrorCover; do testone "$key"; done
echo 'All second-kind rank-two certificates reproduced.'
