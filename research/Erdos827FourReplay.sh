#!/usr/bin/env bash
set -eu
cd "$(dirname "$0")"
python_bin="$1"
dir=$(mktemp -d)
trap 'rm -rf "$dir"' EXIT
"$python_bin" -c 'import flint; assert __debug__; print("python-flint",flint.__version__)'
"$python_bin" Erdos827FourParam.py --audit > "$dir/a"
cmp "$dir/a" Erdos827FourParamAudit.txt
"$python_bin" Erdos827FourParam.py > "$dir/p"
cmp "$dir/p" Erdos827FourParam.txt
echo '19 base fields verified'
"$python_bin" Erdos827FourMotion.py > "$dir/m"
cmp "$dir/m" Erdos827FourMotion.txt
echo '741 cases verified'
"$python_bin" Erdos827FourAudit.py > "$dir/c"
cmp "$dir/c" Erdos827FourAudit.txt
echo 'Independent radius and label checks passed'
"$python_bin" Erdos827TwoMovingChords.py

