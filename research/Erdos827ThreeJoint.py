from Erdos827ThreePair import *

def pairbad(A):
    for lab in C(range(5),4):
        B=[A[i] for i in lab]
        for a,b in C(range(4),2):
            c,d=(x for x in range(4) if x not in (a,b))
            if not Mark(B[a],B[b],B[c],B[d])%p:return True
    for i in range(5):
        a=A[i]
        b,*others=[A[j] for j in range(5) if j!=i]
        for h,c in enumerate(others):
            d,e=[q for j,q in enumerate(others) if j!=h]
            if (sq(a,b)*sq(b,c)*sq(a,c)*area(a,d,e)**2-sq(a,d)*sq(d,e)*sq(a,e)*area(a,b,c)**2)%p==0:return True
    return False

def duplicate(A,y):
    G=nmod_poly([],p)
    allinf=True
    for tr in C(A,3):
        B=list(tr)+[y]
        if not gp(B) or not good(B):continue
        F=nmod_poly([1],p)
        for f,lab in zip(make(B),labels(D4)):
            v=lab[2].get(3,0)
            d=f.compose(s+proj(y),t+y[1]).to_dict()
            f0=nmod_poly([int(d.get((h,v-h),0)) for h in range(v+1)],p)
            F*=f0
            if not F:break
        G=G.gcd(F)
        if F.degree()==sum(lab[2].get(3,0) for lab in labels(D4)):allinf=False
        if not allinf and G.degree()==0:return False
    return True
def joint(P,A,trace=False):
    rr=rows(P,A);rd=reduced(A,rr)
    G=nmod_poly([],p)
    for b in rr:
        T=[]
        runseed(A,rr,b,False,rd,T)
        G=G.gcd(prod([v for l,v in T],start=nmod_poly([1],p)))
    assert G
    roots=sorted((int(h),n) for h,n in G.roots())
    assert G.degree()==sum(n for h,n in roots)
    ys=[];caps=[]
    for h,n in roots:
        D=nmod_poly([],p)
        for b in rr:
            w=prod(aspoly(g.compose(R.constant(h),s)) for g in rd[b][0])
            D=D.gcd(w)
        if D.degree()==0:continue
        Q=D.roots()
        assert len(Q)==1 and Q[0][1]==D.degree()
        t0=int(Q[0][0])
        y=(h+k*t0)%p,t0
        ys.append(y)
        caps.append(n if n==1 or duplicate(A,y) else 1)
    pairs=[(a,b) for a,b in C(range(len(ys)),2) if all(pairbad([*T,ys[a],ys[b]]) for T in C(A,3))]
    assert len(ys)<=12
    num=max(sum(caps[u] for u in U) for j in range(len(ys)+1) for U in C(range(len(ys)),j) if all(b in pairs for b in C(U,2)))
    if trace:print(G.degree(),roots,caps,pairs,num,flush=True)
    return num
if __name__=='__main__':
    pp=reps()
    for i in map(int,sys.argv[1:]):
        P=pp[i];seed,S=sample(P);print(i,P,seed,len(S),flush=True)
        joint(P,S[0],True)

