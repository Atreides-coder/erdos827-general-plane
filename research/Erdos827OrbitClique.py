from Erdos827OrbitRun import *
from Erdos827ThreeJoint import duplicate
def bad(P):
    for a,b in C(range(5),2):
        c,d,e=(i for i in range(5)if i not in (a,b))
        for x,y in [(c,d),(d,e),(e,c)]:
            if fm.Mark(P[x],P[y],P[a],P[b]).is_zero():return True
    for j,a in enumerate(P):
        b,*others=P[:j]+P[j+1:]
        for i,c in enumerate(others):
            d,e=others[:i]+others[i+1:]
            if (fm.sq(a,b)*fm.sq(a,c)*fm.sq(b,c)*fm.area(a,d,e)**2-fm.sq(a,d)*fm.sq(a,e)*fm.sq(d,e)*fm.area(a,b,c)**2).is_zero():return True
    return False
def passx(A,y,z):
    return all(bad([*t,y,z])for t in C(A,3))
def selflimit(A,o,J):
    if not J:return 1
    d=o.d
    B=cv(A,d)
    ok={j for j in range(1,d)if (J>>j)&1 and passx(B,o.y,tuple(y.frobenius(j)for y in o.y))}
    return clique(range(d),[(i,j)for i,j in C(range(d),2)if j-i in ok and d+i-j in ok])[0]
def upper(A,O,E,trace=False):
    cap={};rep=[];cs=[]
    for i,o in enumerate(O):
        m=o.mult
        if m>1 and o.d==1 and not duplicate(A,tuple(map(int,o.y))):m=1
        j=selflimit(A,o,E.get((i,i),0))
        cap[i]=m*j
        if m>1:rep.append(i)
        if j>1:cs.append(i)
    h,U=clique(range(len(O)),E,cap)
    if trace:
        print('mult',len(rep),'self',len(cs),'max',h,U)
        for a in U:
            v=O[a]
            print(a,v.d,cap[a],v.mult,resid(A,tuple(map(int,v.y))) if v.d==1 else '-',v.occurrences[:3])
    return h,U,cap
def calc(m,n=0,trace=False):
    T0=get(m,n)
    ct,O=build(T0)
    E=pairfilter(T0.A,O)
    h,U,cap=upper(T0.A,O,E,trace)
    ext=sum(Y.rec[i].d//2 for Y in [T0.Y]for i in Y.all)
    assert all(T0.Y.rec[i].ty in ('O','M')for i in T0.Y.all)
    return (len(O),len(E),h,ext,h+ext)
def batch():
    jobs=unroll([0,1,2,5])
    for m in jobs:
        if hyp(data(m)):continue
        try:print(m,calc(m),flush=True)
        except Exception as e:
            import traceback;traceback.print_exc()
            print('failure',m,type(e).__name__,flush=True)
if __name__=='__main__':
    if len(sys.argv)==1:batch()
    else:mains(lambda m,d:print(m,calc(m,trace=d),flush=True))
