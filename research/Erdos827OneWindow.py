"""Single window for Erdos 827. Rational input with metric dx^2+h dy^2.
Extension points are arbitrary reals. Use python-flint 0.9, assertions on."""
from itertools import combinations as choose
from collections import Counter
from functools import lru_cache
from math import isqrt
import json,sys
from flint import fmpq as Q, fmpq_poly as Poly, fmpq_mpoly_ctx, arb, ctx
from Erdos827FivePointCompatibility import Field, zero_at_pair, evaluate
if not __debug__: raise RuntimeError("Assertions required")
ctx.prec=192
I=tuple(range(5))
W=I[:4]
ZERO=Poly()
ONE=Poly([1])
X=Poly([0,1])

def poly(x):
    return x if isinstance(x,Poly) else Poly([x])

def minus(a,b):
    return (a[0]-b[0],a[1]-b[1])
def det(a,b):
    return a[0]*b[1]-a[1]*b[0]
def dot(a,b,h):
    return a[0]*b[0]+a[1]*b[1]*h
def norm(a,h):
    return dot(a,a,h)
def mul(a,b,h):
    return (a[0]*b[0]-a[1]*b[1]*h,a[0]*b[1]+a[1]*b[0])

def circle(b,t,h):
    i,j,k=t
    e=minus(b[j],b[i])
    f=minus(b[k],b[i])
    return det(e,f)**2,norm(e,h)*norm(f,h)*norm(minus(e,f),h)

def sqroot(q):
    assert q>=0
    a,b=isqrt(int(q.p)),isqrt(int(q.q))
    if a*a==q.p and b*b==q.q:return Q(a,b)

def checkbase(b,h):
    assert len(b)==5 and h>0
    scores={}
    for t in choose(I,3):
        a,d=circle(b,t,h)
        assert a and d
        scores[t]=a/d
    good=[]
    for w in choose(I,4):
        e,f,g=(minus(b[j],b[w[0]]) for j in w[1:])
        assert norm(e,h)*det(f,g)-norm(f,h)*det(e,g)+norm(g,h)*det(e,f)
        if len({str(scores[t]) for t in choose(w,3)})==4:
            good.append(w)
    assert W in good and len(set(map(str,scores.values())))<10
    return scores,good

def charts(b,h,scores,marked_only):
    for i,j in choose(W,2):
        e=minus(b[j],b[i])
        for k in W:
            if k in (i,j): continue
            f=minus(b[k],b[i])
            q=(dot(e,f,h)-norm(f,h))/(h*det(e,f))
            yield ('M',i,j,k),q,Q(0)
            yield ('H',i,j,k),None,Q(0)
        if marked_only:continue
        for t in choose(W,3):
            if len({i,j}&set(t))!=1:continue
            r=(1/(scores[t]*h*norm(e,h))-1)/h
            if r<0:continue
            d=sqroot(r)
            label=('C',i,j,t)
            if d is None:yield label,None,r
            else:
                yield label,d,Q(0)
                if d:yield label,-d,Q(0)

def quadratic(r):
    class Pair:
        __slots__=('a','b')
        def __init__(self,a,b=ZERO):
            self.a,self.b=poly(a),poly(b)
        def __add__(self,b):
            if isinstance(b,Pair):return Pair(self.a+b.a,self.b+b.b)
            return Pair(self.a+b,self.b)
        __radd__=__add__
        def __neg__(self):return Pair(-self.a,-self.b)
        def __sub__(self,b):return self+(-b)
        def __rsub__(self,b):return -self+b
        def __mul__(self,b):
            if isinstance(b,Pair):
                return Pair(self.a*b.a+self.b*b.b*r,self.a*b.b+self.b*b.a)
            return Pair(self.a*b,self.b*b)
        __rmul__=__mul__
        def __pow__(self,k):
            assert k==2
            return self*self
        def __bool__(self):return bool(self.a or self.b)
        def norm(self):return self.a*self.a-r*self.b*self.b
    return Pair

def parametrise(b,h,chart):
    (kind,i,j,k),q,r=chart
    a=b[i]
    e=minus(b[j],a)
    T=X
    if r:
        R=quadratic(r)
        T=R(X)
        q=R(ZERO,ONE)
    v=(T*e[0]-h*e[1],T*e[1]+e[0])
    if kind=='H':
        d=mul(minus(b[k],a),minus(b[k],b[j]),h)
        num=det(mul(v,e,h),d)
        den=det(mul(v,v,h),d)
    else:
        num=T+q*h
        den=T*T+h
    return den*a[0]+v[0]*num,den*a[1]+v[1]*num,den

