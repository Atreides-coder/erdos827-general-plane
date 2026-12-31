"""All-marked pentads without parallelograms or orthocentric quadruples.

Exact characteristic-zero verification. Requires python-flint 0.9.0 and Singular
with elim.lib. Run with --singular-input to inspect the 17 Gröbner computations.
"""

import subprocess
import sys
from itertools import combinations, permutations, product
from flint import fmpz_mpoly_ctx

if not __debug__:
    raise SystemExit("Enable assertions")

V = tuple(range(5))
EDGES = tuple(combinations(V, 2))
PERMS = tuple(permutations(V))
RING = fmpz_mpoly_ctx.get(("u", "v", "s", "t"))
u, v, s, t = RING.gens()
ZERO = RING.constant(0)


def relabel(pattern, perm):
    out = [None] * 5
    for i, (a, b) in enumerate(pattern):
        out[perm[i]] = tuple(sorted((perm[a], perm[b])))
    return tuple(out)


def possible(pattern):
    # A pair ij represents the triangle missing i and j.
    classes = {e: {e} for e in EDGES}
    for i, (c, d) in enumerate(pattern):
        union = classes[tuple(sorted((i, c)))] | classes[tuple(sorted((i, d)))]
        for e in union:
            classes[e] = union
    for edges in classes.values():
        if any(sum(i in e for e in edges) > 2 for i in V):
            return False
        if len(set().union(*edges)) <= len(edges):
            return False
    return True


def orbit_list():
    choices = [[e for e in EDGES if i not in e] for i in V]
    left = set(product(*choices))
    assert len(left) == 6**5
    survivors, count = [], 0
    while left:
        pattern = min(left)
        orbit = {relabel(pattern, p) for p in PERMS}
        assert orbit <= left
        left -= orbit
        if possible(pattern):
            survivors.append(pattern)
            count += len(orbit)
    assert (count, len(survivors)) == (1764, 18)
    return survivors


def normalize(pattern):
    for p in PERMS:
        y = relabel(pattern, p)
        if y[4] == (2, 3) and y[3] == (1, 4):
            return y
    return None


def equations(pattern, z, w, units, automatic):
    """z and w are separately scaled lists of coordinates and conjugates."""
    out = []
    for i, (c, d) in enumerate(pattern):
        a, b = sorted(set(V) - {i, c, d})

        def prod(j, x):
            return (x[j] - x[c]) * (x[j] - x[d])

        f = prod(a, z) * prod(b, w) - prod(a, w) * prod(b, z)
        assert bool(f) == (i not in automatic)
        if f:
            for g in units:
                assert g and g.total_degree() > 0
                while not f % g:
                    f = f // g
            out.append(f)
    assert len(out) == 3
    return out


def singular_program(patterns):
    z = (ZERO, 1 + u, 1 + v, u + s, v + t)
    w = (ZERO, v*s*t*(1 + u), u*s*t*(1 + v), v*t*(u + s), u*s*(v + t))
    units = [x[i] - x[j] for i, j in EDGES for x in (z, w)]
    units += [u, v, s, t, 1 + u, 1 + v, 1 - s, 1 - t, u + s, v + t, u - v]
    remove = [u, v, s, t, u-1, v-1, u-v, u+1, v+1, s-1, t-1, u+s, v+t, u-t, v-s]
    src = ['LIB "elim.lib"; ring R=0,(s,t,u,v),dp; option(redSB); option(redTail);',
           'ideal I; int before;']
    for i, pattern in enumerate(patterns):
        y = normalize(pattern)
        assert y is not None
        eqs = equations(y, z, w, units, {3, 4})
        src.append("I=" + ",".join(map(str, eqs)) + "; I=std(I); before=dim(I);")
        for g in remove:
            src.append(f"if(dim(I)>1){{I=sat(I,ideal({g})); I=std(I);}}")
        src.append(f'print("{i} "+string(before)+" "+string(dim(I)));')
    return "\n".join(src + ["quit;\n"])


def cyclic(pattern):
    assert normalize(pattern) is None
    assert pattern == tuple(tuple(sorted(((i+1) % 5, (i+2) % 5))) for i in V)
    h, n = 1 + u*s*t**2, (u + s)*(1 + t)
    z = (n, (1+v)*h, (u+s)*h, ZERO, (1+u)*h)
    w = (u*v*s*t*n, u*s*(1+v)*h, v*(u+s)*h, ZERO, v*s*(1+u)*h)
    units = [u, v, s, t, h, n, 1+u, 1+v, 1-s, u+s, 1+t, u-v, t*u*s-1, t*u-1]
    f, g, j = equations(pattern, z, w, units, {0, 1})
    M = v**2*t - s*t - s + 1
    L = v**2*t*(1+t-s*t) - s*t
    assert f in (L*u + M, -L*u - M)
    assert L - (1+t-s*t)*M == -(1+t)*(s-1)*(s*t-1)

    def substitute(poly):
        d = poly.degrees()[0]
        return sum(int(c) * (-M)**a * L**(d-a) * v**b * s**k * t**m
                   for (a, b, k, m), c in poly.terms())

    G, J = substitute(g), substitute(j)
    assert (G.total_degree(), J.total_degree()) == (12, 17)
    assert G.gcd(J) in (s*t-1, 1-s*t)


def main():
    patterns = orbit_list()
    cyclic(patterns[-1])
    src = singular_program(patterns[:-1])
    if sys.argv[1:] == ["--singular-input"]:
        print(src)
        return
    assert len(sys.argv) == 1
    results = subprocess.run(["Singular", "--no-rc", "-q"], input=src, text=True,
                             stdout=subprocess.PIPE, stderr=subprocess.STDOUT, check=True)
    rows = results.stdout.strip().splitlines()
    print("7776 assignments, 1764 after filtering, 18 orbits")
    print("orbit, dimension before/after saturation")
    print(results.stdout, end="")
    assert len(rows) == 17
    assert [tuple(map(int, r.split())) for r in rows] == [
        (i, 1 if i in {0, 1, 2, 7, 14, 15} else 2,
         -1 if i in {3, 6, 9, 10, 16} else 1) for i in range(17)]
    print("17: degrees 12,17 and gcd s*t-1")
    print("All 18 rank bounds verified in characteristic zero.")


if __name__ == "__main__":
    main()
