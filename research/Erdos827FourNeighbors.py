"""Two incident marked faces alongside a generic marked four-set.
Use labels of Erdos827ThreePair. Dummy 4 is not used."""
from Erdos827ConicReplay import *
from Erdos827ThreePair import typ,label,rev,perm,sym
D4=(0,1,2,3)
Ds=((0,2,3),(1,2,3))
@cache
def sup(l):
    mirror,ab,c=typ(l)
    obs=tri(*ab,c) if mirror else ab
    qr=ab if mirror else (c,)
    on=ab if mirror else tri(*ab,c)
    if l in (16,21):on=D4
    return Spec('M'if mirror else'H',obs,qr,on,l)
def eq6(r,h,off=5):
    e=label(r,off)
    return (Ds,e,label(h,11-off))
@cache
def eqs(l,j):
    a=sup(l)
    if a.ty=='H':
        return tuple((tri(*e,a.obs[0]),tri(*e,a.obs[1]))for e in C(sorted(set(a.on)-set(a.obs))+[j],2))
    return (label(l,j),)
@cache
def eref(l,i):
    return eqtable((Ds,)+eqs(l,i),7)
def count0(l,i,E,a):
    n=mult0(E,i,a)
    if n:return n
    L=eref(l,11-i)
    u,v=[tri(*(a if j==i else j for j in q))for q in E]
    if u==v or len(set(u))!=3 or len(set(v))!=3:return 0
    return int(L[u]==L[v])
@cache
def pts(seed,l):
    A=base(seed)
    B,=branch(A,sup(l))
    return B
def joinrows(seed,r,h,flip=False):
    A=base(seed);R0=(r,h)
    ss=tuple(sup(l)for l in R0)
    co=[(R.constant(a),R.constant(b),R.constant(1))for a,b in A]+[None]
    G=[]
    for l,S in zip(R0,(s,t)):
        X,F=param(A,sup(l),pts(seed,l),S,dirs(l))
        co.append(X);G.append(F)
    @cache
    def comp(E):
        f=form(co,E)
        if not f:return f
        o,b=obase(E)
        degs=[0,0]
        for i,j in enumerate((5,6)):
            if j not in o|b:continue
            isH=ss[i].ty=='H'
            degs[i]=((8 if isH else 4)+4*int(j in b)) if len(b)==1 else (2 if not isH and j in o else 4)
            if not isH:
                d=2 if len(b)==1 else int(j in o)
                if d:f,rem=divmod(f,co[j][2]**d);assert not rem
            for a,q in G[i].items():
                n=count0(R0[1-i],j,E,a)
                if n:
                    f,rem=divmod(f,q**n);assert not rem
                    degs[i]-=n
        if r==h:
            n=mult0(E,5,6)
            if n:f,rem=divmod(f,(s-t)**n);assert not rem
            degs=[d-n for d in degs]
        assert tuple(degs)==tuple(f.degrees()),(r,h,E,degs,f.degrees())
        return f
    rows={}
    for V in C(D4,3):
        row={}
        for E in C(C(V+(5,6),3),2):
            f=comp(E)
            if not f:break
            if f.total_degree()>0:row[E]=f
        else:rows[V]=row
    return rows,co,G
def labelsat(d):return [l for l in range(6*d,6*d+6)if l not in [1,6,16,21]]
def cp(r,h):
    return min(tuple(sorted([perm(r,g),perm(h,g)]))for g in sym)
def pool0():
    return sorted(set(cp(r,h)for d in D4 for r,h in multic(labelsat(d),2) if r!=h or sup(r).ty=='H'))
def coll(rr):
    P=[]
    for V in rr:
        g=getx(rr,V)
        if g:
            return V,g
    return None,None
def examples(seed):
    for r,h in pool0():
        rr,co,G=joinrows(seed,r,h)
        v,g=coll(rr)
        more=[]
        if v is not None:
            for p0,_ in g.factor()[1]:
                q=over(rr,p0)
                if not q:more.append('horiz');continue
                for a,n in q.factor()[1]:
                    more.append((p0.degree(),a.degree()))
        print(r,h,len(rr),v,Counter(more),flush=True)
if __name__=='__main__':examples(0)
