"""One marked face D=0124 which is a parallelogram, plus a mixed comparison with 3."""
from Erdos827MultiCore import *
from Erdos827OrbitCouple import *
AA0=[(O-1,O-1,O),(O,O,O),(u,v,O),(s,t,O),(u-O,v-O,O)]
EE=(mark(M[1],(0,2)),mark(M[1],(1,4)))
SINGLEW=tuple(g for g in C(I,4)if g!=M[1])
@cache
def oneparcases():
    Q=eqtable(EE,5)
    units=[form(AA0,mark(g,o))for g in SINGLEW for o in C(g,2)]
    rows=[[q*q,x*q,y*q,x*y]for x,y,q in AA0]
    units+= [det([rows[i][:k]for i in ix])for k in (3,4)for ix in C(I,k)]
    units+=[AA0[i][j]-AA0[k][j]for i,k in C(I,2)for j in (0,1)]
    ban={str(h)for q in units for h,k in q.factor()[1]}
    seen=set()
    out=[]
    for e in mixed:
        L=eqtable(EE+(e,),5)
        if len(set(L.values()))!=7 or any(len({L[q]for q in C(g,3)})!=4 for g in SINGLEW):continue
        key0=ecode(Q[q]for q in e)
        if key0 in seen:continue
        seen.add(key0)
        f=form(AA0,e)
        for h,k in f.factor()[1]:
            if str(h)in ban:continue
            assert h.degrees()[3]>0
            out.append((h,e))
    return out
def hyp1(Y):
    pairs=((0,2),(1,4))
    ind={j for j,k in Y.keys.items()if k[0]=='H'and k[1]in pairs and set(M[1])-set(k[1])<=set(k[2])}
    assert len(ind)==2 and set.union(*(set(Y.locs[i])for i in ind))==set(SINGLEW)
    return ind
def get1(m,index=0):
    f,e=oneparcases()[m]
    Y=Data(('1p',m),SINGLEW,table=EE+(e,))
    assert not Y.all
    skip=hyp1(Y)
    rng=Random(98320)
    for j in range(500):
        a,b,c=[rng.randrange(3,p)for i in range(3)]
        F=evpoly(f,p,a,b,c)
        if F.degree()!=f.degrees()[3]:continue
        for d,n in sorted(F.roots(),key=lambda q:int(q[0])):
            if n!=1:continue
            sig=(a,b,c,int(d))
            A=[tuple(int(q(*sig))%p for q in (z,w))for z,w,_ in AA0]
            if not fm.validate(A):continue
            assert all(val0(A,x)==val0(A,y)for x,y in Y.E)
            if len({val0(A,x)for x in TT})!=7:continue
            G0=Y.forms(A)
            if G0 is None:continue
            if index:index-=1;continue
            T0=Cover(Y,(sig,A,G0))
            T0.available=[[x for x in v0 if x not in skip]for v0 in T0.available]
            return T0
    raise ValueError('no sample')
def test0p(m,index=0):
    f,e=oneparcases()[m]
    T0=get1(m,index);Y=T0.Y
    large=[]
    for ij,u in T0.mult():
        if not u:large.append(ij)
    print(m,e,f.degrees(),T0.sig,len(large),[[sym(Y.rec[i])for i in ij]for ij in large[:9]],flush=True)
    return T0
if __name__=='__main__':
    for m in range(len(oneparcases())):test0p(m)

def cut1(T0,ij):
    assert len(ij)==2
    Y=T0.Y;m=Y.m[1]
    f=oneparcases()[m][0]
    def z(i,l):
        q=Y.rec[i]
        assert q.ty=='H'
        a,c=obase(q.edge);assert c=={3,5}
        return prod(AA0[3][l]-AA0[k0][l] for k0 in a)
    i,j=ij
    assert not (z(i,0)*z(j,1)-z(i,1)*z(j,0))%f
    u=aspoly(T0.F[i].resultant(T0.F[j],1))
    assert u.degree()==2
    u,r=divmod(u,nmod_poly([-proj(T0.A[3]),1],p));assert not r
    return u
def off1(m,n=0,mode=0):
    T0=get1(m,n);Y=T0.Y;A=T0.A
    ct,O=build(T0,cut1)
    a,b,c=0,2,1
    off=[];cut=[]
    for o in O:
        B=cv(A,o.d)
        if fm.Mark(B[a],B[b],B[c],o.y).is_zero():cut.append(o)
        else:off.append(o)
    print('on',m,len(cut),Counter((o.d,o.mult)for o in cut))
    if mode==1:
        for o in cut[:9]:print(o.y,[sym(Y.rec[j])for j in o.occurrences[0][0]])
    c,O=banorb(T0,off)
    E=pairfilter(A,O)
    cap=caparray(A,O,E,True)
    h,U=clique(range(len(O)),E,cap)
    print(m,len(O),len(E),h,U,flush=True)
    if mode:
        for i in U:
            o=O[i];print(i,o.d,o.mult,cap[i],resid(A,tuple(map(int,o.y)))if o.d==1 else'-',o.occurrences[:2])
    return T0,ct,O,E,cap,h,cut

