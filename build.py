"""Generate a diagonal control for the erasure verifier."""

from fractions import Fraction as F
from math import comb
import json


def example(k=8):
    # E is the computational PVM, H_1=P_0-3I/4, H_2=0.
    U = [[0] * (k + 1) for _ in range(k + 1)]
    for i in range(k + 1):
        U[i][i] = str(comb(k, i) * max(0, F(i, k) - F(3, 4)))
    return dict(
        d=2,
        k=k,
        p="3/4",
        E=[[[1, 0], [0, 0]], [[0, 0], [0, 1]]],
        H=[[["1/4", 0], [0, "-3/4"]], [[0, 0], [0, 0]]],
        U=U,
    )


if __name__ == "__main__":
    print(json.dumps(example(), indent=1))
