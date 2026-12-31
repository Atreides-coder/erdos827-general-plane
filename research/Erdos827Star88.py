"""Exact partial coverings, reducing the 88-purchase eleven-point case.
Use Python 3.10+ and a C++17 compiler. Run single-threaded. Use --fresh to
rebuild the 9- and 10-point archives. Add --cross to compute four-hole
prefixes a second way by direct search. Use --last alone to check only
the 172 archived ten-point tables and the two final extension tests.
"""

import gzip
import subprocess
import sys
from collections import Counter
from itertools import combinations, permutations
from pathlib import Path
from tempfile import TemporaryDirectory

from Erdos827Packing132 import HERE, compile_tool
from Erdos827Star131 import special

if not __debug__:
    raise SystemExit("Enable assertions")


def star(h):
    return any(
        (a & b & c).bit_count() == 1
        and all((x & y).bit_count() == 3 for x, y in combinations([a, b, c], 2))
        for a, b, c in combinations(h, 3)
    )


def split(row):
    return tuple([x for x in row if x.bit_count() == k] for k in [4, 5])


def validate(rows, n):
    pentads = [
        (w, [w ^ (1 << j) for j in range(n) if w >> j & 1])
        for w in range(1 << n)
        if w.bit_count() == 5
    ]
    for row in rows:
        b, h = map(set, split(row))
        assert len(b) + len(h) == len(row) and all(0 < x < 1 << n for x in row)
        assert all((x & y).bit_count() <= 3 for x, y in combinations(h, 2))
        private = set()
        for w, g in pentads:
            hits = b.intersection(g)
            assert bool(hits) == (w not in h)
            if len(hits) == 1:
                private.update(hits)
        assert private == b


def orbit8(row):
    # Eight points, fourteen blocks. The new vertex has to be the centre.
    b = set(row)

    def send(x, p):
        return sum(1 << p[j] for j in range(8) if x >> j & 1)

    group = [p for p in permutations(range(8)) if {send(x, p) for x in b} == b]
    candidates = set()
    for a, c, d in combinations([x for x in range(256) if x.bit_count() == 2], 3):
        if a & c or a & d or c & d:
            continue
        u = tuple(sorted((a | c, c | d, a | d)))
        if b.isdisjoint(u):
            candidates.add(u)
    assert len(group) == 1344 and len(candidates) == 224
    rep = min(candidates)
    assert {tuple(sorted(send(x, p) for x in rep)) for p in group} == candidates
    return [row, rep]


def read(data):
    return [tuple(map(int, line.split())) for line in data.splitlines()]


def run(tool, mode, rows):
    print(Path(tool).name, mode, len(rows), "input rows", flush=True)
    data = "".join(" ".join(map(str, r)) + "\n" for r in rows)
    return read(subprocess.check_output([tool, *mode.split()], input=data, text=True))


def archive(name):
    with gzip.open(HERE / name, "rt") as stream:
        return read(stream.read())


def generate(tmp, ext):
    levels = compile_tool("Erdos827CoverHierarchy", tmp)
    partial = compile_tool("Erdos827Eleven87", tmp)
    b8 = [(15,)]
    for n, k in [(6, 3), (7, 9), (8, 18)]:
        b8 = run(levels, f"{n} {k}", b8)
    b9 = archive("Erdos827Nine33.txt.gz")
    b10 = archive("Erdos827Ten55.txt.gz")
    if "--fresh" in sys.argv:
        assert run(levels, "9 33", b8) == b9
        assert run(levels, "10 55", b9) == b10
    # Large maximum degree on eleven points.
    # The 56-item lower bound used when filling the fourth hole.
    test = run(partial, "triple-generate", b10)
    assert len(test) == 1636 and not any(star(split(r)[1]) for r in test)
    old10 = run(partial, "generate", b10)
    big = [r for r in old10 if 51 <= len(r) <= 54 and len(split(r)[1]) <= 2]
    big.sort(key=lambda r: (-len(r), len(split(r)[1])))
    assert len(big) == 1744
    (base,) = [r for r in old10 if len(r) == 50]
    assert not run(ext, "fifty", read(special(set(base))))
    assert not run(ext, "high", big)
    # Low maximum degree on eleven points. Classify ten-point stars.
    old9 = run(partial, "nine", b9)
    old8 = run(partial, "eight", b8)
    assert len(old9) == 28673 and len(old8) == 229
    validate(old9, 9)
    validate(old8, 8)
    small = [r for r in old9 if len(r) <= 32 or star(split(r)[1])]
    assert len(small) == 1007
    intact = [r for r in small if star(split(r)[1])]
    assert len(intact) == 1 and len(intact[0]) == 33 and len(split(intact[0])[1]) == 3
    t3 = run(ext, "ten3", [r for r in small if len(split(r)[1]) in (0, 1, 3)])
    # Degree 23 with all three outside degrees 22.
    (b,) = [r for r in old8 if len(r) == 14]
    regular = run(ext, "symmetric", orbit8(b))
    regular += run(ext, "nine3", [r for r in old8 if len(r) > 14])
    regular = sorted(set(regular))
    assert len(regular) == 582
    validate(regular, 9)
    assert all(len(r) == 34 and star(split(r)[1]) for r in regular)
    t3 += run(ext, "regular", intact + regular)
    t3 = sorted(set(t3))
    t4 = run(ext, "fourth", t3)
    if "--cross" in sys.argv:
        assert t4 == run(ext, "ten4", small)
    return sorted(set(t3 + t4))


def main(tmp):
    ext = compile_tool("Erdos827Star88", tmp)
    roots = archive("Erdos827TenStar56.txt.gz")
    if sys.argv[1:] != ["--last"]:
        assert set(sys.argv[1:]) <= {"--fresh", "--cross"}
        assert generate(tmp, ext) == roots
    assert len(roots) == len(set(roots)) == 172
    t3 = [r for r in roots if len(split(r)[1]) == 3]
    t4 = [r for r in roots if len(split(r)[1]) == 4]
    assert (len(t3), len(t4)) == (164, 8)
    assert run(ext, "fourth", t3) == t4
    print("Ten point inputs", Counter(len(split(r)[1]) for r in roots), flush=True)
    validate(roots, 10)
    assert all(len(r) == 56 and star(split(r)[1]) for r in roots)
    out = run(ext, "outside", roots)
    print("Surviving eleven-point partial tables:", len(out))
    if out:
        print(out[0])
        raise SystemExit("Further verification needed")
    # Second search ignores degree bounds and the shape of the new hole.
    relaxed = compile_tool("Erdos827Packing133", tmp)
    prefixes = [(4 - len(h), *b) for b, h in map(split, roots)]
    assert not run(relaxed, "check-star", prefixes)
    print("Relaxed extensions: 0")


if __name__ == "__main__":
    with TemporaryDirectory() as tmp:
        main(tmp)
