"""Independent rational checks of Haar matrix units and weighted cutoffs."""

from math import comb, factorial, prod
from itertools import product
from fractions import Fraction as F


def joint(counts):
    # Stick-breaking on the simplex, using independent Beta(1,h) factors.
    if len(counts) == 1:
        return F(1)
    x, *other = counts
    h = len(other)
    m = h - 1 + sum(other)
    beta = sum((-1) ** k * F(comb(m, k), x + k + 1) for k in range(m + 1))
    return h * beta * joint(other)


def exponents(s, d):
    return tuple(s.count(i) for i in range(d))


def tensor():
    count = 0
    for d, k in [(2, 5), (3, 3), (4, 2)]:
        n = comb(d + k - 1, k)
        ns = sorted(set(exponents(w, d) for w in product(range(d), repeat=k)))
        assert len(ns) == n
        for x in ns:
            g = factorial(k) // prod(map(factorial, x))
            assert g * n * joint(x) == 1
            for a, b in product(range(d), repeat=2):
                # h(z)=conj(z_a) z_b. Only m+e_b=x+e_a survives phases.
                m = list(x)
                m[a] += 1
                moment = joint(m)
                m[b] -= 1
                if m[b] < 0:
                    assert x[b] == 0
                    continue
                j = factorial(k) // prod(map(factorial, m))
                assert n * g * j * moment == F(g * (x[b] + int(a == b)), k + d)
                count += 1
    print("matrix unit moments", count)


def integral(d, t, j):
    return (d - 1) * sum(
        (-1) ** i * comb(d - 2, i) * (1 - t ** (i + j + 1)) / (i + j + 1)
        for i in range(d - 1)
    )


def cap():
    count = 0
    for d in range(2, 13):
        last = 0
        for k in range(1, 101):
            t = F(k, 101)
            A = 1 + (d - 1) * t
            b = t + (1 - t) ** 2 / ((d + 1) * A)
            eta = A * (1 - t) ** (d - 1)
            mu = integral(d, t, 1)
            assert eta == d * mu and 0 < eta < 1
            assert (b + (1 - b) / d) * mu == integral(d, t, 2)
            assert last < b < 1 and t < b
            last = b
            if b > F(1, 2):
                assert (
                    (1 + (d - 1) * b) * (1 - b) ** (d - 1)
                    < eta
                    < d * (1 - b) ** (d - 1)
                )
                count += 1
    print("strict high-visibility comparisons", count)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("enable assertions")
    tensor()
    cap()
