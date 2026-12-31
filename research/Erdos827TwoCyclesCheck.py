"""Independent of orbit classification. Uses Erdos827TwoCycles.py to generate transversal covers."""
from itertools import combinations
from collections import Counter
from Erdos827TwoCycles import diagrams, labels


def incompatible(p, q):
    # Chord p has slope -1/(t_i t_j). Its unordered pair of
    # magnitude indices, and sign of t_i t_j, are represented below.
    def data(pair):
        x,y=pair
        return frozenset((x//2,y//2)), (x+y)%2
    A,a=data(p)
    B,b=data(q)
    return bool(A & B) and (A,a)!=(B,b)


def angle_diff(i,k,h1,h2):
    # Coefficient vector for theta_Xi - theta_X(i+1), through k.
    r=Counter()
    for a,b,s in ((h1[k],i,1),(h1[k],k,1),
                  (h2[k],i+1,-1),(h2[k],k,-1)):
        r[tuple(sorted((a//2,b//2)))] += s*(-1)**((a+b)%2)
    return r


def last(L):
    for i in (0,2,4,6):
        def nbrs(v):
            return {p if q==v else q:a for a,p,q in L if v in (p,q)}
        h1,h2=nbrs(i),nbrs(i+1)
        assert len(h1)==2 and h1.keys()==h2.keys()
        a,b = [angle_diff(i,k,h1,h2) for k in h1]
        assert all(a[x]+b[x]==0 for x in set(a)|set(b))
    # All four antipodal segments would be seen under right angles.


if __name__=='__main__':
    stats=Counter()
    for g in diagrams():
        for L in labels(g):
            pairs=Counter(tuple(sorted(p)) for t in L for p in combinations(t,2))
            repeats=[p for p,n in pairs.items() if n>=2]
            if any(incompatible(p,q) for p,q in combinations(repeats,2)):
                stats['nonparallel']+=1
            else:
                assert not repeats
                last(L)
                stats['right angles']+=1
    assert stats==Counter({'nonparallel':624,'right angles':24})
    print(stats)

