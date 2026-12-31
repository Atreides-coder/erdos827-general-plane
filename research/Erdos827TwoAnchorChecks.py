"""Exact checks of the two-anchor identities on a range of point sets."""
from itertools import combinations
from Erdos827Harmonic import Q,det,parity,onH,table
def normalize(points,a,b):
    # Put anchor b at (1,0).
    x,y=points[a]
    u,v=points[b][0]-x,points[b][1]-y
    s=u*u+v*v
    return {i:(Q((z-x)*u+(w-y)*v,s),Q((w-y)*u-(z-x)*v,s))
            for i,(z,w) in enumerate(points) if i not in (a,b)}
def verify(data,a,b):
    tab,X,V,D,s=data
    xab=X[a,b]; factor=Q(xab,s*s)
    O=list(i for i in range(len(V)) if i not in (a,b))
    def p(i,j,k):return tab[tuple(sorted((i,j,k)))]*factor
    points=[(u[1],u[2]) for u in V]
    P=normalize(points,a,b)
    x,y,T,W,h,A,G,R={},{},{},{},{},{},{},{}
    for i,(u,v) in P.items():
        x[i]=u;y[i]=v
        T[i]=u/v;W[i]=(u-1)/v
        h[i]=(u*u+v*v-u)/v
        A[i]=u*u+v*v
        G[i]=[u*u+v*v-u,(2*u-1)*v,v*v]
        R[i]=p(a,b,i)
        assert R[i]*(1+h[i]**2)==1
    U,J={},{}
    def D4(t):
        return parity(t)*Q(D[tuple(sorted(t))],xab*xab)
    for i,j in combinations(O,2):
        Xij=Q(X[i,j],xab)
        E=D4([a,b,i,j])
        assert E==y[i]*y[j]*(h[j]-h[i])
        U[i,j]=Xij/E
        M=(T[i]-T[j])*(W[i]-W[j])*y[i]*y[j]/Xij
        J[i,j]=U[i,j]*M
        assert M**2*R[i]*R[j]==p(a,i,j)*p(b,i,j)
        assert J[i,j]*(h[j]-h[i])==(T[i]-T[j])*(W[i]-W[j])
        assert U[i,j]-J[i,j]==1/y[i]-1/y[j]
        assert Xij*(p(a,i,j)+p(b,i,j)-2*M*R[i]*R[j]*(1+h[i]*h[j]))==(h[i]-h[j])**2*R[i]*R[j]
    for i,j,k in combinations(O,3):
        e,f,g=D4([a,b,i,j]),D4([a,b,j,k]),D4([a,b,k,i])
        assert (U[i,j]+U[j,k]-U[i,k])*e*f*g==-D4([a,i,j,k])*D4([b,i,j,k])
        # The signed C_i used in the five-point inverse simplifies over Q.
        I=[i,j,k]
        def C(i,j,k):
            Ajk=x[j]*y[k]-x[k]*y[j];Bjk=Ajk+y[j]-y[k]
            Aij=x[i]*y[j]-x[j]*y[i];Bij=Aij+y[i]-y[j]
            Aik=x[i]*y[k]-x[k]*y[i];Bik=Aik+y[i]-y[k]
            return y[j]*y[k]/(A[j]*A[k])*(Ajk/Bjk+Aij*Aik/(Bij*Bik)*(A[i]-2*x[i]+1)/A[i])
        c=[C(i,j,k),C(j,k,i),C(k,i,j)]
        if det([G[t] for t in I])==0:
            assert c[0]==c[1]==c[2]
        else:
            assert len(set(c))==3
            assert (c[1]-c[0])*(h[k]-h[i])==(c[2]-c[0])*(h[j]-h[i])
    return len(O)
if __name__=='__main__':
  for P in [[(0,0),(4,0),(1,2),(1,Q(3,2)),(3,5),(-3,-2)], [(t,t*t) for t in range(1,10)], [onH(i) for i in [1,2,-2,3,-3,4,-4,5,6]], [(Q(3*(1-i*i),1+i*i),Q(4*i,1+i*i)) for i in [-32]+[Q(t,32) for t in range(1,9)]]]:
    data=table(P)
    for a,b in combinations(range(len(P)),2): verify(data,a,b)
    print(len(P),'OK')
