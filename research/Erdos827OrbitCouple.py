from Erdos827OrbitRestrict import *
def reflect(T0):
    a,b,c,L=parsheet(T0.Y)
    u0,v0=(fm.sub(T0.A[j],T0.A[c])for j in (a,b))
    return u0[0]*v0[0]*pow(u0[1]*v0[1],-1,p)%p
def homcap(B,r):
    f,e=B
    if f.is_zero():return 6
    n=f.degree()+e
    if n<=3:return n
    if isinstance(f,nmod_poly):
        g=nmod_poly([0]*e+[int(f[i])*pow(r,i,p)%p for i in range(f.degree(),-1,-1)],p)
    else:
        g=f.context()([0]*e+[f[i]*pow(r,i,p)for i in range(f.degree(),-1,-1)])
    return min(6,n,3+(f.gcd(g).degree()+min(e,n-g.degree()))//2)
def norm0(F,d):
    f,e=F
    if f.is_zero():return nmod_poly([],p),10000
    q=f.context()
    B=q.one()
    for j in range(d):
        h=q([x.frobenius(j)for x in f.coeffs()])
        B=(B*h)//B.gcd(h)
    B=B.monic()
    return nmod_poly([int(a)for a in B.coeffs()],p),e
def meet(X,Y):
    a,b=X;c,d=Y
    return a.gcd(c),min(b,d)
def graph(m,n=0,trace=False):
    T0,ct,c,c1,O,E,cap=offlist(m,n)
    H=Hyper(T0)
    r=reflect(T0)
    N=range(len(O))
    h,_=clique(N,E,cap)
    L=sorted(set(i for q in E for i in q)|{i for i,v in cap.items() if v>=2})
    R={i:H.spec(O[i])for i in L}
    bounds={i:homcap(f,r)for i,f in R.items()}
    B={i:norm0(f,O[i].d)for i,f in R.items() if bounds[i]>=8-h}
    E1={(i,j):homcap(meet(B[i],B[j]),r)for i,j in E if i in B and j in B and i!=j}
    if trace:
        print('indiv',Counter(bounds.values()),'edges',Counter(E1.values()))
    trials=[]
    for t0 in range(8-h,7):
        nodes=[i for i in L if bounds[i]>=t0]
        eh=[(i,j)for (i,j),v in E1.items()if v>=t0 and min(bounds[i],bounds[j])>=t0]
        a,U=clique(nodes,eh,cap)
        trials.append((t0,a,U,len(eh)))
    print(m,h,len(L),trials,flush=True)
    if trace:
        for i in sorted({i for t0,a,U,c0 in trials if t0+a>=8 for i in U}):
            o=O[i]
            print(i,o.d,cap[i],bounds[i],resid(T0.A,tuple(map(int,o.y)))if o.d==1 else '-',o.occurrences[:2],flush=True)
    return T0,O,E,cap,H,R,B,bounds,E1,h
if __name__=='__main__':
    for m in [(0,0),(1,0),(3,0),(5,1)]:graph(m,trace=True)
