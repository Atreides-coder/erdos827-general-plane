from Erdos827TailFast import *
from itertools import islice
def misses(i,roots=(SOL,FAST)):
    seen=set(j for root in roots for j in read(i,root))
    return [(j,E)for j,E in items(i)if j not in seen]
def diag6(A):
    if A is None or not pointsavail(A):return 'pole'
    for i,j in C(V,2):
        if A[i]==A[j]:return 'eq%d%d'%(i,j)
        if not fm.sq(A[i],A[j])%p:return 'iso%d%d'%(i,j)
    for T0 in C(V,3):
        if not fm.area(*(A[j]for j in T0))%p:return 'l'+''.join(map(str,T0))
    for T0 in C(V,4):
        if len({fm.RR(*(A[j]for j in G))for G in C(T0,3)})==1:return 'c'+''.join(map(str,T0))
    for s0 in YX:
        if len({fm.RR(*(A[j]for j in G)) for G in C(D+(s0,),3)})<8:return 'extra'+str(s0)
    return 'gp'
def ms(a):
    if a<0:return [-1]
    return [j for j in range(1,a.bit_length())if (a>>j)&1]
def inspect0(i,j,B=None,n=24,detail=False):
    if B is None:B=setup(i)[0]
    E=tailcases(i)[j]
    L=frame0(FRQ[i])+E
    Z=list(tryseeds(i,E,B,n))
    if not Z:return 'common',()
    c0=[-1,-1];w0=[-1,-1];g0=[-1,-1];cg=Counter()
    for X,r in Z:
        for c,U in enumerate(r):
            c0[c]&=mask(U)
            w0[c]&=mask(U,[int(a)for a,b in U.roots()])
    if 0 in c0:return 'direct',()
    if 0 not in w0:
        X,r=Z[0]
        axes0=[]
        for c,u0 in enumerate(r):
            axes0.append(tuple((tag,order(u0,g))for tag,g in axes(X,c).items() if not u0%g))
        return 'tied',(*[tuple(ms(m)[:10])for m in w0],*axes0)
    seen=set()
    for X,r in Z:
        for c,U in enumerate(r):
            omit=[]
            for a,b in U.roots():
                a=int(a)
                rr=residue(X,r,E,a,c)
                if rr is None:continue
                if all(pointsavail(A)and ep.gp(A)and len({fm.proj(z)for z in A})==6 for A in rr):omit.append(a)
                for A in rr:
                    if A and tuple(A)in seen:continue
                    if A is not None:seen.add(tuple(A))
                    h0=diag6(A);cg[h0]+=1
                    if detail and A and pointsavail(A)and ep.gp(A) and sum(cg.values())<=4:
                        groups=ep.rows(L,A)
                        print('exam',X.n,c,a,h0,len(groups),testpt(L,tuple(A)),flush=True)
            g0[c]&=mask(U,omit)
    if 0 in g0:return 'pt',tuple(cg.most_common(4))
    return 'bad',tuple(cg.most_common(4))
def inspect(i,n=10,lim=10000):
    B,co,_=setup(i)
    fail=misses(i)
    cnt=Counter();D0=defaultdict(Counter)
    for j,E in islice(fail,lim):
        a,b=inspect0(i,j,B,n)
        cnt[a]+=1;D0[a][tuple([v[0]for v in b])if a!='tied'else b]+=1
        print('test',i,j,show(E),a,b,flush=True)
    print('end',i,len(fail),cnt,{k:z.most_common(3)for k,z in D0.items()},flush=True)
if __name__=='__main__':
    for i in map(int,sys.argv[1:]):inspect(i)

