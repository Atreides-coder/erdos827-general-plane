#!/bin/sh
set -eu
cd "$(dirname "$0")"
py="$1"
d=$(mktemp -d)
trap 'rm -rf "$d"' EXIT
"$py" -c 'import flint; assert __debug__; print("python-flint",flint.__version__)'
testone () {
    key="$1"
    file="$2"
    shift 2
    echo "checking $key"
    nice -n 18 "$py" "Erdos827$file.py" "$@" > "$d/$key"
    cmp "$d/$key" "Erdos827$key.txt"
    tail -1 "$d/$key"
}
for key in GlobalCost Bridge BridgeH IsoJets IsoOrtho; do testone "$key" "$key"; done
testone PassiveMoreH PassiveMore
testone PassiveAudit PassiveAudit --verify
testone ExtraAudit PassiveAudit --verify --more
testone IsoReplay IsoReplay --verify
testone ConicReplay ConicReplay --verify
echo 'All new certificates reproduced.'
