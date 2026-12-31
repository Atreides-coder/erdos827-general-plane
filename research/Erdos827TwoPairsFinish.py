"""Finish the two-pair specialization in the same residue field.
Run Erdos827TwoPairs first. Python 3.10+ and python-flint 0.9.0.
"""
from itertools import combinations
from collections import Counter
from Erdos827GenericFive import (bad,c,fq_default_poly_ctx,infinity,p,points,projection,
                                second,tangents,window)
from Erdos827FourSigns import H, hyperbola_candidates, no_six

if not __debug__:
    raise SystemExit("Enable assertions")

def distinct_by_sides(T):
    """Second test using squared side lengths and Heron, requiring nondegenerate reduction."""
    a=[x*x+y*y for x,y in T]
    ds={(i,j):a[i]+a[j]-2*(T[i][0]*T[j][0]+T[i][1]*T[j][1]) for i,j in combinations(range(5),2)}
    if any(z.is_zero() for z in ds.values()):return False
    values=set()
    for i,j,k in combinations(range(5),3):
        x,y,z=ds[i,j],ds[i,k],ds[j,k]
        num=2*(x*y+y*z+x*z)-x*x-y*y-z*z
        if num.is_zero():return False
        values.add(num/(x*y*z))
    return len(values)==10


T=[2,3,5,7] if not second else [11,19,23,29]
R=hyperbola_candidates(T)
no_six(T,R)
for O,I in (T[:2],T[1::-1]):
    A,B=T[2:]
    assert all((-O*I*I*v)%p!=1 for v in (A,-A,B,-B))
    W=[[H(z) for z in (-O,I,u,v)] for u in (A,-A) for v in (B,-B)]
    C=window(list(map(H,[O,I,A,B])))
    rows=[[C[4],C[5]]]+[window(w) for w in W]
    assert all(f.total_degree()==f.degrees()[1] for row in rows for f in row)
    assert [sum(f.total_degree() for f in row) for row in rows]==[8,114,114,114,114]
    infinity(rows)
    G=projection(rows)
    assert G.degree()==157
    F,pts=points(rows,G)
    assert len(pts)==len({x-c*y for (x,y),n in pts})==18
    L=[tuple(map(F,H(v))) for v in [O,-O,I,-I,A,-A,B,-B]]
    assert (L[0],9) in pts and (L[2],132) in pts
    tangents(rows,H(O),[4]+[3]*4)
    tangents(rows,H(I),[4]+[33]*4)
    on=[x for x,n in pts if n==1 and x[0]*x[1]==F(1)]
    off=[x for x,n in pts if n==1 and x[0]*x[1]!=F(1)]
    assert len(on)==len(off)==8
    Q=fq_default_poly_ctx(F)
    roots=Q([int(x) for x in R]).roots()
    assert len(roots)==60
    assert all((z,1) in roots for z,y in on)
    # Seven actual old anchors, irrespective of which single was completed.
    old=L[:3]+L[4:]
    done=Counter()
    for Y in off:
        for z,n in roots:
            assert n==1
            Z=(z,F(1)/z)
            for k,U in enumerate(combinations(old,3)):
                if not bad([*U,Z,Y],False):
                    assert k in (5,7,10,20) and distinct_by_sides([*U,Z,Y])
                    done[k]+=1
                    break
            else:
                raise AssertionError((Y,Z))
    assert done=={5:400,7:32,10:40,20:8}
    print(p,'complete',O,'projection',G.degree(),'on/off',len(on),len(off),
          'rejected pairs',sum(done.values()),'first rejecting triple',sorted(done.items()))
