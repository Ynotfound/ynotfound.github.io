"""Check the quadratic form in the two-dimensional banana threshold note.
Run with Python 3.8+ and the standard library. All arithmetic is integral.
"""
from itertools import permutations, product
from math import prod


def determinant(matrix):
    """Leibniz expansion, used only for matrices of size at most four."""
    n = len(matrix)
    total = 0
    for p in permutations(range(n)):
        inversions = sum(p[i] > p[j] for j in range(n) for i in range(j))
        total += (-1) ** inversions * prod(matrix[i][p[i]] for i in range(n))
    return total


def quadratic_form(masses):
    # Sum m_i m_j (y_i - y_j)^2 with the last coordinate fixed to zero.
    n = len(masses) - 1
    a = [[0] * n for _ in range(n)]
    for i in range(n):
        for j in range(i + 1, n + 1):
            w = masses[i] * masses[j]
            a[i][i] += w
            if j < n:
                a[j][j] += w
                a[i][j] -= w
                a[j][i] -= w
    return a


if __name__ == "__main__":
    count = 0
    for h in range(2, 6):
        for m in product((1, 2, 3), repeat=h):
            actual = determinant(quadratic_form(m))
            expected = sum(m) ** (h - 2) * prod(m)
            if actual != expected:
                raise ArithmeticError((m, actual, expected))
            count += 1
    print(f"{count} determinants agree")
    print("m = (1, 2, 3), det A =", determinant(quadratic_form((1, 2, 3))))
