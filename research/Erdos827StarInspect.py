from Erdos827StarJet import *
def ranks(i,E):
    return 20-len(set(eqtable(initial(FR[i])+E,6).values()))
def basic(i):
    S=wanted(i)
    H=select(i,S)
    B=bound(i,H)
    return H,B
def rootscap(X,B,E):
    return tuple(residualz(X,B,E,c)for c in (0,1))
def sig(X,g,l):
    if not g:return ('INFTY',)
    A=[]
    for nm,h in grids(X,l).items():
        n=order(g,h)
        if n:
            A+=[nm]*n;g=g//(h**n)
    if g.degree():A.append('x'+str(g.degree()))
    return tuple(A)
def stat(i):
    H,B=basic(i);X=seed0(i)
    c=Counter();cg=Counter();P=Counter()
    for j,E in catalog(i):
        a,b=rootscap(X,B,E)
        r=ranks(i,E)
        if not a.degree()or not b.degree():continue
        p,q=sig(X,a,0),sig(X,b,1)
        if r==6:
            c[p,q]+=1
        else:
            cg[typ(E),r]+=1
            if any(w[0]!='x'for w in p+q):P[p,q]+=1
    print(i,X.n,sum(c.values()),'rank6',len(c),c.most_common(8),'r5',cg,'bad',sum(P.values()),P.most_common(3),flush=True)
if __name__=='__main__':
    for i in map(int,sys.argv[1:]):stat(i)

