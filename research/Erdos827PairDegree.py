"""A moving full pentad and a rigid good four-set cannot have a fixed pair in common.
Run Erdos827TriangleLink.py first to verify the input polynomials."""
from Erdos827TriangleLink import parse,transform,reps,ring,t,u,data,pair
from itertools import product,permutations,combinations
from pathlib import Path
from math import gcd
from collections import defaultdict

def point_curve(f):
    # t,u reused here as the two isotropic point coordinates, base at 0 and 1
    a,b=map(int,f.degrees())
    P=sum(int(x)*t**i*u**(a-i)*(t-1)**j*(u-1)**(b-j)
          for (i,j),x in f.to_dict().items())
    assert not P.is_zero()
    for h in (t,u,t-1,u-1,t-u):
        while (P%h).is_zero():P=P//h
    return P

def bound(f):
    h=point_curve(f)
    # Every absolute factor has the same support as its Galois conjugates.
    # Minimal weights add upon multiplication, even for negative weights.
    k=gcd(*(min(i*a+j*b for i,j in g.to_dict())
            for g in [f,h] for a,b in product(range(-3,4),repeat=2)))
    assert k>0
    return max(map(int,h.degrees()))//k

def main():
    if not __debug__:raise RuntimeError('Keep assertions enabled')
    forms=dict(row.split() for row in Path(__file__).with_name('Erdos827TriangleImages.txt').read_text().splitlines())
    for n,(table,N,v) in enumerate(data()):
        if n<2 or n==8:continue
        def tr(p):
            return tuple(pair(p[a],p[b]) for a,b in (table[p.index(i)] for i in range(5)))
        group=[p for p in permutations(range(5)) if tr(p)==table]
        degrees=defaultdict(dict)
        for T in reps(table):
            name=str(n)+''.join(map(str,T))
            f=parse(forms[name])
            for p in [(0,1,2),(0,2,1),(2,0,1)]:
                g=ring.from_dict({(i,j):x for i,j,x in transform(f,p)})
                d=bound(g)
                for a in group:
                    i,j,k=[a[T[p.index(m)]] for m in range(3)]
                    degrees[pair(i,j)][k]=d
        assert len(degrees)==10 and all(len(z)==3 for z in degrees.values())
        low=min(max(z.values()) for z in degrees.values())
        print(n,low)
        assert low>=5
if __name__=='__main__':main()