def restrictions(b,h,scores,good,point,marked_only):
    x,y,w=point
    g=[(x-w*u,y-w*v) for u,v in b]
    n=[norm(v,h) for v in g]
    bad=[w,*n]
    rows={}
    for i,j in choose(I,2):
        e=minus(b[j],b[i])
        d=det(g[i],e)
        rows[i,j,5]=((d*w)**2,n[i]*n[j]*norm(e,h))
        bad.append(d)
    for i,j,k in choose(I,3):
        e,f=minus(b[j],b[i]),minus(b[k],b[i])
        bad.append(n[i]*det(e,f)-det(g[i],f)*w*norm(e,h)+det(g[i],e)*w*norm(f,h))
    for t,v in scores.items():rows[t]=(v,Q(1))
    table=[]
    for v in good:
        checks=[]
        for t,u in choose(choose(v+(5,),3),2):
            if 5 not in t and 5 not in u: continue
            if marked_only and len(set(t)|set(u))!=4: continue
            a,d=rows[t]
            aa,dd=rows[u]
            f=aa*d-dd*a
            if not f:break
            checks.append(f)
        else:table.append(checks)
    return bad,table

def qnorm(f):
    return f if isinstance(f,Poly) else f.norm()

def inverse(a,m):
    g,v,_=a.xgcd(m)
    assert g==1
    return v%m

def split(m,r):
    # All pairs m(z)=0, theta^2=r via a separating parameter Z=z+k theta.
    if not r:
        yield m,X%m,ZERO
        return
    R=quadratic(r)
    for j in range(1,m.degree()**2+3):
        p=R(0)
        for a in reversed(m.coeffs()):p=p*R(X,-j)+a
        g=p.norm()
        if g.gcd(g.derivative()).degree()!=0:continue
        for v,k in g.factor()[1]:
            assert k==1
            q=(-p.a*inverse(p.b,v))%v
            z=(X-q*j)%v
            assert (q*q-r)%v==0 and m(z)%v==0
            yield v,z,q
        return
    raise ArithmeticError("no separating parameter")

def evalat(f,z,q,m):
    if isinstance(f,Poly):return f(z)%m
    return (f.a(z)+f.b(z)*q)%m

def roots(m):
    pp=m.numer()
    R=pp.complex_roots()
    assert sum(k for z,k in R)==m.degree()
    for z,k in R:
        assert k==1
        if z.imag.is_zero():yield z.real
        elif z.imag.contains(0):raise ArithmeticError("increase precision to decide reality")

class Point:
    def __init__(self,m,x,y,t):
        self.field=Field(m)
        self.root=type('RealRoot',(),{'box':t})
        self.coords=(x,y)
        self.box=(evaluate(x,t),evaluate(y,t))
    def info(self):
        return {'m':list(map(str,self.field.mod.coeffs())),
                'xy':[list(map(str,p.coeffs())) for p in self.coords],
                't':str(self.root.box)}

def chartpoints(b,h,scores,good,chart,marked_only,stats):
    r=chart[2]
    p=parametrise(b,h,chart)
    bad,rs=restrictions(b,h,scores,good,p,marked_only)
    if not all(bad):return
    if not rs:
        raise ValueError("positive dimensional candidate arc; check anchor hypotheses")
    # Norms are used only for rejection. Check each common root in a field.
    checks=[[qnorm(g) for g in row] for row in rs]
    checks.sort(key=lambda a:sum(v.degree() for v in a))
    first={}
    for g in checks[0]:
        assert g
        for m,k in g.factor()[1]:first[str(m)]=m
    for m in first.values():
        if any(not any(not f%m for f in row) for row in checks[1:]):continue
        for v,z,q in split(m,r):
            ev=lambda f:evalat(f,z,q,v)
            if not all(map(ev,bad)):continue
            if any(not any(not ev(f) for f in row) for row in rs):continue
            w=inverse(ev(p[2]),v)
            u,y=((ev(t)*w)%v for t in p[:2])
            for root in roots(v):
                stats['candidate-max-degree']=max(stats['candidate-max-degree'],v.degree())
                yield Point(v,u,y,root)

RING=fmpq_mpoly_ctx.get(('u','v'))

def symbolic(p,i):
    return tuple(RING.from_dict({((j,0) if not i else (0,j)):c
                 for j,c in enumerate(a.coeffs()) if c}) for a in p.coords)

