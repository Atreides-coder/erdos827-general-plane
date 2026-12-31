"""Track parameter values which are individually forbidden."""
from Erdos827StarData import *
from functools import lru_cache
def area0(B,T):
    i,j,k=T
    return sum(sub(B[a],0,B[b])*B[c][1]for a,b,c in [(i,j,k),(j,k,i),(k,i,j)])
def cc(B,T):
    def xs(i,j):return sub(B[i],0,B[j])*sub(B[i],1,B[j])
    a,b,c,d=T
    return sum(xs(i,d)*area0(B,(j,k,d))*B[i][2]**0*B[j][2]*B[k][2]
       for i,j,k in ((a,b,c),(b,c,a),(c,a,b)))
@cache
def grid(i,l):
    f=FR[i];j=l+4;dim=3+l
    A=Exact(i).P
    res={'inf':None};seen=set()
    def add(tag,b):
        if not b:return
        n=0
        for g,e in b.factor()[1]:
            if g.degrees()[dim] and str(g) not in seen:
                seen.add(str(g));res[tag+(str(n)if n else '')]=g;n+=1
    for a,b in axiskeys(f[l+1],j).items():add(a,b)
    add('pole',A[j][2])
    # all new marks T+j imply too many in T+3+j
    for k in range(6):add('r'+str(k),form(A,fk(k,j)))
    for k in (3,0,1,2):
        for d in (0,1):add('zw'[d]+str(k), sub(A[j],d,A[k]))
    for a,b in C(range(4),2):add('l'+str(a)+str(b),area0(A,(a,b,j)))
    for r in C(range(4),3):
        add('c'+''.join(map(str,r)),cc(A,r+(j,)))
    for r in C(range(3),2):
        for k,ob in enumerate(C((*r,3,j),2)):add('m'+''.join(map(str,(*r,k))),form(A,mark((*r,3,j),ob)))
    return res
def hom(f,l,P,spec):
    if f is None:return P[1]
    L=coefficients(f,3+l)
    return sum(int(b(*spec,0,0))%p*(P[0]**k)*(P[1]**(len(L)-1-k))for k,b in enumerate(L))
@lru_cache(maxsize=144)
def grids(X,l):
    return {nm:normp(poly1(hom(g,l,X.par[l],X.seed),l))for nm,g in grid(X.i,l).items()}
def gra(X,l,all=False):
    return {q:rt for q,f in grids(X,l).items()for rt in [sorted(int(a)for a,n in f.roots())]if rt}
def classifyAxis(X,l):
    return {a:nm for nm,rs in gra(X,l).items()for a in rs}
def diagram(i,n,ab=False):
    X=Affine(i,n)
    G=[classifyAxis(X,l)for l in (0,1)];G0=grids(X,0)
    Cnt=Counter();J=set();Y=defaultdict(set);z0=Counter()
    for j,E in enumerate(trials(i)):
        g=X.root(E)
        if not g:continue
        for a,b in parts(X,E):
            tag=landscape(X,a,b)
            if tag=='pass':continue
            aa=G[0].get(a,'?');bb=G[1].get(b,'?')
            z0[tag+' '+('?'if aa=='?'or bb=='?'else '✓')]+=1
            if ab:continue
            key=aa,bb,tag
            Z=tangent(X,E,a,b)[0]
            Cnt[key]+=1
            Y[key].add(str(Z))
    print(i,FR[i],'axes',len(G0),len(G[0]),'tags',dict(z0),flush=True)
    if not ab:
        for key,N in Cnt.most_common():print(*key,N,','.join(sorted(Y[key])))
if __name__=='__main__':
    for i in map(int,sys.argv[1:]):diagram(i,1)

