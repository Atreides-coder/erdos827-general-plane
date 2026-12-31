"""Common components and asymptotes on the parallelogram chart."""
from Erdos827OrbitStrong import *
def provepar(Y):
    # old D' anti pairs
    assert hyp(Y)
    n,i=Y.m
    f=factors(n)[i][0]
    a,b=[q for w,q in back(Y)if w==M[1]]
    X=chart(bars[n])[0]
    D=prod(X[j][2]for j in M[1])
    for k0 in (0,1):
        assert not sum(X[j][k0]*(D//X[j][2])*(1 if j in a else -1)for j in M[1])%f
def hg(Y,ij):
    h,g=sorted([Y.rec[i]for i in ij],key=lambda q:q.ty,reverse=True)
    assert h.ty=='H'and g.ty=='G'
    o,e=obase(h.edge)
    a,b=o
    c,=e-{5}
    n,i=Y.m
    f=factors(n)[i][0]
    X=chart(bars[n])[0]
    def prod0(edges,k0):
        return prod(X[j][k0]*X[k][2]-X[k][k0]*X[j][2]for j,k in edges)
    P=[(a,c),(b,c)];Q=[tuple(set(z)-{5})for z in g.edge]
    assert not (prod0(P,0)*prod0(Q,1)-prod0(P,1)*prod0(Q,0))%f
def cut(T0,ij):
    Y=T0.Y
    assert len(ij)==2
    hg(Y,ij)
    i,j=ij
    U,V0=Y.rec[i],Y.rec[j]
    f,g=T0.F[i],T0.F[j]
    u=aspoly(f.resultant(g,1))
    assert u.degree()==10
    for a,b in permutations(I,2):
        if all((any(a in x and b in y for x,y in permutations(q.edge)) if q.ty=='G' else {a,b}==set(q.edge[0])^set(q.edge[1]))for q in (U,V0)):
            u,r=divmod(u,nmod_poly([-proj((T0.A[a][0],T0.A[b][1])),1],p))
            assert not r
    for x,a,b in zip(T0.A,U.wt,V0.wt):
        if a*b:
            u,r=divmod(u,nmod_poly([-proj(x),1],p)**(a*b))
            assert not r
    return u
def par(m,trace=False):
    T0=get(m)
    provepar(T0.Y)
    ct,O=build(T0,cut)
    c,O=banorb(T0,O)
    E=pairfilter(T0.A,O)
    cap=caparray(T0.A,O,E,True)
    h,U=clique(range(len(O)),E,cap)
    print(m,len(O),len(E),h,U,flush=True)
    for i in U:
        o=O[i]
        print(i,o.d,cap[i],o.mult,resid(T0.A,tuple(map(int,o.y)))if o.d==1 else '-',o.occurrences[:2],flush=True)
if __name__=='__main__':
    for m in [(0,0),(1,0),(3,0),(5,1)]:par(m)
