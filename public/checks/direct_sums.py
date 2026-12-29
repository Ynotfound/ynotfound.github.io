"""Exact checks for the oblique projection in Direct sums through projections."""
from fractions import Fraction as F
from itertools import product


def add(x, y):
    return x[0] + y[0], x[1] + y[1]


def scale(a, x):
    return a*x[0], a*x[1]


def det(x, y):
    return x[0]*y[1] - x[1]*y[0]


def sq(x):
    return x[0]**2 + x[1]**2


def check(d):
    u, w = (1, 0), (1, d)
    zero = (0, 0)

    def p(x):
        return x[0] - x[1]/d, 0

    def q(x):
        return add(x, scale(-1, p(x)))

    assert p(u) == u and p(w) == zero
    bound = 1 + 1/d**2
    witness = (d, -1)
    assert sq(p(witness)) == bound * sq(witness)
    count = 0
    for x in product(range(-4, 5), repeat=2):
        a, b = det(x, w)/det(u, w), det(u, x)/det(u, w)
        assert add(scale(a, u), scale(b, w)) == x
        assert p(x) == scale(a, u) and q(x) == scale(b, w)
        assert p(p(x)) == p(x) and q(q(x)) == q(x)
        assert p(q(x)) == q(p(x)) == zero
        assert sq(p(x)) <= bound * sq(x)
        count += 1
    if d == F(1, 1000):
        assert p((1, 0)) == (1, 0) and p((1, F(1, 500))) == (-1, 0)
    return count


if __name__ == "__main__":
    slopes = [F(2), F(1), F(1, 7), F(1, 1000)]
    n = sum(check(d) for d in slopes)
    u, v, w = (1, 0), (0, 1), (1, 1)
    assert det(u, v) and det(u, w) and det(v, w)
    assert add(add(u, v), scale(-1, w)) == (0, 0)
    print(f"{len(slopes)} slopes, {n} vectors, {len(slopes)} sharp witnesses")
    print("signal reversal and three-line ambiguity verified")
