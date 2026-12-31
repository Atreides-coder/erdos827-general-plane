"""Window supports for a hyperbolic mover X and a circular mover Y at a real pole."""
from Erdos827PoleMasks import *
edge=lambda i,j:tuple(sorted((i,j)))
edges=tuple(C(range(5),2))
def autoY(n,D):
    a=at(brows(n,D))
    return next(i for i in a[0]if i not in D[0])if a else None
def code(H,D,j):
    return min((tuple(sorted(s[i] for i in H[0])),tuple(sorted(s[i]for i in H[1])),tuple(sorted(s[i]for i in D[0])),s[j]if j is not None else 5) for s in permutations(range(5)))
def types0():
    return sorted(set(code(X,Y,autoY(n,Y))for n,X,Y in samples()))
def shape(c):
    U,B,e,j=c
    return (U,B),e,(hit(*e,j)if j!=5 else 0)
def desc(c):return ''.join(str(i)for i in c[0]+c[1])+'-'+''.join(str(i)for i in c[2]+(c[3],))
def ineq(c,save=False):
    X,ch,b0=shape(c); autos=arows(X)|b0
    A=same(X);B=tuple(e for e in edges if e!=ch)
    ans=Counter();seen=set()
    # D is the only possible match of type c_i=c_j
    for D in [()]+[e for e in edges if e!=X[0]]:
        Vs=tuple([D]if D else [])+tuple((i,)for i in range(5)if i not in D)
        for Nb in range(3):
            for P in C(B,Nb):
                if Nb>1 and set(P[0])&set(P[1]):continue
                ends=sum(P,())
                if D and set(D)<=set(ends):continue
                # M: c_i=a_ij. N: c_i=b_ij. At most two M with the same target and Y is the corresponding mirror.
                # H + N implies N uses one of the two H indices.
                # Each class may carry either, both, or neither side of the possible cross equality.
                for ab in [((),())]+list(product(A,P)):
                    ax,bx=ab
                    start=autos|(hit(*D)if D else 0)
                    if ax:start|=group(hit(*e,*bx)for e in ax)
                    tasks=ALL^start
                    data={}
                    pot=defaultdict(list)
                    for g in Vs:
                        if not tasks:break
                        cand=[]
                        for a,b in [((),())]+[(a,bx if a==ax else ())for a in A]+[((),b)for b in P if b!=bx]:
                            if not a and not b:continue
                            if a and any(i in ends for i in g):continue
                            q=group(hit(i,*e)for i in g for e in a+((b,)if b else ()))
                            if not q&tasks:continue
                            m=tuple((i,(e[0]+e[1]-i))for i in g for e in a if i in e)
                            n=tuple((i,(b[0]+b[1]-i))for i in g if i in b)
                            if len(m)>1 or len(n)>1:continue
                            if D and n and n[0][0] not in D:continue
                            if m and set(edge(*m[0]))<=set(ends): # i in ends already banned
                                continue
                            el=(g,a,b)
                            for k in range(10):
                                if tasks&q&(1<<k):pot[1<<k].append(el)
                            data[el]=(q,m,n)
                    def step(todo,G=(),a0=(),b1=(),M=(),N=()):
                        if not todo:
                            if any(b not in b1 and b!=bx for b in P):return
                            key=(D,ab,tuple(sorted(G)))
                            if key in seen:return
                            seen.add(key)
                            z=('H'if D else '')+('M'*len(M))+('N'if N else '')+('P' if bx in ax else '')
                            cat=(z,len(P),int(bool(bx)))
                            ans[cat]+=1
                            if save:yield (D,ab,tuple(sorted(G)),P,M,N,cat)
                            return
                        r=min((1<<k for k in range(10)if todo&(1<<k)),key=lambda y:len(pot[y]))
                        for el in pot[r]:
                            g,a,b=el
                            if any(x[0]==g for x in G)or (a and a in a0)or (b and b in b1):continue
                            q,m,n=data[el]
                            if n and N:continue
                            if m and M:
                                if len(M)>=2 or ch!=edge(M[0][0],m[0][0]) or c[3]!=m[0][1] or c[3]!=M[0][1]:continue
                            yield from step(todo&~q,G+(el,),a0+(a,),b1+(b,),M+m,N+n)
                    yield from step(tasks)
    if not save:yield ans
if __name__=='__main__':
    for c in types0():
        a=next(ineq(c))
        print(desc(c),sum(a.values()),sorted(a.items()),flush=True)
