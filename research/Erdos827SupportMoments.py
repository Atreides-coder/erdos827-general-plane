"""Exact integer certificate of the 189-comparison forest bound.

The only auxiliary code is the existing class degree generator.
The selected classes are restricted to a prefix of at most fourteen.
"""
from collections import Counter
from functools import lru_cache
from itertools import combinations
from math import isqrt

from Erdos827TripleBudget import degrees

if not __debug__:
    raise SystemExit("Run without -O")


def bin2(n):
    """The polynomial n(n-1)/2, also used for negative n."""
    return n * (n - 1) // 2


LIMIT = 188
WINDOWS = 1287
M = [0] * 27
for size, collisions, degree_profile in degrees():
    M[size] = max(M[size], collisions)
print("M(1)..M(26):", M[1:])


@lru_cache(None)
def admits(prefix, outside_cap):
    """Necessary for a set of selected components and ANY allowed completion."""
    k = len(prefix)
    n = 286 - sum(prefix)
    # The smallest edge moment follows by balancing 3*n among 78 edges.
    d, extra = divmod(3 * n, 78)
    fmin = 78 * bin2(d) + extra * d
    required = max(4 * fmin - 15 * n, 2 * fmin - 7 * n, 0)
    if 10 * outside_cap < required:
        return False
    # Optional shortcut: simply keep these prefixes; never prune on it.
    if WINDOWS * required <= outside_cap * 45 * n:
        return True

    # Point counts are g_i = (66 - 6k) + sum_H (6 - d_i(H)).
    base = 66 - 6 * k
    deficit = [3 * (26 - m) for m in prefix]
    norms = [2 * M[m] - 390 + 11 * u for m, u in zip(prefix, deficit)]
    assert min(norms) >= 0
    gmax = (13 * bin2(base) + base * sum(deficit)
            + sum((s - u) // 2 for s, u in zip(norms, deficit))
            + sum(isqrt(s * t) for s, t in combinations(norms, 2)))

    # Any gap >= 3 makes the required side increase faster with F than 7F.
    for a in range(7):
        slack = 7 * fmin + gmax - a * 45 * n + bin2(a + 1) * WINDOWS
        for b in range(a + 3, 10):
            if (2 * (b-a) - 1) * (required - b * outside_cap) > slack:
                return False
    return True


cap = [[0] * 26 for _ in range(LIMIT + 1)]
for cost in range(LIMIT + 1):
    for largest in range(1, 26):
        cap[cost][largest] = cap[cost][largest-1]
        if cost >= largest:
            cap[cost][largest] = max(cap[cost][largest],
                                     M[largest+1] + cap[cost-largest][largest])


def accepts_prefixes(sizes, possible):
    used = 0
    for k, m in enumerate(sizes[:14], 1):
        used += M[m]
        if not admits(sizes[:k], possible-used):
            return False
    return True


stats = Counter()


def visit(left, largest, total, sizes):
    # An incomplete prefix may eventually stop or be extended.
    upper = total + cap[left][largest]
    if upper < WINDOWS:
        stats['capacity'] += 1
        return
    if not accepts_prefixes(sizes, upper):
        stats['moment'] += 1
        return
    if total >= WINDOWS:
        stats['checked stops'] += 1
        if accepts_prefixes(sizes, total):
            stats['surviving stops'] += 1
            raise AssertionError(sizes)
    for c in range(min(left, largest), 0, -1):
        visit(left - c, c, total + M[c+1], sizes + (c+1,))


visit(LIMIT, 25, 0, ())
print("pruned by remaining capacity or moment:", stats['capacity'], stats['moment'])
print("stops checked after pruning:", stats['checked stops'])
print("surviving stops with cost at most", LIMIT, ":", stats['surviving stops'])
