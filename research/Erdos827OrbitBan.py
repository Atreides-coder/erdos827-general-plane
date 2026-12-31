from Erdos827OrbitClique import *
from Erdos827ConicPair import center,plus,minus
def circlepts(Y,A):
    CC={q:center(*(A[i]for i in q))for q in TT}
    eq=Y.eq
    out=defaultdict(list)
    for a in TT:
        for b in TT:
            if eq[a]!=eq[b]:continue
            for k in b:
                for xi in (-1,1):
                    pt=tuple((g+xi*(v-h))%p for g,h,v in zip(CC[a],CC[b],A[k]))
                    if pt in A:continue
                    out[pt].append((a,b,k,xi))
    return out
def see(m,detail):
    T0=get(m);Y,A=T0.Y,T0.A
    _,O=build(T0)
    Cpts=circlepts(Y,A)
    print(m,flush=True)
    for i,o in enumerate(O):
        if o.d!=1:continue
        y=tuple(map(int,o.y));typ=resid(A,y)
        if typ.startswith('cir')or typ.startswith('old'):
            print(i,o.mult,typ,'dup'if duplicate(A,y)else '-',Cpts.get(y,['?'])[0],flush=True)
if __name__=='__main__':mains(see)

from Erdos827IsoForbid import add,diff,neg,congr
def geos(Y,A):
    basis=[tuple(int(i==j)for i in range(15))for j in range(15)]
    X=basis[:5]
    values=A[:]
    cen={}
    old=Y.eq
    C0={q:center(*(A[i]for i in q))for q in TT}
    for t in TT:
        if t in cen:continue
        cen[t]=basis[len(values)];values.append(C0[t])
        for _ in TT:
            for e,g in permutations(TT,2):
                if e not in cen or old[e]!=old[g]or len(set(e)&set(g))!=2:continue
                i,j=set(e)&set(g)
                nc=diff(add(X[i],X[j]),cen[e])
                if g in cen:assert nc==cen[g]
                cen[g]=nc
    def value(q):return tuple(sum(c*x[j]for c,x in zip(q,values))%p for j in (0,1))
    for t in TT:assert value(cen[t])==C0[t]
    V=defaultdict(set)
    for q,c in cen.items():
        for i in q:
            h=diff(X[i],c)
            V[old[q]].update([h,neg(h)])
    bans=defaultdict(set)
    for q,c in cen.items():
        for u0 in V[old[q]]:
            pt=add(c,u0)
            y=value(pt)
            if y not in A:bans[y].add(pt)
    def pairs(pt):
        H=X+[pt]
        D={q:{old[q]}for q in TT}
        for i,j in C(I,2):
            D[i,j,5]=set()
            for r,U in V.items():
                for u0 in U:
                    c=diff(X[i],u0)
                    if diff(X[j],c)in U and diff(pt,c)in U:
                        D[i,j,5].add(r)
                        break
        T=A+[value(pt)]
        def verifies(i):
            u,v=Y.rec[i].edge
            if not (D[u]&D[v]or congr(H,u,v)):return False
            if not all(fm.area(*(T[j]for j in q))%p for q in (u,v)):return False
            if len(set(u)&set(v))==2:
                a,b=set(u)^set(v);c,d=set(u)&set(v)
                if not fm.validate([T[j]for j in sorted(set(u)|set(v))]):return False
                assert not fm.Mark(T[a],T[b],T[c],T[d])%p
            return True
        return verifies
    def deduct(y,ij):
        for pt in bans.get(y,()):
            h=pairs(pt)
            if all(h(i)for i in ij):return True
        return False
    return deduct
def banorb(T0,O,trace=False):
    Y,A=T0.Y,T0.A
    deduct=geos(Y,A)
    out=[];ct=Counter()
    for i,o in enumerate(O):
        if o.d==1:
            y=tuple(map(int,o.y));typ=resid(A,y)
            if typ.startswith(('cir','line')):
                den=[]
                for ij,n in o.occurrences:
                    if deduct(y,ij):o.mult-=1;ct['forbid']+=1
                    else:den.append(ij)
                if trace and den:print(i,typ,[[sym(Y.rec[j])for j in ij]for ij in den])
        if o.mult:out.append(o)
    return ct,out
def demo(m,d):
    t=get(m);_,O=build(t);c,U=banorb(t,O,d)
    print(m,c,len(O),len(U),flush=True)

