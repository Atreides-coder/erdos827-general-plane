"""A 2-mark rank-two pentad with a completed parallelogram on its common support."""
from Erdos827OrbitCouple import *
from collections import namedtuple
from Erdos827FourParam import s as Svar
import flint
def elim(n):
    Y=data((n,0))
    a,b,c,L=parsheet(Y)
    A=L[:5]
    assert all(not form(A,e)for e in Y.E)
    rows=[[q*q,x*q,y*q,x*y]for x,y,q in A]
    U=[]
    P=bars[n]
    ob=P[0]
    z=[q[0]for q in A]
    w=[q[1]for q in A]
    if 3 in ob:
        i,j=sorted(set(T)-set(ob));k0,=set(T)-{i,j}
        mm=Svar*(z[i]-z[k0])*(w[j]-w[k0])
        nn=(z[j]-z[k0])*(w[i]-w[k0])
    else:
        i,j=ob;k0,=set(T)-{i,j}
        mm=(z[k0]-z[i])*(z[k0]-z[j])
        nn=Svar*(w[k0]-w[i])*(w[k0]-w[j])
    U.extend([Svar,Svar*nn-mm])
    for i,j in C(I,2):
        U.extend(A[i][l]*A[j][2]-A[j][l]*A[i][2]for l in (0,1))
    U.extend([x[2]for x in A])
    U.extend(det([rows[i][:k]for i in ix])for k in (3,4)for ix in C(I,k))
    U.extend(form(A,mark(g,o))for g in G for o in C(g,2))
    assert all(U)
    ban={str(h)for q in U for h,r in q.factor()[1]}
    F={}
    for e in C(TT,2):
        g=form(A,e)
        if not g:
            assert Y.eq[e[0]]==Y.eq[e[1]]
            continue
        for h,r in g.factor()[1]:
            if str(h)in ban:continue
            F.setdefault(str(h),(h,[]))[1].append(e)
    out=[]
    for f,E0 in F.values():
        rel=eqtable(tuple(Y.E)+tuple(E0),5)
        if any(len({rel[q]for q in C(g,3)})<4 for g in G):continue
        if any(max(Counter(rel[tri(i,j,k)]for k in I if k not in(i,j)).values())>2 for i,j in C(I,2)):continue
        J=set.intersection(*({rel[q]for q in C(g,3)}for g in G))
        if not J:continue
        count={q:2-sum(rel[tri(j,3,4)]==q for j in T)for q in sorted(J)}
        if sum(count.values())>=2:out.append((f,E0,count))
    return Y,A,out
if __name__=='__main__':
    for n in (0,3):
        Y,A,out=elim(n)
        print(n,len(out))
        for j,(f,d,g)in enumerate(out):print(j,f.degrees(),d,g)

from Erdos827ConicPair import Spec,circlecenters
def lowpar():
    assert len(elim(0)[2])==0
    Y,AA,out=elim(3)
    assert len(out)==1
    f,E0,cs=out[0]
    assert f.degrees()[2]==2 and cs=={(0,1,3):2}
    rng=Random(234)
    for j in range(200):
        U,V0=rng.randrange(3,p),rng.randrange(3,p)
        F=evpoly(f,p,U,V0)
        if F.degree()!=2:continue
        for s0,e in sorted(F.roots(),key=lambda b:int(b[0])):
            if e!=1:continue
            sig=(U,V0,int(s0),0)
            if any(not int(d(*sig))%p for z,w,d in AA):continue
            A=[tuple(int(q(*sig))*pow(int(d(*sig)),-1,p)%p for q in (z,w))for z,w,d in AA]
            if not fm.validate(A)or not all(fm.good([A[i]for i in W])for W in G):continue
            assert len(set(fm.RR(*q)for q in C(A,3)))==6
            cen=circlecenters(A,Spec('O',(0,1,3),(3,4),(),0))
            if len(cen)!=2:continue
            h=Hyper(Trim(Y,(sig,A,{})))
            ds=[]
            for c0 in cen:
                # Generic signed circle point, z-coordinate a new parameter
                r=-fm.RR(A[0],A[1],A[3])%p
                zz=234
                y=((zz+c0[0])%p,(c0[1]+r*pow(zz,-1,p))%p)
                assert fm.RR(A[3],A[4],y)==-r%p
                o=Orbit(1,cv([y],1)[0])
                ds.append(h.count(o,False))
            print('projection',sig,'centers',cen,'H capacities',ds)
            if min(ds)<=5:return
            raise AssertionError()
    raise ValueError('sample')
if __name__=='__main__':lowpar()

