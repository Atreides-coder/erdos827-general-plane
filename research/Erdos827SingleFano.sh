#!/bin/sh
# After the previous SingleTarget pipeline, pass chord0 chord1 sel827.
# If needed set PYTHON and CPPFLAGS/LDFLAGS for the local FLINT installation.
set -eu
test "$#" -eq 3
d=$(mktemp -d)
trap 'rm "$d"/* ; rmdir "$d"' EXIT
sed 's/histogram\[marks.size()\]++;/histogram[marks.size()]++; for(int e:T) cerr << e << " "; cerr << "\\n";/' Erdos827SingleTarget.cpp > "$d/rows.cpp"
c++ -std=c++20 -O2 "$d/rows.cpp" -o "$d/rows"
"$d/rows" < "$3" > "$d/rows.log" 2> "$d/tables"
diff -u Erdos827SingleTarget.txt "$d/rows.log"
c++ -std=c++20 -O2 ${CPPFLAGS:--I/opt/homebrew/include} ${LDFLAGS:--L/opt/homebrew/lib} Erdos827SingleFano.cpp -lflint -o "$d/helper"
"${PYTHON:-python3}" Erdos827SingleFano.py "$1" "$2" "$d/tables" "$d/helper"
