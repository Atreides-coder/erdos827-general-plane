#!/bin/sh
# Run inside a fresh copy of the package. Use PYTHON pointing to a python-flint installation.
set -eu
cd "$(dirname "$0")"
p=${PYTHON:-python3}
d=$(mktemp -d "${TMPDIR:-/tmp}/erdos827common.XXXXXXXX")
export PYTHON="$p"
export PYTHONDONTWRITEBYTECODE=1
echo "Logs $d"
"$p" -B Erdos827CommonFactorCheck.py > "$d/common"
cmp "$d/common" Erdos827CommonFactorCheck.txt
cat "$d/common"
sh Erdos827TripleAttachment.sh >"$d/attachment"
cmp "$d/attachment" Erdos827TripleAttachment.txt
head -2 "$d/attachment"
sh Erdos827Audit28.sh >"$d/audit"
cat "$d/audit"
c=$(sed -n 's/^audit logs: //p' "$d/audit")
"$p" -B Erdos827SingleTargetControl.py "$c/chord0.out" "$c/chord1.out" 2>"$d/control"
sh Erdos827SingleFano.sh "$c/chord0.out" "$c/chord1.out" "$c/chords.out" > "$d/fano"
cmp "$d/fano" Erdos827SingleFano.txt
cat "$d/fano"
echo "Common-factor checks passed"
