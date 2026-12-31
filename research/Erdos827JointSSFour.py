"""Six anchors, degree four. Necessary label conditions only. Standard Python 3."""
from itertools import combinations
from collections import defaultdict
assert __debug__

S = 'xLcdef'
E = {''.join(p): frozenset(p) for p in combinations(S, 2)}
W = ('xLce', 'xLcf', 'xLde', 'xLdf', 'xcef', 'xdef', 'Lcef', 'Ldef', 'cdef')
old = [('xLc', 'xLd'), ('xLe', 'xLf')] + [(t,) for t in map(''.join, combinations(S, 3))
        if t not in ('xLc', 'xLd', 'xLe', 'xLf', 'xcd', 'xef', 'Lcd', 'Lef')]
def norm(e):
    return {'xd': 'xc', 'Ld': 'Lc'}.get(e, e)
def outer(e):
    return bool(E[e] & set('ef'))
labels = [e for e in E if e == norm(e)]
O = ['%02d'%i for i in range(len(old))]
def join(st, a, b):
    i, j = st[a], st[b]
    if i == j:
        return st
    return {e:(i if k == j else k) for e,k in st.items()}
def parts(st):
    groups = defaultdict(list)
    for e, k in st.items():
        groups[k].append(e)
    return tuple(sorted(tuple(g) for g in groups.values()))
def good(k,star_bound):
    reserved = []
    for g in k:
        edges = [a for a in E if norm(a) in g]
        hits = [int(x) for x in g if x in O]
        if len(hits) > 1:
            return False
        if hits:
            if any(not outer(a)  for a in edges):
                return False
            if any(E[a] <= set(t) for a in edges for t in old[hits[0]]):
                return False
        if any(E[a]&E[b] and norm(a)!=norm(b) for a,b in combinations(edges,2)):
            return False
        if hits:
            reserved.extend(a for a in edges if outer(a))
    # Impose cubic theorem
    for j,l in [('e','f'),('f','e')]:
        for z,y in [('x','L'),('L','x')]:
            if any(z+j in g and y+'c' in g for g in k) and any((y+l in g and z+'c' in g) or ('ef' in g and z+'c' in g) or ('xL' in g and any(i+l in g for i in 'cd')) for g in k):return False
    if not star_bound:
        if len(reserved)>2: return False
    else:
        if len(set(reserved)-{'ef'})>2: return False
        if any(sum(v in E[a] for a in reserved)>2 for v in 'ef'): return False
    if any("xL" in g and (("ce" in g and "df" in g) or ("cf" in g and "de" in g)) for g in k):return False
    return True
def search(star_bound):
    initial = {a:a for a in labels + O}
    pool = {parts(initial):initial}
    counts = []
    for w in W:
        window = frozenset(w)
        opts = [(norm(a),norm(b)) for a,b in combinations(E,2)
                if E[a]|E[b] == window]
        opts += [(norm(a),o) for a in E for o in O
                 if any(E[a]|set(t) == window for t in old[int(o)])]
        new = {}
        for st in pool.values():
            for a,b in opts:
                nxt = join(st, a, b)
                k = parts(nxt)
                if k not in new and good(k,star_bound):
                    new[k] = nxt
        pool = new
        counts.append(len(pool))
    print('window counts', counts)

    return pool

assert not search(False)
assert not search(True)
