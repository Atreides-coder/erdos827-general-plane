"""Additional hypersurfaces on a two-parameter S chart."""
from Erdos827MovingBase import *
from Erdos827DropPair import rename
from Erdos827FourMotion import tri
from Erdos827Bridge import eqtable
from Erdos827ConicPair import form
from math import prod
import Erdos827FourMotion as m
from collections import defaultdict
from random import Random
L=[0,3,4,1,2]
perms=[a+(b,7-b) for a in permutations(range(3))for b in (3,4)]
def canonall(P):
    return min(rename(P,g) for g in perms)
old=[n for n,P in enumerate(PP)if canonall(P)==P]
assert len(old)==13
def coords(n):
    _,_,z,w,d=abc(n)
    return tuple((z[L.index(i)],w[L.index(i)],d[L.index(i)])for i in range(5))
def marks(P):
    return tuple((tri(x,*b),tri(y,*b))for (x,y),b in zip(P,base0(P)))
def more(P):
    E=marks(P)
    p=eqtable(E,5)
    seen=set()
    for x,y in C(C(range(5),3),2):
        if p[x]==p[y]: continue
        key=tuple(sorted([p[x],p[y]]))
        if key in seen:continue
        seen.add(key)
        q=eqtable(E+((x,y),),5)
        if any(len({q[t] for t in C((0,1,2,a),3)})<4 for a in (3,4)):continue
        if any(len({q[tri(*e,i)]for i in V-set(e)})==1 for e in C(range(5),2)): continue
        if any(len({q[t]for t in C(a,3)})<=2 and max(Counter(q[t]for t in C(a,3)).values())>=3 for a in C(range(5),4)):continue
        # Prefer a shared edge. The double mark must swap obs and base.
        opts=[(a,b) for a,b in C(C(range(5),3),2)if tuple(sorted([p[a],p[b]]))==key]
        opts.sort(key=lambda e:len(set(e[0]+e[1])))
        yield opts[0]
def text(E):
    return '='.join(''.join(map(str,t))for t in E)
def equations(n,types='e'):
    B=coords(n)
    if 'e' in types:
        for E in more(PP[n]):
            yield text(E),form(B,E)
    def D(i,j,c):
        return B[i][c]*B[j][2]-B[j][c]*B[i][2]
    for i,j,k in permutations(range(5),3):
        if j>k:continue
        if 'l' in types or ('b' in types and max(i,j,k)<=2):
            yield 'L%d%d%d'%(i,j,k),D(i,j,0)*D(i,j,1)*B[k][2]**2-D(i,k,0)*D(i,k,1)*B[j][2]**2
        if 'r' in types:
            yield 'R%d%d%d'%(i,j,k),D(i,j,0)*D(i,k,1)+D(i,j,1)*D(i,k,0)
@cache
def factors(n,types='e'):
    f,units,_,_,_=abc(n)
    G=defaultdict(set);H={}
    for a,q in equations(n,types):
        assert q,(n,a)
        for g,_ in q.factor()[1]:
            if str(g) not in units:
                assert g!=f,(n,a)
                if any(g.degrees()[2:]):G[str(g)].add(a);H[str(g)]=g
    return [(H[g],sorted(G[g]))for g in sorted(G,key=str)]
def hs(n,g):
    f,units,_,_,_=abc(n)
    z=f.resultant(g,3)
    assert z
    return sorted([(h,l)for h,l in z.factor()[1]if str(h)not in units and h.degrees()[2]],key=lambda t:str(t[0]))
def allg(n,types):
    for i,(g,a) in enumerate(factors(n,types)):
        for j,(h,r) in enumerate(hs(n,g)):
            yield (n,i,j),a,g,h,r
def scan(n,types):
    A=list(allg(n,types))
    print(n,rep(PP[n]),'generators',len(factors(n,types)),'factors',len(A),'s',sorted(Counter((int(h.degrees()[2]),int(r)) for k,a,g,h,r in A).items()),flush=True)
def scans(types):
    print('all types',old)
    for n in range(len(PP)): scan(n,types)
if __name__=='__main__':scans(sys.argv[1]if len(sys.argv)>1 else 'eb')

