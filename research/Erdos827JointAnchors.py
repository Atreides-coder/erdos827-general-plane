"""Two different radii, two different possible common vertices. Standard library only."""
from fractions import Fraction
from itertools import combinations


def sub(a, b):
    return (a[0] - b[0], a[1] - b[1])


def dot(a, b):
    return a[0] * b[0] + a[1] * b[1]


def norm(a):
    return dot(a, a)


def det(a, b):
    return a[0] * b[1] - a[1] * b[0]


def check_general_position(points):
    assert len(set(points)) == len(points)
    for a, b, c in combinations(points, 3):
        assert det(sub(b, a), sub(c, a))
    for o, a, b, c in combinations(points, 4):
        u, v, w = sub(a, o), sub(b, o), sub(c, o)
        assert norm(u) * det(v, w) + norm(v) * det(w, u) + norm(w) * det(u, v)


def radius2(a, b, c):
    u, v = sub(b, a), sub(c, a)
    return Fraction(norm(u) * norm(v) * norm(sub(u, v)), 4 * det(u, v)**2)


def good_count(points):
    return sum(len({radius2(*tri) for tri in combinations(window, 3)}) == 10
               for window in combinations(points, 5))


def recover(quad):
    a, b, c, d = quad
    u, v = sub(a, b), sub(d, c)
    den = 2 * det(u, v)
    # The circumcenter of 0, u, v
    t = (Fraction(norm(u)*v[1] - norm(v)*u[1], den),
         Fraction(norm(v)*u[0] - norm(u)*v[0], den))
    return norm(t), sub(b, (-t[0], -t[1])), sub(c, (-t[0], -t[1]))


def main():
    anchors = [(-8, -4), (-9, -3), (-8, 0), (-7, 7),
               (-32, -20), (10, -20), (23, 19), (-19, 23)]
    choices = [(0, 0), (-9, 3)]
    assert good_count(anchors) == 56
    for x in choices:
        points = [x] + anchors
        check_general_position(points)
        assert good_count(points) == 108
        for quad, value in ((anchors[:4], 25), (anchors[4:], 445)):
            r2, u, v = recover(quad)
            assert r2 == value == norm(sub(x, u)) == norm(sub(x, v))
            assert all(radius2(x, y, z) == r2 for y, z in zip(quad, quad[1:]))
            assert (u[0]+v[0], u[1]+v[1]) == choices[1]
        print(x, 'general position; 108/126 good; squared radii 25 and 445')
    print('anchors only: 56/56 good')


if __name__ == '__main__':
    main()
