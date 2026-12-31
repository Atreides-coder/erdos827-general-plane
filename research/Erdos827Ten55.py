"""Generate every required ten-point minimal cover from the unique five-point type.

python3 Erdos827Ten55.py           # regenerate and compare with the archive
python3 Erdos827Ten55.py --check   # validate the saved tables and old 941 types
"""

from collections import Counter
import gzip
from itertools import combinations
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

from Erdos827Check188 import canonical

HERE = Path(__file__).resolve().parent
DATA = HERE / "Erdos827Ten55.txt.gz"
LEVELS = {
    6: {3: 1}, 7: {7: 1, 9: 14}, 8: {14: 1, 17: 13, 18: 108},
    9: {30: 3, 31: 18, 32: 459, 33: 10569},
    10: {50: 1, 52: 4, 53: 56, 54: 880, 55: 23224},
}
if not __debug__:
    raise RuntimeError("Keep assertions enabled")


def generate():
    rows = "15\n"
    with TemporaryDirectory() as tmp:
        exe = Path(tmp) / "gen"
        subprocess.run(["c++", "-O3", "-std=c++17", str(HERE / "Erdos827CoverHierarchy.cpp"),
                        "-o", str(exe)], check=True)
        for n, counts in LEVELS.items():
            rows = subprocess.check_output([exe, str(n), str(max(counts))], input=rows, text=True)
            assert Counter(len(r.split()) for r in rows.splitlines()) == counts
            print(n, counts, flush=True)
    return rows


def validate(rows):
    # Also check each old private pentad by a different, forward incidence count.
    supersets = {x: [x | (1 << i) for i in range(10) if not x >> i & 1]
                 for x in range(1024) if x.bit_count() == 4}
    pentads = [x for x in range(1024) if x.bit_count() == 5]
    old = {canonical(set(map(int, r.split())))
           for r in (HERE / "Erdos827TenMinimal.txt").read_text().splitlines()}
    seen = set()
    counts = Counter()
    for r in rows.splitlines():
        blocks = tuple(map(int, r.split()))
        assert tuple(sorted(set(blocks))) == blocks
        assert blocks not in seen
        seen.add(blocks)
        hits = [0] * 1024
        for x in blocks:
            for y in supersets[x]:
                hits[y] += 1
        assert all(hits[y] for y in pentads)
        assert all(any(hits[y] == 1 for y in supersets[x]) for x in blocks)
        counts[len(blocks)] += 1
        if len(blocks) < 55:
            old.remove(canonical(blocks))
    assert not old and counts == LEVELS[10]
    print("Checked all archived covers, private sets and the 941 prior types.", counts)


if __name__ == "__main__":
    assert sys.argv[1:] in ([], ["--check"])
    with gzip.open(DATA, "rt") as f:
        rows = f.read()
    validate(rows)
    if len(sys.argv) == 1:
        assert generate().split() == rows.split()
        print("Regenerated the complete archive.")
