"""Exact final arithmetic for the Erdos 827 nine point deletion lemma."""
from math import comb
from itertools import product
from functools import lru_cache

if not __debug__:
    raise RuntimeError("Use Python with assertions enabled")


@lru_cache(None)
def P(n):
    return max([0] + [
        min(4*comb(d, 2), comb(d, 2)+3*(9-d)) + 3*(d//3)+comb(d%3, 2)
        + d*(n-d) + P(n-d) for d in range(1, n+1)
    ])


def states(c, h, special):
    u = 9-c
    # (special, high degree, observer count, edge budget)
    types = [(1,0,2,7), (0,0,2,6), (0,0,1,7), (0,0,0,7), (0,1,1,7), (0,1,0,8)]
    for is_h, high, m, g in types:
        if is_h != special:
            continue
        for b in range((u-1)//2 + 1):
            for t in range(b+1):
                if t and b > 2-high:
                    continue
                edges = min(g, 7) if t else g
                loss = max(0, h-5) if special and b==2 else 0
                pair = int(t>0 and b==2)
                value = 4*m + 6*edges - 3*loss + 7*t - 4*pair
                yield m, b, 2*pair-(b-t), value


def bound(c,h):
    dp = {(0,0,0): 0}
    for i in range(9-c):
        nxt = {}
        for m,b,z,v in states(c,h,i<h):
            for (M,B,Z), score in dp.items():
                key = M+m, B+b, Z+z
                nxt[key] = max(nxt.get(key,-1), score+v)
        dp = nxt
    return max([0]+[score-max(0,Z)+3*c*(9-c)+6*P(c)
                    for (M,B,Z),score in dp.items() if M==B and M%2==0])


def main():
    for a,b,d in product(range(5),range(3),range(3)):
        if 2*a+3*b+4*d <= 8:
            q = a+2*b+3*d
            assert 4*(comb(q,2)-b-3*d) <= 6*q+b
    top=0
    print("stable P(c) max_4W then bounds by h in increasing order, '-' infeasible")
    for c in range(10):
        row=[bound(c,h) for h in range(10-c)]
        top=max(top,max(row))
        print(c,P(c),max(row),*[v or '-' for v in row])
    print('maximum', top, '<', 4*comb(9,5))
    assert top < 4*comb(9,5)


if __name__ == '__main__':
    main()
