"""Projective certificates for moving marked-free pentads. Run with python-flint 0.9.
The proof of specialization and removal of the moving points is in the companion note.
"""
from itertools import combinations as C
from flint import fmpz, nmod_mpoly_ctx, nmod_poly as M
from Erdos827CompactTriple import build, boundary
from Erdos827InversionExample import P, O, F, branch, grid

if not __debug__:
    raise RuntimeError("Keep assertions enabled")
one=[O,*branch(O,F(1,13),F(4,9),F(7,4)),*branch(O,F(3,8),F(-8,21),F(-7,3))]
two=[O,*grid(F(2,11),F(-3,8),F(5,7),F(2,3))]
rpair=((0,1,2),(0,3,4))
spair=((0,1,3),(0,2,4))

def check(points, pairs, p,allow=()):
    assert fmpz(p).is_prime() and p%4==1
    I=next(pow(a,(p-1)//4,p) for a in range(2,64) if pow(a,(p-1)//2,p)==p-1)
    assert I*I%p==p-1
    def red(x):return x.numerator*pow(x.denominator,-1,p)%p
    V=[((red(a)+I*red(b))%p,(red(a)-I*red(b))%p) for a,b in points]
    assert V[0]==(0,0)
    assert all(len({v[h] for v in V})==5 for h in range(2))
    R,con,cir,eq,rows=build(V,p)
    assert len(rows)==5 and all(R.values())
    assert {t for t in C(R,2) if R[t[0]]==R[t[1]]}==set(pairs)
    protected={a for t in pairs for a in t}
    def keep(f):
        if f[0]==1:return tuple(sorted(f[1:])) not in protected
        if f[0]==2 and f[1:3] in allow:return True
        if f[0]==2:return f[3:] not in protected
        return True
    rows={w:[f for f in r if keep(f)] for w,r in rows.items()}
    G=con|cir|eq
    # Old points and both kinds of infinity. This helper uses the actual rows.
    boundary(V,p,G,rows)
    F2=nmod_mpoly_ctx.get(('z','w'),p)
    z,w=F2.gens()
    H={f:g.compose(z,w,F2.constant(1)) for f,g in G.items()}
    def center(t):
        _,a,b=t
        x,y=V[a];u,v=V[b]
        inv=pow(x*v-u*y,-1,p)
        return (x*u*(v-y)*inv%p,y*v*(x-u)*inv%p)
    extra=[]
    for t,u in pairs:
        c,d=center(t),center(u)
        assert c!=d and c[0]*c[1]%p==d[0]*d[1]%p==R[t]
        extra.append(tuple((a+b)%p for a,b in zip(c,d)))
    B=V+extra
    assert all(len({b[i] for b in B})==len(B) for i in range(2))
    for a,b in C(V,2):
        for c,d in C([v for v in V if v not in (a,b)],2):
            def uv(h):
                x=(h[0]-a[0])*(h[1]-b[1])%p
                y=(h[1]-a[1])*(h[0]-b[0])%p
                return x,y
            x,y=uv(c);s,t=uv(d)
            assert (x*t-s*y)%p!=0
    # Each of the five windows has at most 39 factors. Two coordinate
    # projections, without dividing by a leading coefficient at a root.
    seeds=next(iter(rows.values()))
    def project(axis):
        coord=1-axis
        maxd=0
        for f in seeds:
            assert H[f].degrees()[axis]>0
            g=M([],p)
            for row in list(rows.values())[1:]:
                if f in row:continue
                h=M([1],p)
                for u in row:
                    S=H[f].resultant(H[u],axis)
                    v=M([],p)
                    for ij,c in S.to_dict().items():
                        assert ij[axis]==0
                        v[ij[coord]]=int(c)
                    h*=v
                    if not h:break
                g=g.gcd(h)
                if g:
                    maxd=max(maxd,g.degree())
                    for pt in B:
                        lin=M([-pt[coord],1],p)
                        while not g(pt[coord]):g=g//lin
                if g.degree()==0:break
            assert g.degree()==0,(f,axis,g.degree())
        return maxd
    degs=project(0),project(1)
    def hits(Q,row):
        return [f for f in row if not H[f](*Q)]
    for a in B:
        for b in B:
            if a!=b:assert not all(hits((a[0],b[1]),r) for r in rows.values())
    # At c+d (origin is old point 0), record all possible zeros in two rows.
    # The proof needs their *universal* vanishing, not just vanishing mod p.
    dets=[]
    for Q,(t,u) in zip(extra,pairs):
        other=hits(Q,rows[1,2,3,4])
        _,a,b=t; _,c,d=u
        assert other==[(3,a,b,c,d)]
        # Pick one row containing a complete protected pair, having only
        # the three compulsory zeros, with the same center 0.
        for (i,j),k in [((a,b),c),((a,b),d),((c,d),a),((c,d),b)]:
            first=hits(Q,rows[tuple(sorted((0,i,j,k)))])
            if set(first)=={(0,0,*sorted((i,k))),(0,0,*sorted((j,k))),(3,0,k,i,j)}:
                break
        else:
            raise AssertionError(('additional vanishing in every window',t,u))
        def grad(f):return tuple(int(H[f].derivative(i)(*Q)) for i in (0,1))
        A,B0=grad(other[0])
        for f in first:
            U,V0=grad(f)
            dets.append((A*V0-B0*U)%p)
            assert dets[-1]!=0
    print('p',p,'row sizes',list(map(len,rows.values())),'seeds',len(seeds),
          'projection max intermediate degrees',degs,'grid',len(B)**2,'moving determinants',dets,'PASS')

if __name__=='__main__':
    for label,S,conditions in [('one',one,[rpair]),('two',two,[rpair,spair]),('control',P[:5],[rpair,spair])]:
        print(label)
        for prime in (1000000009,998244353):
            check(S,conditions,prime)
