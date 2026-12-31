"""Small arithmetic and incidence cross-checks. These do not verify the
geometric lemmas or the input inequalities of the covering argument.
"""

from itertools import combinations
from math import comb

if not __debug__:
    raise SystemExit("Enable assertions")

V = frozenset(range(6))
quads = list(map(frozenset, combinations(V, 4)))
assert len(quads) == 15
for mask in range(1 << 15):
    if mask.bit_count() < 7:
        continue
    good = [w for i, w in enumerate(quads) if mask >> i & 1]
    assert any(len(w & v) == 3 for w, v in combinations(good, 2))
    assert not any(all(set(p) <= w for w in good) for p in combinations(V, 2))
    if all(sum(w <= V - {i} for w in good) <= 4 for i in V):
        assert len(good) <= 12

for n, target in ((5, 4), (6, 8)):
    best = 0
    for k in range(n + 1):
        for r in range(k // 2 + 1):
            pairs = [{2 * i, 2 * i + 1} for i in range(r)]
            hits = [
                w
                for w in quads
                if max(w) < n
                and len(w & set(range(k))) == 3
                and any(p <= w for p in pairs)
            ]
            best = max(best, len(hits))
            if len(hits) >= 7:
                assert (k, r) == (4, 2)
    assert best == target

# A five-point subtable charged by the proof determines the three old
# vertices. The choice of the fourth is unique by the midpoint argument.
tested = 0
for K in map(frozenset, combinations(V, 4)):
    eligible = [w for w in quads if len(w & K) == 3]
    for omit in [None, *eligible]:
        good = set(eligible) - {omit}
        for x in V:
            count = 0
            for i in K - {x}:
                kept = [w for w in good if i not in w]
                if len(kept) == 2:
                    assert kept[0] & kept[1] == K - {i}
                    count += 1
            assert 3 * (len(good) - 6) <= 2 * count
            tested += 1

total = 8 * (comb(13, 4) - 78 * 5) + 28 * (comb(12, 3) - 12 * 5 - comb(12, 2))
excess = total - 6 * comb(12, 5) - 2 * comb(12, 4) // 3
assert (total, excess) == (5232, 150)
assert ((excess + 8) // 9, (excess + 5) // 6) == (17, 25)
print(tested, "exceptional incidences checked; anchor bounds 17, 25")

# Minimize both bounds jointly. For fixed J the worst q is the least allowed.
for covered, target in ((False, 230), (True, 237)):
    best = 10**6
    for j in range(391):
        q = max(187 - j, 725 - 4 * j, 0)
        if covered and q:
            continue
        for e in range(391 - j):
            best = min(best, max(2 * j + q - 143 + 2 * e, 3 * j + q - 286 - 15 * e))
    assert best == target
    print("every pentad has a bad four-set" if covered else "unrestricted", best)
