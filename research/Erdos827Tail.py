"""Two different triples of the same marked face. No rank assumption for support enumeration."""
from Erdos827Star import *
D=tuple(range(4))
YX=(4,5)
EQ=mark(D,(0,1))
T4=[tuple(k for k in D if k!=a)for a in D]
def qmark(q,j):
    # q=6i + 0..5, i omitted old label
    i,r=divmod(q,6)
    a,b,c=qtr(q)
    return mark((*T4[i],j),(b,c)if r<3 else (a,j))
def qtr(q):
    i,r=divmod(q,6);a=T4[i][r%3]
    return a,*[b for b in T4[i]if b!=a]
def values(L,w):
    return len({L[t]for t in C(w,3)})
def simple(Q,L,a):
    # require k=2 and no extra comparisons on each pentad containing D
    X=D+(a,)
    if values(L,X)!=8:return False
    seen=[]
    for W in C(X,4):
        n=values(L,W)
        if n<3:return False
        if n==3:seen.append(W)
    if len(seen)!=2:return False
    om=Q[a-4]//6
    if seen[1]!=T4[om]+(a,):return False
    # cannot repeat an observation pair, even across a different chord, within a k=2 pentad
    return obase(qmark(Q[a-4],a))[0]!=frozenset((0,1))
def frame0(Q):
    return (EQ,*(qmark(q,j) for q,j in zip(Q,YX)))
@cache
def validate0(Q,L):
    r=eqtable(L)
    for i,j in C(V,2):
        if max(Counter(r[tri(i,j,k)]for k in V if k not in (i,j)).values())>2:return
    if not all(simple(Q,r,a)for a in YX):return
    # check all observations on two adjacent chords imply the third observation
    # explicitly use only closure; geometry applied separately.
    return tuple(e for e in C(TT,2)if r[e[0]]==r[e[1]])
def dgroup():
    return [(i,1-i,j,5-j,k,9-k)for i in (0,1)for j in (2,3)for k in (4,5)]
@cache
def mapq(g,q):
    i,r=divmod(q,6)
    return 6*g[i]+T4[g[i]].index(g[qtr(q)[0]])+3*(r//3)
def fracts(Q,g):
    return tuple(mapq(g,Q[g.index(j)-4])for j in YX)
def tableq():
    M={}
    for q,z in perm(range(24),2):
        if q//6==z//6:continue
        Q=q,z
        if not validate0(Q,frame0(Q)):continue
        k=min(fracts(Q,g)for g in dgroup())
        M[k]=0
    return sorted(M)
FRQ=tableq()
def stab0(Q):
    return [g for g in dgroup()if fracts(Q,g)==Q]
def remaining(Q):
    return tuple(a for a in D if a not in [q//6 for q in Q])
def rows0(Q):
    i,j=[q//6 for q in Q]
    k,l=remaining(Q)
    def row(w,b):
        MM=[mark((i,j,4,5),o)for o in C((i,j,4,5),2)] if b else []
        M=[mark((a,w,4,5),o)for a in (i,j)for o in C((a,w,4,5),2)]
        G=[e for e in C(C(sorted((i,j,w,4,5)),3),2) if len(through(e))==5]
        assert len(M)==12 and len(G)==15
        return MM+M+G
    return (row(k,False),row(l,False),[mark((i,j,4,5),o)for o in C((i,j,4,5),2)])
def normalize(E):
    return tuple(sorted(ecode(z)for z in E))
@cache
def tailcases(i):
    Q=FRQ[i];K,L,M0=rows0(Q)
    St=stab0(Q);F=frame0(Q)
    R={}
    def put(e):
        e=normalize(e)
        O=validate0(Q,F+e)
        if O is None:return
        k=min(tuple(sorted(act(g,a)for a in O))for g in St)
        R.setdefault(k,e)
    for e in M0:put((e,))
    for k,l in product(K,L):put((k,l))
    validate0.cache_clear()
    return list(R.values())
def rank(i,E):
    return 20-len(set(eqtable(frame0(FRQ[i])+E).values()))
def marks(i,E):
    r=eqtable(frame0(FRQ[i])+E)
    return [D0 for D0 in face if values(r,D0)<4]
def stats():
    H=Counter()
    print(len(FRQ))
    for i,Q in enumerate(FRQ):
        m=Counter((rank(i,E),len(E))for E in tailcases(i))
        print(i,Q,show(frame0(Q)),sum(m.values()),m,flush=True)
        H.update(m)
    print('total',sum(H.values()),H,flush=True)
if __name__=='__main__':stats()
