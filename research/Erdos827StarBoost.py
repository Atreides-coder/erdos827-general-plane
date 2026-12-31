from Erdos827StarInspect import *
def fldaxes(g):
    return g
def mkpoly(h,l):
    return R.from_dict({((k,0)if l==0 else (0,k)):int(c)for k,c in enumerate(h.coeffs())if c})
def checkmult(X,c,v):
    a,b=v
    g0=X.fn(c)
    ax=[mkpoly(grids(X,l)[h],l)for l,h in enumerate(v)]
    dz=g0
    for n in range(5):
        du=g0
        for j in range(n):du=du.derivative(1)
        for j in range(n+1):
            if j:
                du=g0
                for k in range(n):du=du.derivative(int(k>=j))
            if not (du%ax[0])%ax[1]:continue
            return n
    return 5
def extend(i,S,H):
    P=seed0(i)
    # at least one tag not split
    D=splitgrid(P)
    @cache
    def mult(e,ab):return checkmult(P,e,ab)
    for k in usepairs(i):
        if (0,k)not in S or (1,k)not in S:continue
        for a in S[0,k]:
            for b in S[1,k]:
                if a in D[0] and b in D[1]:continue
                m=mult(k[0],(a,b))
                if not m:continue
                n=mult(k[1],(a,b))
                if not n:continue
                H[k][a,b]=(m,n,0)
    return H
def improve(H):
    # extra cost at a tangency
    T=defaultdict(dict)
    for k,L in H.items():
        for key,(m,n,d)in L.items():
            val=m*n+d
            if d and key[0]==key[1] in ('0','1','2') and d==min(m,n) and max(m,n)==2:
                val=2*m*n
            if d==m==n==2 and key==('pole','pole'):val=8
            T[k][key]=(m,n,d,val)
    return T
def optimum(i,H,B,S):
    # pilot upper target, truncated to empirically attained values, used solely as a heuristic
    t=improve(H)
    HB=bound(i,t)
    for k,L in HB.items():
        for a in L:L[a]=min(L[a],S[k][a])
    return HB
def stat2(i):
    S=wanted(i);H=extend(i,S,select(i,S));B=bound(i,H)
    C0=Counter();X=seed0(i)
    U=optimum(i,H,B,S)
    d=Counter();dc=Counter()
    for j,E in catalog(i):
        for l,L in enumerate((B,U)):
            p,q=rootscap(X,L,E)
            if not p.degree()or not q.degree():continue
            a,b=sig(X,p,0),sig(X,q,1)
            if ranks(i,E)==6:
                C0[l]+=1
                if l:d[a,b]+=1
            elif l and all(any(k[0]!='x'for k in row)for row in(a,b)):dc[tuple(k for k in a if k[0]!='x'),tuple(k for k in b if k[0]!='x')]+=1
    print(i,len(H),sum(map(len,H.values())),C0,d.most_common(6),'bad5',sum(dc.values()),dc.most_common(4),flush=True)
if __name__=='__main__':
    for i in map(int,sys.argv[1:]):stat2(i)

