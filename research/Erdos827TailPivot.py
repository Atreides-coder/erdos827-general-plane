"""Interlocking centred P4's on the same six people."""
from Erdos827TailLogic import *
def equn(R0):
    return tuple(e for e in C(TT,2)if R0[e[0]]==R0[e[1]])
@cache
def index(i):
    return {equn(eqtable(frame0(FRQ[i])+E)):j for j,E in enumerate(tailcases(i))if rank(i,E)==5}
@cache
def reframe(E0):
    R0=eqtable(E0)
    simple0=[F for F in face if values(R0,F)==3]
    marks0=[F for F in face if values(R0,F)<4]
    M={F:next(e for e in E0 if through(e)==set(F))for F in simple0}
    result=[]
    if len(set(R0.values()))!=15:return ()
    for F in simple0:
        A,B=obase(M[F])
        others=tuple(a for a in V if a not in F)
        adj=[]
        for k in others:
            P0=[f for f in marks0 if k in f and set(f)<=(set(F)|{k})]
            if len(P0)!=1 or P0[0]not in simple0:break
            adj.append(P0[0])
        if len(adj)<2 or set(adj[0])&set(F)==set(adj[1])&set(F):continue
        best=None
        for a,b,c in product(perm(A),perm(B),perm(others)):
            t=a+b+c;g=tuple(t.index(k)for k in V)
            S=[act(g,M[adj[others.index(k)]]) for k in c]
            Q=tuple(next(q for q in range(24)if qmark(q,j)==e)for j,e in zip(YX,S))
            if Q not in FRQ:continue
            i=FRQ.index(Q)
            L=tuple(sorted(act(g,e)for e in E0))
            j=index(i).get(L)
            if j is None:continue
            assert frame0(Q)[0]==act(g,M[F])
            best=(F,i,j,g)
            break
        if best:result.append(best)
    return tuple(result)
def pivots(i,E):
    a,b=closure0(i,E)
    if a!='pass':return ()
    return reframe(equn(b))
def may3(i,E,k):
    # assuming that the old two pentads on D are k=2. Reject k=5 elsewhere by the full-five theorem.
    a,b=closure0(i,E)
    if a!='pass':return False
    W=tuple(v for v in V if v!=k)
    forced=[F for F in C(W,4)if values(b,F)<4]
    for pair in C(W,2):
        if any(not set(pair)<=set(F)for F in forced):continue
        M=tuple(mark(F,pair)for F in C(W,4)if set(pair)<=set(F))
        z,m=closure0(i,E+M)
        if z!='pass':continue
        if any(values(m,F)<4 for F in C(W,4)if not set(pair)<=set(F)):continue
        return True
    return False
def sure(i,E):
    return [p0 for p0 in pivots(i,E)if all(k>=4 or not may3(i,E,k)for k in V if k not in p0[0])]
def report(i,j):
    E=tailcases(i)[j]
    PP=pivots(i,E)
    print(i,j,show(frame0(FRQ[i])+E),'alt',[(F,k,l)for F,k,l,g in PP],'sure',[(F,k,l)for F,k,l,g in sure(i,E)],flush=True)
if __name__=='__main__':
    for a in sys.argv[1:]:report(*map(int,a.split('.')))

