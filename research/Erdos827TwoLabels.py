"""Classify supports common to two of the three good windows. Sixth person is 5."""
from Erdos827TwoCap import *
import Erdos827ThreePair as ep
import Erdos827Split as split
from itertools import permutations
from collections import namedtuple
from functools import lru_cache
from Erdos827ThreeJoint import joint
from Erdos827IsoCert import mask as sizes,runcheck
from Erdos827FourMotion import labels as flab
from Erdos827FourMotion import R as R2,s as sx,k as shear,checkrow,fibre
from flint import fmpz
assert __debug__ and fmpz(p).is_prime()
def at(t0,i):return tri(*(i if j==-1 else j for j in t0))
@cache
def factors(n):
    F,B=extra(n)
    assert not F
    return B
@cache
def marks5(m):
    n,i=m
    g,r=factors(n)[i]
    assert g.degrees()[3]
    return labels(bars[n])+tuple(r)
@cache
def known(m):return eqtable(marks5(m),5)
def nominal(m,W,l,eq=None):
    if eq is None:eq=known(m)
    ty,(a,b),mass,x,y=flab(W)[l]
    U,V0=(at(t0,5)for t0 in (x,y))
    wt=tuple(mass.get(i,0)if i in W else int(eq[at(x,i)]==eq[at(y,i)])for i in I)
    if ty in ('O','M'):
        hit=[i for i in I if i not in U and eq[at(x,i)]==eq[y]]
        if len(hit)>=2:return
        if hit:
            ty='M'
            a,b=2,1
            V0=at(x,hit[0])
            wt=tuple(int(i in U) for i in I)
        key='C',U,eq[V0]
    elif ty=='H':
        q,h=obase((U,V0))
        i,j=sorted(q);c,=h-{5}
        occ=tuple(l for l in I if l not in q and (l==c or eq[tri(i,c,l)]==eq[tri(j,c,l)]))
        key='H',tuple(sorted(q)),occ
    else:key='G',ecode((U,V0))
    return key,split.Item(ty,a,b,wt,(U,V0))
class Data:
    def __init__(self,m,windows,table=None):
        self.m=m
        self.E=marks5(m)if table is None else tuple(table)
        self.eq=known(m)if table is None else eqtable(self.E,5)
        self.win=windows
        locs=defaultdict(dict)
        self.rec={}
        self.maps={}
        for W in windows:
            for l in range(39):
                a=nominal(m,W,l,self.eq)
                if a is None:continue
                key,v=a
                j=self.maps.setdefault(key,len(self.maps))
                locs[j][W]=(l,v)
                self.rec.setdefault(j,v)
        self.keys={v:k0 for k0,v in self.maps.items()}
        self.codes=list(locs)
        self.locs=dict(locs)
        self.shared=[i for i in self.codes if len(locs[i])>=2]
        self.all=[i for i in self.codes if len(locs[i])==len(windows)]
        self.uniq={W:[i for i in self.codes if W in locs[i]and len(locs[i])==1]for W in windows}
    def attached(self,ij):
        return self.E+tuple(z[1].edge for i in ij for z in self.locs[i].values())
    def status(self,ij):
        L=self.attached(ij)
        Eq=eqtable(L)
        if len({Eq[T]for T in TT})!=len(set(self.eq.values())):return 'old'
        for a,b in C(range(6),2):
            if max(Counter(Eq[tri(a,b,k)]for k in range(6)if k not in(a,b)).values())>2:return '3'
        return 'go'
    def duo(self):
        out={}
        for i in self.shared:
            if i in self.all:continue
            W,=set(self.win)-set(self.locs[i])
            for j in self.codes:
                if W not in self.locs[j]or j in self.all:continue
                ij=tuple(sorted((i,j)))
                if ij in out:continue
                out[ij]=self.status(ij)
        return out
    def forms(self,A,verify=True):
        R={};inf=[]
        for W in self.win:
            if not fm.good([A[j]for j in W]):return None
            rr=fm.make([A[j]for j in W])
            for j,V0 in self.locs.items():
                if W not in V0:continue
                l,q=V0[W]
                f=rr[l]
                if q.ty=='M':
                    x,y=q.edge
                    a,b=x[:2]
                    k0,=set(y)-set(x)
                    f=Mark(A[k0],Z,A[a],A[b])
                if f.total_degree()!=q.d or f.degrees()[1]!=q.d:return None
                if j in R:
                    if verify:assert f*int(R[j].leading_coefficient())==R[j]*int(f.leading_coefficient())
                else:
                    R[j]=f
        return R
    def samples(self):
        n,i=self.m
        g,T=factors(n)[i]
        for sig,A in samples(n,g,T):
            if len(set(fm.RR(*q)for q in C(A,3)))!=len(set(self.eq.values())):continue
            assert all(fm.RR(*(A[j]for j in x))==fm.RR(*(A[j]for j in y))for x,y in self.E)
            R=self.forms(A)
            if R:yield sig,A,R
@cache
def data(m):return Data(m,G)
def unroll(U):
    return tuple((k,a)for k in range(6)for a in range(len(factors(k))) if not U or k in U)
def inf0(Y,idx,F):
    H=nmod_poly([1],p)
    J=H;K=H
    for i in idx:
        q=Y.rec[i]
        d,b=q.d,q.b
        g=F[i].compose(sx-shear*fm.t,fm.t).to_dict()
        def cut(a):return nmod_poly([int(g.get(e,0))for e in a],p)
        H*=cut((j,d-j)for j in range(d-b,b+1))
        J*=cut((b,j)for j in range(d-b+1))
        K*=cut((j,b)for j in range(d-b+1))
    return H,J,K
def solo(Y,A,F):
    rr={}
    inf=None
    for W,L in Y.uniq.items():
        r=inf0(Y,L,F)
        inf=r if inf is None else tuple(u.gcd(v)for u,v in zip(inf,r))
        rr[W]=({i:F[i]for i in L},{i:Y.rec[i].wt for i in L})
    if any(u.degree()for u in inf):return 'inf',tuple(u.degree()for u in inf)
    best=None
    for W in sorted(rr,key=lambda W:len(rr[W][0])):
        h=bound(A,rr,W)
        d=sum(k if k>=0 else 10000 for k in h.values())
        if best is None or d<best[0]:best=d,W,h
        if not d:break
    return best
def run():
    for m in unroll(set(map(int,sys.argv[1:]))):
        Y=data(m);sig,A,F=next(Y.samples())
        ss=solo(Y,A,F)
        print(m,'labels',len(Y.shared),len(Y.all),'duos',Counter(Y.duo().values()),'solo',ss,flush=True)
if __name__=='__main__':run()
