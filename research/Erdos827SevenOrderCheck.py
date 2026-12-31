"""Check the finite order obstruction for seven points in the positive hyperbola sector.

Assumptions on F: symmetric, strictly increasing in each coordinate, and for a<b<c<d
with F(i,a,d)=F(i,b,c), the difference F(t,a,d)-F(t,b,c) is strictly decreasing
for positive t. Triples with repetitions use the same algebraic expression.
"""
from itertools import combinations_with_replacement, product

N = 6
triples = list(combinations_with_replacement(range(N), 3))
index = {t: k for k, t in enumerate(triples)}
base_edges = [(k, l) for k, a in enumerate(triples) for l, b in enumerate(triples)
              if a != b and all(x <= y for x, y in zip(a, b))]

def marker(omitted, apex):
    a, b, c, d = (j for j in range(N) if j not in (omitted, apex))
    def compare(t):
        outer = index[tuple(sorted((t, a, d)))]
        inner = index[tuple(sorted((t, b, c)))]
        return outer, inner
    edges = []
    for t in range(N):
        if t == apex:
            continue
        outer, inner = compare(t)
        edges.append((inner, outer) if t < apex else (outer, inner))
    return compare(apex), edges

markers = {(m, i): marker(m, i) for m in range(N) for i in range(N) if m != i}

def consistent_on_six(f):
    if any(f[i] == m for m, i in enumerate(f)):
        return False
    parents = list(range(len(triples)))
    def root(k):
        while k != parents[k]:
            k = parents[k]
        return k
    edges = base_edges.copy()
    for m, i in enumerate(f):
        (u, v), extra_edges = markers[m, i]
        parents[root(u)] = root(v)
        edges.extend(extra_edges)
    outgoing = [set() for _ in triples]
    for u, v in edges:
        outgoing[root(u)].add(root(v))
    remaining = set(map(root, range(len(triples))))
    while remaining:
        sinks = {u for u in remaining if outgoing[u].isdisjoint(remaining)}
        if not sinks:
            return False
        remaining -= sinks
    return True

options = [[j for j in range(N) if j != i] for i in range(N)]
patterns = [f for f in product(*options) if consistent_on_six(f)]
assert len(patterns) == 47

# In row m, column j records the excluded apex of the five-set omitting m,j.
# Global choice of one witness per five-set makes the two entries (m,j),(j,m) equal.
domains = []
for m in range(7):
    keep = [j for j in range(7) if j != m]
    domains.append([{k: keep[f[pos]] for pos, k in enumerate(keep)} for f in patterns])

counts = [0] * 8
def compatible_selections(chosen):
    m = len(chosen)
    counts[m] += 1
    if m == 7:
        return
    for row in domains[m]:
        if all(row[j] == prior[m] for j, prior in enumerate(chosen)):
            compatible_selections(chosen + [row])

compatible_selections([])
print("consistent six-point patterns:", len(patterns))
print("compatible selections at depths 0..7:", counts)
assert sum(counts) == 3091 and counts[-1] == 0
