"""All residues of isolated 2- or 3-label attachments using the same prime and embedding."""
from Erdos827TwoFast import *
import Erdos827OrbitField as of
from dataclasses import dataclass,field
from math import gcd
@dataclass
class Orbit:
    d:int
    y:tuple
    occurrences:list=field(default_factory=list)
    mask:int=0
    mult:int=0
    def id(self):return (self.d,of.key(self.y[0]),of.key(self.y[1]))
def cv(A,d):return [tuple(of.K(d)(int(c))for c in a)for a in A]
def force(A,L):
    eq=eqtable(L,len(A))
    for W in C(range(len(A)),4):
        for a,b in C(W,2):
            i,j=set(W)-{a,b}
            if eq[tri(i,a,b)]==eq[tri(j,a,b)]and not fm.Mark(A[i],A[j],A[a],A[b]).is_zero():return False
    return True
def build(T0,ex=None):
    Y=T0.Y;A=T0.A;F=T0.F
    orbs={}
    ct=Counter()
    for ij,u in chain(T0.mult(),T0.single()):
        if not u:
            if ex is None:raise ValueError(('infinite',Y.m,ij))
            u=ex(T0,ij)
        assert u
        ct['labels']+=1
        for f0,n in u.factor()[1]:
            h=of.ints(f0)
            d=len(h)-1
            B=cv(A,d)
            for y in of.roots(h,[F[i]for i in ij]):
                if not force(B+[y],Y.attached(ij)):ct['forced']+=d;continue
                z=Orbit(d,y)
                a=orbs.setdefault(z.id(),z)
                a.occurrences.append((ij,n))
                a.mult+=n
    O=sorted(orbs.values(),key=lambda x:x.id())
    return ct,O
def get(m,n=0):
    Y=data(m)
    S=next(islice(Y.samples(),n,None))
    return Trim(Y,S)
def profile(T0,O):
    ct=Counter()
    for o in O:
        o.mask,mx,rt=of.basisdata(T0.A,o.y,o.d)
        ct[o.d,o.mask.bit_count()]+=1
    return ct
def examo(m,detail,n=0):
    T0=get(m,n)
    ct,O=build(T0)
    print(m,ct,'orbs',len(O),'pts',sum(a.d for a in O),'duplicates',sum(a.mult>1 for a in O),flush=True)
    q=profile(T0,O)
    print('trios',Counter({n:sum(c for (d,i),c in q.items()if n==i)for n in range(11)}),'degs',sorted(set(a.d for a in O)),flush=True)
    if detail:
        for a in O:
            if a.mask.bit_count()<4: print('weak',a.d,a.mult,a.mask.bit_count(),a.occurrences[:4])
if __name__=='__main__':mains(examo)
