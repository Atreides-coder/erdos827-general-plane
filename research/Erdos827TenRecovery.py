"""Integer certificate for the ten-point deletion lemma for Erdos #827."""
from functools import lru_cache
from itertools import product
from math import comb

if not __debug__:
    raise RuntimeError("Use Python with assertions enabled")


def choose2(n):
    return comb(n, 2)


def norm_pairs(n):
    q, r = divmod(n, 3)
    return 3*q + choose2(r)


def one_centre(n):
    return min(4*choose2(n), choose2(n) + 3*(10-n)) + norm_pairs(n)


@lru_cache(None)
def many_centres(n):
    if n == 0:
        return 0
    return max(one_centre(j) + j*(n-j) + many_centres(n-j) for j in range(1, n+1))


def main():
    links = 0
    for a, b, c in product(range(5), range(4), range(3)):
        if 2*a+3*b+4*c > 9:
            continue
        links += 1
        q = a+2*b+3*c
        assert choose2(q)-b-3*c <= 2*q
    print('link size multisets', links)
    # For a quadratic, non-stable target the partition allows at
    # most one triple class and the cocyclic matching has size <= 2.
    assert 2 + max(a+3*b for a in range(5) for b in range(2) if 2*a+3*b<=9)==8
    print('stable  internal_pairs  other_terms  coverage')
    limit = 0
    for c in range(11):
        u = 10-c
        z = max(16*u+2*v+c*u+min(12*u, 6*u-6*v+12*c) for v in range(u+1))
        total = z + 2*many_centres(c)
        limit = max(limit, total)
        print(c, many_centres(c), z, total)
    assert limit == 250 < comb(10, 5)
    print('maximum',limit,'<',comb(10, 5))

if __name__ == '__main__':
    main()
