"""K=3, independent additional equality R(013)=R(024), W=0123.
Run with python-flint 0.9.0, no -O."""
from Erdos827FourParam import V, det, C, product, O, u,v,s,t,strip,unit_coeff,evpoly
from collections import Counter
from functools import lru_cache
def rename(P,g):
    return tuple(tuple(sorted(g[j] for j in P[g.index(i)])) for i in range(3))
def base(P):
    return tuple(tuple(sorted(V-set(p)-{i})) for i,p in enumerate(P))
def valid(P):
    if len(set(P))<3 or len(set(base(P)))<3:return False
    return True
def canon(P):
    return min(P,rename(P,(0,2,1,4,3)))
Ps=[p for p in product(*(list(C(sorted(V-{i}),2)) for i in range(3))) if valid(p)]
templates=sorted(set(map(canon,Ps)))
def join(P):
    c={q:q for q in C(range(5),3)}
    def link(u,v):
        a,b=c[u],c[v]
        for q in c:
            if c[q]==b:c[q]=a
    for (a,b),(d,e) in zip(P,base(P)):
        link(tuple(sorted((a,d,e))),tuple(sorted((b,d,e))))
    forced=c[0,1,3]==c[0,2,4]
    link((0,1,3),(0,2,4))
    if any(len({c[t] for t in C((0,1,2,a),3)})<4 for a in (3,4)):return 'bad'
    if forced:return 'forced'
    return 'ok'

