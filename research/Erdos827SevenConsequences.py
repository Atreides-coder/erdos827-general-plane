"""Exact integer consequences of Erdos827SevenLinks.cpp. No packages needed."""
from itertools import combinations_with_replacement
from math import comb
from fractions import Fraction

def lower(a, b, lo, c):
    # a is the coefficient of J in a*J+q0.
    assert a in (2,4)
    return Fraction(1716*lo+7*504*16*b*c, 7*504*10**10)

def seven():
    assert lower(2,499505637,4321411473584,190) > 362
    assert lower(4,13702592,14369793236340,187) > 703
    assert lower(4,55334313,14030087124096,187) > 698
    # Under the cap 13, B+C <=549 implies C<=189.
    for c in [187,188,189]:
        t=3*c-549
        minimum=6708-36*c+8*t
        f3=(t-5+2)//3
        assert f3>=2
        maximum=156-11*(10 if f3>=5 else 9)
        assert minimum>maximum
        print("C, min t, required 2D*, upper 2D*", c,t,minimum,maximum)
    for m in range(96):
        for s in range((286-3*m)%2,287-3*m,2):
            for E in range(9):
                if 2*429+3*(m-s)-6*E<1100:
                    continue
                assert m-s>=82+2*E and E<=6 and s<=10
                for w in range(m+1):
                    # C >=187; C <=143+(m-s)/2+w-E.
                    if 286+m-s+2*w-2*E<374:
                        continue
                    u=(704-572+3*w+2*s+4*E+1)//2
                    assert u>=66
                    if m==82:
                        assert s==E==0 and w>=3 and u>=71
    print("Triple classes >=82, paths >=66. At 82: >=71 paths.")

def many_classes():
    for m in (17,18,19):
        p=(286-m)//2
        total=3*m//2
        if 3*m-2*total==1:
            total-=1
        maxpair=comb(m-3,2)+3
        if m==19:
            assert 4*p+maxpair+2*m < 699  # split 16+3, four-cycle charge <=2
            maxpair=comb(15,2)+comb(4,2)
        assert 2*(4*p+maxpair+total)+3*m < 2*699

def single(m):
    p=(286-m)//2
    M=comb(m,2)
    count=[0]*5
    for n in range(4,14):
        # d_i <= n-1. Also 4p+M+2m-Z >=699 and Z >= (m-d_i)(d_i-6).
        allowed=[v for v in range(1,n) if (m-v)*(v-6)<=4*p+M+2*m-699]
        for seq in combinations_with_replacement(allowed,n):
            if sum(seq)!=3*m:
                continue
            count[0]+=1
            d=seq[::-1]
            A=sum(comb(i,2) for i in d)
            if 4*p+A+m<699:
                continue
            count[1]+=1
            if any(sum(d[:h])>h*(h-1)+sum(min(v,h) for v in d[h:])
                   for h in range(1,n+1)):
                continue
            count[2]+=1
            floor=0
            for h in range(1,n+1):
                inside=sum(d[:h])-sum(d[h:])
                doubled=sum(max(0,2*i-n+1) for i in d[:h])
                floor=max(floor,max(doubled,inside)-comb(h,2))
            min_z=max([0]+[(m-v)*(v-6) for v in d])
            for lam in range(floor,3*m//2+1):
                if (3*m-2*lam) in (1,2) or M+lam-A<min_z:
                    continue
                count[3]+=1
                if 4*p+A+2*lam-max(0,2*lam-m,4*lam-3*m+d.count(1))<699:
                    continue
                count[4]+=1
                raise ArithmeticError((m,d,lam))
    print("Single class",m,"successive counts",count)

if __name__=="__main__":
    seven()
    many_classes()
    for m in [17,18]:
        single(m)
