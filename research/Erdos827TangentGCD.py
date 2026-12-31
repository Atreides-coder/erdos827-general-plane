"""Exact projective intersection for the five windows on one tangent. Needs python-flint.
Each polynomial is stored in the chart (1,t), with its homogeneous degree tracked separately.
"""
from flint import fmpz_poly as R
from itertools import combinations as C
from math import lcm
from Erdos827InversionExample import P, unit, F
if not __debug__:
    raise RuntimeError("Assertions required")

def sub(x,y): return (x[0]-y[0],x[1]-y[1])
def dot(x,y):return x[0]*y[0]+x[1]*y[1]
def det(x,y):return x[0]*y[1]-x[1]*y[0]
def norm(x): return dot(x,x)

def test(points, W, T, U, e, center):
    scale=lcm(*(f.denominator for p in [points[i] for i in W]+[center] for f in p))
    def to_int(p):
        return tuple(int((a-b)*scale) for a,b in zip(p,points[e]))
    p={i:to_int(points[i]) for i in W}
    d=to_int(center)
    assert norm(d)>0 and all(norm(sub(p[i],d))!=norm(d) for i in W if i!=e)
    t=R([0,1]); n=(R([1]),t); Q=1+t*t; D=dot(n,d)
    def old(triple):
        i,j,k=triple
        a,b=sub(p[j],p[i]),sub(p[k],p[i])
        return norm(a)*norm(b)*norm(sub(b,a)),4*det(a,b)**2,0
    def new(pair):
        i,j=pair
        B=sub(p[j],p[i])
        def A(i): return norm(p[i])*Q+4*D*(D-dot(n,p[i]))
        if e in pair:
            a=i if j==e else j
            return norm(B)*A(a),4*det(p[a],n)**2,2
        L=2*D*det(B,n)-det(B,p[i])*Q
        return norm(B)*A(i)*A(j),4*L**2,4
    assert all(old(S)[0]==norm(d)*old(S)[1] for S in [T,U])
    allg=None; inf=10000
    for K in C(W,4):
        labels=list(C(K,2))
        anchors=list(C(K,3))
        assert len({F(*old(a)[:2]) for a in anchors})==4
        a0=R([1]); degree=0; cnt=0
        for A,B in list(C(labels,2))+[(a,b) for a in labels for b in anchors if b not in [T,U]]:
            Na,Da,da=new(A)
            Nb,Db,db=new(B) if len(B)==2 else old(B)
            H=Na*Db-Nb*Da
            deg=da+db
            if len(B)==3 and e not in A and set(A)|{e}==set(B):
                H,rem=divmod(H,D)
                assert not rem
                deg-=1
            assert H and H.degree()<=deg
            a0*=H; degree+=deg;cnt+=1
        allg=a0 if allg is None else allg.gcd(a0)
        inf=min(inf,degree-a0.degree())
        print(' ',K,'factors',cnt,'homogeneous degree',degree,'gcd degree incl infinity',allg.degree()+inf)
    print(" affine content-free gcd",allg//allg.content(),"infinity multiplicity",inf)
    assert inf==0 and allg.degree()-allg.gcd(allg.derivative()).degree() <= 1
    return allg.degree()+inf

def main():
    tests=[((0,1,2),(1,9,10),2,(1,0)),
           ((0,1,2),(0,3,4),0,unit(F(-1,3))),
           ((0,1,3),(0,2,4),0,unit(F(-1,2)))]
    for (T,U,e,v),expected in zip(tests,(1,2,0)):
        r=F(1) if T==(0,1,3) else F(1,2)
        center=tuple(a+b*r for a,b in zip(P[e],v))
        W=tuple(sorted(set(T)|set(U)))
        print('W',W,'e',e,'center',center)
        g=test(P,W,T,U,e,center)
        assert g==expected
        print('common homogeneous gcd degree',g)
if __name__=='__main__':main()
