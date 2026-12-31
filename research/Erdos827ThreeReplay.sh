#!/bin/sh
set -eu
cd "$(dirname "$0")"
py="$1"
d=$(mktemp -d)
trap 'rm -rf "$d"' EXIT
"$py" -c 'import flint; assert __debug__; print("python-flint",flint.__version__)'
sh Erdos827TripleAttachment.sh > "$d/attachment"
cmp "$d/attachment" Erdos827TripleAttachment.txt
echo "Characteristic-zero label exclusions verified."
sh Erdos827FullFive.sh "$py"
for name in Erdos827DropPair Erdos827ForceThree Erdos827ThreeBudget; do
  nice -n 10 "$py" "$name.py" > "$d/$name"
  cmp "$d/$name" "$name.txt"
  echo "$name verified."
done
nice -n 10 "$py" Erdos827ThreeAudit.py --verify > "$d/pairs"
cmp "$d/pairs" Erdos827ThreeAudit.txt
head -1 "$d/pairs"
tail -3 "$d/pairs"
echo "All new certificates reproduced."

