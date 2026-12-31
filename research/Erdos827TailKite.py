"""Rank-2 old marked face in tail 18.87. All arithmetic exact, p=1000003.
All seeds selected by hand. No dependence on an external data table.
"""
from Erdos827TailOld import *
from Erdos827FourMotion import validate, make, labels, good, proj, checkrow, RR
from Erdos827Tail import eqtable
def masses(P,W):
    rel=eqtable(P)
    def at(t,r):return tuple(sorted(r if a==-1 else a for a in t))
    return [tuple(l.get(a,0) if a in W else int(rel[at(f,a)]==rel[at(g,a)])
                  for a in range(6)) for _,_,l,f,g in labels(W)]
def no_seventh(P,A):
    assert validate(A)
    assert all(RR(*(A[k] for k in f))==RR(*(A[k] for k in g))for f,g in P)
    inf=None
    rows={}
    for W in C(range(6),4):
        B=[A[i]for i in W]
        if not good(B):continue
        fs=make(B)
        top=checkrow(fs)
        inf=top if inf is None else [u.gcd(w)for u,w in zip(inf,top)]
        rows[W]=(fs,masses(P,W))
    assert inf and all(v0.degree()==0 for v0 in inf)
    W=(0,1,2,4)
    S=[ur([-proj(a),1])for a in A]
    failed=[]
    assert len(rows[W][0])==len(rows[W][1])==39
    for j,(f,m)in enumerate(zip(*rows[W])):
        H=ur([])
        for Q in sorted(set(rows)-{W},key=lambda q:len(set(q)&set(W))):
            gs,n=rows[Q]
            res=ur([1])
            for g in gs:
                v0=aspoly(f.resultant(g,1))
                res*=v0
                if not res:break
            if not res:continue
            for w,a0,z in zip(S,m,zip(*n)):
                if a0*sum(z):
                    res,r=divmod(res,w**(a0*sum(z)))
                    assert not r
            H=H.gcd(res)
            if not H.degree():break
        if H.degree()!=0:failed.append((j,H.degree(),str(H)[:60]))
    assert not failed,failed
    return len(rows)
def hints():
    return [(u-v*h,1,1517,[107835,375785,472595]),
            (2*u*v*h-u*v+u*h-v**2*h+v*h**2-2*v*h,14,375247,[36892,127250,761494])]
def check():
    if not __debug__:raise RuntimeError('requires assertions')
    J=TBase(18); E=tailcases(18)[87]
    P=frame0(FRQ[18])+E
    assert show(P)=='023:123 124:234 015:125 014:045 235:345'
    assert p==1000003
    print('18.87',show(P))
    labs=J.prove(E)
    assert labs[:3]==['divisor',0,'ort']
    tests=((0,37),(0,41),(1,33),(1,47),(0,31),(1,61))
    assert all(not J.ex[e] for e in E) and J.cutinfo(E,0,'ort')
    S=keyholes(J,E,0,'ort',tests)
    assert set(S)=={str(F)for F,*_ in hints()}
    for F,X,U,roots in hints():
        assert F.degrees()[0]==1 and len(factors(F))==1
        a,b=coefficients(F,0)
        V,H=37,41
        assert int(b(0,V,H,X,0))%p and int(F(U,V,H,X,0))%p==0
        raw=[direction(form(J.P,e),0,F)for e in E]
        A,B=[ideal(g)for g in raw]
        assert A and B and (A==B or A==-B)
        assert A.degrees()[3:]==(3,3)
        G=ur(int(q(0,V,H,X,0))for q in coefficients(A,4))
        assert G.degree()==3 and sorted(int(a)for a,n in G.roots())==roots
        print('old',F,'(u,v,h,x)',(U,V,H,X),'cubic',G)
        for Y in roots:
            C0=[tuple(int(g(U,V,H,X,Y))%p for g in Q)for Q in J.P]
            assert all(q[2]for q in C0)
            A0=[vec(q)for q in C0]
            assert all(not (int(form(C0,e))%p)for e in P)
            n0=no_seventh(P,A0)
            assert n0==10
            print('root',Y,'windows',n0,'all 39 seeds in 0124 rejected')
if __name__=='__main__':check()

