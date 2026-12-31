"""Exact small-core checks for the fixed-radius triangle graph, using SymPy."""

from collections import Counter
from itertools import combinations

from sympy import Matrix, QQ, sqrt


def edges_of(face):
    return tuple(combinations(sorted(face), 2))


def has_permitted_short_cycles(faces, adjacency):
    squares = set()
    for i, j in combinations(range(len(faces)), 2):
        common = adjacency[i] & adjacency[j]
        if j in adjacency[i] and common:
            return False
        if len(common) > 2:
            return False
        if len(common) == 2:
            squares.add(frozenset((i, j, *common)))
    if any(s & t for s, t in combinations(squares, 2)):
        return False
    for i, nbr in enumerate(adjacency):
        for j in nbr:
            for k in adjacency[j] - {i}:
                for l in adjacency[k] - {i, j}:
                    for m in (adjacency[l] & nbr) - {j, k}:
                        if not set.intersection(*(faces[t] for t in (i, j, k, l, m))):
                            return False
    return True


def geometric_obstruction(faces, point_count):
    """Every coordinate lies in the kernel of C_i+C_j-p_s-p_t=0."""
    rows = []
    for i, j in combinations(range(len(faces)), 2):
        base = faces[i] & faces[j]
        if len(base) == 2:
            row = [0] * (point_count + len(faces))
            row[point_count + i] = row[point_count + j] = 1
            for label in base:
                row[label] = -1
            rows.append(row)
    kernel = Matrix.hstack(*Matrix(rows).nullspace())
    positions = [tuple(kernel.row(i)) for i in range(point_count)]
    return "forced_coincidence" if len(set(positions)) < point_count else "unresolved"


def check_core(degree_three, boundary_size):
    """Grow one face along the first open edge; new labels follow encounter order."""
    face_count = degree_three + boundary_size
    cap = tuple(range(boundary_size))
    if cap:
        first = []
        uses = Counter(tuple(sorted((i, (i+1) % boundary_size))) for i in cap)
        known_labels = boundary_size
        max_labels = (face_count + boundary_size)//2 + 1
    else:
        first = [(0, 1, 2)]
        uses = Counter(edges_of(first[0]))
        known_labels = 3
        max_labels = face_count//2 + 2
    counts = Counter()

    def visit(faces, edge_counts, labels):
        open_edges = [edge for edge, n in edge_counts.items() if n == 1]
        if len(open_edges) > 3*(face_count-len(faces)):
            return
        if not open_edges:
            if len(faces) != face_count:
                return
            counts["closed"] += 1
            triples = [set(t) for t in faces]
            neighbors = [{j for j, u in enumerate(triples) if len(t & u) == 2}
                         for t in triples]
            degrees = Counter(map(len, neighbors))
            if degrees != Counter({3: degree_three, 2: boundary_size}):
                return
            reached, stack = {0}, [0]
            while stack:
                new = neighbors[stack.pop()] - reached
                reached.update(new)
                stack.extend(new)
            if len(reached) != face_count or not has_permitted_short_cycles(triples, neighbors):
                return
            counts["short_cycles_pass"] += 1
            reason = geometric_obstruction(triples, labels)
            counts[reason] += 1
            return
        base = min(open_edges)
        for k in range(min(labels+1, max_labels)):
            if k in base:
                continue
            new_face = tuple(sorted((*base, k)))
            if new_face in faces or new_face == cap:
                continue
            new_edges = edges_of(new_face)
            if any(edge_counts[e] == 2 for e in new_edges):
                continue
            next_counts = edge_counts.copy()
            next_counts.update(new_edges)
            visit(faces + [new_face], next_counts, max(labels, k+1))

    visit(first, uses, known_labels)
    print(f"a={degree_three}, b={boundary_size}: {dict(counts)}")
    return counts


