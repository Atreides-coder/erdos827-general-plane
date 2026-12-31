"""Check explicitly every possible orthocenter above a marked face of the five anchors."""
from Erdos827ConicReplay import *
from Erdos827ThreePair import compatible
def ortho(P):
    a,b,c=P
    return minus(plus(plus(a,b),c),mul(center(a,b,c),2))
def audit(i,m):
    A,K,seed,j=info0(i)
    out=[]
    for v in zmarks(m):
        o,d=obase(v)
        a,b=sorted(o)
        for c in sorted(d):
            h,=d-{c}
            X=ortho([A[e]for e in (a,b,c)])
            B=A+[X]
            P=(a,b,c,5)
            S=list(C(sorted(P),3))
            os=[(S[0],T) for T in S[1:]]
            L=tuple(zmarks(m)+os+[(tri(a,h,5),tri(b,h,5))])
            if not compatible(B):
                out.append((a,b,c,'bad'));continue
            rule=tightening(L,B)
            assert rule is not None,(i,a,b,c,X,gp(B))
            out.append((a,b,c,rule))
    return out
def cover(i,m):
    # Each label offered to the graph must actually be a common label on its locus.
    # It suffices for the list of loci to be a superset.
    ss=conics(m);W=eqtable(tuple(zmarks(m)))
    for u in (0,1):
        for l in range(39):
            q=info(m,u,l)
            if not q:continue
            f,g=q.edge
            if (f,W[g])in common(m) or sharedH(m,q):
                if q.ty=='H':
                    o,b=obase(q.edge)
                    assert any(k.ty=='H' and set(k.obs)==o and b-{5}<=set(k.on) for k in ss)
                else:
                    assert any(k.ty==q.ty and set(k.base)==set(f)-{5}and W[g]==W[k.obs] for k in ss)
    P=pairs(m)
    ct=Counter(prunes(m,l,h)for l,h in P)
    return len(P),ct['test'],len(action(m)),len(claims(m))
if __name__=='__main__':
    for i,m in enumerate(M):
        print(i,cover(i,m),audit(i,m),flush=True)
