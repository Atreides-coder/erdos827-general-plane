"""Exact algebraic construction. Arb certifies signs, equalities follow from the two circles."""
from itertools import combinations as choose
from flint import arb, ctx
ctx.prec = 256

def add(a,b): return (a[0]+b[0],a[1]+b[1])
def mul(t,a): return (t*a[0],t*a[1])
def sub(a,b): return add(a,mul(-1,b))
def perp(a): return (-a[1],a[0])
def dot(a,b): return a[0]*b[0]+a[1]*b[1]
def sq(a): return dot(a,a)
def unit(t): return ((1-t*t)/(1+t*t),2*t/(1+t*t))

x=(arb(0),arb(0))
d=arb(1)/1000000
y=(d,arb(0))
s=1-d/2
points=[x,y]
for i in range(5):
    t=arb(3**i)/400
    p=unit(t)
    m,n=unit(t/10)
    assert s*s > n*n
    lam=m-(s*s-n*n).sqrt()
    assert lam>0
    w=sub(p,y)
    H=(s*s-sq(w)-lam*lam)/(2*lam)
    assert sq(w)>H*H
    v=mul(1/sq(w),add(mul(H,w),mul((sq(w)-H*H).sqrt(),perp(w))))
    for sign in (-1,1):
        z=add(p,add(mul(m,v),mul(sign*n,perp(v))))
        assert z[0]>d and z[1]>0
        points.append(z)
points.append((arb(-7),arb(3)))
radii={}
for tri in choose(range(13),3):
    a,b,c=(points[i] for i in tri)
    u,v=sub(b,a),sub(c,a)
    area=dot(perp(u),v)
    assert abs(area)>0
    radii[tri]=sq(u)*sq(v)*sq(sub(u,v))/(4*area*area)
classes={k:{(k,2*i,2*i+1) for i in range(1,6)} for k in (0,1)}
special=classes[0]|classes[1]
for tri in radii.keys()-special:
    assert radii[tri] > 1
for a,b in choose(radii,2):
    if any({a,b} <= C for C in classes.values()): continue
    assert abs(radii[a]-radii[b])>0
# Four concyclic points would have four equal radii on their four triples.
for quad in choose(range(13),4):
    assert not any(set(choose(quad,3)) <= C for C in classes.values())
def bad(W):
    return any(len(set(choose(W,3)) & C)>=2 for C in classes.values())
windows=list(choose(range(13),5))
failed=[W for W in windows if bad(W)]
assert len(windows)==1287 and len(failed)==20
print("GP verified. Two classes of 5, all other 276 triples unique and above 1.")
print("lowest other squared radius",min(radii[t] for t in radii.keys()-special))
print("bad",len(failed),"good",len(windows)-len(failed))
print("bad windows:", failed)
