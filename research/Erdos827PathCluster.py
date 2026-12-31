"""Small finite verification for the signed anchors of H(2,3)."""
import itertools as it

assert __debug__
V = set(range(7))
def label(i):
    return i//2 if i < 4 else i
def transverse(s):
    return len(set(map(label,s))) == len(s)
def weight(s):
    return sum(4 <= i <= 6 for i in s)
E = [frozenset(e) for e in it.combinations(sorted(V), 2) if transverse(e)]
assert len(E) == 19 and sum(map(weight, E)) == 18

def row(base, new):
    alltri = list(base) + list(new)
    if len(set(alltri)) != len(alltri):
        return
    if any(len(a&b&c) == 2 for a,b,c in it.combinations(alltri,3)):
        return
    # Three triangles on four points force the fourth one in this class.
    for a,b,c in it.combinations(alltri,3):
        if len(a|b|c) == 4 and not (len(alltri)==4 and len(frozenset.union(*alltri))==4):
            return
    marks = set()
    windows = set()
    lost = 0
    active = set()
    for a,b in it.combinations(alltri,2):
        p = a|b
        if len(p-V) != 1:
            continue
        if len(p) == 4:
            if not transverse(p):
                return
            marks.add(p)
            if a-V and b-V and weight(p)<3:
                active.add(p)
        if len(p) != 5:
            continue
        if transverse(p):
            windows.add(p)
        elif a-V and b-V:
            if len(set(map(label,p)))<4:
                return
            lost += 1
    q = sum(not any(m<=p for m in marks) for p in windows)
    return 2*q - sum(map(weight,new)) - len(active) - lost

for B in [[], [(0,4,5),(1,4,5)], [(4,5,6)]]:
    base = list(map(frozenset,B))
    for n in range(1,5-len(base)):
        best = -100
        total = 0
        # Permute exterior points to remove their names. Equal-label edges
        # can be ordered arbitrarily. For an empty base work at a single X.
        patterns = {(7,)*n} if not B else {tuple(sorted(t)) for t in it.product(range(7,7+n),repeat=n)
               if set(t)==set(range(7,max(t)+1))}
        for t in sorted(patterns):
            for q in it.product(E,repeat=n) if B else it.combinations(E,n):
                new = [s|{x} for x,s in zip(t,q)]
                v = row(base, new)
                if v is not None:
                    total += 1
                    best = max(best, v)
        print(len(base), n, total, best)
        assert best <= {0:0, 2:7, 1:6}[len(base)]
