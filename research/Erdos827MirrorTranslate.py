"""All ten limiting squared radii on a window for a translating pair."""
from Erdos827MirrorBase import *
from Erdos827PoleMasks import vs
def trans(n):
    Q=pts(n);f=abc(n)[0];E=table(n)
    for x,y in C(mirrorlabels(n),2):
        if E[tri(*x)]!=E[tri(*y)]:continue
        A,r=circ(n,x);B,q=circ(n,y)
        def b(i,j,A):return -hh(Q[i],Q[j])*(Q[i][1]-A[1])*(Q[j][1]-A[1])
        R={tri(i,j,h):b(i,j,B0)for i,j in edges for h,B0 in [(5,A),(6,B)]}
        R.update({(i,5,6):-hh(A,B)*(Q[i][1]-A[1])*(Q[i][1]-B[1])for i in range(5)})
        for v0 in sorted(vs,key=lambda v0:(not {3,4}<=set(v0),v0)):
            R[v0]=rr(*(Q[i]for i in v0))
            Y=[]
            for I,J in C(C(v0+(5,6),3),2):
                g=(R[I]-R[J]).n
                if not g or not g%f:break
                Y.append(((x,y,I,J),g))
            else:
                assert len(Y)==45
                yield from Y
                break
        else:yield (x,y),O-1
@cache
def poolT(n):return mkpool(n,trans)
if __name__=='__main__':driver(poolT)
