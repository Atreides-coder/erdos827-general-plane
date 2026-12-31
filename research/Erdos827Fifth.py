"""Test a second full pentad sharing four points, including boundary limits.
Run on the sections produced by Erdos827Slices.py. No float calculations.
"""
from Erdos827Slices import R,F
from itertools import combinations, product
import sys,collections
from Erdos827SixOverlap import possible
V=set(range(5))
triples=list(combinations(range(5),3))
def prod(seq):
    r=R(1)
    for x in seq:r=r*x
    return r
def conics(pts,ijk):
    def z(i,j):
        a,b=pts[i];c,d=pts[j]
        return (a-c)/(b-d)
    for i in ijk:
        j,k=sorted(set(ijk)-{i})
        a,b=pts[j];c,d=pts[k]
        h=z(i,j)*z(i,k)
        yield (F(1),F(0),-h,-a-c,h*(b+d),a*c-h*b*d)
        h=z(i,k)/z(i,j)
        yield (F(0),1-h,F(0),h*b-d,h*c-a,a*d-h*c*b)

def val(row,x,y,w):
    a,b,c,d,e,f=row
    return (x*a+y*b+w*d)*x+(y*c+w*e)*y+w*w*f
def tangent(row,x,y,w):
    a,b,c,d,e,f=row
    return (2*a*x+b*y+d*w,b*x+2*c*y+e*w,d*x+e*y+2*f*w)
def normalized(u):
    for t in u:
        if t!=0:return tuple(x/t for x in u)
    return None

def chart(row,x,y):
    # Release the FLINT polynomial while its field context is still live.
    # Keeping it as a module global can crash Python during finalization.
    T=R.gen()
    a,b,c,d,e,f=row
    assert val(row,x,y,F(1))==0
    D,E,_=tangent(row,x,y,F(1))
    M=(T*T)*c+T*b+R([a])
    L=T*E+R([D])
    g=M.gcd(L)
    # slope T = dv/du
    assert c!=0 or (b!=0 and E!=0)
    if g.degree()==0:
        yield (M*x-L,M*y-T*L,M)
        if c!=0:yield (R([c*x]),R([c*y-E]),R([c]))
    else:
        # degenerate hyperbola, one line passes through x,y
        assert c!=0 and g.degree()==1
        t=-g[0]
        yield (T+R([x]),T*t+R([y]),R(1))
        m=M//g;l=L//g
        yield (m*x-l,m*y-T*l,m)
        yield (R([c*x]),R([c*y-E]),R([c]))
def passes(f,polys):
    for g in polys:
        if g.is_zero():return f
    return f.gcd(prod(polys))
def trim(f,g):
    assert not f.is_zero()
    while f.degree()>0:
        h=f.gcd(g)
        if h.degree()==0:break
        f=f//h
    return f

stats=collections.Counter()
def incompatible(pts,C,X,Y,W,H,base,n):
    # Check each irreducible factor, even if it does not split over F.
    total=R(1)
    for H0,m in H.factor()[1]:
        total*=H0**m
        opts={}
        needed=[tuple(sorted(V-{i})) for i in V]+[v+(5,) for v in base]
        for U in needed:
            v=U[:3]
            x,y,w=(X,Y,W) if U[3]==5 else (*[R([t]) for t in pts[U[3]]],R(1))
            choices=[]
            for h,r in enumerate(C[v]):
                if (val(r,x,y,w)%H0).is_zero():
                    l=v[h//2]
                    choices.append(tuple(sorted(set(v)-{l})) if h%2 else (l,U[3]))
            assert choices
            opts[tuple(sorted(set(range(6))-set(U)))]=choices
        assert len(opts)==9
        for sel in product(*opts.values()):
            table=dict(zip(opts,sel))
            assert not possible(table,6)
            # Independent connected-component check, using triangle labels only.
            parts=[]
            for omitted,edge in table.items():
                block={tuple(sorted(edge+(i,))) for i in set(range(6))-set(omitted)-set(edge)}
                assert len(block)==2
                for old in parts[:]:
                    if old & block:
                        block.update(old)
                        parts.remove(old)
                parts.append(block)
            assert max(map(len,parts))>=4
        stats[n,'pruned']+=1
    assert total.monic()==H.monic()

def check(pts,n):
    C={u:list(conics(pts,u)) for u in triples}
    for a in range(5):
        base=[u for u in triples if a not in u]
        for i,(x,y) in enumerate(pts):
            # Count only conics guaranteed through the moving anchor.
            slopes=[]
            for u in base:
                J=[j for j,r in enumerate(C[u]) if val(r,x,y,F(1))==0]
                if i in u:
                    if not all(j%2==0 or u[j//2]!=i for j in J):continue
                elif len(J)!=1:continue
                slopes.append(set(normalized(tangent(C[u][j],x,y,F(1))) for j in J))
            common=set.intersection(*(s for s in slopes if None not in s))
            assert not common
        for x,y in [(F(1),F(0)),(F(0),F(1))]:
            slopes=[{normalized(tangent(r,x,y,F(0))) for r in C[u][1::2]} for u in base]
            assert not set.intersection(*slopes)
        assert not set.intersection(*({r[2] for r in C[u][::2]} for u in base))
        u=base[0]
        for j,r in enumerate(C[u]):
            i=next(k for k in u if k!=u[j//2])
            for X,Y,W in chart(r,*pts[i]):
                assert val(r,X,Y,W).is_zero()
                if W.is_zero():continue
                def pull(v):
                    return [val(q,X,Y,W) for q in C[v]]
                if max(X.degree(),Y.degree(),W.degree())==0:
                    if any(X==W*x and Y==W*y for x,y in pts):continue
                    assert not all(any(h.is_zero() for h in pull(v)) for v in base[1:])
                    continue
                f=R(0)
                for v in base[1:]:
                    f=passes(f,pull(v))
                    if f.degree()==0:break
                assert not f.is_zero()
                f=trim(f,W)
                for x,y in pts:
                    if f.degree()<=0:break
                    f=trim(f,(X-W*x).gcd(Y-W*y))
                if f.degree()<=0:continue
                stats[n,'four']+=1
                incompatible(pts,C,X,Y,W,f,base,n)

def main(side):
    past=set()
    stats.clear()
    count=0
    orbits=0
    for line in open(sys.argv[1]):
        n,d,*arr=map(int,line.split())
        if d!=side:continue
        count+=1
        pts=tuple((F(arr[i:i+12]),F(arr[i+12:i+24])) for i in range(0,120,24))
        if pts in past:continue
        assert len(pts)==5
        ps=pts
        for i in range(12):
            past.add(ps)
            ps=tuple((x.frobenius(),y.frobenius()) for x,y in ps)
        assert ps==pts
        check(pts,n)
        orbits+=1
    assert count==184
    print("side",side,"roots",count,"orbits",orbits,
          "charts with candidates",sum(stats[i,'four'] for i in range(2,11)),
          "factors pruned",sum(stats[i,'pruned'] for i in range(2,11)))

if __name__=='__main__':
    if not __debug__:raise RuntimeError("Keep assertions enabled")
    main(0)
    main(1)
