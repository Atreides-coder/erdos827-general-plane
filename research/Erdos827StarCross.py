from Erdos827StarCert import *
# X_a shares coordinate d with p3, X_b shares the opposite coordinate with X_a.
def isot(e,l,d):
    a=4+l;b=5-l
    A={a,3};B={a,b}
    obs,base=obase(e)
    if len(base)==1:
        return all(A<=set(g)or B<=set(g)for g in e)
    def ab(x,y0,w):
        return {x,y0}==(A if d==w else B)
    i,j=base
    return all(any(ab(x,k,w)for x,w in ((u,0),(v,1))for k in obs)for u,v in ((i,j),(j,i)))
def safe(X,l,d):
    # simple and separated on one fibre proves distinctness over char 0
    a=4+l;b=5-l
    tag=('z3','w3')[d];g=grids(X,l)[tag]
    assert g.degree()==len(g.roots())==deg0(X.i,l,tag)
    Y=X.B[b];P=X.B[a]
    dr=2 if X.f[2-l]<3 else 1
    D=[]
    for u,_ in g.roots():
        u0=int(u)
        z,w,k=[int(e(u0,u0))for e in P]
        assert k
        h=poly1(Y[1-d]*k-Y[2]*(z,w)[1-d],1-l)
        for v1,_ in [(X.den[1-l],0)]:
            h=h//h.gcd(v1)
        assert h.degree()==dr and h.gcd(h.derivative()).degree()==0
        assert all(h.gcd(w).degree()==0 for w in grids(X,1-l).values())
        D.append(h)
    return dr
def crosscert(i,B):
    B={k:Counter(m)for k,m in B.items()}
    for l in (0,1):
        for d0,nm in enumerate(('z3','w3')):
            r=safe(seed0(i),l,d0)
            for e,f in usepairs(i):
                if isot(e,l,d0)and isot(f,l,d0):
                    B.setdefault((l,(e,f)),Counter())[nm]+=r
    return B
@cache
def star2(i):return crosscert(i,costs(i))
def gaps(i,folder=WORK):
    p=folder/('%02d'%i)
    used={j for j,a in map(json.loads,p.read_text().splitlines())}if p.exists()else set()
    return [(j,E)for j,E in catalog(i)if j not in used]
def shows(i):
    X=seed0(i)
    B=star2(i)
    c=Counter()
    for j,E in gaps(i):
        g,h=rootscap(X,B,E)
        if not g.degree()or not h.degree():continue
        p0,q=sig(X,g,0),sig(X,h,1)
        c[ranks(i,E),tuple(a if not a.startswith('x')else 'x' for a in p0),tuple(a if not a.startswith('x')else 'x' for a in q)]+=1
    print(i,len(gaps(i)),sum(c.values()),c.most_common(5),flush=True)
if __name__=='__main__':
    for i in map(int,sys.argv[1:]):shows(i)