def coincides(p,q):
    if any(not a.overlaps(b) for a,b in zip(p.box,q.box)):return False
    return all(zero_at_pair(a-b,p,q) for a,b in zip(symbolic(p,0),symbolic(q,1)))

def candidates(b,h,marked_only=False):
    scores,good=checkbase(b,h)
    if marked_only:
        assert 3<=len(good)<=4
        for i,j in choose(I,2):
            for k,l in choose([x for x in I if x not in (i,j)],2):
                assert minus(b[i],b[k])!=minus(b[l],b[j])
    else:assert len(good)==5
    stats=Counter()
    points=[]
    for chart in charts(b,h,scores,marked_only):
        stats['curves']+=1+int(bool(chart[2]))
        for p in chartpoints(b,h,scores,good,chart,marked_only,stats):
            stats['raw']+=1
            if not any(coincides(p,q) for q in points):points.append(p)
    for p in points:
        assert p.field.mod.degree()<=8
        assert all(circle([(*a,) for a in b]+[p.box],w,h)[0]>0
                   for w in choose(range(6),3))
    stats['vertices']=len(points)
    return points,stats

def cyclic(P,ids,h):
    i,j,k,l=ids
    a,b,c=(minus(P[t],P[i]) for t in [j,k,l])
    return norm(a,h)*det(b,c)-norm(b,h)*det(a,c)+norm(c,h)*det(a,b)

def graph(b,h,points,marked_only,stats):
    p0=[tuple(map(arb,p)) for p in b]
    P=p0+[p.box for p in points]
    B=[tuple(map(RING.constant,p)) for p in b]
    adj=[set() for p in points]
    @lru_cache(maxsize=32000)
    def score(t):
        a,d=circle(P,t,h)
        assert d>0
        return a/d
    triples=list(choose(I,3))
    labels=[list(choose((*t,5,6),3)) for t in triples]
    opts=[[ (k,l) for k,l in choose(range(10),2)
            if not marked_only or len(set(t[k])|set(t[l]))==4]
            for t in labels]
    for u,v in choose(range(len(points)),2):
        p,q=points[u],points[v]
        ids=(*I,5+u,5+v)
        todo=[]
        for row,op in zip(labels,opts):
            sc=[score(tuple(ids[z] for z in t)) for t in row]
            hits=[(row[i],row[j]) for i,j in op if sc[i].overlaps(sc[j])]
            if not hits:break
            todo.append(hits)
        else:
            stats['pair-exact']+=1
            QP=B+[symbolic(p,0),symbolic(q,1)]
            test=lambda f: zero_at_pair(f,p,q)
            if any(test(det(minus(QP[5],a),minus(QP[6],a))) for a in B):continue
            if any(test(cyclic(QP,(*t,5,6),h)) for t in choose(I,2)):continue
            def equal(t1,t2):
                a,d=circle(QP,t1,h)
                aa,dd=circle(QP,t2,h)
                return test(a*dd-aa*d)
            if not all(any(equal(t1,t2) for t1,t2 in checks) for checks in todo):continue
            adj[u].add(v)
    stats['edges']=sum(map(len,adj))
    stats['pairs']=len(points)*(len(points)-1)//2
    return adj

def cliques(adj,k):
    def rec(prefix,rest):
        if len(prefix)==k:
            yield prefix
        elif len(prefix)+len(rest)>=k:
            for t in sorted(rest):
                yield from rec(prefix+(t,),rest&adj[t])
    yield from rec((),set(range(len(adj))))

def run(base,metric=1,marked_only=False,target=8,dump=None):
    b=[tuple(map(Q,p)) for p in base]
    h=Q(metric)
    points,stats=candidates(b,h,marked_only)
    adj=graph(b,h,points,marked_only,stats)
    for k in range(3,target+1):
        n=sum(1 for z in cliques(adj,k))
        stats['cliques-'+str(k)]=n
        if not n:break
    if dump:
        data=dict(stats=stats,base=[list(map(str,p)) for p in b],h=str(h),
                  marked_only=marked_only,points=[p.info() for p in points],
                  edges=[sorted(L) for L in adj])
        with open(dump,'w') as out:json.dump(data,out,indent=1)
    return points,adj,dict(stats)

def main():
    if len(sys.argv)>1:
        with open(sys.argv[1]) as f:job=json.load(f)
    else:
        job={'base':[(2,0),(-1,1),(-1,-1),(7,1),(-5,3)],'metric':3}
    print(json.dumps(run(**job)[2],sort_keys=True))
if __name__=='__main__':main()

