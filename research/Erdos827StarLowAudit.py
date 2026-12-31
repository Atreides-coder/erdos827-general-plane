"""Replay all two-free-parameter projections and handle isosceles base triangles."""
from Erdos827StarSlope import *
from Erdos827StarAxes import area0,cc
def sparsepull(g,w):
    if not g:return Z0
    bag=defaultdict(int)
    d=g.degrees()[1]
    for (i,j,k,l,n),val0 in g.terms():
        a=(i-j+d,0)if w==0 else (0,2*i+j)
        bag[a+(k,l,n)]+=int(val0)
    return ctx.from_dict({a:c for a,c in bag.items()if c})
class Iso:
    def __init__(self,i,w):
        self.i=i;self.w=w
        self.S=Line(i)
        self.P=Exact(i).P;self.pp={}
        self.hh={}
    def eq(self,e):
        if e not in self.pp:
            z=sparsepull(self.S.eq(e),self.w)
            assert z
            # remove all factors independent of at least one of the three motions
            for j in range(2,5):
                t0=cut(z,j);z=z//t0
            self.pp[e]=z
        return self.pp[e]
    def test(self,E):
        g=ur([]);preserve=True
        for e in E:
            if e not in self.hh:
                r=self.eq(e)
                f=r.subs({0:37,1:41,2:61,3:73})
                assert f
                q=ur(z.leading_coefficient() if z else 0 for z in coefficients(f,4))
                self.hh[e]=q,q.degree()==r.degrees()[4]
            q,t0=self.hh[e]
            g=g.gcd(q);preserve=preserve and t0
        if preserve and g.degree()==0:return 'sample'
        a=Z0
        for e in E:a=a.gcd(self.eq(e))
        if a.is_constant():return 'exact'
        for D in C(V,4):
            b=sparsepull(cc(self.P,D),self.w)
            assert b
            a=drop(a,b)
            if a.is_constant():return 'cc'+''.join(map(str,D))
        for D in C(V,3):
            b=sparsepull(area0(self.P,D),self.w)
            assert b
            a=drop(a,b)
            if a.is_constant():return 'line'+''.join(map(str,D))
        print('unresolved',self.i,self.w,show(E),a.factor(),flush=True);return 'open'
def iso(i,w,ids):
    M=Iso(i,w)
    D=Counter(M.test(trials(i)[j])for j in ids)
    print('iso',i,w,D,flush=True)
    return D
def exceptions(i,J):
    A=Slice(i)
    for j in J:
        E=trials(i)[j]
        assert i in (0,5) and j in (93,95)
        w,k,z=next(A.first(E))
        r=A.exact(k,z).gcd(A.exact(k,24))
        assert r and drop(r,u*v-1).is_constant()
def check(i,root=ROOM):
    L=samplelist(i)
    assert L
    C0={j:unpack(z)for j,z in map(json.loads,(root/('%02d'%i)).read_text().splitlines())}
    M=Slice(i)
    J=[]
    for j in L:
        if j in C0:M.test(trials(i)[j],C0.pop(j))
        else:J.append(j)
    assert not C0
    print('frame',i,'total',len(L),'directional',len(L)-len(J),'extra',J,flush=True)
    if J:
        exceptions(i,J)
        assert not iso(i,0,J)['open']
    if i==0:assert not iso(i,2,L)['open']
if __name__=='__main__':
    for i in map(int,sys.argv[1:]):check(i)
