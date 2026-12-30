"""The 25 quadrilateral orders with denominator four times an odd number.

All linear systems and ranks use exact arithmetic. The small field class below
stores coefficients in the power basis of a primitive d-th root of unity.
"""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations

from areas import phi

if not __debug__:
    raise SystemExit("Run with assertions enabled.")

# Angles in cyclic order, in units of a full turn divided by d.
TABLE = {
    (5, 20): [(2, 5, 4, 9), (2, 5, 6, 7), (3, 5, 7, 5), (3, 5, 4, 8),
              (1, 5, 8, 6), (1, 5, 9, 5), (1, 4, 7, 8), (1, 4, 8, 7),
              (3, 5, 5, 7), (1, 5, 5, 9)],
    (5, 60): [(2, 15, 14, 29)],
    (7, 28): [(2, 7, 6, 13), (3, 4, 9, 12), (3, 4, 12, 9), (3, 7, 7, 11),
              (3, 7, 8, 10), (3, 7, 11, 7), (4, 7, 6, 11)],
    (9, 36): [(2, 5, 12, 17), (2, 5, 17, 12), (2, 7, 12, 15),
              (2, 7, 15, 12), (4, 5, 11, 16), (4, 5, 16, 11)],
    (13, 52): [(6, 13, 10, 23)],
}

# The only dependencies x*C + y*D + F_hole = 0.
REL = {
    (2, 5, 4, 9): (-F(5, 2), F(35, 2)),
    (2, 5, 6, 7): (5, 0),
    (3, 5, 4, 8): (0, -5),
    (1, 5, 8, 6): (F(25, 2), F(5, 2)),
    (1, 4, 7, 8): (5, -20),
    (1, 4, 8, 7): (-10, 25),
}


def gauss(rows, width):
    """Row-reduce over Q or K. Pivot only in the first width columns."""
    a = [list(r) for r in rows]
    h = 0
    for j in range(width):
        i = next((i for i in range(h, len(a)) if a[i][j]), None)
        if i is None:
            continue
        a[h], a[i] = a[i], a[h]
        inverse = a[h][j] ** -1
        a[h] = [x * inverse for x in a[h]]
        for i in range(len(a)):
            if i != h and a[i][j]:
                a[i] = [x - a[i][j] * y for x, y in zip(a[i], a[h])]
        h += 1
    return a, h


class K:
    """Q[X] modulo the currently selected cyclotomic polynomial."""

    def __init__(self, coefficients):
        a = list(coefficients)
        while len(a) > deg:
            y = a.pop()
            if y:
                for i, x in enumerate(poly[:-1]):
                    if x:
                        a[len(a) - deg + i] -= y * x
        self.v = tuple(map(F, a)) + (F(0),) * (deg - len(a))

    def __bool__(self):
        return any(self.v)

    def __eq__(self, y):
        return self.v == element(y).v

    def __neg__(self):
        return K(-x for x in self.v)

    def __add__(self, y):
        return K(x + z for x, z in zip(self.v, element(y).v))

    __radd__ = __add__

    def __sub__(self, y):
        return self + (-y)

    def __rsub__(self, y):
        return -self + y

    def __mul__(self, y):
        if not isinstance(y, K):
            return K(x * y for x in self.v)
        a = [0] * (2 * deg - 1)
        for i, x in enumerate(self.v):
            if x:
                for j, z in enumerate(y.v):
                    if z:
                        a[i + j] += x * z
        return K(a)

    __rmul__ = __mul__

    def __pow__(self, p):
        assert p == -1
        rows, rank = gauss(zip(*[(self * x).v for x in roots[:deg]], one.v), deg)
        assert rank == deg
        return K(row[-1] for row in rows)

    def sigma(self):
        return K(x * (-1)**j for j, x in enumerate(self.v))


def element(y):
    return y if isinstance(y, K) else K([y])


def rank(*z):
    return gauss(zip(*(x.v for x in z)), len(z))[1]


