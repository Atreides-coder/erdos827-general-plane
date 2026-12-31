"""Necessary conditions for supports at the circular isotropic poles."""
from Erdos827PoleCover import *
def HN(c,item,strict=1):
    X,ch,b0=shape(c)
    D,ab,G,P,M,N,cat=item
    if not D and not N:return True
    if ab[0]:return False
    for i in ([N[0][0]]if N else D):
        # contacts with c_k on the other four old indices
        if strict>0 and any(b and any(k!=i for k in g)for g,a,b in G):continue
        aa=[k for g,a,b in G if a for k in g if k!=i]
        if len(aa)>=2 and (strict==2 or not set(aa)<=set(ch) or i in ch):continue
        return True
    return False
def analyze(c):
    Ct=Counter()
    for z in ineq(c,True):
        if not ('H'in z[-1][0]or 'N'in z[-1][0]):continue
        for strict in (0,1,2):
            if HN(c,z,strict):Ct[strict]+=1
    return Ct
if __name__=='__main__':
    for c in types0():
        print(desc(c),analyze(c),flush=True)
