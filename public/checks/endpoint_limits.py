"""Polynomial integrals and endpoint concentration, using exact rationals."""
from fractions import Fraction as Q
from math import comb, factorial, prod


def mass(n, a, b):
    return Q(factorial(b) * n**a, prod(n+j for j in range(1, b+2)))


def expanded(n, a, b, r):
    return n**a * sum((-1)**k * comb(b, k) * r**(n+k+1) / (n+k+1)
                      for k in range(b+1))


def run():
    totals = strips = 0
    for b in (1, 2, 3, 5):
        for a in (b, b+1, b+2):
            for n in (1, 2, 7, 16, 32, 128):
                assert expanded(n, a, b, Q(1)) == mass(n, a, b)
                totals += 1
    for n in (8, 16, 32, 128):
        for c in (1, 5):
            r = 1 - Q(c, n)
            whole = mass(n, 2, 1)
            end = whole - expanded(n, 2, 1, r)
            assert 0 < end < whole
            assert end/whole == 1 - r**(n+1) * (1 + (n+1)*(1-r))
            strips += 1
    n = 128
    grid = [Q(j, 8) for j in range(9)]
    weights = [Q(1, 16)] + [Q(1, 8)] * 7 + [Q(1, 16)]
    assert sum(weights) == 1
    value = sum(w * n**2 * x**n * (1-x) for w, x in zip(weights, grid))
    assert 0 < value <= n**2 * Q(7, 8)**n < Q(1, 1000)
    assert mass(n, 2, 1) > Q(97, 100)
    print(f"{totals} full integrals, {strips} strip checks")
    print("fixed grid below 1/1000, integral above 97/100")


if __name__ == "__main__":
    run()
