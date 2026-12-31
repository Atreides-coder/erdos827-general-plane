"""Exact obstruction to rank-six density descent, and its midpoint budget.

Run with Python 3 and SymPy. Graph vertices are triangles, not original points.
"""
from collections import Counter
from fractions import Fraction
from itertools import combinations

from sympy import Matrix


def add(*points):
    return tuple(map(sum, zip(*points)))


def sub(p, q):
    return p[0]-q[0], p[1]-q[1]


def norm(p):
    return p[0]**2+p[1]**2


def det(p, q):
    return p[0]*q[1]-p[1]*q[0]


def unit(t):
    return Fraction(1-t*t, 1+t*t), Fraction(2*t, 1+t*t)


def unit_faces():
    a, b, c, d, e, f = (unit(t) for t in (2, 3, 7, 16, 29, 41))
    s = add(a, b, c, d, e, f)
    points = [a, b, c, add(a,b,d), add(a,c,e), add(b,c,f),
              add(a,d,e), add(b,d,f), add(c,e,f),
              sub(s,a), sub(s,b), sub(s,c), (Fraction(10), Fraction(9))]
    radii = {}
    for tri in combinations(range(13), 3):
        x, y, z = (points[i] for i in tri)
        u, v = sub(x, z), sub(y, z)
        assert det(u, v), tri
        radii[tri] = norm(u)*norm(v)*norm(sub(u,v))/(4*det(u,v)**2)
    total = excess = internal = 0
    for quad in combinations(range(13), 4):
        x, y, z, origin = (points[i] for i in quad)
        u, v, w = (sub(p, origin) for p in (x,y,z))
        assert norm(u)*det(v,w)+norm(v)*det(w,u)+norm(w)*det(u,v), quad
        count = Counter(radii[tri] for tri in combinations(quad, 3))
        hits = sum(n*(n-1)//2 for n in count.values())
        total += hits
        internal += hits if max(quad)<12 else 0
        excess += max(0, hits-1)
    assert (excess, 390-total, internal) == (15, 330, 60)
    return [frozenset(t) for t, radius in radii.items() if radius == 1]


def neighbors(faces):
    return [{j for j, u in enumerate(faces) if len(t & u) == 2} for t in faces]


def connected(adj):
    reached, stack = {0}, [0]
    while stack:
        new = adj[stack.pop()] - reached
        reached.update(new)
        stack.extend(new)
    return len(reached) == len(adj)


def maximal_edges(adj):
    # Count the edges of every induced subgraph by deleting its least vertex.
    masks = [sum(1 << j for j in row) for row in adj]
    counts = bytearray(1 << len(adj))
    maxima = [0]*(len(adj)+1)
    for mask in range(1, len(counts)):
        bit = mask & -mask
        rest = mask ^ bit
        size = mask.bit_count()
        counts[mask] = counts[rest] + (rest & masks[bit.bit_length()-1]).bit_count()
        maxima[size] = max(maxima[size], counts[mask])
    return maxima


def midpoint_classes(faces):
    rows = []
    for i, j in combinations(range(len(faces)), 2):
        base = faces[i] & faces[j]
        if len(base) == 2:
            row = [0]*(12+len(faces))
            for u in base:
                row[u] = 1
            row[12+i] = row[12+j] = -1
            rows.append(row)
    kernel = Matrix.hstack(*Matrix(rows).nullspace())
    assert len(rows) == 23 and kernel.cols == 7
    classes = {}
    for i, j in combinations(range(12), 2):
        classes.setdefault(tuple(kernel.row(i)+kernel.row(j)), set()).add((i,j))
    return [pairs for pairs in classes.values() if len(pairs)>1]


if __name__ == "__main__":
    faces = unit_faces()
    adj = neighbors(faces)
    assert len(faces) == 20 and connected(adj) and all(len(n)==3 for n in adj)
    maxima = maximal_edges(adj)
    assert all(maxima[k] < k+5 for k in range(1,15))
    print("Maximum induced edges for 1 through 14 triangles:", maxima[1:15])
    removed = {frozenset(t) for t in [(0,1,3), (0,1,2), (0,2,4)]}
    patch = [t for t in faces if t not in removed]
    adj = neighbors(patch)
    assert connected(adj) and Counter(map(len,adj)) == {3:12, 2:5}
    assert midpoint_classes(patch) == [{(0,9),(1,10),(2,11),(3,8),(4,7),(5,6)}]
    print("Rank-seven patch: 17 faces, 23 edges; 6 midpoint pairs forced by the linear kernel.")
    print("General position verified. E=15, D0=330; the first 12 points carry 60 witnesses.")
