"""Exact direction/position compatibility test for seven points.
Python >=3.10. Only standard library, exhaustive up to labelled permutations.
The geometric hypotheses are proved in Erdos827-零秩方向相容.md.
"""
from collections import Counter
from fractions import Fraction
from itertools import combinations, permutations
from math import lcm, factorial

if not __debug__:
    raise SystemExit("Assertions are required")

V = tuple(range(7))
edges = list(combinations(V, 2))
eid = {e: i for i, e in enumerate(edges)}
def edge(i, j):
    return eid[min(i,j), max(i,j)]

def move(p, t):
    return tuple(sorted(p[i] for i in t))

# Exhaustive enumeration on the complements of all marked four-sets.
def families():
    triples = list(combinations(V, 3))
    bit = {t: 1 << i for i, t in enumerate(triples)}
    es = [[eid[e] for e in combinations(t, 2)] for t in triples]
    contain = [[i for i, f in enumerate(es) if e in f] for e in range(21)]
    quads = [sum(bit[t] for t in combinations(q,3)) for q in combinations(V,4)]
    adj = [[b for b in quads if b >> i & 1] for i in range(35)]
    maps = [tuple(bit[move(p,t)] for t in triples) for p in permutations(V)]
    covered, visited = set(), set()
    def go(mask, counts, a):
        if mask in visited:
            return
        visited.add(mask)
        if counts.count(0) > 3*(14-len(a)):
            return
        if 0 in counts:
            choices = contain[counts.index(0)]
        else:
            if mask not in covered:
                orbit = {sum(m[i] for i in a) for m in maps}
                assert mask in orbit
                covered.update(orbit)
                yield sorted(tuple(sorted(set(V)-set(triples[i]))) for i in a), len(orbit)
            # A genuine cover may contain unnecessary blocks.
            choices = range(35)
        for i in choices:
            if mask >> i & 1 or any(counts[e] == 2 for e in es[i]):
                continue
            if any((mask & b).bit_count() >= 2 for b in adj[i]):
                continue
            c = counts.copy()
            for e in es[i]:
                c[e] += 1
            yield from go(mask | (1 << i), c, a+[i])
    yield from go(0, [0]*21, [])
    assert covered <= visited

# Each block is typed by an unordered axis pair or () for orthocentric.
def assignments(blocks, labelled):
    def has_neighbor(t):
        return any(len(set(t)&set(s)) == 3 for s in blocks)
    choices = {t: ([] if has_neighbor(t) else [()]) + list(combinations(t,2))
               for t in blocks}
    order = sorted(blocks, key=lambda t:(len(choices[t]), t))
    act = []
    for p in permutations(V):
        moved = [move(p,t) for t in order]
        if set(moved) != set(order):
            continue
        row = []
        for t in order:
            i = moved.index(t)
            row.append((i, {a: move(p,a) for a in choices[order[i]]}))
        act.append(row)
    assert len(act)*labelled == factorial(7)

    def nonminimal(a):
        # Prune only on a strict lexicographic decrease already decided.
        for row in act:
            for j, (i, table) in enumerate(row):
                if max(i,j) >= len(a):
                    break
                u = table[a[i]]
                if u != a[j]:
                    if u < a[j]:
                        return True
                    break
        return False

    def compatible(t,w,r,u):
        common = set(t)&set(r)
        if len(common) < 3:
            return True
        assert w and u
        if (set(w) <= common) == (set(u) <= common):
            return False
        # The apex of the isosceles face is on the witness axis.
        first, second = (w,u) if set(w) <= common else (u,w)
        return (set(second)&common) <= set(first)

    def go(a):
        if nonminimal(a):
            return
        if len(a) == len(order):
            yield tuple(zip(order,a))
            return
        t = order[len(a)]
        for w in choices[t]:
            if all(compatible(t,w,r,u) for r,u in zip(order,a)):
                yield from go(a+[w])
    yield from go([])

# Equation r[:21].x = r[-1]/2 mod 1. Never divide an integer row.
def normalize(r):
    if next((v for v in r[:-1] if v), 0) < 0:
        r = [-v for v in r]
    r[-1] %= 2
    return r

