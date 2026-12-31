"""Proof check for the moving sixth point on exceptional five point bases."""
from Erdos827MovingMotion import *
from flint import fmpz
assert __debug__ and fmpz(p).is_prime()
def samples0(n,g,h,seed=0,lim=200):
    f,units,_,_,_=abc(n)
    coord=coords(n)
    rng=Random(1729+seed)
    refusals=Counter()
    for j in range(lim):
        U,Vv=rng.randrange(3,p),rng.randrange(3,p)
        H=evpoly(h,p,U,Vv)
        if H.degree()!=h.degrees()[2]:continue
        for rr,ml in sorted(H.roots(),key=lambda x:int(x[0])):
            if ml!=1:continue
            S=int(rr)
            F,G=[evpoly(q,p,U,Vv,S)for q in (f,g)]
            if F.degree()!=f.degrees()[3] and G.degree()!=g.degrees()[3]:
                refusals['top']+=1;continue
            J=F.gcd(G)
            if J.degree()<=0 or len(J.roots())!=J.degree():
                refusals['split']+=1;continue
            pts=[]
            for tt,ll in sorted(J.roots(),key=lambda x:int(x[0])):
                T=int(tt);sig=U,Vv,S,T
                if any(int(k(*sig))%p==0 for k in units.values()):
                    refusals['unit']+=1;break
                def val(q,k0):
                    return int(q(*sig))*pow(int(k0(*sig)),-1,p)%p
                A=[(val(z,d),val(w,d))for z,w,d in coord]
                if not m.validate(A):refusals['gp']+=1;break
                for (a,b),(c,d) in zip(PP[n],base0(PP[n])):
                    assert m.Mark(A[a],A[b],A[c],A[d])%p==0
                assert m.good(A[:4]) and m.good(A[:3]+A[4:])
                assert not int(h(*sig))%p and not int(f(*sig))%p and not int(g(*sig))%p
                pts.append((sig,A))
            else:
                return pts,None
        if refusals['unit']>=4:break
    return [],dict(refusals)
def rels(n,a):
    return marks(PP[n])+tuple(tuple(tuple(map(int,b))for b in lab.split('='))for lab in a if '='in lab)
def makeeq(E):
    def eq(i,j):
        def at(t,r):return tuple(sorted(r if a==-1 else a for a in t))
        _,_,_,u,v=m.labels(m.W)[j]
        rel=eqtable(E+((at(u,5),at(v,5)),),6)
        def masses(B):
            return [tuple(l.get(a,0) if a in B else int(rel[at(u,a)]==rel[at(v,a)])
                    for a in range(6))for _,_,l,u,v in m.labels(B)]
        return masses
    return eq
def js0(A,F):
    allR={m.RR(*q)for q in C(A[:3]+A[4:],3)}
    for j,(typ,_,wt,a,b)in enumerate(m.labels(m.W)):
        if typ=='G':continue
        if typ=='H':
            if 3 in (set(a)^set(b)):continue
            if 3 in wt and F[j](m.proj(A[4]),A[4][1]):continue
        else:
            if 3 in a:continue
            if m.RR(*[A[q]for q in b])not in allR:continue
            if m.kind(None,j)=='ban':continue
        yield j
def one(A,E):
    F=m.make(A[:4])
    assert all(m.RR(*[A[q]for q in x])==m.RR(*[A[q]for q in y])for x,y in E)
    o1,o2=m.equality,m.getbase
    m.equality=makeeq(E)
    m.getbase=lambda i,seed:(A,F)
    ans=[]
    try:
        for j in js0(A,F):
            X=m.samples(None,j,0)
            if not X:
                ans.append((j,'x'))
                continue
            R=[]
            for x in X:
                try:
                    a,d=m.check(None,j,A,x,F)
                except AssertionError as e:
                    if e.args:raise
                    a='err'
                R.append(a)
            if all(isinstance(v,int)for v in R): ans.append((j,max(R)))
            else:ans.append((j,str(R)))
    finally:
        m.equality=o1
        m.getbase=o2
    return ans
def batch(n,types='eb',seed=0):
    for key,a,g,h,mult in allg(n,types):
        pts,why=samples0(n,g,h,seed)
        if not pts:
            print(key,a,'NONE',why,flush=True);continue
        for sig,A in pts:
            ans=one(A,rels(n,a))
            seen=[(j,r)for j,r in ans if not isinstance(r,int)or r>6]
            print(key,a,sig,ans,'ERR' if seen else 'ok',seen,flush=True)
if __name__=='__main__':
    for n in (list(map(int,sys.argv[2:])) or range(len(PP))):
        batch(n,sys.argv[1])
