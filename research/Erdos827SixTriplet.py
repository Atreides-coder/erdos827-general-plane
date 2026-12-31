"""Three disjoint pairs of triangles with equal radius. Two new points on two fixed circles."""
from Erdos827SixBlock import add,sub,unit,minus,inv,split,certificate,p,fm,C
from flint import nmod_mpoly_ctx,nmod_poly
K=nmod_mpoly_ctx.get(('s','t'),p)
s,t=K.gens()
def orig(a,c,d):
    B=add(unit(1),unit(a));C0=add(unit(c),unit(d))
    u,v=split(sub(C0,B))
    return (add(B,u),add(B,v),unit(1),unit(c))
def pol(P,c):
    # z4=s,w4=1/s,z5=n+t,w5=m+1/t
    z,w=P
    n=1+c;m=1+inv(c)
    x=s-z;y=n+t-z;u=1-w*s;v=1+(m-w)*t
    return x*y*(x-y)*u*v*(u*t-v*s)+(x*v*s-y*u*t)**2
def uni(q):
    assert q and not q.degrees()[1]
    return nmod_poly([int(q.to_dict().get((i,0),0))for i in range(q.degrees()[0]+1)],p)
def compute(a,c,d,verbose=True):
    T=orig(a,c,d)
    if not fm.validate(T):raise ValueError
    f,g=[pol(j,c)for j in T[:2]]
    h=uni(f.resultant(g,1))
    if verbose:print((a,c,d),T,'degrees',f.degrees(),g.degrees(),h.degree(),[(str(j)if j.degree()==1 else j.degree(),m)for j,m in h.factor()[1]])
    return f,g,h,T
eq={tuple(i+1 for i in map(int,w))for w in '012 013 045 145 234 235'.split()}
def group(t):
    t=tuple(sorted(t));return 0 if t in eq else t
def cap(P):
    W=(1,2,3,5)
    import io,contextlib
    with contextlib.redirect_stdout(io.StringIO()):keep=certificate(P,W,group)
    print('remaining seed degrees',[(j,h.degree())for j,h in keep])
    assert [(j,h.degree())for j,h in keep]==[(18,50),(31,50),(37,50)]
    for ell,h0 in keep:
        typ,_,_,tri,y=fm.labels(W)[ell]
        assert typ=='O' and y in eq
        i,j=tri[1:]
        old,=[k for k in range(1,7)if tuple(sorted((i,j,k)))in eq]
        assert old not in W
        q=fm.Mark(P[old],fm.Z,P[i],P[j])
        assert q.total_degree()==q.degrees()[1]==2
        H=nmod_poly([],p)
        for W0 in C(range(1,7),4):
            B=[P[z] for z in W0]
            if not fm.good(B):continue
            fs=fm.make(B)
            R=nmod_poly([1],p)
            for f in fs:
                R*=fm.aspoly(q.resultant(f,1))
                if not R:break
            if not R:continue
            for z in (i,j):
                # Outside W0 we ignore even the guaranteed multiplicity.
                n=sum(m.get(z,0)for _,_,m,_,_ in fm.labels(W0))
                R,u=divmod(R,nmod_poly([-fm.proj(P[z]),1],p)**n)
                assert not u
            H=H.gcd(R)
            if H.degree()==0:break
        print('mirror',i,j,old,H)
        assert H.degree()==0
def residual(a,c,d):
    f,g,h,T=compute(a,c,d)
    X=nmod_poly([0,1],p)
    assert h.degree()==30
    poly,r=divmod(h,X**2*(X-a)**2*(X-d)**2*(X-1)**6*(X-c)**6)
    assert not r and poly.degree()==12
    print('residual',poly)
    return f,g,poly,T
def main():
    assert __debug__
    X=nmod_poly([0,1],p)
    _,_,G,_=residual(2,3,6)
    z=X
    for k in range(1,13):
        z=pow(z,p,G)
        if k in (4,6):assert (z-X).gcd(G).degree()==0
    assert z==X
    print('degree 12 irreducible')
    f,g,h,T=residual(2,3,8)
    for D in (f,g):
        assert D.degrees()==(4,4)
        for r0 in (0,1,3,2,8):assert uni(D.compose(K.constant(r0),s)).degree()==4
        assert max(k[1]for k,v in D.terms()if k[0]==4)==3
    r=419556;u=60577
    assert not h(r) and h.derivative()(r)
    F=uni(f.compose(K.constant(r),s));G=uni(g.compose(K.constant(r),s))
    assert F.degree()==G.degree()==4 and F.gcd(G)==X-u
    P=[None,*T,unit(r),add(unit(1),unit(3),unit(u))]
    print('residue',P[1:])
    R={t:fm.RR(*(P[i]for i in t))for t in C(range(1,7),3)}
    assert fm.validate(P[1:])and all((group(t)==group(h))==(R[t]==R[h])for t,h in C(R,2))
    cap(P)
    print('No seventh point.')
if __name__=='__main__':main()
