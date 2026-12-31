from Erdos827MultiCore import *
OA=[(O-1,O-1,O),(O,O,O),(u,v,O),((u+v)*(u-1),(u+v)*(1-v),u-v),(s,t,O)]
OE=tuple(mark(D,q)for q in C(D,2))
GE=(tri(0,1,4),tri(2,3,4))
@cache
def omodels():
    assert all(not form(OA,q)for q in OE)
    rows=[[q*q,x*q,y*q,x*y]for x,y,q in OA]
    units=[form(OA,mark(g,o))for g in WIN for o in C(g,2)]
    units+=[det([rows[i][:k]for i in ix])for k in (3,4)for ix in C(I,k)]
    units+=[OA[i][j]*OA[k][2]-OA[k][j]*OA[i][2]for i,k in C(I,2)for j in (0,1)]
    ban={str(h)for q in units for h,k in q.factor()[1]}
    L=[]
    f=form(OA,GE)
    for h,k in f.factor()[1]:
        if str(h)in ban:continue
        assert h.degrees()[3]>0
        E=OE+tuple(e for e in mixed if not form(OA,e)%h)
        L.append((h,E))
    return L
def oo(m,k0=0):
    f,E=omodels()[m]
    rng=Random(9782)
    for n in range(200):
        U,V0,S0=[rng.randrange(3,p)for _ in range(3)]
        F=evpoly(f,p,U,V0,S0)
        if F.degree()!=f.degrees()[3]:continue
        for a,e in sorted(F.roots(),key=lambda a:int(a[0])):
            if e!=1:continue
            sig=(U,V0,S0,int(a))
            A=[tuple(int(q(*sig))*pow(int(d(*sig)),-1,p)%p for q in (x,y))for x,y,d in OA]
            if not fm.validate(A):continue
            if len({val0(A,t)for t in TT})!=len(set(eqtable(E,5).values())):continue
            T0=apply(m,A,E);T0.sig=sig
            if k0:k0-=1;continue
            return T0
    raise ValueError('no sample')
def test1(m):
    h,e=omodels()[m]
    print(m,h.degrees(),e[6:])
    T0=oo(m);Y=T0.Y
    print(T0.sig)
    big=[ij for ij,a in T0.mult()if not a]
    print('infty',len(big),[[sym(Y.rec[l])for l in ij]for ij in big[:10]])
    if not big:print(coverbound(T0,trace=True))
if __name__=='__main__':
    for m in range(len(omodels())):test1(m)
