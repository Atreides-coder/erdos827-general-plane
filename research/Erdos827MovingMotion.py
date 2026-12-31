"""Test the moving points on specified additional loci. Like DropPair, with one fixed trdeg 2 triangle."""
from Erdos827MovingExtra import *
p=m.p
def givesample(n,g,h,seed=0,lim=120):
    f,units,_,_,_=abc(n)
    coord=coords(n)
    ucoef=unit_coeff(f) if False else None
    rng=Random(1729+seed)
    refusals=Counter()
    seen=0
    for j in range(lim):
        U,Vv=rng.randrange(3,p),rng.randrange(3,p)
        H=evpoly(h,p,U,Vv)
        if H.degree()!=h.degrees()[2]:continue
        for rr,ml in sorted(H.roots(),key=lambda x:int(x[0])):
            if ml!=1:continue
            S=int(rr)
            F,G=[evpoly(q,p,U,Vv,S) for q in (f,g)]
            if F.degree()!=f.degrees()[3] and G.degree()!=g.degrees()[3]:
                refusals['top']+=1;continue
            J=F.gcd(G)
            if J.degree()!=1:
                refusals[J.degree()]+=1;continue
            T=int(-J[0]/J[1]);sig=U,Vv,S,T
            if any(int(k(*sig))%p==0 for k in units.values()):
                refusals['unit']+=1;continue
            def val(q,k):
                return int(q(*sig))*pow(int(k(*sig)),-1,p)%p
            A=[(val(z,d),val(w,d))for z,w,d in coord]
            if not m.validate(A):refusals['gp']+=1;continue
            for (a,b),(c,d) in zip(PP[n],base0(PP[n])):
                assert m.Mark(A[a],A[b],A[c],A[d])%p==0
            assert m.good(A[:4]) and m.good(A[:3]+A[4:])
            assert not int(h(*sig))%p and not int(f(*sig))%p and not int(g(*sig))%p
            return sig,A
        if sum(refusals.values())>=5:break
    return dict(refusals),None
def screen(types):
    counts=Counter()
    for n in range(len(PP)):
        for key,a,g,h,r in allg(n,types):
            sig,A=givesample(n,g,h)
            if A:
                counts['good']+=1
            else:
                counts['fail']+=1
                print(key,a,r,int(h.degrees()[2]),sig,flush=True)
    print(counts)
if __name__=='__main__':screen(sys.argv[1]if len(sys.argv)>1 else 'eb')
