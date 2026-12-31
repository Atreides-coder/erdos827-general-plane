"""Check rooted supports for the rank-three handoff. Python 3.10+ and Node.
Combinatorial interfaces only. No realizability decision is made."""
from collections import Counter
from itertools import combinations, permutations
from pathlib import Path
from subprocess import check_output

if not __debug__:
    raise RuntimeError('Assertions must be on')

def canonical(faces):
    # Reordering faces generates all renamings of their incidence columns.
    return min(tuple(sorted(sum(1 << i for i, face in enumerate(order) if p in face)
                            for p in set().union(*order)))
               for order in permutations(faces))

def chord_edges(F):
    return [(i,j) for i,j in combinations(range(4),2) if len(F[i] & F[j])==2]

def block(F,i):
    B={i}
    while True:
        old=len(B)
        for x,y in chord_edges(F):
            if x in B or y in B:
                B.update((x,y))
        if len(B)==old:
            return B

# Grow by incident triangles, canonizing at each size. Relabeling points
# outside each partial support cannot change any final incidence pattern.
layer={canonical((set(range(3)),))}
for n in range(1,4):
    nxt=set()
    for cols in layer:
        P=range(len(cols))
        F=[frozenset(p for p in P if cols[p]>>i & 1) for i in range(n)]
        for t in (1,2,3):
            if len(P)+3-t>8:
                continue
            for part in combinations(P,t):
                G=frozenset(part).union(range(len(P),len(P)+3-t))
                if G not in F:
                    nxt.add(canonical(F+[G]))
    layer=nxt
assert len(layer)==47
survive=set()
for cols in layer:
    F=[{p for p,m in enumerate(cols) if m>>i & 1} for i in range(4)]
    if any(len(a&b&c)>=2 or (len(cols)>4 and len(a|b|c)==4)
           for a,b,c in combinations(F,3)):
        continue
    survive.add(cols)
assert len(survive)==37

def candidates(F):
    # Only guaranteed marks are used to reject a proposed unmarked window.
    marks=[F[x]|F[y] for x,y in chord_edges(F)]
    for i in range(4):
        b=block(F,i)
        W={F[i]|f for f in F if len(F[i]&f)==1
           and not any(mark <= F[i]|f for mark in marks)}
        if len(b)==4:
            assert len(set().union(*F))<=6
            assert any(all(a & t for t in F) for a in F)
            yield 'E4'
        elif len(W)==4-len(b):
            assert all(F[i] & t for t in F)
            yield 'E'+str(len(b))

rows=check_output(['node',str(Path(__file__).with_name('Erdos827FourSeedTypes.mjs'))],
                  text=True).splitlines()
seen=set()
tot=Counter()
kept=Counter()
print('n triangles                   admissible roles (necessary tests only)')
for row in rows:
    if not row or row[0] not in '45678': continue
    n,kind,*tri=row.split()
    F=[frozenset(t) for t in tri]
    key=canonical(F)
    assert key in survive and key not in seen
    assert len(key)==int(n)
    seen.add(key)
    roles=set(candidates(F))
    tot[n]+=1
    kept[n]+=bool(roles)
    print(n,' '.join(tri),' '*10,','.join(sorted(roles)) or '-')
assert seen==survive
assert [tot[n] for n in '45678']==[1,2,10,14,10]
assert [kept[n] for n in '45678']==[1,2,7,9,7]
print('kept',sum(kept.values()),'of',len(seen),'by size',dict(kept))

# Direct scalar checks. The premises are proved in the rank-three notes.
assert 22*4+24*25//12==23*6 and 22+24==23*2
assert 1149*23 < 22*734+24*429 < 1150*23
for d in range(11):
    for m in range(46):
        p=m-4-(d==0)
        if p>0:
            assert m>=5
            assert 2*m-(10-d)>=2*p-(d==1)>=p
for x in range(46):
    for y in range(46):
        assert x*(x-1)//2+y*(y-1)//2>=x+y-2
print('OK: 47 raw, 37 reduced, 26 sufficient for the rooted test. No geometry assumed in generation.')
