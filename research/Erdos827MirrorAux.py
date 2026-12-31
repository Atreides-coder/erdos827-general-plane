"""Stationarity and the two complex poles of mirror circles."""
from Erdos827MirrorBase import *
def aux(n):
    Q=pts(n);M=mirrorlabels(n)
    for X,Y in C(M,2):
        A,r=circ(n,X);B,q=circ(n,Y)
        yield ('center',X,Y),A[1]-B[1]
        for i,j in edges:
            yield ('sum',X,Y,i,j),A[1]+B[1]-Q[i][1]-Q[j][1]
    for X in M:
        A,r=circ(n,X)
        for (i,j),(k,l)in C(edges,2):
            if len({i,j,k,l})<4:continue
            yield ('inv',X,i,j,k,l),sum(t/(Q[u][1]-A[1])for u,t in [(i,1),(j,1),(k,-1),(l,-1)])
        for i in V-set(X[:2]):
            z,w=zi(n,X,i)
            dw=-r/(z-A[0])**2
            D={j:1/(z-Q[j][0])-dw/(w-Q[j][1])for j in V-{i}}
            for k,l in C(sorted(V-{i}),2):
                if (k,l)!=X[:2]:yield ('der',X,i,k,l),D[k]-D[l]
                yield ('ang',X,i,k,l),D[k]+D[l]
@cache
def poolA(n):return mkpool(n,aux)
if __name__=='__main__':driver(poolA)
