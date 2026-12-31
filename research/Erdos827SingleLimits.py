from Erdos827SingleHB import *
def specials(T0,O,trace=False):
    Y=T0.Y;A=T0.A;m=Y.m[1]
    if m!=1:return O
    f=oneparcases()[m][0]
    P=AA0+[(u-s,v-t,AA0[0][2])]
    rows=[[q*q,x*q,y*q,x*y]for x,y,q in P]
    assert not det([rows[j]for j in (0,1,3,5)])%f
    y0=tuple((g-h)%p for g,h in zip(A[2],A[3]))
    assert y0 not in A
    @cache
    def through0(i):
        return not form(P,Y.rec[i].edge)%f
    @cache
    def jet(i):
        assert Y.rec[i].wt[3]==1
        d=[[shift(q)for q in a]for a in AA0]
        B=[]
        for j in (0,1):
            x=d[3].copy();x[j]+=l5
            z=coeff(form(d+[x],Y.rec[i].edge))
            assert not z[0] and len(z)>1
            B.append(z[1])
        return B
    out=[]
    for o in O:
        if o.d==1 and tuple(map(int,o.y))==y0:
            for ij,k in o.occurrences:
                if all(through0(i)for i in ij):o.mult-=1
            if trace:print('anti-3 left',o.mult,flush=True)
        if o.d==1 and tuple(map(int,o.y))==A[3]:
            for ij,k in o.occurrences:
                assert len(ij)==2
                a,b=[jet(i)for i in ij]
                if not (a[0]*b[1]-a[1]*b[0])%shift(f):o.mult-=1
            if trace:print('old-3 left',o.mult,flush=True)
        if o.mult:out.append(o)
    return out
def singleoff(m,n=0,trace=False,flip=0):
    T0=get1(m,n);Y=T0.Y
    ct,O=build(T0,cut1)
    O=markH(T0,O)
    O=specials(T0,O,trace)
    c1,O=banorb(T0,O)
    O=remove_cross(T0,O)
    E=pairfilter(T0.A,O,flip)
    cap=caparray(T0.A,O,E,True)
    h,U=clique(range(len(O)),E,cap)
    if trace:print(m,len(O),len(E),h,U)
    return T0,ct,O,E,cap,h
class Central(Hyper):
    def __init__(self,T0):
        self.t0=T0
        X=parsheet(data((0,0)))[3][-1]
        self.P=[evpoly(q,p,*T0.sig[:3])for q in X]
        x,y,d=self.P
        assert max(q.degree()for q in self.P)==2 and not x.gcd(y).gcd(d).degree()
        self.E={}
        for j in M[1]:
            a,b=T0.A[j]
            r=(x-d*a).gcd(y-d*b)
            assert r.degree()==1
            self.E[j]=r
        assert len(set(str(u)for u in self.E.values()))==4
def trace1(m,n=0,trace=True,flip=0):
    T0,ct,O,E,cap,h=singleoff(m,n,trace,flip)
    assert h<8
    H=Central(T0)
    k0=fm.sub(T0.A[2],T0.A[1])
    k0=k0[0]*pow(k0[1],-1,p)%p
    L=sorted(set(i for q in E for i in q)|{i for i,v in cap.items()if v>=2})
    R={i:H.spec(O[i])for i in L}
    bounds={i:homcap(f,k0)for i,f in R.items()}
    B={i:norm0(f,O[i].d)for i,f in R.items() if bounds[i]>=8-h}
    E1={(i,j):homcap(meet(B[i],B[j]),k0)for i,j in E if i in B and j in B and i!=j}
    trials=[]
    for r in range(8-h,7):
        nodes=[i for i in L if bounds[i]>=r]
        eh=[(i,j)for (i,j),b in E1.items()if b>=r and min(bounds[i],bounds[j])>=r]
        a,U=clique(nodes,eh,cap)
        trials.append((r,a))
        if trace and r+a>7:
            for i in U:
                o=O[i]
                print(i,o.d,cap[i],bounds[i],resid(T0.A,tuple(map(int,o.y)))if o.d==1 else '-',o.occurrences[:2])
    print(m,T0.sig,len(O),len(E),h,trials,flush=True)
    return max([min(h+6,7)]+[r+a for r,a in trials])
if __name__=='__main__':
    for m in (0,1,3):trace1(m)

