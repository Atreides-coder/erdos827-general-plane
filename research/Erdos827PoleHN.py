from Erdos827PoleCover import *
def filt(c):
 X,ch,_=shape(c);A=on(X)
 for v in ineq(c,True):
    D,(a,b),G,P,M,N,cat=v
    if (not D and not N) or a or (D and N):continue
    for i in ([N[0][0]] if N else D):
        if any(i in e for e in M):continue
        aa=[(j,a0) for g,a0,b0 in G if a0 for j in g if j!=i]
        bb=[(j,b0) for g,a0,b0 in G if b0 for j in g if j!=i]
        if any(i in f or j in f for j,f in bb):continue
        if any(any(i in e for e in a0)for g,a0,b0 in G if a0 and i in g):continue
        # if j=-i compulsory zero
        if any(edge(i,j)==X[0] and not all(j in e or i in e for e in t) for j,t in aa):continue
        sel=[(j,t)for j,t in aa if not (edge(i,j)==X[0])]
        if len(sel)>=2 and (i in ch or not all(j in ch for j,t in sel)):continue
        if any(any(i in e for e in a0)for j,a0 in sel):continue
        yield i,sel,bb,v
if __name__=='__main__':
 for c in types0():
    for i,sel,bb,v in filt(c):
        if not v[4] or not sel:print(desc(c),i,sel,bb,v)
