from Erdos827OrbitPar import *
def parsheet(Y):
    n,i=Y.m
    a,b=next(q for w,q in back(Y)if w==M[1] and 4 not in q)
    c,=set(T)-{a,b}
    L=chart(bars[n])[0][:4]
    S=[0,1,u];W=[0,1,v]
    D0,Z0=W[a]-W[b],S[a]-S[b]
    Z,W0=S[a]+S[b]-S[c],W[a]+W[b]-W[c]
    L.append((Z,W0,O))
    mm=(S[c]-S[a])*(S[c]-S[b])
    nn=t*(W[c]-W[a])*(W[c]-W[b])
    D=t*nn-mm
    Bn=(S[b]-S[a]+t*W[a])*nn-mm*W[b]
    Zn=S[a]*D+t*(Bn-W[a]*D)
    L.append((Zn,Bn,D))
    assert all(not form(L,d)for d in Y.E)
    return a,b,c,L
def removeH(T0,O,trace=False):
    Y=T0.Y;A=T0.A
    a,b,c,L=parsheet(Y)
    E=[evpoly(q,p,*T0.sig[:3])for q in L[-1]]
    @cache
    def r(i):
        g=form(L,Y.rec[i].edge)
        assert g
        return g
    @cache
    def gcdH(ij):
        g=r(ij[0])
        for j in ij[1:]:g=g.gcd(r(j))
        if not g.degrees()[3]:return
        return evpoly(g,p,*T0.sig[:3])
    ct=Counter()
    keep=[]
    def val(f,h):return sum(int(c)*h**i for i,c in enumerate(f))
    for i,o in enumerate(O):
        A0=cv(A,o.d)
        y=o.y
        if fm.Mark(A0[a],A0[b],A0[c],y).is_zero() and all(not fm.sq(w,y).is_zero()for w in A0):
            s0=(y[0]-A0[a][0])/(y[1]-A0[a][1])
            z,w,d=[val(q,s0)for q in E]
            assert not d.is_zero()and z==y[0]*d and w==y[1]*d
            for ij,k0 in o.occurrences:
                g=gcdH(ij)
                if g is not None and val(g,s0).is_zero()and not val(g.derivative(),s0).is_zero():
                    o.mult-=1;ct['H']+=o.d
                elif trace:print('missing',i,o.d,ij)
        if o.mult:keep.append(o)
    return ct,keep
def plan(m):
    T0=get(m);Y=T0.Y
    provepar(Y)
    ct,O=build(T0,cut)
    c,O=removeH(T0,O,True)
    c1,O=banorb(T0,O)
    E=pairfilter(T0.A,O)
    cap=caparray(T0.A,O,E,True)
    h,U=clique(range(len(O)),E,cap)
    print(m,ct,c,c1,len(O),len(E),h,U,flush=True)
    for i in U:
        o=O[i]
        print(i,o.d,cap[i],o.mult,resid(T0.A,tuple(map(int,o.y)))if o.d==1 else '-',o.occurrences[:2])
if __name__=='__main__':
    for m in [(0,0),(1,0),(3,0),(5,1)]:plan(m)
