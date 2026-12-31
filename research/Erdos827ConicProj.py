"""A necessary graph over one special fibre, before any coalescence tests."""
from Erdos827Taylor import *
from flint import fq_default_ctx, fq_default_poly_ctx,fmpz_mod_poly_ctx
fpc=fmpz_mod_poly_ctx(p)
def deg(m,ss,E,i):
    if i not in through(E):return 0
    obs,base=obase(E)
    r=ss[i-5]
    if len(base)==1:
        Z=(8 if r.ty=='H' else 4)+4*int(i in base)
    else:Z=2 if r.ty!='H' and i in obs else 4
    return Z-sum(mass(m,ss[6-i],i,E,a)for a in r.on)
def outer(rr,m,ss):
    # It suffices that a nonzero coefficient of the expected degree be reached per form.
    for row in rr.values():
        for E,f in row.items():
            if tuple(f.degrees())!=(deg(m,ss,E,5),deg(m,ss,E,6)):
                return False
    for i in (0,1):
        end=False
        gcd=nmod_poly([],p)
        for row in rr.values():
            if not end and all(f.to_dict().get(tuple(f.degrees()),0) for f in row.values()):end=True
            F=nmod_poly([1],p)
            for g in row.values():
                d=g.degrees()
                c=g.to_dict()
                if not i:B=nmod_poly([int(c.get((d[0],l),0))for l in range(1+d[1])],p)
                else:B=nmod_poly([int(c.get((l,d[1]),0))for l in range(1+d[0])],p)
                F*=B
            gcd=gcd.gcd(F)
            if end and gcd.degree()==0:break
        if not end or gcd.degree()!=0:return False
    return True
def over(rr,u):
    # project the fibre above an irreducible factor to a necessary polynomial in Y
    d=u.degree()
    if d==1:
        x=int(-u[0]/u[1])
        return atx(rr,x)
    F=fq_default_ctx(modulus=fpc(list(map(int,u))),fq_type='FQ_NMOD')
    P=fq_default_poly_ctx(F)
    def spec(f):
        dz,dw=f.degrees()
        G=f.to_dict()
        return P([F([int(G.get((a,j),0))for a in range(dz+1)])for j in range(dw+1)])
    H=P([])
    for row in rr.values():
        z=P([1])
        for f in row.values():
            a=spec(f)
            if not a.degree()>=0:
                z=a;break
            z=z*a if H.degree()<0 else z*(a%H)%H
            if z.degree()<0:break
        if z.degree()>=0:H=H.gcd(z)
        if H.degree()==0:return nmod_poly([1],p)
    if H.degree()<0:return nmod_poly([],p)
    U=P([1])
    for l in range(d):
        U*=P([x.frobenius(l)for x in H.coeffs()])
    return nmod_poly([int(x) for x in U.coeffs()],p)
def possible(rr,V=None):
    # Pivot chosen for a small intersection with its other windows.
    if V is None:V=min(rr,key=lambda x:(len(rr[x]),x))
    rr=dict(sorted(rr.items(),key=lambda z:(len(set(V)&set(z[0])),z[0])))
    G=getx(rr,V)
    if not G:return None
    out=[]
    for h,_ in G.factor()[1]:
        Q=over(rr,h)
        if not Q:return None
        for g,_ in Q.factor()[1]:out.append((h,g))
    return out
@cache
def stage(i,trial=0):
    m=M[i]
    ss=conics(m)
    for seed,j,A in first(m):
        R0=[branch(A,q)for q in ss]
        if any(not opt for opt in R0):continue
        if trial:trial-=1;continue
        K=[(q,b) for q,Hr in zip(ss,R0)for b in Hr]
        return A,K,seed,j
def dirs(j):
    return (23+5*j,43+j,17+7*j)
def agent(i,r,h,trial=0):
    m=M[i]
    A,K,a,b=stage(i,trial)
    SS,B=zip(K[r],K[h])
    rr,co,F=raw(A,SS,B,(dirs(r),dirs(h)),m)
    return rr,co,F,A,SS
def full(i,r,h,trial=0,debug=False):
    m=M[i]
    rr,co,F,A,ss=agent(i,r,h,trial)
    if not outer(rr,m,ss):
        if debug:
            print('outer',ss)
            for row in rr.values():
                for E,f in row.items():
                    if tuple(f.degrees())!=(deg(m,ss,E,5),deg(m,ss,E,6)):
                        print(E,f.degrees(),(deg(m,ss,E,5),deg(m,ss,E,6)))
                        return
        return None
    cl=possible(rr)
    if cl is None:return None
    def describe0(j,f):
        if f.degree()>1:return 'ext'+str(f.degree())
        x=int(-f[0]/f[1])
        Z=coordsat(co[5+j],x)
        if Z in A:return str(A.index(Z))
        return describe(A,Z)[0]+str(x)
    return [(describe0(0,f),describe0(1,g))for f,g in cl]
if __name__=='__main__':
    if len(sys.argv)>2:print(full(*map(int,sys.argv[1:]),debug=True))
    else:
        i=int(sys.argv[1]);A,K,a,b=stage(i)
        for r,h in C(range(len(K)),2):
            q=full(i,r,h)
            print(i,r,h,'outer' if q is None else q,flush=True)

