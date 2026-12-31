"""Small star-class check for the seven-anchor joint-hit lemma, Erdos 827."""
from itertools import combinations
from collections import Counter

if not __debug__:
    raise RuntimeError("Assertions are needed for the certificate")

WEAK = frozenset(range(6))
STRONG = frozenset((6,7))
POINTS = WEAK | STRONG
WINDOWS = [(frozenset(w), 2 if WEAK.issuperset(w) else 1)
           for w in combinations(POINTS,5) if len(STRONG.intersection(w))<=1]


def check(centre):
    edges = [frozenset((centre,i,j)) for i,j in combinations(POINTS-{centre},2)
             if len(STRONG.intersection((centre,i,j)))<=1]
    hist = Counter()
    eq = Counter()

    def visit(start, chosen, once, twice):
        if len(chosen)>=2:
            fixed = frozenset.intersection(*chosen)
            d = sum(len((t-fixed)&WEAK) for t in chosen)
            m = sum(len((t^u)&WEAK) for t,u in combinations(chosen,2) if len(t&u)==2)
            w = sum(weight for window,weight in WINDOWS
                    if sum(t<=window for t in chosen)>=2)
            hist[2*d+m-w] += 1
            assert w<=2*d+m
            if w==2*d+m:
                eq[len(chosen),w,d,m] += 1
                assert (len(chosen)==2 and len(fixed)==2 and d==m) or w==20
        for j in range(start,len(edges)):
            t = edges[j]
            e = t-{centre}
            if e & twice:
                continue
            visit(j+1, chosen+(t,), once|e, twice|(once&e))

    visit(0,(),frozenset(),frozenset())
    print('centre',centre,'families',sum(hist.values()),'minimum slack',min(hist))
    print('equality (faces,w,d,m)',sorted(eq.items()))


if __name__=="__main__":
    assert sum(weight for _,weight in WINDOWS)==42
    check(0)
    check(6)
