"""Exhaust the single-mark exceptional case, Python 3.10+.
The 7 old labels are 0,...,6. 012 is the support of the sole new
shared-edge comparison. 3456 may have at most one old comparison.
For O, 01 is the common old base. For H, 01 and 02 have equal new radii.
The test permits a spurious old mark and unused extra collisions.
"""

from itertools import combinations as choose, product


def mask(*points):
    return sum(1 << i for i in points)


def bits(m):
    while m:
        x = m & -m
        yield x
        m ^= x


edges = sorted(mask(*p) for p in choose(range(7), 2))
ww = sorted(mask(*p) for p in choose(range(7), 4))
win = {w: 1 << i for i, w in enumerate(ww)}


def dmask(group):
    return sum(win[x | y] for x, y in choose(group, 2) if not x & y)


def emask(group):
    return sum(1 << edges.index(e) for e in group)


group = [
    g
    for k in range(4)
    for g in choose(edges, k)
    if not any(x & y for x, y in choose(g, 2))
]
be = {1 << i: [] for i in range(21)}
bw = {1 << i: [] for i in range(35)}
for g in group:
    pair = (emask(g), dmask(g))
    for k in bits(pair[0]):
        be[k].append(pair)
    for k in bits(pair[1]):
        bw[k].append(pair)


# Assign old triangles to any uncovered windows. Reusing the same triangle
# is allowed. Every old triple has a unique color, and equal-colored old
# triples sharing an edge must use 3456. In the H branch, an old triple containing a
# same-color hit edge would give a forbidden additional O comparison.
def possible(rem, used=(), m=0):
    if not rem:
        return True
    k = ww[(rem & -rem).bit_length() - 1]
    for e, v in zip(hit, color):
        if e & k != e:
            continue
        for x in bits(e):
            T = k ^ x
            if H and any(T & g == g and v == t for g, t in zip(hit, color)):
                continue
            if (T, v) in used:
                if possible(rem & (rem - 1), used, m):
                    return True
                continue
            new = m
            for U, u in used:
                if U == T:
                    break
                if u == v and (U & T).bit_count() == 2:
                    if U | T != 120 or new:
                        break
                    new = 1
            else:
                if possible(rem & (rem - 1), used + ((T, v),), new):
                    return True
    return False


# L = edges whose radius class has not been chosen yet.
# r = remaining windows. f = those containing no hit edge, forced to use D.
# Each ordinary matching of q<=3 edges covers at most q windows.
# The bound 4*len(hit)+2 for M is proved in the accompanying note.
def dfs(L, r, f):
    global tries, leaves
    tries += 1
    if (
        f.bit_count() > L.bit_count()
        or r.bit_count() > L.bit_count() + 4 * len(hit) + 2
    ):
        return
    if not r or not L:
        if not f:
            leaves += 1
            if possible(r):
                raise ValueError((special, hit, color, L, r, f))
        return
    for q, u in bw[f & -f] if f else be[L & -L]:
        if q & L == q:
            dfs(L ^ q, r & ~u, f & ~u)


W = sum(win[w] for w in ww if w & 7 != 7 and w != 120)
print("type hits nodes leaves survivors")
for H in [0, 1]:
    for nh in [1, 2, 3]:
        tries = leaves = 0
        for hit in group:
            if len(hit) != nh:
                continue
            if not H and 3 not in hit:
                continue
            if H and (3 in hit or 5 in hit):
                continue
            # Complete the unique nonmatching color (H), including zero or more
            # edges disjoint from 012. Its color does not hit any old triple.
            special = (
                [()]
                if not H
                else [
                    (3, 5) + g
                    for g in group
                    if all(not e & 7 and e not in hit for e in g)
                ]
            )
            for color in product(*[range(i + 1) for i in range(nh)]):
                if any(color[i] > 1 + max(color[:i]) for i in range(1, nh)):
                    continue
                m = sum(
                    win[e | f]
                    for (e, c), (f, d) in choose(zip(hit, color), 2)
                    if c == d
                )
                y = sum(win[w] for w in ww if any(w & e == e for e in hit))
                for s in special:
                    r = W & ~(m | dmask(s))
                    L = (1 << 21) - 1 - emask(hit) - emask(s)
                    dfs(L, r, r & ~y)
        print("H" if H else "O", nh, tries, leaves, 0)