def make(P,ij):
    L=sorted(V-set(ij))+list(ij)
    rev=lambda old: L.index(old)
    P=tuple(tuple(sorted(map(rev,P[L[i]]))) if L[i]<3 else None for i in range(5))
    z, w, d = [O-1,O,u], [O-1,O,v], [O,O,O]
    units = [s,t]
    for i,h in [(3,s),(4,t)]:
        obs = P[7-i]
        if i in obs:
            a,b = sorted(set(range(3))-set(obs))
            c, = set(obs)-{i}
            m = h*(z[a]-z[c])*(w[b]-w[c])
            n = (z[b]-z[c])*(w[a]-w[c])
        else:
            a,b = obs
            c, = set(range(3))-{a,b}
            m = (z[c]-z[a])*(z[c]-z[b])
            n = h*(w[c]-w[a])*(w[c]-w[b])
        D = h*n-m
        E = (z[b]-z[a]+h*w[a])*n-m*w[b]
        Z = z[a]*D+h*(E-w[a]*D)
        units.extend([D,n,m])
        common = Z.gcd(E).gcd(D)
        z.append(Z//common)
        w.append(E//common)
        d.append(D//common)

    def dx(i,j):
        return z[i]*d[j]-z[j]*d[i]

    def dy(i,j):
        return w[i]*d[j]-w[j]*d[i]

    def mark(a,b,c,d):
        def r(i,j):
            return dx(i,c)*dx(i,d)*dy(j,c)*dy(j,d)
        return r(a,b)-r(b,a)

    F = [mark(*sorted(V-{i}-set(obs)),*obs) if obs else None for i,obs in enumerate(P)]
    assert F[3]==F[4]==0 and F[0] and not F[1]
    units.extend(d)
    units.extend(q(i,j) for q in (dx,dy) for i,j in C(range(5),2))
    for rem in (1,2):
        units.extend(mark(*sorted(V-{rem}-set(p)),*p) for p in C(sorted(V-{rem}),2))
    rows = [[D*D,X*D,Y*D,X*Y,X*X,Y*Y] for X,Y,D in zip(z,w,d)]
    units.extend(det([rows[i][:k] for i in lab]) for k in (3,4) for lab in C(range(5),k))
    units.append(det([r[:3]+r[4:] for r in rows]))
    assert all(units)
    units = {str(h):h for q in units for h,mul in q.factor()[1]}
    def radii(x):
        a,b,c=map(rev,x)
        den=det([[d[j],z[j],w[j]] for j in (a,b,c)])**2 * (d[a]*d[b]*d[c])**2
        num=O
        for i,j in C((a,b,c),2):num*=dx(i,j)*dy(i,j)
        return num,den
    n1,d1=radii((0,1,3))
    n2,d2=radii((0,2,4))
    f,g = [strip(x,units) for x in (F[0],n1*d2-n2*d1)]
    return f,g,units,z,w,d



import Erdos827FourMotion as m
from random import Random
PRIME=m.p
@lru_cache(None)
def family(i):
    assert join(templates[i])=='ok'
    ij={1:(0,1),4:(0,2),21:(2,1),33:(2,1),42:(2,1),58:(0,2),59:(2,1)}.get(i,(1,2))
    L=sorted(V-set(ij))+list(ij)
    f,g,units,z,w,d=make(templates[i],ij)
    assert f.gcd(g)==O
    unit_coeff(f)
    for k in (3,):
        raw=f.resultant(g,k)
        assert raw
        ff=[(q,r) for q,r in raw.factor()[1] if str(q) not in units]
        assert all(q.degrees()[5-k]>0 for q,r in ff)
        if k==3:
            assert all(r==1 or i==58 for q,r in ff)
            fs=sorted([q for q,r in ff],key=lambda q:(q.degrees()[2],str(q)))
    if i==58:
        other=f.resultant(g,2)
        assert other and all(str(q) in units or q==u-v*t for q,_ in other.factor()[1])
        h,=fs
        assert f.resultant(u-v*t,3)%h==g.resultant(u-v*t,3)%h==0
        g=u-v*t
        # p1+p2=p3+p4. The H_23 track would yield five marked faces.
        for zz in (z,w):
            q=O-1
            for a,sgn in [(1,1),(2,1),(3,-1),(4,-1)]:
                r=zz[L.index(a)]*sgn
                for b in (1,2,3,4):
                    if a!=b:r*=d[L.index(b)]
                q+=r
            assert q.resultant(g,3)%h==0
    if i==65:
        # For the linear factor of the s-resultant, H_21 reduces to the bisector.
        def pk(q,n):
            return sum((c*u**a*v**b*s**e for (a,b,e,r),c in q.terms() if r==n),O-1)
        h=fs[0]
        assert h.degrees()[2]==1
        delta=lambda zz,a,b: zz[L.index(a)]*d[L.index(b)]-zz[L.index(b)]*d[L.index(a)]
        def length(j): return delta(z,0,j)*delta(w,0,j)*d[L.index(3-j)]**2
        q=length(1)-length(2)
        lin=f
        while lin.degrees()[3]>=g.degrees()[3]:
            a,b=lin.degrees()[3],g.degrees()[3]
            lin=pk(g,b)*lin-pk(lin,a)*g*t**(a-b)
        assert lin.degrees()[3]==1 and pk(lin,1)%h!=0 and q.resultant(lin,3)%h==0
    return L,f,g,units,z,w,d,fs

def branches(i,branch,p=PRIME,seed=0):
    L,f,g,units,z,w,d,fs = family(i)
    for h in [fs[branch]]:
        rng = Random(1729+seed)
        for j in range(100):
            U,Vv = rng.randrange(3,p),rng.randrange(3,p)
            H = evpoly(h,p,U,Vv)
            if H.degree()!=h.degrees()[2]:
                continue
            for rr,ml in sorted(H.roots(),key=lambda x:int(x[0])):
                if ml!=1:
                    continue
                S = int(rr)
                F,G = [evpoly(q,p,U,Vv,S) for q in (f,g)]
                if F.degree()!=f.degrees()[3] or G.degree()!=g.degrees()[3]:
                    continue
                J = F.gcd(G)
                if J.degree()!=1:
                    continue
                T = int(-J[0]/J[1])
                sig = U,Vv,S,T
                if any(int(k(*sig))%p==0 for k in units.values()):
                    continue
                jac = f.derivative(2)*g.derivative(3)-f.derivative(3)*g.derivative(2)
                if i!=58 and int(jac(*sig))%p==0:
                    continue
                def val(q,k):
                    return int(q(*sig))*pow(int(k(*sig)),-1,p)%p
                pts = [(val(z[L.index(l)],d[L.index(l)]),val(w[L.index(l)],d[L.index(l)]))
                       for l in range(5)]
                if not m.validate(pts):
                    continue
                yield (i,int(h.degrees()[2]),sig,pts)
                break
            else:
                continue
            break
        else:
            raise ValueError(('failed to find sample',i,p,seed))



@lru_cache(None)
def get(i,seed):
    idx,b=divmod(i,100)
    _,d,sig,A=next(branches(idx,b,seed=seed))
    F=m.make(A[:4])
    assert m.good(A[:4]) and m.good(A[:3]+A[4:])
    for (a,b),(c,d) in zip(templates[idx],base(templates[idx])):
        assert m.Mark(A[a],A[b],A[c],A[d])%m.p==0
    assert m.RR(A[0],A[1],A[3])==m.RR(A[0],A[2],A[4])
    assert len({m.RR(*r) for r in C(A,3)})==6
    return A,F
def js(i):
    A,F=get(i,0)
    P=templates[i//100]
    for j,(typ,_,wt,a,b) in enumerate(m.labels(m.W)):
        if typ=='G':continue
        if typ=='H':
            if 3 in (set(a)^set(b)):continue
            if 3 in wt and F[j](m.proj(A[4]),A[4][1]):continue
        else:
            if 3 in a:continue
            if m.RR(*[A[q] for q in b]) not in [m.RR(*q) for q in C(A[:3]+A[4:],3)]: continue
            if m.kind(i,j)=='ban':continue
        yield j

from Erdos827FourMotion import labels,W,tri
def equality(i,j):
    rel={q:q for q in C(range(6),3)}
    def join(u,v):
        a,b=rel[u],rel[v]
        for h in rel:
            if rel[h]==b:rel[h]=a
    P=templates[i//100]
    for (a,b),(c,d) in zip(P,base(P)):
        join(tri(a,c,d),tri(b,c,d))
    join((0,1,3),(0,2,4))
    def at(t,r):return tuple(sorted(r if a==-1 else a for a in t))
    _,_,_,u,v=labels(W)[j]
    join(at(u,5),at(v,5))
    def masses(B):
        return [tuple(l.get(a,0) if a in B else int(rel[at(u,a)]==rel[at(v,a)])
                  for a in range(6)) for _,_,l,u,v in labels(B)]
    return masses
def audit(i,j):
    if (i,j)==(5800,23):return ('two-opposite-pairs',0)
    if (i,j)==(6500,21):return ('axis',1)
    last=None
    for seed in range(30):
        xx=m.samples(i,j,seed)
        if not xx:continue
        A,F=get(i,seed)
        rec=[m.check(i,j,A,x,F) for x in xx]
        if all(isinstance(q,int) and q<=5 for q,d in rec):
            return seed,max(q for q,d in rec)
        last=rec
    raise AssertionError((i,j,last))
def run():
    stats=Counter(map(join,templates))
    assert len(Ps)==124 and len(templates)==66 and stats==Counter(ok=38,bad=24,forced=4)
    print(len(Ps),len(templates),stats)
    for i,P in enumerate(templates):
        if join(P)=='forced':print('forced',i,P,base(P))
    records=Counter()
    m.equality=equality
    m.getbase=get
    try:
        for n,P in enumerate(templates):
            if join(P)!='ok':continue
            fs=family(n)[-1]
            if not fs: print(n,'empty')
            for b,h in enumerate(fs):
                i=n*100+b
                result=[(j,*audit(i,j)) for j in js(i)]
                records['factors']+=1
                records['degree']+=int(h.degrees()[2])
                records.update(cap if isinstance(seed,int) else seed for j,seed,cap in result)
                print(n,b,int(h.degrees()[2]),result,flush=True)
    finally:
        m.equality=old1
        m.getbase=old2
    print(records)
    assert records==Counter({'factors':35,'degree':237,0:350,1:30,4:7,5:1,'axis':1,'two-opposite-pairs':1})
old1,old2=m.equality,m.getbase
if __name__=='__main__':run()

