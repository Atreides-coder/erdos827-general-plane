"""Recheck the 87-block exclusion and the R=90 consequence.

Use Python 3.10+ and a C++17 compiler. No third-party libraries.
Run python3 Erdos827Eleven87.py. Add --fresh to regenerate the ten-point
archive from five points as well. Runs one search at a time.
"""

from collections import Counter
from itertools import combinations, permutations
from pathlib import Path
from tempfile import TemporaryDirectory
import gzip
import subprocess
import sys

from Erdos827Ten55 import HERE, DATA, validate, generate
from Erdos827FourSingles import split_cores
from Erdos827CoverHierarchy import sizes, price_core

if not __debug__:
    raise RuntimeError("Enable assertions")


def stage(exe, args, rows):
    return subprocess.check_output([exe, *map(str, args)], text=True, input=rows)


def private(blocks):
    hits = Counter()
    for s in combinations(range(11), 5):
        w = sum(1 << i for i in s)
        owners = blocks.intersection(w ^ (1 << i) for i in s)
        assert owners
        if len(owners) == 1:
            hits[next(iter(owners))] += 1
    assert set(hits) == blocks
    return hits


def small_cores(rows):
    # Test even triples of blocks with singleton private sets, independently
    # of whether these three pentads are pairwise nonadjacent.
    counts = Counter()
    for line in rows.splitlines():
        blocks = set(map(int, line.split()))
        priv = private(blocks)
        if len(blocks) == 84:
            assert min(priv.values()) >= 3
            # To leave the pentad for a purchased facet with three
            # private pentads, BOTH extra ordinary blocks must help it.
            low = {x for x in blocks if priv[x] == 3}
            known = set()
            for x in low:
                for i in range(11):
                    if x >> i & 1:
                        continue
                    u = x | (1 << i)
                    if sum((y & u) == y for y in blocks) == 1:
                        known.add(u)
            help_max = max(
                sum((x | y) in known for x in low)
                for y in range(2048)
                if y.bit_count() == 4
            )
            assert (len(low), help_max) in {(4, 1), (0, 0), (6, 2)}
            continue
        unique = []
        for s in combinations(range(11), 5):
            w = sum(1 << i for i in s)
            owners = blocks.intersection(w ^ (1 << i) for i in s)
            if len(owners) == 1 and priv[next(iter(owners))] == 1:
                unique.append(w)

        def independent(S):
            return all((x & y).bit_count() <= 3 for x, y in combinations(S, 2))

        assert not any(map(independent, combinations(unique, 4)))
        if any(map(independent, combinations(unique, 3))):
            assert any(
                sum(x & s == x and priv[x] >= 4 for x in blocks) == 15
                for s in range(2048)
                if s.bit_count() == 6
            )
            counts["triple"] += 1
    assert counts["triple"] == 2
    print(
        "86-block cores: two independent triples, no independent quartet.", flush=True
    )


def orbit_rows(line):
    # The choice of ten labels is immaterial. Try permutations of the five
    # fixed pairs and their internal swaps, using only verified symmetries.
    B = set(map(int, line.split()))
    assert len(B) == 50

    def send(x, p):
        return sum(1 << j for i, j in enumerate(p) if x >> i & 1)

    group = []
    for r in permutations(range(5)):
        for w in range(32):
            p = [2 * r[i // 2] + ((i & 1) ^ (w >> (i // 2) & 1)) for i in range(10)]
            assert sorted(p) == list(range(10))
            if {send(x, p) for x in B} == B:
                group.append(p)
    assert len(group) == 240
    unseen = {x for x in range(1024) if x.bit_count() == 4} - B
    assert len(unseen) == 160
    rows = []
    while unseen:
        x = min(unseen)
        orbit = {send(x, p) for p in group}
        assert orbit <= unseen
        unseen -= orbit
        rows.extend((line, str(x)))
    assert list(map(int, rows[1::2])) == [23, 27, 86]
    return "\n".join(rows) + "\n"


def partial_tables(text):
    counts = Counter()
    H, rest = [], []
    supersets = {
        x: [x | (1 << i) for i in range(10) if not x >> i & 1]
        for x in range(1024)
        if x.bit_count() == 4
    }
    pentads = {x for x in range(1024) if x.bit_count() == 5}
    for line in text.splitlines():
        S = set(map(int, line.split()))
        assert len(S) == len(line.split())
        B, holes = S - pentads, S & pentads
        hits = Counter(y for b in B for y in supersets[b])
        assert pentads - hits.keys() == holes
        assert all(any(hits[y] == 1 for y in supersets[b]) for b in B)
        assert all((x & y).bit_count() <= 3 for x, y in combinations(holes, 2))
        counts[len(S), len(holes)] += 1
        (H if len(S) == 50 else rest).append(line)
    print("Partial tables", sorted(counts.items()), flush=True)
    assert len(H) == 1 and len(rest) == 58845
    return "\n".join(rest) + "\n", orbit_rows(H[0])


def high_costs(cover, stars, r11, r12):
    assert sizes(r12) == {126: 3, 127: 2, 129: 139, 130: 678}
    groups = split_cores(r11)
    for b, r, singles in ((84, 4, 8), (86, 4, 7)):
        assert not stage(cover, [12, 132, singles, b], groups[b, r])
    kept = {126: [], 129: [], 130: []}
    for row in r12.splitlines():
        B = set(map(int, row.split()))
        assert len(B) == len(row.split())
        if price_core(B) not in ("single", "disjoint"):
            kept[len(B)].append(row)
    assert {k: len(v) for k, v in kept.items()} == {126: 1, 129: 7, 130: 676}
    for cap, t in ((191, 9), (192, 12)):
        for rows, num in ((kept[129] + kept[130], t - 2), (kept[126], t)):
            assert not stage(cover, [13, cap, num], "\n".join(rows) + "\n")
    for n in (3, 4):
        subprocess.run([stars, str(n)], check=True)


def run():
    assert sys.argv[1:] in ([], ["--fresh"])
    with gzip.open(DATA, "rt") as f:
        ten = f.read()
    validate(ten)
    if sys.argv[1:]:
        assert generate().split() == ten.split()
    with TemporaryDirectory() as tmp:

        def build(stem):
            out = Path(tmp) / stem
            subprocess.run(
                [
                    "c++",
                    "-O3",
                    "-std=c++17",
                    str(HERE / (stem + ".cpp")),
                    "-o",
                    str(out),
                ],
                check=True,
            )
            return out

        cover, partial, stars = map(
            build,
            ["Erdos827CoverHierarchy", "Erdos827Eleven87", "Erdos827StarSupports"],
        )
        r11 = stage(cover, [11, 86], (HERE / "Erdos827TenMinimal.txt").read_text())
        assert sizes(r11) == {84: 3, 86: 229}
        small_cores(r11)
        regular, special = partial_tables(stage(partial, ["generate"], ten))
        assert not stage(partial, ["regular"], regular)
        assert not stage(partial, ["any"], special)
        r12 = stage(cover, [12, 130], r11)
        high_costs(cover, stars, r11, r12)
        subprocess.run([build("Erdos827StarCrossCheck")], check=True)
    print("All R=90 checks passed.")


if __name__ == "__main__":
    run()