def setup(order):
    global d, m, deg, poly, roots, one
    d, m = order, order // 4
    assert m % 2 and 4 * m == d
    poly = phi(d)
    deg = len(poly) - 1
    one, u = element(1), K([0, 1])
    roots = [one]
    for _ in range(d - 1):
        roots.append(roots[-1] * u)
    assert roots[-1] * u == one and one not in roots[1:]


def cos(r):
    return (roots[r % d] + roots[-r % d]) * F(1, 2)


def sin(r):
    return cos(m - r)


def area(r, lengths):
    return sum((lengths[i] * lengths[j] * sin(r[j] - r[i]) * F(1, 2)
                for i, j in combinations(range(len(lengths)), 2)), element(0))


def check(n, t, exceptional):
    assert m % n == 0 and sum(t) == d
    r = [0]
    for v in t[:-1]:
        r.append(r[-1] + 2 * m - v)
    g = [x % 2 for x in r]
    # Signed sums, real closure and imaginary closure.
    A = [[element(int(x % 4 == j) - int(x % 4 == j + 2)) for x in r]
         for j in range(2)]
    A += [[cos(x) for x in r], [sin(x) for x in r]]
    B, h = gauss([row + [element(int(i == j)) for j in range(2)]
                  for i, row in enumerate(A)], 4)
    if h < 4:
        assert h == 3 and t in [(1, 5, 5, 9), (3, 5, 5, 7), (3, 7, 7, 11)]
        assert (r[3] - r[1]) % d == 2 * m and t[1] == t[2] == m
        w = [one, -cos(r[1]), -cos(r[2]), element(0)]
        p, q, x, y = (sum(a * b for a, b in zip(w, row)) for row in A)
        assert not x and not y and rank(p, q) == 2
        return "singular"

    P, Q = zip(*(row[4:] for row in B))
    # Verify the inverse columns, including their involution parities.
    for j, col in enumerate((P, Q)):
        assert all(sum(x * y for x, y in zip(row, col)) == int(i == j)
                   for i, row in enumerate(A))
        assert all(z.sigma() == z * (-1)**(j + g[i]) for i, z in enumerate(col))
    C, D = area(r, P), area(r, Q)
    E = area(r, [x + y for x, y in zip(P, Q)]) - C - D
    hole = area(list(range(0, d, d // n)), [one] * n)
    if g == [0, 1, 0, 1]:
        J = (-1 if (r[1] - m) % 4 else 1) * Q[0] * P[1]
        assert t[1] == t[3] == m and not C and not D and J * (E - J)
        return "alternating"
    assert rank(C, D) == 2
    if t in REL:
        assert n == 5 and d == 20
        a, b = map(F, REL[t])
        assert a * C + b * D + hole == 0
        assert min(a, b) <= 0 or (a.denominator * b.denominator) % 2 == 0
    else:
        assert rank(C, D, hole) == 3
    # The zero signed-sum case needs a nonobtuse pair in each class.
    axes = {g[j] for j in range(4) if max(t[j - 1], t[j]) <= m}
    if len(axes) == 2:
        a, b, c, e = t
        assert b == m and min(t) == a and 0 < 2 * m - e < a and 0 < m - c < a
        assert 2 * (m - c) < min(2 * a, c, 2 * m - d // n)
        if 2 * (m - c) == a:
            assert g[0] == g[1] != g[2] == g[3]
        exceptional.append(t)
    return "consecutive"


def run(records):
    assert {(n, d, t) for (n, d), rows in TABLE.items() for t in rows} == set(records)
    counts, exceptional = Counter(), []
    for (n, d), rows in TABLE.items():
        setup(d)
        for t in rows:
            counts[check(n, t, exceptional)] += 1
    assert counts == dict(singular=3, alternating=3, consecutive=19)
    assert len(exceptional) == 6
    print("Quadrilaterals", dict(counts))
    print("Nonobtuse endpoint pairs in both classes", exceptional)
