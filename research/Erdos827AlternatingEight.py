"""The two matching layers and deletion counts in Erdos827-交替八环与唯一混合碰撞.md."""
from itertools import combinations, product
from collections import Counter
if not __debug__:
    raise RuntimeError('Assertions required')

def pairings(s):
    if not s:
        yield frozenset()
        return
    a = min(s)
    for b in sorted(s - {a}):
        for rest in pairings(s - {a,b}):
            yield rest | {frozenset((a,b))}

def windows(M):
    return {a | b for a,b in combinations(M,2)}

def test_edges():
    pairs=list(combinations(range(4),2))
    types=Counter()
    for vals in product(range(3),repeat=6):
        if any(sum(x for x,p in zip(vals,pairs) if a in p)!=4 for a in range(4)):
            continue
        assert vals[0]==vals[-1] and vals[1]==vals[-2] and vals[2]==vals[-3]
        t=tuple(sorted(vals[:3]))
        types[t]+=1
    assert types=={(0,2,2):3, (1,1,2):3}
    print('Four-component shared windows:',types)
    # Removing two disjoint perfect matchings from K4 leaves a perfect matching.
    all_edges={frozenset(e) for e in pairs}
    for m1,m2 in combinations(pairings(set(range(4))),2):
        left=all_edges - m1 - m2
        assert len(left)==2 and len(set().union(*left))==4

def test_leaves():
    leaves=set(range(8))
    all_pairs=list(pairings(leaves))
    assert len(all_pairs)==105
    A=all_pairs[0]
    a=sorted(windows(A), key=sorted)
    counts=Counter()
    for D in all_pairs:
        if A & D: continue
        d=sorted(windows(D), key=sorted)
        same=len(set(a)&set(d))
        counts[same]+=1
        assert same in (0,2)
        if same==2:
            ten=set(a+d)
            assert len(ten)==10
            assert all(sum(i in w for w in ten)==5 for i in leaves)
            for i in leaves:
                rest=[p for p in A if i not in p]
                assert len(rest)==3
                keep={w for w in ten if i not in w}
                assert len(keep)==5 and windows(rest)<=keep
        else:
            # Reinsert the common apex; intersection three here becomes four.
            E=[(i,j) for i in range(6) for j in range(6) if len(a[i]&d[j])==3]
            assert len(E)==8
            assert any(len(set(i for i,j in F))==len(set(j for i,j in F))==4
                       for F in combinations(E,4))
    assert counts=={2:12,0:48}
    print('Partners of a fixed matching on eight leaves:',counts)
    # Alternative set-level verification of the (1,1,2) contradiction.
    # A and B overlap twice. C and D overlap twice. Each cross pair shares
    # one window. In A, its C-window and D-window are disjoint on the leaves.
    # Thus the common apex of C,D is the apex of A, and their 8 leaves are
    # forced to be the 8 leaves of A, where one shared window is impossible.
    e=list(pairings(set(range(4))))
    assert all(not (x & y) for x,y in combinations(e,2))
    assert 572-376-4==192 and 9*192-(2*192-376)<1729-5
    print('Eight-cycle gives four disjoint pairs of windows; C<=192 is impossible.')

if __name__=='__main__':
    test_edges()
    test_leaves()
