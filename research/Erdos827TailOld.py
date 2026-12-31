"""Certificate for the old marked face of rank two in a k=2 -- k=2 chain."""
from Erdos827TailSpecial import *
def modcheck(J,E,F):
    # Nonzero specialized resultant witnesses nonvanishing in the integral domain.
    b=max(range(3),key=lambda k:F.degrees()[k])
    for tt in range(1,6):
        Z=[35+tt,87+3*tt,19+13*tt,29+tt,51+tt]
        g=F.subs({j:Z[j]for j in range(3)if j!=b})
        if not g:continue
        ff=ur(c.leading_coefficient()if c else 0 for c in coefficients(g,b))
        if ff.degree()!=F.degrees()[b]:continue
        for r0,m in ff.roots():
            Z[b]=int(r0)
            for k in (3,4):
                polys=[]
                for e in E:
                    H=J.supply(e)
                    v0=H.subs({j:Z[j]for j in range(5)if j!=k})
                    if not v0:break
                    f=ur(c.leading_coefficient() if c else 0 for c in coefficients(v0,k))
                    if f.degree()!=H.degrees()[k]:break
                    polys.append(f)
                if len(polys)==2 and not polys[0].gcd(polys[1]).degree():
                    return True
    return False
def keyholes(J,E,l,nm,tests):
    A={}
    for det in J.determinants(E,l,nm):
        f=J.reduce_rat(det)
        assert f
        if f.is_constant():continue
        q=pol0(f,J.lin)
        assert q.degree()==f.total_degree()
        for k,a in tests:
            assert k in (0,1)
            q=q.gcd(J.mod(E,k,a))
        if not q.degree():continue
        for F,m in factors(f):
            if q.gcd(pol0(F,J.lin)).degree()>0:A[str(F)]=F
    return A
def resolve(J,E,rule):
    assert rule[0]=='divisor'
    _,l,nm,*_=rule
    assert (l,nm)in J.pts+J.ext and J.cutinfo(E,l,nm)
    for e in E:
        J.supply(e)
        assert not J.ex[e]
    tests=((0,37),(0,41),(1,33),(1,47),(0,31),(1,61))
    C0=[]
    S=keyholes(J,E,l,nm,tests)
    assert S
    ok=True
    for k,F in sorted(S.items()):
        if modcheck(J,E,F):sol=['res']
        else:sol=specialist(J,E,F)
        if sol[0]not in ('res','constant','ban','gcd','sample'):ok=False
        C0.append((k,sol))
    return ['divisor'if ok else 'pending',l,nm,C0]
def proveface(J,E,lim=18):
    a=J.prove(E,lim)
    if a[0]=='divisor':a=resolve(J,E,a)
    return a
def replayface(J,E,a):
    if a[0]=='divisor':
        z=resolve(J,E,a)
        assert json.dumps(z,default=int)==json.dumps(a,default=int)
        return
    J.audit(E,a)
OK0={'const','ok','divisor'}
D0=Path('/tmp/827told')
def runold(i,budget=18,where=D0,check=False,only=None):
    where.mkdir(exist_ok=True)
    t0=perf_counter();J=TBase(i)
    f=where/('%02d'%i)
    H={j:c0 for j,c0 in map(json.loads,f.read_text().splitlines())}if f.exists()else {}
    fail=[];C0=Counter();total=0
    with f.open('a')as w:
        for j,E in items(i):
            if only is not None and j not in only:continue
            total+=1
            if not check and (j not in H or H[j][0]not in OK0):
                a=proveface(J,E,budget)
                print(json.dumps([j,a],separators=(',',':'),default=int),file=w,flush=True)
                H[j]=a
            a=H[j]
            C0[a[0]]+=1
            if a[0]not in OK0:fail.append(j)
            elif check:replayface(J,E,a)
            if total%200==0:print('progress',i,total,round(perf_counter()-t0,2),flush=True)
    print('old',i,total,dict(C0),'left',fail[:16],round(perf_counter()-t0,2),flush=True)
    return fail
if __name__=='__main__':
    for i in map(int,sys.argv[2:]):runold(i,int(sys.argv[1]))

