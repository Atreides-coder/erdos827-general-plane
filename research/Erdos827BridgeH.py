from Erdos827Bridge import *
import Erdos827ThreePair as ep
def reach(A,W,c):
    a,b,e=[i for i in W if i!=c]
    n,d=circle(A,(a,b,c),c)
    h,f=circle(A,(a,e,c),c)
    r=n*f-d*h
    assert r.degree()==2
    v,o=divmod(r,nmod_poly([-A[a][0],1],p))
    assert not o
    t0=int(v.roots()[0][0])
    assert t0!=A[a][0] and d(t0) and f(t0)
    x=t0,int(n(t0)/d(t0))
    assert all(not Mark(A[c],x,A[i],A[j])%p for i,j in C((a,b,e),2))
    return x
@cache
def rel(P):
    m,W,c=P
    eq={q:q for q in C(range(6),3)}
    for x,y in zmarks(m)+[(tri(i,j,c),tri(i,j,5)) for i,j in C(set(W)-{c},2)]:
        a,b=eq[x],eq[y]
        for h in eq:
            if eq[h]==b:eq[h]=a
    return eq
def run(M):
    old=ep.relation
    ep.relation=rel
    Cnt=Counter()
    for m in M:
        seed,As=next(samples(m))
        for a in sorted(data(m)[0]):
            W=tuple(i for i in I if i!=a)
            for c in W:
                rec=[]
                for A in As:
                    x=reach(A,W,c)
                    P=m,W,c
                    assert len(set(map(proj,A+[x])))==6
                    if not forced(P,A+[x]):rec.append("transitive");Cnt["transitive"]+=1;continue
                    rr=check6(P,A+[x],6)
                    assert rr and rr[0]<=6
                    Cnt[rr[0]]+=1
                    rec.append((rr[0],rr[1]))
                print(m,a,c,rec,flush=True)
    print(dict(Cnt))
    ep.relation=old
if __name__=='__main__':run(M)
