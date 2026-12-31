from Erdos827OrbitBan import *
def dupfq(A,o):
    d=o.d;q=of.pol(d);L=cv(A,d);y=o.y
    g=q.zero()
    inf=True
    x=q.gen()
    X=(x**10+y[0],x**9+y[1])
    for t in C(L,3):
        W=[*t,y]
        if any(fm.sq(a,b).is_zero()for a,b in C(W,2))or any(fm.area(*b).is_zero()for b in C(W,3)):continue
        if len({of.key(of.rr(*b))for b in C(W,3)})<4:continue
        F=q.one();dd=0
        for ty,(u,v),wt,r,s0 in flab((0,1,2,3)):
            B=W+[X]
            if ty in ('M','H'):
                obs,base=obase((r,s0))
                f=fm.Mark(*(B[j]for j in tuple(obs)+tuple(base)))
            else:
                j,k0=([B[i]for i in T]for T in (r,s0))
                def numer(T):
                    a,b,c=T
                    return fm.sq(a,b)*fm.sq(b,c)*fm.sq(c,a)
                f=numer(j)*fm.area(*k0)**2-numer(k0)*fm.area(*j)**2
            m=wt.get(3,0)
            assert all(f[i].is_zero()for i in range(9*m))
            F*=q([f[9*m+h]for h in range(m+1)])
            if F.is_zero():break
            dd+=m
        if F.is_zero():continue
        g=g.gcd(F)
        if F.degree()==dd:inf=False
        if not inf and not g.degree():return False
    return True
def caparray(A,O,E,check=False):
    cap={}
    for i,o in enumerate(O):
        j=selflimit(A,o,E.get((i,i),0))
        m=o.mult
        if m>1:
            r=dupfq(A,o)
            if o.d==1 and check:assert r==duplicate(A,tuple(map(int,o.y)))
            if not r:m=1
        cap[i]=m*j
    return cap
def strong(m,n=0,trace=False):
    T0=get(m,n)
    ct,O=build(T0)
    c,O=banorb(T0,O)
    E=pairfilter(T0.A,O)
    cap=caparray(T0.A,O,E,True)
    h,U=clique(range(len(O)),E,cap)
    ext=sum(T0.Y.rec[i].d//2 for i in T0.Y.all)
    assert all(T0.Y.rec[i].ty in ('O','M')for i in T0.Y.all)
    if trace or h+ext>=8:
        for i in U:
            v=O[i]
            print(i,v.d,cap[i],v.mult,resid(T0.A,tuple(map(int,v.y))) if v.d==1 else '-',v.occurrences[:2],flush=True)
    return (len(O),len(E),h,ext,h+ext)
if __name__=='__main__':
    if len(sys.argv)>1:mains(lambda m,d:print(m,strong(m,trace=d),flush=True))
    else:
        for m in unroll([0,1,2,5]):
            if not hyp(data(m)):
                try:print(m,strong(m),flush=True)
                except Exception as e:
                    import traceback;traceback.print_exc()
                    print('failure',m,flush=True)
