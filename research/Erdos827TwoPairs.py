"""Two antipodal pairs and two singles on xy=1. Run with --second for the second prime.
Requires python-flint 0.9.0 and assertions. See the proof for specialization and lifting.
"""
from collections import Counter
from Erdos827GenericFive import (PP,c,cross,diff,fq_default_poly_ctx,infinity,initial,
    norm,p,points,prod,projection,rr,s,second,sub,t,tangents,window)
from Erdos827FourSigns import hyperbola_candidates

def point(z):
    return z%p,pow(z,-1,p)

ts=[2,3,5,7] if not second else [11,19,23,29]
O,I,A,B=ts
W=[[point(u) for u in (O,I,v,w)] for v in (A,-A) for w in (B,-B)]
ix=[j for j in range(39) if j not in (1,3,4,5)]
rows=[[window(w)[j] for j in ix] for w in W]
iso=PP([1+c*c,2*c,1],p)
for w,row in zip(W,rows):
    assert len({rr(*u) for u in sub(w,3)})==4
    assert sum(g.total_degree() for g in row)==102
    assert sum(1 for g in row if g.total_degree()==2 and initial(g,2)%iso)==12
    assert all(g.degrees()[1]==g.total_degree() for g in row)
infinity(rows)
print(p,ts,"infinity OK")
for z in (O,I,-O,-I,A,-A,B,-B):
    x,y=point(z)
    if z in (O,I):
        # O or I: only factor 6 can share the infinitesimal direction.
        products=[]
        for row in rows:
            l=[]
            for j,f in zip(ix,row):
                g=f.compose(s+(x-c*y)%p,t+y%p)
                d=min(sum(k) for k in g.monoms())
                h=initial(g,d)
                assert h.degree()==d
                l.append(h)
            assert prod(l).degree()==27 and l[ix.index(6)].degree()==2
            products.append(l)
        h=PP([],p)
        for l in products:
            h=h.gcd(prod(l))
        assert h.degree()==2
        for l in products:
            assert all(u.gcd(h).degree()==0 for j,u in zip(ix,l) if j!=6)
        # Hyperbolic F(O,I,z) would have to agree with F(A,B,z).
        u,v,h=[w*w%p for w in (O,I,z)]
        def evalf(u,v):
            return ((1+u*v)*(1+u*h)*(1+v*h)*pow(u*v*h,-1,p))%p
        assert evalf(u,v)!=evalf(A*A,B*B)
    else:
        tangents(rows,(x,y),[3 if z in (-O,-I) else
                            (33 if (x,y) in w else 2) for w in W])
G=projection(rows)
assert G.degree()==2244
F,pts=points(rows,G)
assert len(pts)==len({x-c*y for (x,y),n in pts})==726
def lift(z):
    return tuple(F(v) for v in point(z))
H=[lift(z) for z in (O,I,A,-A,B,-B)]
op=[lift(-O),lift(-I)]
assert all(((x,y),731 if (x,y) in H[:2] else 9 if (x,y) in op else 4) in pts
           for x,y in H+op)
def ev(f,X):
    x,y=X
    return sum((x-c*y)**u*y**v*int(a) for (u,v),a in f.to_dict().items())
def hits(X):
    return [[j for j,f in zip(ix,row) if ev(f,X).is_zero()] for row in rows]
Q=fq_default_poly_ctx(F)
for X,n in pts:
    if n!=16:continue
    assert all(norm(diff(X,j)).is_zero() for j in H[:2])
    assert hits(X)==[[0,2,13,20]]*4
    g=Q([])
    for row in rows:
        l=[]
        for j in (0,2,13,20):
            f=row[ix.index(j)]
            u=Q([ev(f.derivative(k),X) for k in (1,0)])
            assert u.degree()==1
            l.append(u)
        g=g.gcd(prod(l))
    assert g.degree()==0
assert Counter(n for x,n in pts)=={731:2,4:4,9:2,16:2,1:716}
P=[x for x,n in pts if n==1]+op
R=Q([int(v) for v in hyperbola_candidates(ts)])
assert sum(1 for x,y in P[:-2] if x*y==F(1))==52
for x,y in P[:-2]:
    if x*y==F(1):assert R(x).is_zero()
print("projection",G.degree(),"fibres",len(pts),"simple",len(P)-2,"on H 52, off H 664")

def rad(x,y,z):
    return norm(diff(x,y))*norm(diff(x,z))*norm(diff(y,z)),cross(x,y,z)**2
def repeated(A):
    return any(u*y==v*x for (u,v),(x,y) in sub(A,2))
T=list(sub(range(6),3))
old=[rad(*(H[j] for j in t)) for t in T]
rads=[{(i,j):rad(x,H[i],H[j]) for i,j in sub(range(6),2)} for x in P]
Rs=[[tuple(w[ij] for ij in sub(t,2)) for t in T] for w in rads]
Hids={j for j,(x,y) in enumerate(P) if x*y==F(1)}
print('H',len(Hids),flush=True)
def edges():
    for j,x in enumerate(P):
        for l in range(j):
            if j in Hids and l in Hids:continue
            y=P[l]
            both={}
            for m,t in enumerate(T):
                for i in t:
                    if i not in both:both[i]=rad(x,y,H[i])
                if not repeated([old[m],*Rs[j][m],*Rs[l][m],*(both[i] for i in t)]):break
            else:yield j,l
E=list(edges())
adj=[set() for x in P]
for i,j in E:
    adj[i].add(j)
    adj[j].add(i)
assert len(Hids)==54
d=Counter(len(w) for i,w in enumerate(adj) if i not in Hids)
print('edges meeting off H',len(E),'degrees',sorted(d.items()),flush=True)
assert d=={0:456,1:200,3:8} and len(E)==220
for i,w in enumerate(adj):
    if i in Hids or len(w)<2:continue
    assert w&Hids=={len(P)-2,len(P)-1}
    h=hits(P[i])
    assert all(len(row)==1 for row in h)
    assert {row[0] for row in h} in ({8,22},{15,28})
    for row,win in zip(h,W):
        j=row[0]
        pair,observer={8:((0,2),1),15:((0,3),1),22:((1,2),0),28:((1,3),0)}[j]
        l=op[observer]
        assert ev(window(win)[j],l).is_zero()
        a,b=[tuple(map(F,win[k])) for k in pair]
        assert not cross(a,b,l).is_zero()
print('All 8 degree-three vertices lose both antipodal neighbours by the mirror-circle identity.')
