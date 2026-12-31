"""The special point J=p0+p1-p4 in shape 6. The two new people may
approach J but neither can equal it in characteristic zero."""
from Erdos827ConicFinal import *
from Erdos827IsoForbid import diff,add
@cache
def ex6():
    A,K,seed,j=info0(6)
    m=M[6]
    assert zmarks(m)==[((0,2,3),(1,2,3)),((1,2,3),(1,2,4)),((0,2,3),(0,3,4))]
    O,c,v,_,ban=uc(m)
    d=diff(add(*O[:2]),O[4])
    assert d in ban
    for T in [(0,3,4),(1,2,4)]:assert diff(d,c[T]) in v[0,2,3]
    J=minus(plus(*A[:2]),A[4])
    P=A+[J];assert gp(P)
    assert validate([P[k] for k in (0,1,4,5)])
    for r,x in [(1,964498),(2,506925)]:
        assert state(6,r,(-x%p,1))==('c',J)
    assert K[1][0].obs==(0,1) and K[1][0].base==(4,) and K[1][0].ty=='H'
    assert K[2][0].obs==(0,1,4) and K[2][0].base==(0,1) and K[2][0].ty=='M'
    return P,Utable(m)[d]
def forced(r,h,E,j):
    P,U=ex6()
    k=11-j
    if k not in through(E):
        T,T1=[tri(*(5 if a==j else a for a in u))for u in E]
        return bool(U[T]&U[T1]) and (len(obase(E)[1])==1 or validate([P[a]for a in set(T+T1)]))
    a,b=obase(E)
    if [r,h][k-5]==1 and a in [{4,j},{0,1}] and b<={0,1,4,j,k} and len(b)==2:return True
    return False
def trim(r,h,E,f):
    for j,l,S in ((5,r,s),(6,h,t)):
        if l not in (1,2) or j not in through(E):continue
        if forced(r,h,E,j):
            x=964498 if l==1 else 506925
            f,h0=divmod(f,S-x);assert not h0,(E,r,h,j)
    return f
def twice():
    P,U=ex6()
    g=nmod_poly([],p)
    x=964498
    for V in ((0,2,4),(2,3,4)):
        q=nmod_poly([1],p)
        for E,f in selfrows(6,1)[V].items():
            f=trim(1,1,E,f)
            if f(x,x):continue
            assert len(obase(E)[1])==1
            for T in E:
                H=tri(*(5 if j==6 else j for j in T))
                if H==(0,5,5):H=(0,4,5)
                assert (0,2,3)in U[H]
            n,u=low(f,x,x)
            assert n==1 and u.degree()==1
            q*=u
        g=g.gcd(q)
    assert g.degree()==0
    return True

def six_edge(x,h):
    P,U=ex6()
    A=P[:5]
    m=M[6]
    O,c,v,items,ban=uc(m)
    C0=c[0,2,3]
    D=v[0,2,3]
    J=diff(add(*O[:2]),O[4])
    X=state(6,0,(-x%p,1))[1]
    vec=A+[center(*(A[t]for t in a)) for a in items]
    L,=[code for code in ban if tuple(sum(w[j]*d for w,d in zip(vec,code))%p for j in (0,1))==X]
    V=O+[L,J]
    R0=A+[X,P[5]]
    assert gp(R0)
    def unit(T):
        return any(all(diff(V[j],z)in D for j in T)for z in (diff(V[T[0]],d)for d in D))
    def identity(e):
        return all(unit(T)for T in e) and (len(obase(e)[1])==1 or validate([R0[j]for j in through(e)]))
    q=info0(6)[1][0][0]
    assert q.ty=='H' and q.obs==(0,1)and q.base==(3,)
    assert identity(((0,3,5),(1,3,5)))
    assert any(diff(L,c[a])in D for a in c if a in [(0,2,3),(1,2,3),(1,2,4),(0,3,4)])
    rr,co,F,A,ss=prepare(6,0,h)
    y=964498 if h==1 else 506925
    assert state(6,h,(-y%p,1))[1]==P[5]
    used=[]
    g=nmod_poly([],p)
    inf=True
    for t3,row in rr.items():
        a=nmod_poly([1],p)
        n=0
        for E,f in row.items():
            if f(x,y):continue
            if not identity(E):break
            n0,u=low(f,x,y)
            if n0!=1:break
            a*=u;n+=1
        else:
            used.append(t3)
            g=g.gcd(a)
            inf &= a.degree()<n
            if not inf and g.degree()==0:return used
    raise ValueError((x,h,used))
def final_edges(E):
    assert twice()
    away=set()
    for x in fixes[6,0]:
        for h in [1,2]:
            assert six_edge(x,h)
            away.add(((0,(-x%p,1)),(h,((35505 if h==1 else 493078),1))))
    return [v for v in E if v not in away]
def change6():
    import Erdos827ConicFinal as el
    old=el.limit
    el.limit=lambda i,r,v:1 if i==6 and r==1 and v==(35505,1)else old(i,r,v)
    eb.newcap=weight
    weight.cache_clear()
if __name__=='__main__':
    change6()
    E=final_edges(all_edges(6))
    print(max(refined(6,U)for U in cliques(E)))
