"""Exact cyclotomic certificates for the eleven large-order triangles.

Each row of TABLE gives (v, q_aa, q_ab, q_bb, q_ac, q_bc, q_cc).
The six zero values at s times the quadratic monomials are implicit.
"""
from fractions import Fraction as F
from functools import cache
from itertools import product
from math import gcd, lcm

if not __debug__:
    raise SystemExit("Run with assertions enabled.")

COMMON = (0, 1, 0, 1, 0, 0, 2)
TABLE = {
    (11, 44, 2, 7, 13): (1, 0, 0, 0, 0, 0, 2),
    (11, 88, 7, 11, 26): COMMON,
    (13, 52, 1, 10, 15): COMMON,
    (13, 52, 3, 10, 13): COMMON,
    (15, 60, 1, 12, 17): (7, 7, 0, 66, -18, 0, 87),
    (15, 60, 3, 7, 20): (0, -1, 2, 8, 0, 0, 9),
    (15, 60, 3, 10, 17): (1, 1, 0, 21, 4, 0, 24),
    (15, 120, 3, 17, 40): COMMON,
    (21, 84, 7, 12, 23): COMMON,
    (25, 100, 5, 18, 27): COMMON,
    (35, 140, 5, 28, 37): COMMON,
}


def divide(a, b):
    """Polynomial quotient and remainder in increasing order of exponent."""
    assert b[-1] == 1
    a = list(a)
    q = [0] * max(0, len(a) + 1 - len(b))
    while len(a) >= len(b):
        t = len(a) - len(b)
        q[t] = v = a[-1]
        for j, u in enumerate(b):
            a[t + j] -= v * u
        assert a.pop() == 0
    return q, a


@cache
def phi(d):
    """Divide X^d-1 by every proper divisor's cyclotomic polynomial."""
    a = [-1] + [0] * (d - 1) + [1]
    for j in range(1, d):
        if d % j == 0:
            a, r = divide(a, phi(j))
            assert not any(r)
    return tuple(a)


def rank(rows):
    """Rational rank by integer row elimination."""
    pivots = {}
    for raw in rows:
        scale = lcm(*(F(x).denominator for x in raw))
        v = [int(x * scale) for x in raw]
        for i, r in sorted(pivots.items()):
            if v[i]:
                v = [x * r[i] - v[i] * y for x, y in zip(v, r)]
                g = gcd(*v)
                if g:
                    v = [x // g for x in v]
        if any(v):
            pivots[next(i for i, x in enumerate(v) if x)] = v
    return len(pivots)


def verify(key, charge):
    n, d, i, j, k = key
    assert d % (4 * n) == 0 and i + j + k == d // 2
    # Encode each sine as the cosine of the complementary angle.
    a, b, c = [d // 4 - r for r in (i, j, k)]
    u = d // (2 * n)
    s = d // 4 - u

    def coords(*powers):
        coefficients = [0] * d
        for signs in product((-1, 1), repeat=len(powers)):
            index = sum(x * y for x, y in zip(powers, signs)) % d
            coefficients[index] += 1
        remainder = divide(coefficients, phi(d))[1]
        return [F(t, 2 ** len(powers)) for t in remainder]

    monomials = [(a, a), (a, b), (b, b), (a, c), (b, c), (c, c)]
    columns = ([coords(s, *p) for p in monomials] + [coords(s, a, b, c)]
               + [coords(u, *p) for p in monomials])
    rows = list(zip(*columns))
    r = rank(rows)
    # Row-span membership is equivalent to existence of the functional.
    assert rank(rows + [(0,) * 6 + charge]) == r
    v, aa, ab, bb, ac, bc, cc = charge
    if key == (15, 60, 3, 7, 20):
        # The signed length identity permits y = -x.
        assert v == 0 and aa - 2 * ab + bb > 0 and ac == bc and cc > 0
    elif key == (11, 44, 2, 7, 13):
        assert v > 0 and charge[1:] == (0, 0, 0, 0, 0, 2)
    else:
        assert v >= 0 and aa > 0 and aa * bb > ab**2
        assert aa * bb * cc + 2 * ab * bc * ac - aa * bc**2 - bb * ac**2 - cc * ab**2 > 0
    return r


def run():
    ranks = [verify(key, charge) for key, charge in TABLE.items()]
    assert ranks == [9, 10, 12, 8, 8, 8, 8, 11, 11, 12, 12]
    print("Large-order triangle ranks", ranks)


if __name__ == "__main__":
    run()
