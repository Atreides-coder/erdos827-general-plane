"""Integer upper bound on marked xy-triples in the ordered two-row lemma.
No coordinates are sampled. An interval (i,j) refers to distinct blocks i//2,j//2.
"""
from functools import lru_cache
from itertools import combinations


def bound(n):
    def rows(p, q):
        yield ()
        for i in range(p, n):
            for j in range(max((i//2+1)*2, q), n):
                for suffix in rows(i+1, j+1):
                    yield ((i,j),) + suffix

    L = list(rows(0,0))
    W = list(combinations(range(n),3))
    def mask(pred):
        return sum(1 << k for k,w in enumerate(W) if pred(*w))

    edges = {(i,j):mask(lambda a,b,c: i in (a,b,c) and j in (a,b,c))
             for i,j in combinations(range(n),2)}
    def cover(row):
        bits = 0
        for e in row:
            bits |= edges[e]
        return bits
    cov = list(map(cover, L))
    order = sorted(range(len(L)), key=lambda i: -cov[i].bit_count())
    # For X_ij=X_jk in one row, k decreases strictly as i increases.
    def middle(j, p, q):
        yield 0
        for i in range(p, (j//2)*2):
            for k in range(q-1, (j//2+1)*2-1, -1):
                for suffix in middle(j, i+1, k):
                    yield (1 << W.index((i,j,k))) | suffix

    caps = [2*min((j//2)*2, n-(j//2+1)*2) for j in range(n)]
    cuts = {(j,i):list(middle(j,i+1,n)) for j in range(n) for i in range(-1,j)}
    cat = [mask(lambda a,b,c: b==j and a//2 < b//2 < c//2) for j in range(n)]

    @lru_cache(None)
    def extra(j, missing, a, b):
        return max(((u|v) & missing).bit_count() for u in cuts[j,a] for v in cuts[j,b])

    opt = 0
    cap = sum(caps)
    for i in order:
        a, x = cov[i], L[i]
        ux = {r:l for l,r in x}
        for j in order:
            b = cov[j]
            if a.bit_count()+b.bit_count()+cap <= opt:
                break  # remaining b are no larger
            both = a | b
            score = both.bit_count()
            if score+cap <= opt:
                continue
            if score+sum(min((c & ~both).bit_count(),k) for c,k in zip(cat,caps)) <= opt:
                continue
            y = L[j]
            if any((m<=p and t>=q) or (p//2<m//2 and q>=t)
                   or (m==p and t//2!=q//2) for m,t in x for p,q in y):
                continue  # containment and common direction tests
            uy = {r:l for l,r in y}
            total = score+sum(extra(k,c & ~both,ux.get(k,-1),uy.get(k,-1))
                              for k,c in enumerate(cat) if c & ~both)
            opt = max(opt,total)
    print("endpoints",n,"rows",len(L),"mixed",len(W),"max marked in relaxation",opt,
          "unmarked at least",len(W)-opt)
    return opt


if __name__ == "__main__":
    for n, result in [(4,4),(6,16),(8,44),(10,86)]:
        assert bound(n)==result
