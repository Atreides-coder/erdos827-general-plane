"""Three-anchor supports for a hyperbolic and a circular mover.
Run without -O. Algebraic inputs and the proofs of the exclusions are in Erdos827Poles.md."""
from Erdos827PoleCover import *
assert __debug__
def nonsq(X,i,a):
    return any(i not in e and (i not in X[0] or sum(X[0])-i not in e)for e in a)
def station(X,ch,i,z,D,G):
    # Y isotropic at infinity. X has w=w_i, z=z_z if z is a label.
    if z in D:return False
    fixed=[]
    for g,a,b in G:
        for k in g:
            if k==i:continue
            if b and (i in b or k in b):return False
            if a:
                if k==z:
                    if not all(i in e or k in e for e in a):return False
                else:
                    if any(i in e or z in e for e in a):return False
                    fixed.append(k)
    return len(fixed)<2 or (set(fixed)<=set(ch) and i not in ch)
def test(c,row):
    X,ch,_=shape(c)
    D,(a,b),G,P,M,N,cat=row
    bad={i:e for g,e,f in G for i in g if nonsq(X,i,e)}
    if D or N:
        if a or M or D and N:return 'stationary'
        if D and set(D)<=set(bad):return 'flip'
        for i in ([N[0][0]]if N else D):
            Z=[sum(X[0])-i]if i in X[0] else [None] + (sorted(V-on(X)-{i}) if i not in on(X) else [])
            if any(station(X,ch,i,z,D,G)for z in Z):return 'open-HN'
        return 'contact'
    if M:
        for i,j in M:
            if i in ch and bad:return 'rational'
            if i not in ch:
                for k in bad:
                    if k in ch or edge(k,j)!=X[0]:return 'norm'
        if a:
            da=8-2*len(set(a[0])&on(X))
            db=4-2*len(set(b)&set(ch))
            for i,j in M:
                # Two M with source on the chord identify the two X poles over Y.
                q=4-int(i in on(X))-int(j in on(X))
                if i in ch and len(M)==2 and da<2*db:return 'degree'
                if i not in ch and da>q*db:return 'degree'
        return 'open-M'
    if a and bad and set(b)&set(ch):return 'two limits'
    if set(bad)&set(ch):
        for i in set(bad)&set(X[0]):
            if any(set(e)&set(X[0])for k in bad if k not in X[0] for e in bad[k]):
                return 'odd pole'
    return 'open'
def verify():
    print(infinity())
    total=Counter()
    for c in types0():
        ct=Counter()
        for row in ineq(c,True):
            why=test(c,row)
            if why.startswith('open'):print(desc(c),why,row)
            ct[why]+=1
        print(desc(c),sum(ct.values()),sorted(ct.items()))
        total.update(ct)
    print('total',sum(total.values()),sorted(total.items()))
    assert not any(t.startswith('open')for t in total)
if __name__=='__main__':verify()
