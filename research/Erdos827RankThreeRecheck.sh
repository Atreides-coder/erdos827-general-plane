#!/bin/sh
# Recheck the computational interfaces in the rank-three mixed-window argument.
# Run sequentially. See the note for earlier lemmas not regenerated here.
set -eu
cd "$(dirname "$0")"
d="$(mktemp -d)"
trap 'rm -rf "$d"' EXIT
sh Erdos827TripleAttachment.sh > "$d/att.txt"
cmp "$d/att.txt" Erdos827TripleAttachment.txt
nice -n 15 clang++ -O3 -std=c++17 -fsanitize=undefined -fno-sanitize-recover=undefined Erdos827RootedLinks.cpp -o "$d/links"
nice -n 15 "$d/links" --six-overlap < Erdos827OverlapWeights.txt > "$d/flags.txt"
cmp "$d/flags.txt" Erdos827RankThreeWeights.txt
python3 Erdos827RankThreeBudget.py > "$d/budget.txt"
cmp "$d/budget.txt" Erdos827RankThreeBudget.txt
cat "$d/budget.txt"
nice -n 15 node Erdos827ParMarked.mjs > "$d/para.sing"
nice -n 15 Singular --no-rc -q < "$d/para.sing" > "$d/par.txt"
cmp "$d/par.txt" Erdos827ParMarked.txt
nice -n 15 node Erdos827MarkedThree.mjs > "$d/marked.txt"
cmp "$d/marked.txt" Erdos827MarkedThree.txt
nice -n 15 node Erdos827OneZeroRankThree.mjs > "$d/axis.txt"
nice -n 15 clang++ -std=c++17 -O2 Erdos827SixPaschRankThree.cpp -o "$d/axis"
nice -n 15 "$d/axis" >> "$d/axis.txt"
cmp "$d/axis.txt" Erdos827RankThreeAxis.txt
echo "All listed computations reproduced."
