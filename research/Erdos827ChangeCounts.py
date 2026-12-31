"""Integer checks supplementing the witness switching arguments."""

from itertools import combinations as C
from math import comb
from collections import Counter
from Erdos827SpreadCounts import color

if not __debug__:
    raise SystemExit("Enable assertions")


def six():
    # Reconstruct colors on complementary pairs and verify sharpness
    # for abstract colorings via all 15 actual swap tests.
    V = frozenset(range(6))
    P = [frozenset(t) for t in C(range(6), 3) if 0 in t]

    def orient(a, b):
        return b if len(a & b) == 1 else V - b

    def pair(a, b):
        b = orient(a, b)
        return tuple(sorted((a & b) | (V - (a | b))))

    for k in range(2, 6):
        counts = Counter()
        for block in C(P, k):
            a, *rest = block
            if not all(len(orient(a, b) & orient(a, c)) == 1 for b, c in C(rest, 2)):
                continue
            used = {pair(b, c) for b, c in C(block, 2)}
            counts[len(used)] += 1
        print("block size, distribution of distinct swaps", k, dict(counts))
        assert set(counts) == {2: {1}, 3: {3}, 4: {3}, 5: set()}[k]
    R = {}
    for i, block in enumerate(["012 013 024", "014 015 025", "023 034 045"]):
        rows = [frozenset(map(int, t)) for t in block.split()]
        for t in rows:
            a = rows[0] if t == rows[0] else orient(rows[0], t)
            R[a] = 2 * i
            R[V - a] = 2 * i + 1
    for t in C(V, 3):
        R.setdefault(frozenset(t), len(R))
    assert len(R) == 20
    T = list(R)
    assert all(R[a] != R[b] for a, b in C(T, 2) if len(a & b) == 2)

    def edges(x):
        return [(a, b) for a, b in C(T, 2) if x not in a | b and R[a] == R[b]]

    assert all(edges(x) for x in V)
    reusable = []
    for x, y in C(V, 2):

        def swap(t):
            return (t - {y}) | {x} if y in t else t

        if any(R[swap(a)] == R[swap(b)] for a, b in edges(x)):
            reusable.append((x, y))
    assert len(reusable) == 9
    print("abstract six-point reusable edges", reusable)


def cubes():
    for dimension in [3, 4]:
        n = 2**dimension
        adj = [sum(1 << (i ^ (1 << j)) for j in range(dimension)) for i in range(n)]
        best = [10**6] * (3 * n // 4 + 1)
        for mask in range(1 << n):
            count = bin(mask).count("1")
            if count >= len(best):
                continue
            cost = sum(
                bin(b & ~mask).count("1") for i, b in enumerate(adj) if mask >> i & 1
            )
            best[count] = min(best[count], cost)
        assert all(3 * c >= 2 * k for k, c in enumerate(best))
        print("cube dimension, minimum boundaries", dimension, best)
    assert sum(comb(6, d) * 2**d * 2 ** (6 - d) for d in [4, 5]) == 64 * 21
    print("successful incidence cap, deficit", 15 * 64, 6 * 64)


def counts():
    for t in range(1, 6):
        for m in range(1, t + 1):
            assert (5 - m) * max(0, 8 - 2 * t) >= 36 - 12 * t
    N = 13 * 66 * 5 // 2
    assert N == 2145
    print(
        "fully unmarked graph, edges, forced changes of both",
        comb(13, 5) * 40 // 2,
        (36 * comb(13, 5) - 12 * N) // 2,
    )
    assert (36 * comb(13, 5) - 12 * N) // 2 == 10296


def control():
    # The dispersed abstract control is not a planar realization.
    V = range(13)
    R = {frozenset(t): color(t) for t in C(V, 3)}
    N = 0
    for w in C(V, 5):
        if len(set(x // 2 for x in w)) != 5:
            continue
        pairs = [
            (a, b) for a, b in C([frozenset(t) for t in C(w, 3)], 2) if R[a] == R[b]
        ]
        assert len(pairs) == 1
        for x in w:
            if x == 12 or x % 2:
                continue

            def swap(t):
                return (t - {x}) | {x + 1} if x in t else t

            ((a, b),) = pairs
            assert R[a] == R[swap(a)] == R[swap(b)]
            N += 1
    assert N == 960
    print("nongeometric control, unchanged edges", N)


if __name__ == "__main__":
    six()
    cubes()
    counts()
    control()