def form(pos, neg, sign=0):
    r = [0]*21+[sign]
    for e in pos:
        r[e] += 1
    for e in neg:
        r[e] -= 1
    return normalize(r)

def rows(sig):
    for t,w in sig:
        if not w:
            i = t[0]
            for j in t[1:]:
                yield form([edge(i,j)],[edge(*sorted(set(t)-{i,j}))],1)
        else:
            i,j = w
            k,h = sorted(set(t)-set(w))
            yield form([edge(i,j)], [edge(k,h)],1)
            for v in w:
                yield form([edge(v,k),edge(v,h)], [edge(i,j)]*2)

forbidden = [form([edge(i,j)],[edge(i,k)]) for i in V
             for j,k in combinations(set(V)-{i},2)]
forbidden += [form([edge(i,j),edge(k,h)], [edge(i,k),edge(j,h)])
              for i,j,k,h in combinations(V,4)]

def reduce_row(f, pivots, insert):
    while any(f[:-1]):
        i = next(i for i,v in enumerate(f) if v)
        if i not in pivots:
            if insert:
                pivots[i] = f
            return f
        if insert and f[i] < pivots[i][i]:
            f, pivots[i] = pivots[i], f
        q = f[i] // pivots[i][i]
        if not q:
            return f
        f = normalize([a-q*b for a,b in zip(f,pivots[i])])
    return f

def solutions(pivots):
    assert sorted(pivots) == list(range(20))
    vals = [Fraction(0)]*21  # last direction fixed to 0
    def go(i):
        if i < 0:
            yield tuple(vals)
            return
        r = pivots[i]
        y = Fraction(r[-1],2)-sum(r[j]*vals[j] for j in range(i+1,21))
        for k in range(r[i]):
            vals[i] = (y+k)/r[i] % 1
            yield from go(i-1)
    yield from go(19)

def test_position(t):
    """Try to reconstruct all points from the same directed lines.
    A failed modular identity is a characteristic-zero contradiction
    because a primitive n-th root specializes to any primitive n-th root.
    """
    n = lcm(*(v.denominator for v in t))
    x = [int(v*n) for v in t]
    if any(sum(a*b for a,b in zip(f,x)) % n == 0 for f in forbidden):
        return 0
    p = {32:97,36:37,60:61,96:97}[n]
    assert all(p%d for d in range(2,p) if d*d <= p)
    z = next(u for u in range(1,p) if pow(u,n,p)==1 and
             all(pow(u,k,p)!=1 for k in range(1,n)))
    v = [pow(z,k-x[0],p) for k in x]
    a,b = [0,1],[0,1]
    for j in range(2,7):
        h,k = v[edge(0,j)],v[edge(1,j)]
        assert h != k
        w = (1-k)*pow(h-k,-1,p) % p
        b.append(w)
        a.append(h*w % p)
    assert any((a[i]-a[j]-h*(b[i]-b[j])) % p != 0
               for (i,j),h in zip(edges,v))
    return n

def test(sig, orders):
    pivots = {}
    for row in rows(sig):
        f = reduce_row(row,pivots,True)
        if not any(f[:-1]) and f[-1]:
            return "inconsistent"
    if any(not any(reduce_row(f,pivots,False)) for f in forbidden):
        return "forced"
    stats = Counter(test_position(t) for t in solutions(pivots))
    orders.update(stats)
    return "directions" if set(stats) == {0} else "positions"

if __name__ == "__main__":
    total = Counter()
    orders = Counter()
    size = 0
    for blocks, labelled in families():
        hist = Counter(test(sig,orders) for sig in assignments(blocks,labelled))
        size += labelled
        total.update(hist)
        print(" ".join("".join(map(str,t)) for t in blocks),labelled,dict(hist))
    print("labelled supports:", size, "typed orbits:", sum(total.values()), dict(total))
    print("discrete solutions:", sum(orders.values()), "by order (0 = degenerate):", dict(orders))
    print("No compatible configuration.")
