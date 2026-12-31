"""Independent finite label check for the d >= 5 implication.

Python standard library. No test of geometric realizability is presumed.
The ninth window cdef is omitted from the row recursion. Its four-point
subsets still forbid adjacent equalities such as ce = de.
"""
from itertools import combinations
from collections import Counter

assert __debug__
V = 'xLcdef'
F = frozenset
edges = list(map(F, combinations(V, 2)))
triples = set(map(F, combinations(V, 3)))
windows = list(map(F, ('xLce','xLcf','xLde','xLdf','xcef','xdef','Lcef','Ldef','cdef')))
corner = set(windows[:4])
rows = set(windows[4:8])
pairs = {w: [(a,b) for a,b in combinations(edges,2) if a|b==w] for w in windows}
assert all(len(v)==3 for v in pairs.values())

def merge(state,a,b):
    v,w=state[a],state[b]
    return {i:(v if j==w else j) for i,j in state.items()}

start={e:i for i,e in enumerate(edges)}
for a in 'xL':
    start=merge(start,F(a+'c'),F(a+'d'))
banned=[(a,b) for a,b in combinations(edges,2)
        if a&b and any(a|b<=w for w in windows)]

def consistent(state,hit):
    if hit is not None and any(state[hit]==state[b] for b in edges if b!=hit):
        return False
    return all(state[a]!=state[b] for a,b in banned)

def search(todo,hit,state):
    if not todo:
        yield state
        return
    for a,b in pairs[todo[0]]:
        nxt=merge(state,a,b)
        if consistent(nxt,hit):
            yield from search(todo[1:],hit,nxt)

def label(s):
    return ''.join(i for i in V if i in s)

passive=set(map(F,('xcd','xef','Lcd','Lef')))
classes=[set(map(F,('xLc','xLd'))),set(map(F,('xLe','xLf')))]
classes+=[{t} for t in triples-passive-set.union(*classes)]
assert len(classes)==14
print('No old hit: paths',len(list(search(windows[:8],None,start))))
assert not any(search(windows[:8],None,start))
counts=Counter()
for hit in edges:
    if not hit&F('ef'):
        continue
    for group in classes:
        if any(hit < t for t in group):
            continue
        exempt = {w for w in windows if any(hit|t==w for t in group)}
        assert len(exempt&rows)<=1 and not (exempt&rows and exempt&corner)
        todo=[w for w in windows[:8] if w not in exempt]
        results=list(search(todo,hit,start))
        if not results:
            continue
        assert exempt&corner
        assert len(hit&F('xL'))==len(hit&F('ef'))==1
        center,=hit&F('xL')
        other,=F('xL')-hit
        j,=F('ef')-hit
        for s in results:
            assert s[F(center+j)]==s[F(other+'c')]==s[F(other+'d')]
            assert s[F('ef')]==s[F(center+'c')]==s[F(center+'d')]
        counts[label(hit)]+=1
print('Old-hit labels, feasible groups in the relaxation:',sorted(counts.items()))
assert counts==Counter({'xe':3,'xf':3,'Le':3,'Lf':3})
print('All surviving paths force the complementary new edge to hit the opposite active pair.')
