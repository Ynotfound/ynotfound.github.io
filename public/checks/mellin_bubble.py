"""Equal-mass bubble with powers (2, 1). Python 3.9+, standard library.
All enclosure endpoints are fractions. Only the printed comparison uses floats.
"""
from fractions import Fraction as Q
from math import asinh, factorial, sqrt


def small(t, n):
    """n terms in the direct expansion. Valid for 0 <= t < 4."""
    t = Q(t)
    if not 0 <= t < 4 or n < 1:
        raise ValueError("direct expansion needs 0 <= t < 4 and n >= 1")
    term, acc = Q(1, 2), Q(0)
    for k in range(n):
        acc += term
        term *= -t * Q(k + 1, 2 * (2 * k + 3))
    return min(acc, acc + term), max(acc, acc + term)


def positive(t, n):
    """n terms after a change of variable. Valid for every finite t >= 0."""
    t = Q(t)
    if t < 0 or n < 1:
        raise ValueError("positive expansion needs t >= 0 and n >= 1")
    z = t / (4 + t)
    prefactor = 2 / (4 + t)
    partial = prefactor * sum(z**k / (2 * k + 1) for k in range(n))
    nxt = prefactor * z**n / (2 * n + 1)
    return partial + nxt, partial + nxt / (1 - z)


def target(t, bits=40):
    for n in range(1, 4097):
        lo, hi = positive(t, n)
        if (hi - lo) * 2**bits <= lo:
            return n, lo, hi
    raise ArithmeticError("increase the term budget")


if __name__ == "__main__":
    for k in range(13):
        beta = Q(factorial(k)**2, 2 * factorial(2 * k + 1))
        lo, hi = small(Q(1), k + 1)
        assert hi - lo == beta * Q(k + 1, 2 * (2 * k + 3))
    for t in map(Q, ["0", "1/4", "1", "3", "4", "12"]):
        n, lo, hi = target(t)
        if t < 4:
            a, b = small(t, 12)
            assert max(a, lo) <= min(b, hi)
        x = float(t)
        reference = 2 * asinh(sqrt(x) / 2) / sqrt(x * (4 + x)) if x else 0.5
        print(f"t={str(t):>3}  n={n:2}  midpoint={float((lo+hi)/2):.13f}"
              f"  reference={reference:.13f}")
    for t in map(Q, ["4", "12"]):
        try:
            small(t, 8)
        except ValueError:
            continue
        raise AssertionError("direct series guard failed")
    print("13 coefficient checks, 4 overlaps, 2 rejected direct-series requests")
