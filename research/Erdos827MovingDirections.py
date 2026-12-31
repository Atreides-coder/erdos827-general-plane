"""Asymptotes of the possible H tracks against old edge directions."""
from Erdos827MovingProof import *
from itertools import combinations_with_replacement
edges=list(C(range(5),2))
edge=lambda a,b:tuple(sorted((a,b)))
def asym(n):
    L0=set()
    for i in range(3):
        L0.add(tuple(sorted(edge(i,j)for j in range(3)if j!=i)))
    for (a,b),(d,e)in zip(PP[n],base0(PP[n])):
        if (d,e)==(3,4):
            L0.add(tuple(sorted((edge(a,3),edge(b,3)))))
    return sorted(L0)
@cache
def dirs(n):
    A=coords(n)
    return {e:tuple(A[a][k]*A[b][2]-A[b][k]*A[a][2]for k in (0,1))for e in edges for a,b in [e]}
def direction(n,e,f):
    D=dirs(n)
    p=prod(D[a][0]for a in e)*prod(D[b][1]for b in f)
    q=prod(D[a][1]for a in e)*prod(D[b][0]for b in f)
    return p-q
def tests(n):
    for a,b in C(edges,2):
        if set(a).isdisjoint(b):yield ((a,),(b,)),direction(n,(a,),(b,))
    for K in asym(n):
        for e in combinations_with_replacement(edges,2):
            if set(e).intersection(K):continue
            yield (K,e),direction(n,K,e)
def show(r):return '='.join(''.join(map(str,sum(p0,())))for p0 in r)
def syms(n):
    return [a for a in perms if a[0]==0 and rename(PP[n],a)==PP[n]]
def keytrans(r,a):
    return tuple(sorted(tuple(sorted(edge(a[i],a[j])for i,j in p0))for p0 in r))
@cache
def pool(n):
    f,units,*_=abc(n)
    dones={str(g)for g,a in factors(n,'eb')}
    use={}
    forced=[]
    sy=syms(n)
    done=set()
    for r,y in tests(n):
        a=show(r)
        if not y or not y%f:forced.append(a);continue
        key=min(keytrans(r,j)for j in sy)
        if key in done:continue
        done.add(key)
        for g,l in y.factor()[1]:
            if str(g)in units or str(g)in dones or not any(g.degrees()[2:]):continue
            use.setdefault(str(g),(g,[]))[1].append(a)
    return forced,sorted(use.values(),key=lambda p0:str(p0[0]))
def init(n):
    forced,gs=pool(n)
    H=[]
    for i,(g,a)in enumerate(gs):
        for h,l in hs(n,g):H.append((g,a,h,l))
    print(n,len(asym(n)),len(gs),len(H),sum(l>1 for g,a,h,l in H),max([h.degrees()[2]for g,a,h,l in H]+[0]),forced,flush=True)
if __name__=='__main__':
    for n in (list(map(int,sys.argv[1:]))or range(len(PP))):init(n)
