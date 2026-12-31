"""A projectivity cannot give two distinct P contacts on the five old points."""
from Erdos827MirrorBase import *
def trials(C,D,L,M):
    for A,B in [(C,D),(D,C)]:
        c,d=set(A[:2]),set(B[:2])
        for e,g in [(L,M),(M,L)]:
            for i in sorted(set(e)-c-set(g)):
                j=sum(e)-i
                opts=[(r,v)for r,v in ((i,1),(j,0)) if r not in d and r not in g]
                yield A,B,e,g,i,opts
def xpol(n,T0):
    A,B,e,g,i,opts=T0
    j,k=g
    P,U=pts(n)[j],pts(n)[k]
    X=zi(n,A,i)
    for r,v in opts:
        Y=zi(n,B,r,v)
        yield (A,B,e,g,i,r,v),hh(X,P)*hh(Y,P)-hh(X,U)*hh(Y,U)
def cross(n):
    f=abc(n)[0]
    for C0,D0 in C(mirrorlabels(n),2):
        c,d=set(C0[:2]),set(D0[:2])
        for L,M in C([e for e in edges if len(set(e)&c)==len(set(e)&d)<2],2):
            opts=sorted(trials(C0,D0,L,M),key=lambda r:(len(r[-1]),r))
            if not opts:
                assert c==d and C0[2]!=D0[2]
                assert len(set(L)&set(M))==1 and (set(L)|set(M))>c
                continue
            for o in opts:
                q=list(xpol(n,o))
                if all(y.n and y.n%f for k,y in q):
                    yield from q
                    break
            else:yield (C0,D0,L,M),O-1
@cache
def poolK(n):return mkpool(n,cross)
if __name__=='__main__':driver(poolK)
