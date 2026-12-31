"""No extension of either remaining seven-point pattern. Run with python-flint, assertions enabled."""
from Erdos827RingCross import *
import Erdos827FourMotion as fm
from Erdos827TailRingCap import certificate
from itertools import product
base=set(tuple(map(int,t))for t in '012 015 026 045 123 234 345 356'.split())
def structure():
    left=[w for w in C(range(7),5)if len(base&set(C(w,3)))<2]
    assert tuple(left)==WINDOWS
    res={(5,5),(10,25),(21,21),(25,10)}
    for a0,b0 in ((5,5),(10,25)):
        for k in (1,-1):
            for s0 in (0,3):
                perm0=lambda r: (k*(r-1)+1+s0)%6 if r!=6 else r
                tr=lambda t:tuple(sorted(map(perm0,t)))
                assert set(map(tr,base))==base
                e0,e1=[tuple(sorted(map(tr,e)))for e in (all0[a0],all1[b0])]
                if e0 not in all0:e0,e1=e1,e0
                res.discard((all0.index(e0),all1.index(e1)))
    assert not res
def proof(i,j,deg,ell,g0):
    print('testing',names(all0[i]),names(all1[j]))
    H=clean(build(form0(*all0[i])))
    z=split(H,3)
    v=z[0]
    for h in z:v=v.gcd(h)
    assert v.is_one() and len(z)==deg+1
    values=(7,11,19)
    k=[int(t(*values,0,0,0))for t in z]
    t=nmod_poly([0,1],ell)
    G=nmod_poly(k,ell)
    assert G.degree()==deg
    m=t
    for u in range(1,deg+1):
        m=(m**ell)%G
        if u in ({7,2} if deg==14 else {4}): assert (m-t).gcd(G).degree()==0
    assert m==t
    print('content',v,'degree',deg,'irreducible at',values,'mod',ell,G)
    G=nmod_poly(k,p)
    assert G.degree()==deg and not G(g0) and G.derivative()(g0)
    z0=(*values,g0,0,0)
    def val(q):return int(q(*z0))%p
    def inv(t):return pow(t,-1,p)
    assert all(val(z1)for z1 in (a,b,r,g,A,B,D,E,*forbid))
    def quad(W,T,J):
        pol=nmod_poly([val(J),-val(W)*val(T)%p,val(T)],p)
        root=[int(t0) for t0,m in pol.roots()if m==1 and t0]
        assert len(root)==2
        return sorted(root)
    roots=quad(A,D,a*r*g*A),quad(B,E,b*r*g*B)
    pairs=[]
    for c0,f0 in product(*roots):
        z0=(*values,g0,c0,f0)
        if not val(form0(*all0[i])):pairs.append(z0)
    assert len(pairs)==1
    z0=pairs[0]
    assert not val(form0(*all1[j]))
    print('two split quadratics', roots,'unique compatible lift residue', z0)
    pts=[(val(t),val(u)*inv(val(L))%p)for t,u in zip(P,Q)]
    assert fm.validate(pts)
    print('points',pts)
    groups=[base,set(all0[i]),set(all1[j])]
    def group(t):
        z=tuple(sorted(t))
        return next((q for q,h in enumerate(groups)if z in h),z)
    R={t:fm.RR(*(pts[j] for j in t)) for t in C(range(7),3)}
    assert all((group(t)==group(u))==(R[t]==R[u]) for t,u in C(R,2))
    W=(2,3,4,6)
    assert len({R[t]for t in C(W,3)})==4
    left=certificate(pts,W,group)
    print('extra degree',sum(H.degree()for j,H in left))
    assert len(left)==1 and left[0][1]==nmod_poly([1728,1],p)
    print('one extension, already attained by point 0')
if __name__=='__main__':
    if not __debug__:raise RuntimeError('assertions required')
    structure()
    proof(5,5,14,31,950209)
    proof(10,25,8,173,991078)
    print('BOTH COMPLETE')
