"""Integer checks for the rank-three sharp 64 lower bound.
Use Python >= 3.10 with assertions on. No external libraries.
"""
from itertools import combinations as C, combinations_with_replacement as Cwr
from math import comb
assert __debug__
def typ(p,m):
    n=2*p+m
    w=comb(p,2)
    A=[(i,r) for i in range(p+m) for r in range(1+(i<p))]
    def cnt(W):return len(W)-len({i for i,r in W})
    X=[W for W in C(A,5) if cnt(W)>0]
    M={D for D in C(A,4) if cnt(D)>0}
    pair5={D for W in X if cnt(W)==2 for D in C(W,4)}
    a=sum(cnt(W)==1 for W in X)
    c=len(X)-a
    j,j5=len(M),len(pair5)
    # Use actual triples to count pair + singleton and cross-cube contributions.
    K=sum(cnt(T)==1 for T in C(A,3))
    S=sum(cnt(T)==1 and sum(i>=p for i,r in T)==1 for T in C(A,3))
    B=sum(cnt(T)==0 and all(i<p for i,r in T) for T in C(A,3))
    assert (K,S,B)==(p*(n-2),p*m,8*comb(p,3))
    f4=4*(j+j5+11*w-3*a-16*c)+6*K*(n-5)**2+10*B
    h4=f4-4*j+K*(n-5)+S*(7 if n==5 else 10)+7*B
    print(p,m,j,j5,a,c,K,S,B,h4)
    return h4
print("p m j j5 a c pair triples / with singleton / cube / 4h")
nets={(p,m):typ(p,m) for p in range(1,6) for m in range(6-p) if 2*p+m>=5}
assert list(nets.values())==[9,20,14,0,56,28,76,310,472,1080,2760]
# For a fixed T, count up to three hyperbolas (pair in T).
# r_i = n_i - 5. All may charge a singleton even if only some actually do.
# In the single fully occupied case the payment comes from U*,E*,O.
checks=0
for k in range(4):
    for v in Cwr(range(6),k):
        s=sum(v)
        for orth in [0,1]:
            for cube in [0,1]:
                dmin=2*k+s-max(0,k-1)*orth+3*cube
                for d in range(dmin,11):
                    t=d-2
                    K4=6*(t*t-sum(z*z for z in v))+t-s
                    due4=7*cube+sum(7 if z==0 else 10 for z in v)
                    extra4=0
                    if k==1 and d==v[0]+2:
                        assert not cube and K4==0
                        extra4=10
                    elif k==2 and d==3:
                        assert v==(0,0) and orth and not cube
                        extra4=7
                    assert K4+extra4>=due4,(v,d,orth,cube)
                    if not orth and not cube and v in [(),(1,)]:
                        if k==0 and d!=2:
                            assert K4>=5
                        if k==1 and d!=3:
                            assert K4-due4>=9
                    checks+=1
print("local payments",checks)
assert 18*63<4*286 and 18*64-4*286==8
assert 4*11-2*10==24 and 4*26-4*10-4*7==36
assert {u for u,s in nets.items() if s<=8}=={(2,2)}
assert all((v-2)%4 for v in (1,3))
# parity in the support of (2,2)
A=range(6)
v=[T for T in C(A,3) if {0,1}<=set(T) or {2,3}<=set(T)]
odd={e for e in C(A,2) if sum(set(e)<=set(T) for T in v)%2}
assert odd=={(i,j) for i in range(4) for j in range(4,6)}
print("single H22 odd pairs",sorted(odd))
J=143
assert [s for s in range(J//3+1) if 0<=J-3*s<=2]==[47]
n3=47
n2=286-3*n3
n1=9*J-2*n2-3*n3
q=1287-n3-n2-n1
assert (q,n1,n2,n3)==(239,856,145,47)
assert 2*J+q==429+3*64//2
print("L >= 64; at 64, J, q,n1,n2,n3 =",J,q,n1,n2,n3)

