"""Certify a nonzero analytic obstruction to three Pasch circles meeting."""

from itertools import product

from flint import acb, arb, fmpq

from Erdos827TwelvePlaneSaturation import six_squared_magnitudes


PASCH_MISSING = ((0, 1), (2, 5), (3, 4))
RADIUS_SQUARED = arb(fmpq(495, 64))


def add(a, b):
    return a[0] + b[0], a[1] + b[1]


def scale(a, factor):
    return a[0] * factor, a[1] * factor


def difference(a, b):
    return add(a, scale(b, -1))


def squared(a):
    # Polynomial squared length, including for complex candidate centers.
    return a[0] ** 2 + a[1] ** 2


def determinant(a, b):
    return a[0] * b[1] - a[1] * b[0]


def circle_centers(a, b):
    dx, dy = difference(b, a)
    center = scale(add(a, b), arb(fmpq(1, 2)))
    discriminant = RADIUS_SQUARED / squared((dx, dy)) - arb(fmpq(1, 4))
    if discriminant.contains(0):
        raise ArithmeticError("The circle centers cannot be isolated at the reference point.")
    offset = scale((-dy, dx), acb(discriminant).sqrt())
    return add(center, offset), difference(center, offset)


def concurrence_value(a, b, c):
    ab, ac, bc = difference(b, a), difference(c, a), difference(c, b)
    return squared(ab) * squared(ac) * squared(bc) - 4 * RADIUS_SQUARED * determinant(ab, ac) ** 2


def main():
    positive = [x.sqrt() for x in six_squared_magnitudes()]
    by_pair = []
    for i, j in PASCH_MISSING:
        centers = []
        for si, sj in product((-1, 1), repeat=2):
            centers.extend(circle_centers((si * positive[i], si / positive[i]),
                                          (sj * positive[j], sj / positive[j])))
        by_pair.append(centers)

    separate = [concurrence_value(a, b, c) for a, b, c in product(*by_pair)]
    doubled = [concurrence_value(a, scale(a, -1), b)
               for i, centers in enumerate(by_pair) for a in centers
               for j, other in enumerate(by_pair) if i != j for b in other]
    for values, expected in [(separate, 512), (doubled, 384)]:
        if len(values) != expected or any(value.contains(0) for value in values):
            raise ArithmeticError("At least one required nonvanishing check failed.")
        print(f"All {expected} complex intervals exclude zero.")


if __name__ == "__main__":
    main()
