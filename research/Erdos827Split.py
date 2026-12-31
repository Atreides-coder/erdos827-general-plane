"""Projections of both remaining windows of an off-axis k=3 5-set."""
import Erdos827PassiveMore as moe
moe.extend()
from Erdos827OnePassive import *
from collections import namedtuple,defaultdict
from functools import cache
ep.relation=lambda P:eqtable(P)
Item=namedtuple('Item','ty d b wt edge')
@cache
def ws(m):
    return [tuple(i for i in I if i!=u) for u in sorted(data(m)[0])]
def at(u,y):return tri(*(y if i==-1 else i for i in u))
@cache
def info(m,d,l):
    eq=eqtable(tuple(zmarks(m)))
    W=ws(m)[d]
    ty,(a,b),mass,u,v=labels(W)[l]
    wt=tuple(mass.get(i,0)if i in W else int(eq[at(u,i)]==eq[at(v,i)])for i in I)
    if ty in ('O','M'):
        hit=[i for i in I if i not in u and eq[tri(*u[1:],i)]==eq[v]]
        if len(hit)>=2:return None
        if hit:
            ty='M'
            a,b=2,1
            v=tri(*u[1:],*hit)
            wt=tuple(int(i in u) for i in I)
    return Item(ty,a,b,wt,(at(u,5),at(v,5)))
@cache
def ring(m,d,seed,j):
    A=points(m,seed)[j]
    out=make([A[a]for a in ws(m)[d]])
    for l in range(39):
        rec=info(m,d,l)
        if rec is None:out[l]=None;continue
        if rec.ty=='M':
            u,v=rec.edge
            ab=sorted(set(u)-{5})
            h,=set(v)-set(ab)
            out[l]=Mark(A[h],Z,A[ab[0]],A[ab[1]])
        assert out[l].degrees()[1]==rec.d
    return out
def pairs(m):
    B=[{}for _ in range(2)]
    for i in range(2):
        for l in range(39):
            v=info(m,i,l)
            if v is not None:B[i].setdefault(v.edge,l)
    return list(product(*(x.values()for x in B)))
@cache
def recs(m,l,h):return info(m,0,l),info(m,1,h)
def old(m,l,h):return tuple(zmarks(m))+tuple(v.edge for v in recs(m,l,h))
def rem(m,l,h,seed,j):
    A=points(m,seed)[j]
    f=ring(m,0,seed,j)[l];g=ring(m,1,seed,j)[h]
    F,G=recs(m,l,h)
    u=aspoly(f.resultant(g,1))
    if not u:return 'common',None
    expected=F.d*G.d-2*(F.d-F.b)*(G.d-G.b)
    if u.degree()!=expected:return 'inf',None
    if 'G' in (F.ty,G.ty) and {F.ty,G.ty}<=set('GH'):
        for x,y in permutations(I,2):
            if all((any(x in a and y in b for a,b in permutations(A0.edge)) if A0.ty=='G' else {x,y}==set(A0.edge[0])^set(A0.edge[1]))for A0 in (F,G)):
                u,r=divmod(u,nmod_poly([-proj((A[x][0],A[y][1])),1],p))
                assert not r
    extra=0
    for x,a,b in zip(A,F.wt,G.wt):
        if a*b:
            u,r=divmod(u,nmod_poly([-proj(x),1],p)**(a*b))
            assert not r
        if not u(proj(x)):extra+=1
    return 'extra' if extra else 'ok',u
def first(m):
    for seed in range(800):
        for j,A in enumerate(points(m,seed)):
            yield seed,j,A
def stats(i):
    m=M[i]
    seed,j,A=next(first(m))
    c=Counter()
    types=defaultdict(Counter)
    roots=Counter()
    for l,h in pairs(m):
        kind,U=rem(m,l,h,seed,j)
        ty=''.join(sorted(v.ty for v in recs(m,l,h)))
        c[kind]+=1
        types[kind][ty]+=1
        if U is not None:roots[U.degree()]+=1
    print(i,seed,c,*(t+':'+str(dict(q))for t,q in types.items()if t!='ok'),max(roots),flush=True)
if __name__=='__main__':
    for i in (list(map(int,sys.argv[1:])) or range(len(M))):stats(i)

