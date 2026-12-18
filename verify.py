"""Exact strict separation certificate. Standard library. See README for schema."""

from fractions import Fraction as F
from itertools import combinations
from math import comb, factorial, prod
from pathlib import Path
import json
import re
import sys


def require(test, reason):
    if not test:
        raise ValueError(reason)


def fields(items):
    require(len(dict(items)) == len(items), "duplicate key")
    return dict(items)


def rat(x):
    if type(x) is int:
        return F(x)
    require(
        type(x) is str and re.fullmatch(r"-?[0-9]+(/[1-9][0-9]*)?", x), "not rational"
    )
    return F(x)


def entry(x):
    if type(x) is list:
        require(len(x) == 2, "complex pair")
        return rat(x[0]), rat(x[1])
    return rat(x), F(0)


def matrix(x, d):
    require(
        type(x) is list
        and len(x) == d
        and all(type(a) is list and len(a) == d for a in x),
        "matrix size",
    )
    z = [[entry(a) for a in row] for row in x]
    for i in range(d):
        for j in range(d):
            a, b = z[i][j]
            require(z[j][i] == (a, -b), "not Hermitian")
    return z


def psd(m):
    # Realification and exact Schur complements, including zero pivots.
    r = [[a for a, b in row] for row in m]
    t = [[b for a, b in row] for row in m]
    v = [a + [-x for x in b] for a, b in zip(r, t)] + [b + a for a, b in zip(r, t)]
    for i, row in enumerate(v):
        pivot = row[i]
        require(pivot >= 0, "negative pivot")
        if not pivot:
            require(not any(row[i + 1 :]), "null pivot with coupling")
        else:
            for sub in v[i + 1 :]:
                c = sub[i] / pivot
                if c:
                    for j in range(i + 1, len(v)):
                        sub[j] -= c * row[j]


def occupation(d, k):
    for bars in combinations(range(k + d - 1), d - 1):
        marks = (-1,) + bars + (k + d - 1,)
        yield tuple(j - i - 1 for i, j in zip(marks, marks[1:]))


def difference(u, h, ns, g):
    # Form of U minus the compressed one-body observable.
    index = {a: i for i, a in enumerate(ns)}
    v = [row.copy() for row in u]
    for j, n in enumerate(ns):
        for b, count in enumerate(n):
            if not count:
                continue
            for a in range(len(n)):
                m = list(n)
                m[b] -= 1
                m[a] += 1
                i = index[tuple(m)]
                t = F(g[j] * count, sum(n))
                x, y = v[i][j]
                r, s = h[a][b]
                v[i][j] = (x - t * r, y - t * s)
    return v


def verify(obj, control=None):
    require(type(obj) is dict and set(obj) == {"d", "k", "p", "E", "H", "U"}, "schema")
    d, k = obj["d"], obj["k"]
    require(type(d) is int and d >= 2 and type(k) is int and k >= 1, "dimensions")
    p = rat(obj["p"])
    require(F(1, 2) < p < 1, "visibility")
    eta = d * (1 - p) ** (d - 1)
    if control is not None:
        require(eta < control <= 1, "invalid control efficiency")
        eta = control
    require(
        type(obj["E"]) is list
        and type(obj["H"]) is list
        and 1 <= len(obj["E"]) == len(obj["H"]) <= d * d,
        "outcomes",
    )
    E = [matrix(a, d) for a in obj["E"]]
    H = [matrix(a, d) for a in obj["H"]]
    for a in E:
        psd(a)
    for i in range(d):
        for j in range(d):
            require(
                sum(a[i][j][0] for a in E) == int(i == j)
                and sum(a[i][j][1] for a in E) == 0,
                "incomplete POVM",
            )

    def tr(a):
        return sum(row[i][0] for i, row in enumerate(a))

    def pair(a, b):
        return sum(
            x * u + y * v for row, col in zip(a, b) for (x, y), (u, v) in zip(row, col)
        )

    value = eta * sum(
        p * pair(a, b) + (1 - p) * tr(a) * tr(b) / d for a, b in zip(E, H)
    )
    n = comb(d + k - 1, k)
    U = matrix(obj["U"], n)
    psd(U)
    ns = list(occupation(d, k))
    g = [factorial(k) // prod(map(factorial, x)) for x in ns]
    for h in H:
        psd(difference(U, h, ns, g))
    bound = F(d, n) * sum(U[i][i][0] / g[i] for i in range(n))
    require(value > bound, "no strict separation")
    return value, bound


def main(args):
    control = None
    if len(args) == 3 and args[0] == "--control":
        control = rat(args[1])
        args = args[2:]
    require(len(args) == 1, "usage: verify.py [--control eta] file.json")
    data = json.loads(Path(args[0]).read_text(), object_pairs_hook=fields)
    a, b = verify(data, control)
    print("COUNTEREXAMPLE" if control is None else "CONTROL ONLY", a, b, "gap", a - b)


if __name__ == "__main__":
    try:
        main(sys.argv[1:])
    except (ValueError, TypeError, ArithmeticError) as e:
        print("REJECT:", e)
        sys.exit(1)
