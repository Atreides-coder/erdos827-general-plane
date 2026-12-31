from Erdos827StarStat import *
def shift(i,E,c,B,n=2):
    a=seed0(i).n
    G=ur([])
    for k in range(n):
        X=Affine(i,a,hshift=k)
        assert validtrial(X)
        A=rootscap(X,B,E)
        assert all(A)
        G=G.gcd(A[c])
    return X,G
def need(i,j):
    H=alter(i,trials(i)[j])
    return [a for a,(s0,k)in enumerate(H[1:]) if k not in left(s0)]
def run(i):
    J=sorted(left(i));K=[(j,need(i,j))for j in J]
    if not any(len(s)==1 for j,s in K):return
    B,H=extra0(i)
    for j,C0 in K:
        if len(C0)!=1:continue
        c=C0[0];E=trials(i)[j]
        X,G=shift(i,E,c,B,4)
        print(i,j,c,FR[i],show(E),G.degree(),sig(X,G,c),flush=True)
if __name__=='__main__':
    for i in map(int,sys.argv[1:]):run(i)
