"""Exact coefficient check for five consecutive vertices of an affine regular polygon.

For EVERY odd n >= 11, every nonsingular affine image of a regular n-gon
in general position has five consecutive vertices whose ten circumradii
are pairwise distinct. See Erdos827PlaneSymmetryObstructions.md for the
geometric reduction. This proof uses Python's standard library only.
"""
from collections import Counter
from itertools import combinations, product


# Polynomials in T are tuples of integer coefficients, lowest degree first.
def polynomial(coefficients):
    coefficients = list(coefficients)
    while coefficients and coefficients[-1] == 0:
        coefficients.pop()
    return tuple(coefficients)


def scale(p, integer):
    return polynomial(integer * c for c in p)


def add(p, q):
    coefficients = [0] * max(len(p),len(q))
    for i, c in enumerate(p):
        coefficients[i] += c
    for i, c in enumerate(q):
        coefficients[i] += c
    return polynomial(coefficients)


def multiply(p, q):
    if not p or not q:
        return ()
    coefficients = [0] * (len(p)+len(q)-1)
    for i, left in enumerate(p):
        for j, right in enumerate(q):
            coefficients[i+j] += left * right
    return polynomial(coefficients)


def powers(p, degree):
    result = [(1,)]
    for _ in range(degree):
        result.append(multiply(result[-1],p))
    return result


def cosine_polynomials():
    # C_j(2 cos α) = 2 cos(j α).
    t = (0,1)
    c = [(2,),t]
    for _ in range(2,10):
        c.append(add(multiply(t,c[-1]),scale(c[-2],-1)))
    return c


C = cosine_polynomials()
T = (0,1)
ORDER = ((0,1,2),(0,1,3),(0,1,4),(0,2,3),(0,2,4),
         (0,3,4),(2,3,4),(1,3,4),(1,2,4),(1,2,3))


def edge_coefficients(s):
    # Coefficients of W,U,V for 2T times the squared stretch.
    return (scale(T,2),
            multiply(T,add((2,),C[abs(2*s)])),
            scale(add(T,C[abs(2*s+1)]),2))


def triangle_coefficients(triangle):
    edges = [edge_coefficients(i+j-5) for i,j in combinations(triangle,2)]
    coefficients = {}
    for choices in product(range(3),repeat=3):
        monomial = tuple(sorted(choices))
        p = (1,)
        for edge,choice in zip(edges,choices):
            p = multiply(p,edge[choice])
        coefficients[monomial] = add(coefficients.get(monomial,()),p)
    return coefficients


def strictly_positive(p):
    # T = (191+200 z)/(100+100 z) takes z>0 onto 191/100 < T < 2.
    # Clear the positive denominator and check every resulting coefficient.
    degree = len(p)-1
    numerator = powers((191,200),degree)
    denominator = powers((100,100),degree)
    result = ()
    for i,c in enumerate(p):
        result = add(result,scale(multiply(numerator[i],denominator[degree-i]),c))
    return bool(result) and min(result) >= 0


def main():
    if not __debug__:
        raise RuntimeError("Use Python without -O to retain certificate assertions")
    counts = Counter()
    for lower,upper in zip(ORDER,ORDER[1:]):
        left,right = map(triangle_coefficients,(lower,upper))
        assert left.keys() == right.keys() and len(left) == 10
        positive = 0
        for m in left:
            difference = add(right[m],scale(left[m],-1))
            if difference:
                assert strictly_positive(difference), (lower,upper,m,difference)
                positive += 1
        assert positive
        counts["positive"] += positive
        counts["zero"] += 10-positive
    assert counts == {"positive":63,"zero":27}
    print("Nine strict adjacent radius comparisons; 63 positive coefficients and 27 zeros.")


if __name__ == "__main__":
    main()
