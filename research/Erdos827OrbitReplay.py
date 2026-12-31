"""Complete rank-three 2-mark pentad test. Uses only 1 old-field embedding per tested chart."""
from Erdos827LowPar import *
from Erdos827OrbitStrong import caparray
def antipode_only(Y,ij):
    if len(ij)!=2:return False
    if any(Y.rec[j].ty!='H'for j in ij):return False
    Q=[obase(Y.rec[j].edge)for j in ij]
    return all(h=={3,5} for o,h in Q)and Q[0][0]|Q[1][0]==set(M[1])
def remove_cross(T0,O):
    A=T0.A;Y=T0.Y
    r=tuple((A[0][j]+A[1][j]+A[2][j]+A[4][j]-2*A[3][j])*pow(2,-1,p)%p for j in (0,1))
    for o in O:
        o.mult-=sum(n for ij,n in o.occurrences if antipode_only(Y,ij)and o.y!=cv([r],o.d)[0])
        assert o.mult>=0
    return [o for o in O if o.mult]
def repeatable(m,flip=0,n=0,trace=False):
    T0=get(m,n);Y=T0.Y
    assert len(set(Y.eq.values()))==7
    assert len(set(fm.RR(*t)for t in C(T0.A,3)))==7
    special=bool(hyp(Y))
    if special:provepar(Y)
    ct,O=build(T0,cut if special else None)
    n0=sum(o.d for o in O)
    if special:
        c,O=removeH(T0,O)
        O=remove_cross(T0,O)
    c1,O=banorb(T0,O)
    E=pairfilter(T0.A,O,flip)
    cap=caparray(T0.A,O,E,True)
    N=range(len(O))
    h,U=clique(N,E,cap)
    if trace:
        for i in U:
            v=O[i]
            print(i,v.d,cap[i],v.mult,resid(T0.A,tuple(map(int,v.y))) if v.d==1 else '-',v.occurrences[:2])
    assert all(Y.rec[i].ty in ('O','M')for i in Y.all)
    ext=sum(Y.rec[i].d//2 for i in Y.all)
    results=[]
    if special:
        assert not ext and h<8
        H=Hyper(T0)
        k0=reflect(T0)
        # At most six off-anchor points on the conic, hence at least two off it.
        L=sorted(set(i for q in E for i in q)|{i for i,v in cap.items() if v>=2})
        R={i:H.spec(O[i])for i in L}
        bounds={i:homcap(f,k0)for i,f in R.items()}
        B={i:norm0(f,O[i].d)for i,f in R.items() if bounds[i]>=8-h}
        E1={(i,j):homcap(meet(B[i],B[j]),k0) for i,j in E if i in B and j in B and i!=j}
        for q in range(8-h,7):
            nodes=[i for i in L if bounds[i]>=q]
            eh=[(i,j)for (i,j),b in E1.items()if b>=q and min(bounds[i],bounds[j])>=q]
            a,U=clique(nodes,eh,cap)
            results.append((q,a))
            assert a+q<=7,(m,q,a,U)
        bound=max([min(7,h+6)]+[i+j for i,j in results])
    else:
        bound=ext+h
        assert bound<=7,(m,bound,U)
    print('%d.%d'%m,T0.sig,ct['labels'],n0,len(O),len(E),h,ext,results,bound,flush=True)
    return bound
def chartcover():
    assert sum(1 for s0 in passP())==30 and len(bars)==6
    assert all(f.degrees()[3]>0 for k in range(6)for f,z in factors(k))
    J=unroll([])
    par=[m for m in J if hyp(data(m))]
    assert par==[(0,0),(1,0),(3,0),(5,1)]
    for m in J:
        f,e=factors(m[0])[m[1]]
        assert (f.degrees()[2]==0)==(m in par)
        a=next(data(m).samples())[1]
        assert len(set(fm.RR(*t)for t in C(a,3)))==7
    for n in (3,4):
        assert canon2(bars[n],True)==bars[n-2]
    for a,b,pm in [((1,0),(0,0),(1,0,2,3,4)),((5,1),(3,0),(0,2,1,3,4))]:
        def code(m):return {ecode(e)for e in C(TT,2)if known(m)[e[0]]==known(m)[e[1]]}
        assert {ecode(tri(*(pm[i]for i in q))for q in e)for e in code(a)}==code(b)
    chosen=[m for m in J if m[0]not in (3,4)and m not in par]+[(0,0),(3,0)]
    assert len(J)==42 and len(chosen)==28
    print('charts',len(J),'tested',len(chosen),'par',par,flush=True)
    return chosen
if __name__=='__main__':
    print('label cases, raw residues, retained orbits, undirected pairs with loops, clique bound, common circles, conditional on-conic counts, final bound')
    flip=int('--second'in sys.argv)
    h=[repeatable(m,flip)for m in chartcover()]
    print('max total',max(h),'counts',sorted(Counter(h).items()))
    lowpar()
