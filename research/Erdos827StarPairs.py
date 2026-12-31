"""Independent check of the star-pair step on 13 labels. Pure integers."""
from collections import Counter
from itertools import combinations
from math import comb


def matchings(v):
    if not v:
        yield ()
        return
    for j in range(1,len(v)):
        for rest in matchings(v[1:j]+v[j+1:]):
            yield ((v[0],v[j]),)+rest


def stars(hub):
    for leaves in combinations([i for i in range(13) if i != hub],6):
        for pairs in matchings(leaves):
            yield tuple(frozenset((hub,*leaves)).difference(pair) for pair in pairs)


def check_pairs():
    ref = next(stars(0))
    assert ref == tuple(frozenset(range(7)).difference(pair)
                        for pair in ((1,2),(3,4),(5,6)))
    edges = list(map(frozenset,combinations(range(13),2)))
    hit = [e for e in edges if all(e & t for t in ref)]
    assert len(hit)==24
    # The stabilizer of ref acts transitively on its six leaves and
    # transitively on the other six labels outside its seven-set.
    for hub,limit in ((0,16),(1,11),(7,10)):
        count = 0
        hist = Counter()
        for other in stars(hub):
            count += 1
            if any(len(a & b)>=4 for a in ref for b in other):
                continue
            hist[sum(all(e & t for t in other) for e in hit)] += 1
        assert count==comb(12,6)*15 and max(hist)==limit
        print("Second hub",hub,"enumerated",count,"compatible",sum(hist.values()),
              "max jointly hitting pairs",max(hist))


def check_deletions():
    survivors = []
    for c in range(187,190):
        for w in range(7):
            loss = 184+w-c
            if loss<0:
                continue
            full = w-2*loss
            t = 3*w-2*loss
            lower = (6708-36*c+8*t)//2
            # f3 >= (t-5)/3. With t>=12 we have r3>=9.
            upper = 28 if t>=12 else 78
            if full>=1:
                upper=min(upper,24)
            if full>=2:
                upper=min(upper,16)
            if full>=4:
                upper=min(upper,14)
            if lower<=upper:
                survivors.append((c,w,full,t,lower,upper))
    assert survivors==[(189,5,5,15,12,14)]
    print("Before parity",survivors)
    for nu in range(1287//2+1):
        for D in range(15):
            slack=36*189-8*15-nu-6708+2*D
            assert 2*nu+2*slack<12
    print("After parity: none")


if __name__ == "__main__":
    check_pairs()
    check_deletions()
