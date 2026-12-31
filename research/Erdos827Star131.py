"""Three unmarked pentads on one seven-point star. Python 3.10+, C++17.
Run python3 Erdos827Star131.py. With --fresh, regenerate the ten-point archive.
With --leaf, only rerun the twelve-point extension and the terminal checks.
"""
from collections import Counter, defaultdict
from itertools import combinations, permutations
from pathlib import Path
from tempfile import TemporaryDirectory
import gzip
import subprocess
import sys

from Erdos827Ten55 import HERE, DATA, validate, generate
from Erdos827Eleven87 import stage, small_cores
from Erdos827FourSingles import split_cores
from Erdos827CoverHierarchy import price_core, sizes

if not __debug__:
    raise RuntimeError("Keep assertions enabled")


def rows(*blocks):
    return "".join(" ".join(map(str, sorted(b))) + "\n" for b in blocks)


def owners(B, n):
    # List holes under key 0 and private pentads under the unique owner's mask.
    p = defaultdict(list)
    for t in combinations(range(n), 5):
        w = sum(1 << i for i in t)
        hits = [w ^ (1 << i) for i in t if w ^ (1 << i) in B]
        if len(hits) <= 1:
            p[hits[0] if hits else 0].append(w)
    return p


def special(B):
    def send(x, p):
        return sum(1 << j for i, j in enumerate(p) if x >> i & 1)

    G = []
    for r in permutations(range(5)):
        for w in range(32):
            p = [2*r[i//2] + ((i & 1) ^ ((w >> (i//2)) & 1)) for i in range(10)]
            assert sorted(p) == list(range(10))
            if {send(x, p) for x in B} == B:
                G.append(p)
    assert len(G) == 240
    choices = set()
    for a, b, c in combinations([x for x in range(1024) if x.bit_count() == 2], 3):
        if (a & b) or (a & c) or (b & c):
            continue
        h = tuple(sorted((a | b, b | c, a | c)))
        if B.isdisjoint(h):
            choices.add(h)
    print("50-core, candidate stars", len(choices), flush=True)
    reps = []
    while choices:
        h = min(choices)
        orbit = {tuple(sorted(send(x, p) for x in h)) for p in G}
        assert h in orbit and orbit <= choices
        choices -= orbit
        reps.append(h)
    assert len(reps) == 10
    return "".join(rows(B, h) for h in reps)


def eleven(exe, ten):
    tables = stage(exe, ["triple-generate"], ten)
    counts = Counter()
    regular, fifty = [], []
    for line in tables.splitlines():
        S = set(map(int, line.split()))
        assert len(S) == len(line.split())
        B = {x for x in S if x.bit_count() == 4}
        h = S - B
        p = owners(B, 10)
        assert h == set(p[0]) and all(p[x] for x in B)
        counts[len(S), len(h)] += 1
        (fifty if len(S) == 50 else regular).append(B | h)
    print("Ten-point partial covers", sorted(counts.items()), flush=True)
    assert counts == {(50, 0): 1, (52, 0): 4, (52, 1): 1, (53, 0): 56,
                      (53, 1): 39, (54, 0): 880, (54, 1): 655}
    assert not stage(exe, ["triple-star"], special(fifty[0]))
    assert not stage(exe, ["triple-regular"], rows(*regular))


def star(x, y, z):
    return ((x & y & z).bit_count() == 1 and
            all((a & b).bit_count() == 3 for a, b in combinations((x, y, z), 2)))


def check84(B, H, old, D):
    if not D:
        p = owners(B, 12)
        if len(B) == 127:
            unused = [x for x in B-H if not p[x]]
            assert len(unused) == 1
            B = B - set(unused)
            p = owners(B, 12)
        assert len(B) == 126 and not p[0] and all(len(p[x]) >= 5 for x in B)
        return "126 subcover"
    assert len(B) == 127 and len(D) == 3
    # E is the only extra old purchase. It must repair one of the three
    # missing rows. The other two, u and v, must be designated pentads.
    pairs = 0
    for u, v in combinations(D, 2):
        if (u & v).bit_count() != 3:
            continue
        pairs += 1
        E = (set(D) - {u, v}).pop() ^ 2048
        assert E not in H
        for x in H:
            if len(old[x]) > 4 or (x | E) not in old[x]:
                continue
            # A non-real x inside the old designated Y needs E to help
            # and Y must itself be private for x.
            assert not any(star(u, v, Y) for Y in old[x])
    return "test old private" if pairs else "no pair"


def check85(B, Y, D):
    assert len(D) == 2 and (D[0] & D[1]).bit_count() == 4
    if len(B) == 128:
        return "adjacent"
    # The one unselected column has to cover at least one of D.
    assert len(B) == 127
    for u in D:
        for i in range(11):
            if not (u >> i & 1):
                continue
            g = u ^ (1 << i)
            assert g not in B
            deg = [sum(x >> j & 1 for x in B | {g}) for j in range(11)]
            assert (max(deg) > 44 or deg.count(44) > 1 or
                    any(t == 44 and not (Y >> j & 1) for j, t in enumerate(deg)))
    return "degree"


def twelve(exe, data):
    small_cores(data)
    for line in data.splitlines():
        A = set(map(int, line.split()))
        if len(A) == 84:
            p = owners(A, 11)
            if min(len(p[x]) for x in A) == 3:
                assert any(sum((x & w) == x and len(p[x]) >= 5 for x in A) == 15
                           for w in range(2048) if w.bit_count() == 6)
    groups = split_cores(data)
    H = set(map(int, groups[84, 4].split()))
    old = owners(H, 11)
    assert len(H) == 84 and min(len(old[x]) for x in H) >= 4
    reduced = []
    for line in groups[86, 3].splitlines():
        B = set(map(int, line.split()))
        p = owners(B, 11)
        one = {x for x in B if len(p[x]) == 1}
        assert len(one) == 1
        reduced.append(B - one)
    stats = Counter()
    for line in stage(exe, [], rows(H, *reduced)).splitlines():
        B = set(map(int, line.split()))
        assert len(B) == len(line.split())
        A = {x for x in B if x < 2048}
        D = [w for w in range(2048, 4096) if w.bit_count() == 5 and
             not any((w ^ (1 << i)) in B for i in range(12) if (w >> i) & 1)]
        if A == H:
            stats[check84(B, H, old, D)] += 1
        else:
            assert A in reduced
            Y, = owners(A, 11)[0]
            stats[check85(B, Y, D)] += 1
    print("Leaf checks", stats, flush=True)
    assert stats == {"126 subcover": 40, "no pair": 2160, "test old private": 9,
                     "adjacent": 49, "degree": 4}


def thirteen(exe, data):
    assert sizes(data) == {126: 3, 127: 2, 129: 139, 130: 678}
    cases = [r for r in data.splitlines() if len(r.split()) == 130
             and price_core(set(map(int, r.split()))) == "ordinary"]
    assert len(cases) == 611
    assert not stage(exe, [13, 190, 4], "\n".join(cases) + "\n")


def run():
    assert sys.argv[1:] in ([], ["--fresh"], ["--leaf"])
    with TemporaryDirectory() as tmp:
        def build(name):
            exe = Path(tmp) / name
            subprocess.run(["c++", "-O3", "-std=c++17", str(HERE / (name+".cpp")),
                            "-o", str(exe)], check=True)
            return exe

        if "--leaf" not in sys.argv:
            with gzip.open(DATA, "rt") as f:
                ten = f.read()
            validate(ten)
            if "--fresh" in sys.argv:
                assert generate().split() == ten.split()
            eleven(build("Erdos827Eleven87"), ten)
        cover = build("Erdos827CoverHierarchy")
        data = stage(cover, [11, 86],
                     (HERE / "Erdos827TenMinimal.txt").read_text())
        twelve(build("Erdos827Star131"), data)
        if "--leaf" not in sys.argv:
            thirteen(cover, stage(cover, [12, 130], data))
        print("All requested star checks passed.")


if __name__ == "__main__":
    run()
