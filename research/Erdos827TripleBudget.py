"""Exact integer check for circumradius classes in the absence of marked quadruples."""
from itertools import combinations_with_replacement
from math import comb
from collections import Counter

if not __debug__:
    raise RuntimeError("Enable assertions")


def degrees():
    for d in combinations_with_replacement(range(6, -1, -1), 13):
        m, rem = divmod(sum(d), 3)
        if rem:
            continue
        q = sum(comb(x, 2) for x in d)
        if q > comb(m, 2) or any(q > comb(m, 2)-(x-3)*(m-x) for x in d):
            continue
        for j in range(1, 14):
            s, e = sum(d[:j]), comb(j, 2)
            if (2*s > 2*e+sum(min(2*x,j) for x in d[j:])
                    or s > m+e or 2*s > 3*m+e):
                break
        else:
            yield m, q, d


def test():
    M = [0]*27
    eleven = []
    for m, q, d in degrees():
        M[m] = max(q, M[m])
        if m == 11 and q >= 42:
            eleven.append((q,d))
    print("M(1)..M(26):", M[1:])
    assert max(sum(x>0 for x in d) for q,d in eleven) <= 11
    assert { (q,d) for q,d in eleven if q >= 44 } == {
        (45, (4,)*6+(3,)*3+(0,)*4)}
    print("m=11, q>=42:", sorted((''.join(map(str,d)),q) for q,d in eleven))
    # cap[r][c] is the most the remaining classes can contribute with
    # cost AT MOST r, no class costing more than c. One singleton costs 0.
    cap = [[0]*26 for _ in range(180)]
    for r in range(1,180):
        for c in range(1,26):
            cap[r][c] = cap[r][c-1]
            if c<=r:
                cap[r][c] = max(cap[r][c], M[c+1]+cap[r-c][c])
    raw, kept = Counter(), []
    def visit(left, largest, q, sizes):
        if q+cap[left][largest] < 1287:
            return
        if q >= 1287:
            raw[179-left] += 1
            for k in range(1,min(len(sizes),11)+1):
                a = sum(sizes[:k])
                rhs = (45-6*k)*(286-a)+6*(26*k-a)*(12-k)
                if 10*sum(M[m] for m in sizes[k:]) < rhs:
                    break
            else:
                kept.append(sizes)
        for c in range(min(left,largest),0,-1):
            visit(left-c,c,q+M[c+1],sizes+(c+1,))
    visit(179,25,0,())
    print("Part sizes passing 1287, by cost:", sorted(raw.items()))
    print("Passing the triple restrictions:", kept)
    assert kept == [(26,26,26,26,26,25,11,11,11)]
    assert 1287-5*M[26]-M[25] == 132
    assert sum(M[i] for i in kept[0])==1290
    print("Last row excluded by the pair argument in section 7.")


if __name__ == "__main__":
    test()
