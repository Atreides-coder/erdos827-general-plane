"""Eight points after JointSSCore. Counting lower bounds only, Python 3.10+."""
assert __debug__
from itertools import combinations
from collections import Counter
from functools import cache
def subsets(S,k):
    return (frozenset(W) for W in combinations(sorted(S),k))
def name(S):return ''.join(sorted(S))
F=frozenset
S='xycdefuv'
known=set()
for pair,bases in [('cd','xyu'),('ef','xyv')]:
    for ab in subsets(bases,2):
        known.add(F(pair)|ab)
zero={F('xcdef'),F('ycdef')}
cannot={D for W in zero|{F('xycdu'),F('xyefv')} for D in subsets(W,4) if D not in known}
for t in map(F,['xcd','ycd','xef','yef']):
    cannot.update(D for D in subsets(S,4) if t<D and D not in known)
left=[W for W in subsets(S,5) if W not in zero and not any(t<W for t in known)]
assert len(known)==6 and len(cannot)==17 and len(left)==34
def orbit(W):
    q=name(name(W).translate(str.maketrans('ydf','xce')))
    return min(q,name(q.translate(str.maketrans('ceuv','ecvu'))))
weights={'cceeu':3,'cceuv':1,'ccevx':2,'ceuvx':3,'ceuxx':3,'cuvxx':2}
print('5-set counts:',sorted(Counter(orbit(w) for w in left).items()))
w=[weights[orbit(v)] for v in left]
assert sum(w)==82
cannot.update(F("xy"+i+j) for i in "cd" for j in "ef")
assert len(cannot)==21
cand=[T for T in subsets(S,4) if T not in cannot|known]
total=[sum(a for a,U in zip(w,left) if T<U) for T in cand]
print('4-set counts and costs:',sorted(Counter((orbit(t),a) for t,a in zip(cand,total)).items()))
assert max(total)==8
# Blanket lower-bound proof without imposing any additional compatibility tests.
# Potentially allow up to q windows to remain uncovered.
rows=[sum(1<<i for i,U in enumerate(left) if V<U) for V in cand]
choices=[[r for r in rows if (r>>i)&1] for i in range(len(left))]
order=sorted(range(len(left)),key=lambda i:(len(choices[i]),-w[i]))
@cache
def can(mask,n,q):
    if mask.bit_count()<=q:return True
    if n<=0 or mask.bit_count()>4*n+q:return False
    if sum(a for i,a in enumerate(w) if mask>>i&1)>8*n+3*q:return False
    i=next(i for i in order if mask>>i&1)
    return (any(can(mask&~r,n-1,q) for r in choices[i]) or
            (q>0 and can(mask^(1<<i),n,q-1)))

for n,q in [(7,10),(8,7),(9,4),(10,3),(11,1),(12,0)]:
    if q:
        assert not can((1<<34)-1,n,q-1)
    assert can((1<<34)-1,n,q)
    print('total marked faces',n+6,'minimum uncovered among 34 in relaxation',q)
