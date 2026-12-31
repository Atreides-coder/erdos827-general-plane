"""Exact integer checks for the low-multiplicity recovery bounds. No solver."""
from itertools import combinations, product
from math import comb
from functools import lru_cache


def incidence(n, doubles):
    singles = n-2*doubles
    choices = [(comb(i,2), comb(j,2), i*j, 2*i+j-2)
               for i,j in product(range(doubles+1),range(singles+1))
               if 2*i+j>=3]
    for a,b,c,t in choices:
        assert 4*(t-1) <= 4*a+b+2*c

    @lru_cache(None)
    def upper(h, dd, ss, ds):
        if not h:
            return 0
        return max([0]+[t+upper(h-1,dd-a,ss-b,ds-c)
                        for a,b,c,t in choices if a<=dd and b<=ss and c<=ds])
    return upper(n,comb(doubles,2),comb(singles,2),doubles*singles)


def check():
    # v,w,d as in (29), R=m-s-2E>=92, m<=95.
    allowed = [(v,w,d) for v,w,d in product(range(14),range(6),range(9))
               if 2*v+5*w+3*d<=26 and 2*v+3*w+d>=24]
    assert max(v+3*w+d for v,w,d in allowed)==13
    assert (95-92)//2==1
    print("q0 >= 24, possible budgets v,w,d",allowed)
    print("minimum incidence", (comb(12,4)-26-190+7)//8)
    assert (comb(12,4)-26-190+7)//8==35
    table=[incidence(12,i) for i in range(7)]
    print("H bounds by number of double fibres",table)
    assert table==[22,23,24,25,26,26,26]
    # Verify the 7-point old block incidence and every triple extension.
    V=set(range(1,8))
    lines=[set(t) for t in combinations(V,3) if t[0]^t[1]^t[2]==0]
    marks=[V-t for t in lines]
    assert len(marks)==7
    assert all(len(a&b)==2 for a,b in combinations(marks,2))
    assert all(sum(a<=set(t) for a in marks)==1 for t in combinations(V,5))
    assert comb(7,4)-7-4*4==12
    assert 2*12 > 13+2*3+1+2
    assert all(sum(set(t)<=m for m in marks)==2 for t in combinations(V,2))
    for m in marks:
        cuts=[m&other for other in marks if m!=other]
        assert len({frozenset(x) for x in cuts})==6
        assert all(len(a|b|c)<6 for a,b,c in combinations(cuts,3))
    print("two exceptional extensions need >=24, can cover <=22")


def code_and_marks():
    assert 26+110+5*8+4*23+6*10==328<comb(11,4)
    assert all(t*(9-t)<=4*t+6 for t in range(10))
    assert 26+22+4*5<comb(8,4)
    assert max(incidence(7,i) for i in range(4))==9
    # All unordered multisets of six characters on the elementary abelian group.
    from itertools import combinations_with_replacement
    for rank in (3,4):
        total=0
        for chars in combinations_with_replacement(range(1<<rank),6):
            if any(sum((x&y).bit_count()%2 for y in chars)<3 for x in range(1,1<<rank)):
                continue
            total+=1
            assert rank==3 and 0 not in chars and len(set(chars))==6
            dependent=0
            for a,b,c in combinations(chars,3):
                rows={tuple((x&y).bit_count()%2 for y in (a,b,c)) for x in range(8)}
                if len(rows)<8:
                    dependent+=1
                    assert a^b^c==0
            assert dependent==4
        assert total=={3:7,4:0}[rank]
        print("rank, surviving multisets",rank,total)
    counts=[7,6*(9+3),6*3//2+comb(6,2)*3,4*7,comb(6,4)]
    print("marks by external support size",counts,sum(counts))
    assert sum(counts)==176 and 4*sum(counts)+26<734
    joint=max(7+6*9+(18-2*b)+b+45+28+15 for b in range(10))
    assert joint==167
    print("combined bound",joint)


if __name__=="__main__":
    check()
    code_and_marks()
