"""The common curves of two rows cannot provide eight people simultaneously."""
from Erdos827ConicBound import *
import Erdos827ConicBound as eb
from Erdos827IsoForbid import uc,Utable,proves
from Erdos827ConicPair import center
def special_pair(i,r,x):
    m=M[i]
    A,K,_,_=info0(i)
    q=K[r][0]
    a,b=info(m,0,q.lab).edge
    v=((-x)%p,1)
    typ,X=state(i,r,v)
    assert typ=='c'
    # Use a characteristic-zero point X* on an old circle and the assigned H.
    vec=A+[center(*(A[t]for t in u))for u in uc(m)[3]]
    code,=[code for code in Utable(m)
           if tuple(sum(w[j]*c for c,w in zip(code,vec))%p for j in (0,1))==X]
    assert code in proves(m,(a,b))
    def check(T,U,mark=True):
        P=A+[X]
        return bool(Utable(m)[code][T]&Utable(m)[code][U]) and (not mark or len(set(T)&set(U))!=2 or validate([P[j]for j in sorted(set(T+U))]))
    assert check(a,b)
    g=nmod_poly([],p);inf=True
    used=[]
    for V,row in selfrows(i,r).items():
        q0=nmod_poly([1],p);dg=0
        for E,f in row.items():
            if f(x,x):continue
            if mult0(E,5,6):break
            u1,u2=(tri(*(5 if j==6 else j for j in T)) for T in E)
            if len(set(u1))<3 or len(set(u2))<3 or u1==u2:break
            if not check(u1,u2,len(obase(E)[1])==2):break
            n,h=low(f,x,x)
            if n!=1:break
            dg+=1;q0*=h
        else:
            used.append(V)
            inf &= q0.degree()<dg
            g=g.gcd(q0)
            if not inf and g.degree()==0:return v,used
    return None
fixes={(5,3):[298757],(6,0):[490556,165302]}
@cache
def limit(i,r,u):
    if len(u)==2 and -u[0]%p in fixes.get((i,r),[]):
        assert special_pair(i,r,-u[0]%p)
        return 1
    return singlecap(i,r,u)
@cache
def weight(i,r,us):
    q=info0(i)[1][r][0]
    if q.ty!='H':return 1
    n0=6-len(q.on)
    S=sum(limit(i,r,v)for v in us)
    cnt=0
    for v in us:
        w=opposite(i,r,v)
        if w in us:
            cnt+=min(limit(i,r,v),cntanti(i,r,v),limit(i,r,w),cntanti(i,r,w))
    return min(S,n0+min(n0,cnt//2))
def all_edges(i,read_again=False):
    E=record_edges(i)if read_again else load_edges(i)
    if i==6:
        vals=set(chain.from_iterable(E))
        s0=[v for v in vals if v[0]==1]
        s1=[v for v in vals if v[0]==2]
        E+=list(product(s0,s1))
    return E
def stat(i,read_again=False,verbose=3):
    A,K,a,b=info0(i)
    E=all_edges(i,read_again)
    eb.newcap=weight
    out=[(refined(i,U),U)for U in cliques(E)]
    print(i,'seed',a,b,'supports',len(K),'edges',len(E),'maximal',len(out),'capacity',max(w for w,U in out),flush=True)
    bad=[(w,U)for w,U in out if w>=8]
    for w,U in sorted(bad,reverse=True)[:verbose]:
        by=defaultdict(set)
        for r,f in U:by[r].add(f)
        print(w,[(r,weight(i,r,frozenset(L)),[(state(i,r,v)[0],(-v[0]%p),limit(i,r,v),cntanti(i,r,v) if opposite(i,r,v)in L else '-')for v in L]if K[r][0].ty=='H'else list(map(lambda v:state(i,r,v)[0],L)))for r,L in sorted(by.items())],flush=True)
    return bad
if __name__=='__main__':
    for i in list(map(int,sys.argv[1:]))or range(len(M)):stat(i,i==6)

