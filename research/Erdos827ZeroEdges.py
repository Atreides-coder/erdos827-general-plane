"""Zero-mark generic pair classification. Run with and without --second.
Check Erdos827GenericFive and Erdos827FivePaschAudit first.
"""
from itertools import combinations as C
from collections import Counter
import Erdos827GenericFive as g

if not __debug__:
    raise RuntimeError("Enable assertions")
B = g.make(0)
rows = [g.window(W,0) for W in C(B,4)]
F,S = g.points(rows,g.projection(rows))
base = [tuple(map(F,p)) for p in B]
pts = [p for p,m in S if m==1]
assert len(pts)==98
def q(a,b,c):
    return g.cross(a,b,c)**2/(g.norm(g.diff(a,b))*g.norm(g.diff(a,c))*g.norm(g.diff(b,c)))
seed=q(*base[:3])
def hit(x):
    return tuple((i,j) for i,j in C(range(5),2) if q(base[i],base[j],x)==seed)
def det3(L):
    (a,b,c),(d,e,f),(h,i,j)=L
    return a*(e*j-f*i)-b*(d*j-f*h)+c*(d*i-e*h)
def reflect(i,a,b):
    M=[]
    for x,y in [base[i],base[a],base[b]]:
        M.append([x*x-y*y,2*x*y,x,y])
    A,B,Cc,D=[(-1)**k*det3([r[:k]+r[k+1:] for r in M]) for k in range(4)]
    d=A*A+B*B
    assert not d.is_zero()
    ctr=(-(A*Cc+B*D)/d,(A*D-B*Cc)/d)
    return [g.diff(ctr,base[j]) for j in (a,b)]
def gp(P):
    assert all(not g.norm(g.diff(*U)).is_zero() for U in C(P,2))
    assert all(not g.cross(*U).is_zero() for U in C(P,3))
    for a,b,c,d in C(P,4):
        assert not (g.norm(g.diff(a,d))*g.cross(a,b,c)
            -g.norm(g.diff(a,b))*g.cross(a,d,c)
            -g.norm(g.diff(a,c))*g.cross(a,b,d)).is_zero()
T=list(C(base,3))
known=set()
for i in range(1,5):
    a,b=(3,4) if i<3 else (1,2)
    x,y=reflect(i,a,b)
    assert x in pts and y in pts
    assert hit(x)==((0,b),) and hit(y)==((0,a),)
    gp(base+[x,y])
    known.add(tuple(sorted([pts.index(x),pts.index(y)])))
assert len(known)==4
seen=set()
blocked=Counter()
for i,j in C(range(len(pts)),2):
    x,y=pts[i],pts[j]
    if not all(g.bad((*t,x,y),0) for t in T):
        continue
    if (i,j) in known:
        seen.add((i,j));continue
    e=hit(x)
    assert e==hit(y) and len(e)==2
    for a,b in e:
        # If these two seeded hits persisted, the non-cyclic shared-edge
        # equation would have to hold at the specialization as well.
        assert not g.det(g.angle(x,y,base[a]),g.angle(x,y,base[b])).is_zero()
    blocked[e]+=1
assert seen==known
assert blocked=={((1,2),(3,4)):1, ((1,3),(2,4)):4, ((1,4),(2,3)):4}
print('p',g.p,'blocked shared-edge failures',sorted(blocked.items()),'surviving reflection pairs',len(known))
