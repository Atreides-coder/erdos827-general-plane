"""Sylvester determinant without powers of the high-variable coefficients."""
from Erdos827TailPrime import *
def bareiss(mat):
    A=[r[:]for r in mat]
    den=O
    n=len(A)
    for k in range(n-1):
        m=min(((len(A[i][j]),i,j) for i in range(k,n)for j in range(k,n)if A[i][j]),default=None)
        if m is None:return Z0
        _,i,j=m
        A[k],A[i]=A[i],A[k]
        for row in A:row[j],row[k]=row[k],row[j]
        for i in range(k+1,n):
            for j in range(k+1,n):
                z=A[k][k]*A[i][j]-A[i][k]*A[k][j]
                if not den.is_one():z,r=divmod(z,den);assert not r
                A[i][j]=z
        den=A[k][k]
    return A[-1][-1]
def hybrid(A,B,n):
    a,b=coefficients(A,n),coefficients(B,n)
    if len(a)<len(b):a,b=b,a
    m,d=len(a)-1,len(b)-1
    T=[]
    for i in range(m-d):T.append([Z0]*i+b+[Z0]*(m-d-i-1))
    for l in range(d,0,-1):
        row=[Z0]*m
        for r in range(l,m+1):
            for k in range(l):row[r-l+k]+=a[r]*b[k]
            if r<=d:
                for k in range(l):row[r-l+k]-=b[r]*a[k]
        T.append(row)
    return bareiss(T)
def testdet():
    zz=Random(29587)
    for m in range(1,9):
        for d in range(1,m+1):
            for i in range(2):
                A,B=[sum(y**k*(zz.randint(1,8)+u*zz.randint(1,7)+v*zz.randint(-1,3))for k in range(r+1)) for r in (m,d)]
                q=A.resultant(B,4);z=hybrid(A,B,4)
                assert q==z or q==-z,(m,d)
def timer(i,js):
    from Erdos827TailBase import TBase,project,pol0
    J=TBase(i)
    for j in js:
        E=tailcases(i)[j]
        plans=sorted(z for l,tag in J.pts+J.ext if(z:=J.cutinfo(E,l,tag)))
        if not plans:print(i,j,'empty',flush=True);continue
        *_,l,tag=plans[0]
        A,B=[J.field(e,l,tag)[-1]for e in E]
        for f,g in product(A,B):
            F,G=f[-1],g[-1]
            tm=perf_counter()
            print('try',i,j,l,tag,f[:3],g[:3],flush=True)
            R0=hybrid(F,G,4-l)
            print('det',len(R0),R0.total_degree(),round(perf_counter()-tm,3),flush=True)
            Q=J.reduce_rat(R0)
            print('strip',len(Q),Q.total_degree(),round(perf_counter()-tm,3),flush=True)
            q0=pol0(R0)
            f0,g0=[project(X,*((xx(0),t)if l==0 else(t,xx(0)))) for X in (F,G)]
            d=aspoly(f0.resultant(g0,1))
            assert q0==d or q0==-d
if __name__=='__main__':
    testdet()
    print('ok',flush=True)
    timer(0,[113,139,153,156])

