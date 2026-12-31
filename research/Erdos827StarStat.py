from Erdos827StarScan import classify
from Erdos827StarFinal import *
from Erdos827StarLow import keyvary
@cache
def related(i):
    D={}
    for j,E in enumerate(trials(i)):
        L=initial(FR[i])+E
        for h0 in stabilizer(FR[i]):
            D[tuple(sorted(act(h0,e)for e in clean(L)))]=j
    clean.cache_clear()
    return D
def alter(i,E):
    from Erdos827StarLow import countmap
    Q=[set()for _ in range(3)]
    for r,H in countmap(i):
        j=related(r)[tuple(sorted(act(H,e)for e in clean(initial(FR[i])+E)))]
        Q[H.index(3)-3].add((r,j))
    assert all(len(w)==1 for w in Q)
    return [next(iter(w))for w in Q]
@cache
def left(i):
    seen=keepers(i)
    return {j for j,E in gaps(i) if j not in seen}
def summary0():
    for i in range(12):
        for j in sorted(left(i)):
            E=trials(i)[j]
            m=alter(i,E)
            print('%d.%d'%(i,j),ranks(i,E),typ(E),show(E),*['%d.%d'%(r,k)+('?'if k in left(r)else '+')for r,k in m],flush=True)
def stat0(i,J,n=40):
    B,H=extra0(i)
    for j in sorted(J):
        E=trials(i)[j]
        M=[-1,-1];N=[-1,-1];cc=[Counter(),Counter()]
        st=[Counter(),Counter()]
        good=[0,0]
        total=0
        for X,A in rawsteps(i,E,n,B):
            total+=1
            for c,r in enumerate(A):
                R0=mask(r)
                RR0=[int(a)for a,b in r.roots()]
                M[c]&=R0;N[c]&=mask(r,RR0)
                st[c][tuple(sorted(q.degree()for q,v in r.factor()[1]for _ in range(v)))]+=1
                for a in RR0:
                    q=residue(X,A,E,a,c)
                    if q==None:cc[c]['nosplit']+=1;continue
                    if not q:cc[c]['none']+=1;continue
                    for pp in q:cc[c][classify(X,*pp[-2:])]+=1
        m=alter(i,E)
        print('id',i,j,show(E),m,total,flush=True)
        for c in range(2):
            print(' ',c,'all',M[c],'nonlinear',N[c],dict(cc[c]),'masks',st[c].most_common(2),flush=True)
if __name__=='__main__':
    if len(sys.argv)==1:summary0()
    else:stat0(int(sys.argv[1]),list(map(int,sys.argv[2:])))
