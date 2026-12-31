"""Certified forbidden roots produced by unit-circle centers, in the A-field."""
from Erdos827IsoAudit import *
from Erdos827ConicPair import center,plus,minus
from itertools import chain

def add(P,Q):return tuple(a+b for a,b in zip(P,Q))
def diff(P,Q):return tuple(a-b for a,b in zip(P,Q))
def neg(P):return tuple(-a for a in P)
@cache
def uc(m):
    L=tuple(zmarks(m))
    rel=eqtable(L)
    items=sorted(set(rel[q] for q in C(I,3)))
    assert len(items)==7
    unit=[tuple(int(i==j)for i in range(12))for j in range(12)]
    A=unit[:5]
    cen={q:unit[i+5] for i,q in enumerate(items)}
    for z in range(4):
        for e in L:
            a,b=obase(e)
            i,j=sorted(b)
            for q,r in permutations(e):
                if q not in cen:continue
                new=diff(add(A[i],A[j]),cen[q])
                if r in cen:assert cen[r]==new
                else:cen[r]=new
    assert len(cen)==10
    vect=defaultdict(set)
    for q,c in cen.items():
        for j in q:
            v=diff(A[j],c)
            vect[rel[q]].update((v,neg(v)))
    ban=set()
    # forbidden points on any old circumcircle
    for q,c in cen.items():
        for v in vect[rel[q]]:
            ban.add(add(c,v))
    for e in L:
        o,b=obase(e)
        i,j=o
        for q in b:
            ban.add(diff(add(A[i],A[j]),A[q]))
    return A,cen,vect,items,ban-set(A)
def congr(P,u,v):
    for a in permutations(v):
        if len({diff(P[i],P[j])for i,j in zip(u,a)})==1:return True
        if len({add(P[i],P[j])for i,j in zip(u,a)})==1:return True
    return False
def selfmark(m,e,P):
    a,b=obase(e)
    if len(b)!=2:return False
    for t in zmarks(m):
        o,d=obase(t)
        if a==o:
            i,j=o
            ext=set(d)
            if any(diff(add(P[i],P[j]),P[h])==P[5]for h in d):ext.add(5)
            if b<=ext:return True
    return False
@cache
def Utable(m):
    A,cen,vect,items,ban=uc(m)
    def faces(t,X):
        i,j=sorted(set(t)-{5})
        marks=set()
        for a,D in vect.items():
            # vertices i,j need a simultaneous center (possibly not previously used)
            if any(diff(A[j],c) in D and diff(X,c) in D for c in (diff(A[i],v)for v in D)):marks.add(a)
        return marks
    old=eqtable(tuple(zmarks(m)))
    W={}
    for X in sorted(ban):
        W[X]={q:(faces(q,X)if 5 in q else {old[q]})for q in C(range(6),3)}
    return W
@cache
def proves(m,e):
    A=uc(m)[0]
    u,v=e
    return {X for X,tbl in Utable(m).items() if tbl[u]&tbl[v] or congr(A+[X],u,v) or selfmark(m,e,A+[X])}
@cache
def flagged(m,l,h):
    u,v=recs(m,l,h)
    return sorted(proves(m,u.edge)&proves(m,v.edge))
def evaluate_forbidden(m,l,h,A):
    S=flagged(m,l,h)
    if not S:return []
    items=uc(m)[3]
    vec=A+[center(*(A[i]for i in q))for q in items]
    out=[]
    for X in S:
        x=tuple(sum(w[j]*c for c,w in zip(X,vec))%p for j in (0,1))
        if x in A:continue
        B=A+[x]
        ok=True
        for u in recs(m,l,h):
            a,b=u.edge
            if any(not gp([B[i]for i in t]) for t in (a,b)):ok=False;break
            if len(set(a)&set(b))==2:
                i,j=set(a)^set(b);c,d=set(a)&set(b)
                if Mark(B[i],B[j],B[c],B[d])%p or not validate([B[k]for k in sorted(set(a)|set(b))]):
                    ok=False;break
            elif RR(*(B[i]for i in a))!=RR(*(B[i]for i in b)):ok=False;break
        if ok and x not in out:out.append(x)
    return out
def stripped(m,l,h,seed,j):
    tag,u=adjusted(m,l,h,seed,j)
    if not u:return tag,u
    A=points(m,seed)[j]
    for x in evaluate_forbidden(m,l,h,A):
        u,r=divmod(u,nmod_poly([-proj(x),1],p))
        assert not r,(m,l,h,x)
    return tag,u
def modify():
    change()
    ic.rem=stripped
def fix(inds,lim=630):
    modify()
    known=pool()
    for i in inds:
        m=M[i]
        fail=[]
        with open('Erdos827IsoWork/%02d.trans'%i,'a') as out:
            for l,h in claims(m):
                if (i,l,h)in known:continue
                f=flagged(m,l,h)
                need,hist=find(m,l,h,lim)
                print('test',i,l,h,'forbidden',len(f),'left',need,flush=True)
                if need:fail.append((l,h,need))
                else:print(encode(i,l,h,hist),file=out,flush=True)
        print('done',i,fail,flush=True)
if __name__=='__main__':
    fix(list(map(int,sys.argv[1:])))

