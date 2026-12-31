"""Integer degree bounds for classes with no two triangles sharing an edge."""
from math import comb


def candidates(left, degrees=()):
    n = 13 - len(degrees)
    cap = degrees[-1] if degrees else 6
    if left > cap*n:
        return
    if not n:
        if not left:
            yield degrees
        return
    for d in range(min(cap, left), -1, -1):
        yield from candidates(left-d, degrees+(d,))


def allowed(m, d, planar=False):
    for h in range(1, 14):
        edges = comb(h, 2)
        if planar and h >= 3:
            edges = min(edges, 3*h-6)
        if 2*sum(d[:h]) > 2*edges + sum(min(2*v, h) for v in d[h:]):
            return False
        if sum(d[:h]) > m+edges:
            return False
    return True


def bounds(max_size, planar=False):
    for m in range(1, max_size+1):
        data = [(sum(v*(v-4) for v in d), d)
                for d in candidates(3*m) if allowed(m, d, planar)]
        best = max(p for p, d in data)
        print(m, best, [d for p, d in data if p == best and p >= 0])
        yield best


if __name__ == "__main__":
    regular = list(bounds(14))
    assert regular == [-9,-16,-21,-24,-25,-24,-21,-24,-21,-16,-9,0,-1,6]
    print("Empty circumdisks")
    empty = list(bounds(11, True))
    assert max(empty) <= -9