def exact_example():
    """Eight points carry the whole unit-radius component."""
    field = QQ.algebraic_field(sqrt(91), sqrt(2419))
    rational = field.convert
    s = field.from_sympy(sqrt(91))/10
    t = field.from_sympy(sqrt(2419))/82
    h, g = rational(3)/10, rational(4)/5
    a, b = (s, h), (s, -h)
    c = (g/2-t, rational(1)/2+g*t)
    d = (g/2+t, rational(1)/2-g*t)
    f = (rational(0), rational(1))
    coefficients = [
        (0, 0, 0, 0, 0), (1, -1, 0, 0, 0), (1, -1, 0, 1, -1), (0, 0, 0, 1, -1),
        (1, 0, -1, 0, 0), (0, 1, 0, 1, 0), (1, 0, 1, 1, -1), (2, -1, 0, 1, 0),
    ]
    basis = (a, b, c, d, f)
    points = [tuple(sum((k*v[j] for k, v in zip(row, basis)), field.zero)
                    for j in (0, 1)) for row in coefficients]
    points.extend((rational(x), rational(y)) for x, y in
                  ((10, 9), (14, 5), (25, 32), (31, -9), (-7, 18)))
    return field, points


def verify_example():
    field, points = exact_example()
    ids = range(len(points))

    def sub(p, q):
        return p[0]-q[0], p[1]-q[1]

    def norm(p):
        return p[0]*p[0]+p[1]*p[1]

    def det(p, q):
        return p[0]*q[1]-p[1]*q[0]

    radii = {}
    for t in combinations(ids, 3):
        a, b, c = (points[i] for i in t)
        u, v = sub(a, c), sub(b, c)
        cross = det(u, v)
        assert cross, t
        radii[t] = norm(u)*norm(v)*norm(sub(u, v))/(4*cross**2)

    deficit, excess, good_four = 390, 0, 0
    for q in combinations(ids, 4):
        a, b, c, d = (points[i] for i in q)
        u, v, w = (sub(p, d) for p in (a, b, c))
        assert norm(u)*det(v, w)+norm(v)*det(w, u)+norm(w)*det(u, v), q
        multiplicities = Counter(radii[t] for t in combinations(q, 3))
        count = sum(n*(n-1)//2 for n in multiplicities.values())
        deficit -= count
        excess += max(count-1, 0)
        good_four += count == 0
        if count > 1:
            assert q == (0, 1, 2, 3) and count == 2
    assert (deficit, excess, good_four) == (369, 1, 695)

    triangles = [set(t) for t, r in radii.items() if r == field.one]
    adjacency = [{j for j, u in enumerate(triangles) if len(t & u) == 2} for t in triangles]
    assert Counter(map(len, adjacency)) == {2: 4, 3: 10}
    reached, stack = {0}, [0]
    while stack:
        new = adjacency[stack.pop()] - reached
        reached.update(new)
        stack.extend(new)
    assert len(reached) == len(triangles) == 14

    def rings(k):
        found = set()

        def extend(path):
            if len(path) == k:
                if path[0] in adjacency[path[-1]]:
                    found.add(frozenset(path))
                return
            for j in adjacency[path[-1]] - set(path):
                extend(path+[j])

        for i in reached:
            extend([i])
        return found

    assert not rings(3) and not rings(4)
    pentagons = list(rings(5))
    assert len(pentagons) == 2
    assert {frozenset(set.intersection(*(triangles[i] for i in ring)))
            for ring in pentagons} == {frozenset({5}), frozenset({7})}
    assert {frozenset(triangles[i]) for i in pentagons[0] & pentagons[1]} == {
        frozenset((4, 5, 7)), frozenset((5, 6, 7))}
    good = [q for q in combinations(ids, 5) if len({radii[t] for t in combinations(q, 3)}) == 10]
    assert len(good) == 1137 and sum(max(q) < 8 for q in good) == 6
    assert (0, 1, 2, 5, 7) in good
    print("13 points in general position; D0=369, E=1, G=695; good fives: 6/56 and 1137/1287")
    print("Unit component: 14 triangles, 19 edges, a=10, b=4; 0 squares, 2 pentagons")


if __name__ == "__main__":
    verify_example()
    counts = check_core(8, 3)
    assert tuple(counts[k] for k in ("closed", "short_cycles_pass", "forced_coincidence")) == (474, 6, 6)
