#!/bin/sh
set -eu
cd "$(dirname "$0")"
p="${1:-.venv-827/bin/python}"
dir="$(mktemp -d)"
trap 'rm -rf "$dir"' EXIT
"$p" -c 'assert __debug__'
node Erdos827RichFive.mjs Erdos827RichFive.txt
node Erdos827SixComplement.mjs Erdos827SixComplement.txt
"$p" Erdos827FullFiveRank.py
nice -n 10 "$p" Erdos827FullFive.py > "$dir/check"
cmp "$dir/check" Erdos827FullFive.txt
tail -6 "$dir/check"
