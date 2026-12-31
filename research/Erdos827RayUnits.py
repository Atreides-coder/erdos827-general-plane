from Erdos827RayCheck import *
from ast import literal_eval
def signed(q):
    return tuple(map(int,q))
def bad_samples(n,g,h,sd=0,lim=100):
    f,units,*_=abc(n)
    rng=Random(1729+sd)
    for j in range(lim):
        U,Vv=rng.randrange(3,p),rng.randrange(3,p)
        H=evpoly(h,p,U,Vv)
        if H.degree()!=h.degrees()[2]:continue
        for rr,ml in sorted(H.roots(),key=lambda x:int(x[0])):
            if ml!=1: continue
            S=int(rr); sig=U,Vv,S
            F,G=[evpoly(q,p,*sig)for q in(f,g)]
            if F.degree()!=deg(f) or G.degree()!=deg(g) and deg(g)>0 and not G:continue
            J=F.gcd(G)
            if J.degree()<=0:continue
            filt=[];rem=J
            for v0 in sorted(units.values(),key=lambda d:(len(d),str(d))):
                if not deg(v0):continue
                Z=evpoly(v0,p,*sig)
                test=rem.gcd(Z)
                if test.degree()>0:
                    filt.append(v0);rem=rem//test
            yield F,G,J,filt,rem
def impossible(n,g,h):
    f,units,*_=abc(n)
    for F,G,J,filt,rem in bad_samples(n,g,h):
        if J.degree()!=1 or not filt:break
        Z=filt[0]
        if deg(Z)>0:
            # With F of full degree, the resultant is a polynomial of degree <= deg f in y.
            # For generic y it is zero if and only if there is a common finite root.
            if all((g+i*Z) and not f.resultant(g+i*Z,3)%h for i in range(1,deg(f)+1)):return 1
        break
    return 0
def todo(source='/tmp/827sizerays'):
    return sorted(set(literal_eval(l[:l.index(')')+1])for l in open(source)if 'NONE' in l or 'FAIL'in l))
def rawkey(key):
    n,i,j=key
    g,a=pool(n)[1][i]
    h,mult=hs(n,g)[j]
    return a,g,h,mult
def inspect():
    counts=Counter()
    for key in todo():
        n,i,j=key
        a,g,h,mult=rawkey(key)
        if samples0(n,g,h,0,42)[0]:continue
        if impossible(n,g,h):counts['pencil']+=1;continue
        if h.degrees()[2]==1:
            J=getJ(n,g,h)
            if not deg(J):counts['linear']+=1;continue
        rows=list(bad_samples(n,g,h,0,8))
        print(key,a,'mult',int(mult),'h',int(h.degrees()[2]),'f,g',deg(abc(n)[0]),deg(g),[(int(J.degree()),[len(k)for k in filt],int(rem.degree()))for F,G,J,filt,rem in rows[:2]],flush=True)
    print(counts)
if __name__=='__main__':inspect()
