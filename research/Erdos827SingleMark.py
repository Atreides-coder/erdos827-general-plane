"""The single simple marked facet case. D=0123, obs 01; point 4 from two comparisons."""
from Erdos827OrbitStrong import *
from random import Random
D=tuple(range(4))
Old=(mark(D,(0,1)),)
WIN=tuple(w for w in C(I,4)if w!=D)
P4=tuple((a,b,c,d,4)for a,b in permutations((0,1))for c,d in permutations((2,3)))
@cache
def solo_items():
    r=eqtable(Old,4)
    L={}
    for j,(ty,(d,b),w,x,y)in enumerate(flab(D)):
        if ty not in ('G','O'):continue
        X,Y=at(x,4),at(y,4)
        key=ecode((X,Y))
        if ty=='O':
            if any(r[at(x,l)]==r[y]for l in D if l not in X):continue
            key=ecode((X,r[Y]))
        if key not in L:L[key]=j
    return L
def goodold(E0):
    r=eqtable(E0,5)
    return all(len({r[t]for t in C(w,3)})==4 for w in WIN)
def action(x,pm):return ecode(tri(*(pm[j]for j in q))for q in x)
def orbit(E):
    eq=eqtable(E,5)
    allq=tuple(e for e in C(TT,2)if eq[e[0]]==eq[e[1]])
    return min(tuple(sorted(action(e,pm)for e in allq))for pm in P4)
@cache
def systems():
    L=solo_items()
    groups={}
    for a,b in C(L,2):
        E=Old+(a,b)
        if not goodold(E):continue
        if len(set(eqtable(E,5).values()))!=7:continue
        groups.setdefault(orbit(E),[]).append((L[a],L[b]))
    return list(groups.values())
def forced0(pair):
    return Old+tuple(ecode((at(x,4),at(y,4)))for j in pair for x,y in [flab(D)[j][-2:]])
def val0(A,q):return fm.RR(*(A[i]for i in q))
def chart0(seed):
    z=Random(2597+seed)
    o=tuple(z.randrange(2,p)for _ in range(3))+(0,)
    W=chart(bars[0])[0][:4]
    if any(not int(d(*o))%p for _,_,d in W):return
    A=[tuple(int(q(*o))*pow(int(d(*o)),-1,p)%p for q in (x,y))for x,y,d in W]
    if not fm.validate(A)or len(set(fm.RR(*t)for t in C(A,3)))!=3:return
    assert not fm.Mark(*A)%p
    return o,A,fm.make(A)
def removal(ij,A,F):
    a,b=ij
    f,g=F[a],F[b]
    x=flab(D)[a];y=flab(D)[b]
    d,e=x[1];u,v=y[1]
    if f.degrees()[1]!=d or g.degrees()[1]!=u:return
    r=aspoly(f.resultant(g,1))
    if r.degree()!=d*u-2*(d-e)*(u-v):return
    if x[0]==y[0]=='G':
        for i,j in permutations(D,2):
            if all(any(i in a and j in b for a,b in permutations(q[-2:]))for q in (x,y)):
                r,z=divmod(r,nmod_poly([-proj((A[i][0],A[j][1])),1],p))
                assert not z
    for i in D:
        n=x[2].get(i,0)*y[2].get(i,0)
        if n:
            r,z=divmod(r,nmod_poly([-proj(A[i]),1],p)**n)
            assert not z
    return r
def residue(ij,S,l):
    _,A,F=S
    def sub0(f):return aspoly(f.compose(R2.constant(l),sx))
    g=sub0(F[ij[0]]).gcd(sub0(F[ij[1]]))
    roots=sorted((int(a),r)for a,r in g.roots())
    if sum(r for a,r in roots)!=g.degree():return
    return [A+[((l+shear*t0)%p,t0)]for t0,r in roots]
def probe():
    print('labels',len(solo_items()),'pairs',sum(map(len,systems())),'systems',len(systems()))
    for j,B in enumerate(systems()):
        ij=B[0]
        E=forced0(ij)
        S=chart0(0)
        u=removal(ij,*S[1:])
        if u is None:print('drop',j);continue
        print(j,ij,len(B),[flab(D)[i][0]for i in ij],u.degree(),[str(q.degree())+'^'+str(n) for q,n in u.factor()[1]],['old'if not fm.validate(A)else str(len(set(val0(A,t)for t in TT)))for l,n in u.roots()for A in residue(ij,S,int(l))or []])
if __name__=='__main__':probe()
