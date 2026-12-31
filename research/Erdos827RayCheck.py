"""Restricted capacity check. F need only use the common moving labels of both old windows."""
from Erdos827Rays import *
from Erdos827FourMotion import s as ss, t as tt, k as shear, nmod_poly, checkrow, aspoly, proj, fibre, W
def infrow(F,Cand):
    top=zinf=winf=nmod_poly([1],p)
    for i in Cand:
        f=F[i];ty,(d,b),_,_,_=m.labels(W)[i]
        assert ty!='G'
        if f.total_degree()!=d or f.degrees()[1]!=d:return None
        h=f.compose(ss-shear*tt,tt).to_dict()
        def poly(terms):return nmod_poly([int(h.get(a,0))for a in terms],p)
        u=poly((j,d-j) for j in range(d-b,b+1))
        assert u[0] and u[b*2-d]
        top*=u
        zinf*=poly((b,j)for j in range(d-b+1))
        winf*=poly((j,b)for j in range(d-b+1))
    return top,zinf,winf
def size(j,A,x,F,Cand,debug=False):
    P=A+[x]
    B=[h+(5,) for h in C(range(5),3) if m.good([P[a]for a in h+(5,)])]
    masses=m.equality(None,j)
    fweights=masses(W)
    S=[nmod_poly([-proj(a),1],p)for a in P]
    rows=[]; inf=infrow(F,Cand)
    if inf is None:return None
    for b in reversed(B):
        rr=m.make([P[a] for a in b])
        if any(h.degree()for h in inf):
            try:I=checkrow(rr)
            except AssertionError:continue
            inf=tuple(u.gcd(v)for u,v in zip(inf,I))
        rows.append((rr,[sum(q)for q in zip(*masses(b))]))
    if any(h.degree()for h in inf):return None
    rec=[]
    for l,cap in sorted(Cand.items(),key=lambda z:-z[1]):
        f=F[l];wt=fweights[l]
        ty,_,_,u0,_=m.labels(W)[l]
        if ty in ('O','M'):
            hit=[d for d in (4,5) if wt[d]]
            if len(hit)+(ty=='M')>=2:continue
            if hit:
                f=m.Mark(P[hit[0]],m.Z,P[u0[1]],P[u0[2]])
                assert f.degrees()[1]==2
                wt=[int(r in u0) for r in range(6)]
        H=nmod_poly([],p)
        for row,weights in rows:
            prodres=nmod_poly([1],p)
            for g in row:
                q=aspoly(f.resultant(g,1))
                if not q:
                    prodres=q
                    break
                prodres*=q
            if not prodres:continue
            for e,u0,v0 in zip(S,wt,weights):
                if u0*v0:
                    prodres,rem=divmod(prodres,e**(u0*v0))
                    assert not rem,(j,l,e,u0,v0)
            H=H.gcd(prodres)
            if H.degree()==0:break
        if H.degree()>0 and H.degree()<=48:
            for h,ml in H.roots():
                if not fibre(f,rows,int(h)).degree():
                    H=H//nmod_poly([-int(h),1],p)**ml
        if H.degree()!=0:
            rec.append((l,cap if not H else min(cap,H.degree())))
    if debug:print(j,rec,flush=True)
    return sum(d for l,d in rec)
def verified(n,E,a,A,debug=False):
    F=m.make(A[:4])
    assert all(m.RR(*[A[q]for q in x])==m.RR(*[A[q]for q in y])for x,y in E)
    o1,o2=m.equality,m.getbase
    m.equality=makeeq(E)
    m.getbase=lambda i,seed:(A,F)
    try:
        H=list(js0(A,F))
        capacity={j:6 if j in axes else 4 if j in (2,9,23) else 1 if m.labels(m.W)[j][0]=='M' or m.kind(None,j)=='reflect' else 2 for j in H}
        success=[]
        for j in sorted(H,key=lambda j:-capacity[j]):
            if sum(capacity.values())<=7:break
            X=m.samples(None,j,0)
            if not X:continue
            rec=[size(j,A,x,F,capacity,debug)for x in X]
            if all(isinstance(q,int) and q<=6 for q in rec):
                success.append((j,max(rec)))
                del capacity[j]
        return success,capacity
    finally:
        m.equality=o1
        m.getbase=o2
def screen0(n):
    count=succ=defer=0
    for key,a,g,h,mult in jobs(n):
        count+=1
        pts,why=samples0(n,g,h,0,42)
        if not pts:
            print(key,a,'NONE',why,flush=True);defer+=1;continue
        E=marks(PP[n])
        for sig,A in pts:
            success,left=verified(n,E,a,A)
            ok=sum(left.values())<=7
            if ok:succ+=1
            else:defer+=1
            print(key,sig,'ok' if ok else 'FAIL',success,left,flush=True)
    print('chart',n,count,succ,defer,flush=True)
if __name__=='__main__':
    for n in (list(map(int,sys.argv[1:]))or range(len(PP))):screen0(n)
