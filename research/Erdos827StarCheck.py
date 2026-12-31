from Erdos827StarShift import *
def checkat(i,j,l,nm):
    S,D=desk(i);J=Fiber(i);E=trials(i)[j];X=seed0(i);A=star2(i)
    B=J.gr[l][nm]
    print(i,j,l,nm,'loc',B,flush=True)
    for k0 in C(E,2):
        k=tuple(sorted(k0))
        if (l,k) not in S:continue
        print(show(k),'need',S[l,k].get(nm,0),'used',A.get((l,k),{}).get(nm,0),'pairs',[(g,r)for g,r in D[k].items()if g[l]==nm],flush=True)
        gs=[]
        for e in k:
            f=J.equation(e)
            if B is None:f=coefficients(f,3+l)[-1]
            else:f=direction(f,3+l,B)
            gs.append(f);print('deg',f.degrees(),len(f),flush=True)
        g=gs[0].gcd(gs[1])
        print('common',[(len(b),m,b.degrees(),str(b)[:150])for b,m in g.factor()[1]if b.degrees()[4-l]],flush=True)
        if B is not None:
            f0=gs[0].resultant(gs[1],4-l)
            print('result',len(f0),not direction(f0,3+l,B),flush=True)
if __name__=='__main__':
    checkat(3,298,1,'inf')
    checkat(7,1328,0,'pole')
