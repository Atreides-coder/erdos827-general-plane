"""All fees in eighths of a unit. No nonstandard dependencies."""
from itertools import combinations_with_replacement as combos, combinations as choose, product
from math import comb
assert __debug__
def ell(t):return 12*t*t+5*t
def weight(p,m):return {(2,1):14,(2,2):24}.get((p,m),8)
def check_curve(p,m):
    V=[(i,j)for i in range(p+m)for j in range(1+(i<p))]
    n=len(V)
    def pairs(T):return len(T)-len({v for v,t in T})
    w=comb(p,2)
    a=sum(pairs(W)==1 for W in choose(V,5))
    Z=[W for W in choose(V,5)if pairs(W)==2]
    c=len(Z)
    J5={D for W in Z for D in choose(W,4)}
    Tpair=[T for T in choose(V,3) if pairs(T)==1]
    U=[T for T in Tpair if any(v>=p for v,l in T)]
    cubes=[T for T in choose(V,3) if pairs(T)==0 and all(v<p for v,l in T)]
    assert (len(U),len(cubes))==(p*m,8*comb(p,3))
    for T in Tpair:
        avail=sum(tuple(sorted(T+(v,)))not in J5 for v in V if v not in T)
        assert avail==(m-1 if T in U else 0)
    h=8*(12*w-3*a-18*c)+4*len(J5)+len(Tpair)*ell(n-5)+len(U)*weight(p,m)+40*len(cubes)
    assert h>=0 or ((p,m)==(2,2) and h==-20)
    print(p,m,len(J5),a,c,len(Tpair),len(U),len(cubes),h)
print('p m J5 a c used single cube 8h')
types=[(p,m)for p in range(1,6)for m in range(6-p)if 2*p+m>=5]
for v in types:check_curve(*v)
# k=0,1,2,3 hyperbolas using T. single=1 means that its third point has no partner.
slots=[(2*p+m-5,weight(p,m)*single, (m-1)*single, int((p,m)==(1,3))) for p,m in types
       for single in range(2) if (m if single else p-1)>0]
slots=sorted(set(slots))
tested=0
max_gap=-100
for k in range(4):
 for qs in combos(slots,k):
    for ort,cube,zero in product(range(2),repeat=3):
        # ort is a possible orthocentric extension. A cube is formed by one from each of three pairs.
        if zero and (cube or ort):continue
        # Every used curve gives t_i+2 extensions. Only an orthocentric extension can overlap.
        occupied=sum(t+2 for t,w,m,h in qs)-max(0,k-1)*ort+3*cube
        # With ort present we allow the largest possible overlap. Extra free faces only enlarge the choices.
        for d in range(max(occupied,0),11):
            if not zero and d==0:continue
            free=d-occupied
            # upper bound on payable faces. Use a safe relaxation when two or three curves meet
            hcount=sum(m*h for t,w,m,h in qs)
            ncount=sum(m*(1-h)for t,w,m,h in qs)
            cash=ell(d-2)-sum(ell(t)+w for t,w,m,h in qs)-40*cube+48*ort+24*(zero or cube or ort)
            # T has no partner unless an occupied extension (extra charge for a singleton)
            # or a free face allows it.
            # e: a free face charged by a passive outer triple, z: an H13 outer charge
            # r: internal triples charged via H13, s: via another H
            # b: missed internal triples
            for e in range(free*zero+1):
             for z in range(min(d-e,hcount)*zero+1):
              for r in range(min((d-e-z)//2, hcount-z)+1):
               for s in range(min((d-e-z)//2-r,ncount)+1):
                for b in range((d-e-z)//2-r-s+1):
                    if e+z+2*(r+s+b)>d-3*cube:continue
                    # k<=1: a paid internal pair has a face off that curve
                    if k<=1 and e+r+s+b>free:continue
                    if k<=1 and e+2*(b+r+s)+z>free+hcount+ncount:continue
                    if 2*b==d and not zero:continue
                    available=cash
                    if k==1 and not zero and not cube and not ort and qs[0][1] and free==b:
                        # All free faces are passive on T, so a repeated comparison on H is necessary.
                        available+=24
                    need=12*(e+s+b)+4*z+8*r
                    tested+=1
                    max_gap=max(max_gap,need-available)
                    assert available>=need,(qs,ort,cube,zero,d,free,e,z,r,s,b,available,need)
print('local allocations checked',tested,'largest deficit in eighths',max_gap)
assert 77*74<16*358-8 # 77 L >= 5720
assert 77*74 < 5720 <= 77*75
print('77 L >= 5720, hence L >= 75')

