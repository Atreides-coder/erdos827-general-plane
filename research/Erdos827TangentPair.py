"""Verify all support types in the two-endpoint lemma; exact coordinates check separately."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations
from Erdos827InversionExample import P
if not __debug__:
    raise RuntimeError("Run with assertions enabled")

def kind(A,B,x):
    y='Y' if x=='X' else 'X'
    if x not in A:
        A,B=B,A
    if x not in A:
        return '0'   # no occurrence
    if x in B:
        return 'H' if len(A & B)==2 else 'D'
    if 'e' in A or y in A:
        return 'C'  # other endpoint of a chord is on the specified circle
    if len(A & B)==2:
        assert A & B == set('ij')
        return 'M'  # reflected circle through i,j
    return 'Q'

def verify():
    rows=Counter()
    source=[frozenset(t) for t in combinations('eXYij',3)]
    assert len(source)==10
    source.remove(frozenset('eXY'))
    exceptional=[]
    for a,b in combinations(source,2):
        typ=''.join(kind(a,b,z) for z in 'XY')
        rows[typ]+=1
        if 'C' not in typ and 'M' not in typ:
            exceptional.append(typ)
            if typ=='HH':
                assert a & b==set('XY')
            elif typ=='H0':
                assert a|b==set('eXij')
            else:
                assert typ=='0H' and a|b==set('eYij')
    assert Counter(exceptional)=={'H0':3,'0H':3,'HH':1}
    assert sum(rows.values())==36
    print('36 pairs after omitting eXY:',sorted(rows.items()))
    print('Direct circle cases:',36-len(exceptional),'remaining:',sorted(Counter(exceptional).items()))

def radius2(t):
    a,b,c=[P[j] for j in t]
    def sq(a,b):return sum((x-y)**2 for x,y in zip(a,b))
    ar=(b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])
    return sq(a,b)*sq(a,c)*sq(b,c)/(4*ar*ar)

def checkcross(T,U,V):
    e,=set(T)&set(V)
    assert len(set(T)&set(U))==1 and set(V)&(set(T)|set(U))=={e}
    assert radius2(T)==radius2(U)==radius2(V)==F(1,4)
    tests=[]
    for i in sorted(set(T)-{e}):
        for j in sorted(set(U)-set(T)):
            W=tuple(sorted(set(V)|{i,j}))
            tests.append((W,len(set(map(radius2,combinations(W,3))))))
    assert len(tests)==4 and all(t==10 for _,t in tests)
    print('T,U,V:',T,U,V,'cross windows and distinct counts:',tests)

if __name__=='__main__':
    verify()
    checkcross((0,1,2),(1,9,10),(2,11,12))
    checkcross((0,1,2),(0,3,4),(0,5,6))
