"""Inversion displacements, double D, and a possible translating pair."""
from Erdos827MirrorBase import *
from itertools import product
def diff(C0,P):
    B,r=C0
    return B[0]+r/(P[1]-B[1])-P[0]
def shifts(n):
    Q=pts(n)
    for x,y in C(mirrorlabels(n),2):
        A,r=circ(n,x);B,q=circ(n,y)
        I,J=sorted(V-set(x[:2]))+[x[0]],sorted(V-set(y[:2]))+[y[0]]
        U={i:diff((A,r),Q[i])for i in I}
        W={j:diff((B,q),Q[j])for j in J}
        for i,k in C(I,2):
            for j,l in permutations(J,2):
                yield ('shift',x,y,i,k,j,l),U[i]-U[k]-W[j]+W[l]
        T=[(P[1]-A[1])/(P[1]-B[1])for P in Q]
        for (i,j),(k,l)in C(edges,2):
            if len({i,j,k,l})==4:
                yield ('dd',x,y,i,j,k,l),T[i]*T[j]-T[k]*T[l]
@cache
def poolShift(n):return mkpool(n,shifts)
if __name__=='__main__':driver(poolShift)
