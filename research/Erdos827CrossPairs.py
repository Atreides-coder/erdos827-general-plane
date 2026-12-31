"""No compact-support assumption. See Erdos827-移动五锚的全方向排除.md.
python-flint 0.9, with assertions on.
"""
from itertools import combinations as C
from Erdos827MovingLocus import one,rpair,check
from flint import fq_default_ctx
def verify(S,p):
    K=fq_default_ctx(p,4,'t')
    def red(x):return K(x.numerator)*K(x.denominator).inverse()
    def add(a,b):return a[0]+b[0],a[1]+b[1]
    def sub(a,b):return a[0]-b[0],a[1]-b[1]
    def norm(a):return a[0]**2+a[1]**2
    def det(a,b):return a[0]*b[1]-a[1]*b[0]
    def rad(a,b,c):
        u,v=sub(b,a),sub(c,a)
        return norm(u)*norm(v)*norm(sub(u,v))/(4*det(u,v)**2)
    def intersect(a,b):
        u,v=sub(b,a)
        L=u*u+v*v
        assert L and L!=1
        t=(1/L-1).sqrt()
        x,y=add(a,b)
        return ((x-v*t)/2,(y+u*t)/2),((x+v*t)/2,(y-u*t)/2)
    P=[tuple(red(a) for a in pt) for pt in S]
    R=[]
    for i,j in [(3,4),(4,3)]:
        for a in intersect(P[1],P[i]):
            for b in intersect(P[2],P[j]):
                for z in intersect(a,b):
                    assert rad(z,P[1],P[i])==rad(z,P[2],P[j])==K(1)/4
                    assert z not in P+R
                    R.append(z)
    assert len(R)==16
    good=[]; excluded=[]
    for A,B in C(R,2):
        # Same two old chords and same two circle centers force concyclicity.
        if R.index(A)//2==R.index(B)//2:
            excluded.append((R.index(A),R.index(B)))
            continue
        for t in C(P,3):
            X=(*t,A,B)
            if not all(det(sub(b,a),sub(c,a)) for a,b,c in C(X,3)):continue
            c=[rad(*y) for y in C(X,3)]
            if all(a!=b for a,b in C(c,2)):good.append(t);break
        else:raise AssertionError((R.index(A),R.index(B)))
    assert len(excluded)==8 and len(good)==112
    print(p,'roots',len(R),'concyclic pairs',len(excluded),'good extensions',len(good),
          'including via 012',sum(t==tuple(P[:3]) for t in good),'PASS')

if __name__=='__main__':
    for prime in (1000000009,998244353):
        for k in range(1,5):
            E=[(i,j) for i in [1,2] for j in [3,4] if k in [i,j]]
            print('permitted cross edges',E)
            check(one,[rpair],prime,E)
        verify(one,prime)
