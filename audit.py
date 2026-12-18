"""Independent tensor coordinates, rotated control and damaged inputs."""

from itertools import product
from math import factorial
from collections import Counter
from fractions import Fraction as F
from copy import deepcopy
from pathlib import Path
import json
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
import verify as v  # noqa: E402
from build import example  # noqa: E402


def check(z, why, control=None):
    try:
        v.verify(z, control)
    except ValueError as e:
        assert str(e) == why, (str(e), why)
        return
    raise AssertionError("accepted damaged input")


def contractions():
    count = 0
    for d, k in [(2, 1), (2, 8), (3, 4), (4, 3), (5, 2)]:
        strings = list(product(range(d), repeat=k))

        def occupation(s):
            return tuple(s.count(j) for j in range(d))

        sizes = Counter(map(occupation, strings))
        ns = sorted(sizes)
        assert ns == list(v.occupation(d, k))
        g = [factorial(k) // v.prod(map(factorial, x)) for x in ns]
        assert g == [sizes[x] for x in ns]
        n = len(ns)
        h = [[(i + j - 1, i - j) for j in range(d)] for i in range(d)]
        zero = [[(0, 0)] * n for _ in range(n)]
        neg = v.difference(zero, h, ns, g)
        # Directly compress H on the FIRST site only.
        M = [[0j] * n for _ in range(n)]
        for w in strings:
            j = ns.index(occupation(w))
            for a in range(d):
                i = ns.index(occupation((a,) + w[1:]))
                M[i][j] += complex(*h[a][w[0]])
        for i, j in product(range(n), repeat=2):
            assert (-M[i][j].real, -M[i][j].imag) == neg[i][j]
            count += 1
    print("direct tensor entries", count)


def rotated():
    # Eigenvectors (1, +/- i)/sqrt(2) of Y. Sum over all 256 strings.
    z = example()
    z["E"] = [
        [["1/2", [0, "-1/2"]], [[0, "1/2"], "1/2"]],
        [["1/2", [0, "1/2"]], [[0, "-1/2"], "1/2"]],
    ]
    z["H"][0] = [["-1/4", [0, "-1/2"]], [[0, "1/2"], "-1/4"]]
    # U for the positive part of the rotated average; common denominator 8*2^8.
    C = [[0j] * 9 for _ in range(9)]
    for y in product([1, -1], repeat=8):
        weight = max(y.count(1) - 6, 0)
        if not weight:
            continue
        a = [0j] * 9
        for w in product([0, 1], repeat=8):
            a[w.count(0)] += v.prod(1j * s if bit else 1 for s, bit in zip(y, w))
        for i, j in product(range(9), repeat=2):
            C[i][j] += weight * a[i] * a[j].conjugate()

    def code(x):
        assert int(x) == x and abs(x) < 2**52
        return str(F(int(x), 2048))

    z["U"] = [[[code(x.real), code(x.imag)] for x in row] for row in C]
    return z


def main():
    contractions()
    x = example()
    assert x == json.loads(Path(__file__).with_name("control.json").read_text())
    eta = F(3, 4)
    for data in [x, rotated()]:
        assert v.verify(data, eta) == (F(3, 32), F(1, 12))
        check(data, "no strict separation")
        check(data, "no strict separation", F(2, 3))
    print("two positive controls: 3/32 > 1/12; both rejected at target and at equality")
    negative = 0
    for key, bad, reason in [
        ("d", True, "dimensions"),
        ("k", 0, "dimensions"),
        ("p", 0.75, "not rational"),
        ("p", "1/2", "visibility"),
        ("p", "1", "visibility"),
        ("eta", "3/4", "schema"),
        ("H", [], "outcomes"),
        ("U", [], "matrix size"),
    ]:
        check({**x, key: bad}, reason, eta)
        negative += 1
    for key, i, j, num, reason in [
        ("E", (0, 0), 0, 2, "incomplete POVM"),
        ("E", (0, 0), 0, -1, "negative pivot"),
        ("H", (1, 0), 1, 1, "not Hermitian"),
        ("U", 8, 8, "1/5", "negative pivot"),
        ("U", 0, 0, -1, "negative pivot"),
    ]:
        z = deepcopy(x)
        row = z[key][i[0]][i[1]] if type(i) is tuple else z[key][i]
        row[j] = num
        check(z, reason, eta)
        negative += 1
    z = deepcopy(x)
    z["U"][0][1] = z["U"][1][0] = 1
    check(z, "null pivot with coupling", eta)
    z = rotated()
    z["U"] = list(map(list, zip(*z["U"])))
    check(z, "negative pivot", eta)
    print("additional rejected cases", negative + 2)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("enable assertions")
    main()
