"""Necessary finite-pole covers on two copies of the T-hyperbola."""
from Erdos827PoleCover import *
X=((0,1),(2,))
T0=hit(0,1)
far=(2,3,4)
A=same(X)
F=tuple(e for e in edges if max(e)>2)
def finite():
    # P = set of old edges on which Y (finite limit) lies
    for P in [()]+[(e,)for e in F]+[p0 for p0 in C(F,2) if not set(p0[0])&set(p0[1])]:
        ends=sum(P,())
        for D in [()]+list(C(far,2)):
            if D and set(D)<=set(ends):continue
            ini=T0|(hit(*D)if D else 0)|group(hit(*e)for e in P)
            gs=((0,1),)+((D,)if D else ())+tuple((i,)for i in far if i not in D)
            gs=[g for g in gs if not set(g)&set(ends)]
            masks=[]
            for g in gs:
                opts=[]
                for E in A:
                    if max(E[0])<3 and any(i<3 for i in g):
                        # all on H. c2=a01 potentially mixed! c0=a12 implies marked using 02 impossible.
                        if not (2 in g and E==((0,1),)):continue
                    if any(sum(i in e for e in E)>1 for i in g):continue
                    cov=group(hit(i,*e)for i in g for e in E)&~ini
                    if cov:opts.append((g,E,cov))
                if opts:masks.append([None]+opts)
            for val in product(*masks):
                J=[k for k in val if k]
                if len({k[1]for k in J})<len(J): continue
                if ini|group(q for g,e,q in J)!=ALL:continue
                if any(ini|group(t for _,_,t in J[:i]+J[i+1:])==ALL for i in range(len(J))):continue
                yield P,D,tuple((g,e)for g,e,q in J)
if __name__=='__main__':
    ct=Counter()
    for x in finite():
        P,D,J=x
        cat=(len(P),int(bool(D)),len(J))
        if ct[cat]<3:print(x)
        ct[cat]+=1
    print(ct)
