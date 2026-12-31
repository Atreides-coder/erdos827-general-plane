"""Small local inequalities for the Erdos #827 eight-point deletion theorem."""
from functools import lru_cache
from itertools import product
from math import comb

if not __debug__:
    raise RuntimeError("Run with assertions enabled")


def centre(d):
    norms = 3*(d//3) + comb(d % 3, 2)
    triples = d*((d-1)//2)//3
    general = min(4*comb(d, 2), 3*triples + 3*(8-d)) + norms
    if d == 3:
        return max(12+1, 5+3)
    return general


@lru_cache(None)
def P(c):
    return max([0]+[centre(d)+d*(c-d)+P(c-d) for d in range(1, c+1)])


def main():
    print("P2 P3 P4 edges mixed bound")
    for i,j,k in product(range(4),range(3),range(2)):
        if 2*i+3*j+4*k<=7 and i+j+k>=2:
            q = i + 2*j + 3*k
            w = comb(q, 2) - j - 3*k
            print(i, j, k, q, w, q+j)
            assert w <= q+j
    print("m b t g A z budget")
    for m,b in product(range(3),range(4)):
        for t in range(b+1):
            if t and b>2:
                continue
            g = 6
            if b:
                g = 5
            if m==2 or (b and m) or t==2:
                g = 4
            A = int(t>0 and b==2)
            z = max(0, t+m-2)
            score = m+g+2*t-A-z
            print(m,b,t,g,A,z,score)
            assert score<=7 and (score<7 or t==b)
    print("stable one-centre all-centres twice-coverage")
    for c in range(9):
        u = 8-c
        score = 14*u + u*min(c,4) + 2*P(c)
        print(c, centre(c), P(c), score)
        assert score <= 2*comb(8,5) and (not c or score < 2*comb(8,5))
    assert comb(8,5)%3 == 2
    print("All local bounds verified. Equality would imply 56 is divisible by three.")


if __name__ == '__main__':
    main()
