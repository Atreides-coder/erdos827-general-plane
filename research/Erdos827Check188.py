"""Check the input classification, two-star inequality and R=86 arithmetic.
Run together with Erdos827Eleven86.cpp. No third-party packages.
Counts of minimal covers on ten points are taken from Table V of
Applegate, Rains & Sloane, https://neilsloane.com/doc/Me261.pdf .
"""

from collections import Counter
from itertools import combinations
from pathlib import Path

from Erdos827CoverRepresentatives import examples
from Erdos827StarPairs import stars

if not __debug__:
    raise RuntimeError("Keep assertions enabled")


def canonical(blocks):
    """Invariant via degree refinement, with individualization on ties."""
    degrees = [
        [sum((b >> i & 1) and (b >> j & 1) for b in blocks) for j in range(10)]
        for i in range(10)
    ]

    def rec(parts):
        while True:
            buckets = {}
            for k, group in enumerate(parts):
                for i in group:
                    signature = (
                        k,
                        *(tuple(sorted(degrees[i][j] for j in h)) for h in parts),
                    )
                    buckets.setdefault(signature, []).append(i)
            refined = [buckets[x] for x in sorted(buckets)]
            if len(refined) == len(parts):
                break
            parts = refined
        if len(parts) == 10:
            return tuple(
                sorted(
                    sum(1 << k for k, [i] in enumerate(parts) if b >> i & 1)
                    for b in blocks
                )
            )
        k = min((len(h), k) for k, h in enumerate(parts) if len(h) > 1)[1]
        return min(
            rec(parts[:k] + [[i], [j for j in parts[k] if j != i]] + parts[k + 1 :])
            for i in parts[k]
        )

    return rec([list(range(10))])


def check_cores():
    path = Path(__file__).with_name("Erdos827TenMinimal.txt")
    seen = set()
    for line in path.read_text().splitlines():
        raw = tuple(map(int, line.split()))
        blocks = set(raw)
        assert len(blocks) == len(raw)
        assert all(0 < x < 1024 and x.bit_count() == 4 for x in blocks)
        needed = set()
        for w in combinations(range(10), 5):
            full = sum(1 << i for i in w)
            hits = [full ^ (1 << i) for i in w if full ^ (1 << i) in blocks]
            assert hits
            if len(hits) == 1:
                needed.update(hits)
        assert blocks == needed
        code = canonical(blocks)
        assert code not in seen
        seen.add(code)
    counts = Counter(map(len, seen))
    assert counts == {50: 1, 52: 4, 53: 56, 54: 880}
    print("10-point minimal cores", sorted(counts.items()))


def check_nonminimal():
    # In the first two templates each missing block of a complete six
    # needs a duplicate purchase. In the third all blocks have >=4 privates.
    for idx, blocks in enumerate(examples(11)):
        private = Counter({b: 0 for b in blocks})
        for w in combinations(range(11), 5):
            hits = [b for b in combinations(w, 4) if b in blocks]
            assert hits
            if len(hits) == 1:
                private.update(hits)
        assert len(blocks) == 84
        if idx < 2:
            assert any(
                all(private[b] >= 5 for b in combinations(s, 4))
                for s in combinations(range(11), 6)
            )
        else:
            assert min(private.values()) >= 4
    possible = []
    for k in range(1, 85):
        for a in range(3):
            if (4 - a) * k <= 2 * (k + 2 - a) - 2:
                possible.append((k, a))
    assert possible == [(1, 0)]
    print(
        "84 + up to two extra purchases: only (one missing, no extra real) before intersection test"
    )


def charge(pentads, edges):
    avoid = Counter(sum(not w & edge for w in pentads) for edge in edges)
    return 3 * avoid[0] + avoid[1], avoid[0], avoid[1]


def check_stars():
    edges = list(map(frozenset, combinations(range(13), 2)))
    first = next(stars(0))
    best_all = 0
    for hub, limit in [(0, 62), (1, 57), (7, 51)]:
        hist = Counter()
        attempts = 0
        for other in stars(hub):
            attempts += 1
            if any(len(a & b) >= 4 for a in first for b in other):
                continue
            hist[charge(first + other, edges)] += 1
        assert attempts == 13860
        peak = max(hist)
        assert peak[0] == limit
        best_all = max(best_all, peak[0])
        print("hub", hub, "admissible", sum(hist.values()), "peak (score,D0,D1)", peak)
    minimum = 87 * 78 - best_all
    assert minimum == 6724
    for t, nu in [(6, 0), (6, 1), (6, 2), (7, 0)]:
        J = 188 - t - nu
        q = t + 2 * nu
        total = 36 * J + 28 * t + 35 * nu
        assert total == 36 * 188 - 8 * t - nu < minimum
        print("t, nu, J, q0, upper, lower", t, nu, J, q, total, minimum)
    # R is even. Enumerate permitted parameters using only the new R bound.
    allowed = [
        (m, s, E)
        for m in range(96)
        for s in range(287 - 3 * m)
        for E in range(48)
        if (m - s) % 2 == 0 and m - s - 2 * E >= 88
    ]
    assert {m - s - 2 * E for m, s, E in allowed} == {88, 90, 92, 94}
    assert max(s for m, s, E in allowed) == 5 and max(E for m, s, E in allowed) == 3


if __name__ == "__main__":
    check_cores()
    check_nonminimal()
    check_stars()
