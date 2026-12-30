"""Several regular pentagons with one commensurable triangle type.

Use 18 degrees as the angular unit. The only imported mathematics consists of
rational row rank and polynomial arithmetic from the local areas module.
"""
from collections import defaultdict
from fractions import Fraction as F
from math import gcd, lcm

from areas import divide, phi, rank

if not __debug__:
    raise SystemExit("Run with assertions enabled.")

TYPES = [(5, 1), (10, 2), (20, 3), (4, 1), (14, 2), (8, 1), (2, 1)]


def angle_rows(z):
    """All nonnegative incidence rows of nonpositive residual at z."""
    for total, lower in TYPES:
        for k in range(int(total // z[2]) + 1):
            for j in range(int((total - z[2] * k) // z[1]) + 1):
                high = int((total - z[2] * k - z[1] * j) // z[0])
                for i in range(max(0, lower - k - j), high + 1):
                    yield total, (i, j, k)


def canonical(row):
    """Primitive equation ax+by=c after eliminating the largest angle."""
    total, (i, j, k) = row
    a, b, c = i - k, j - k, total - 10 * k
    g = gcd(a, b, c)
    if not g:
        return 0, 0, 0
    if (a, b, c) < (0, 0, 0):
        g = -g
    return a // g, b // g, c // g


def solve(r, s):
    a, b, c = r
    d, e, f = s
    det = a * e - b * d
    if det:
        x, y = F(c * e - b * f, det), F(a * f - d * c, det)
        if 0 <= x <= y <= 10 - x - y:
            return x, y, 10 - x - y
    return None


def cross(p, q):
    return p[0] * q[1] - p[1] * q[0]


def support(rows):
    """Remove rays strictly on one side of a supporting line through zero."""
    vectors = [(a - c, b - c) for _, (a, b, c) in rows]
    keep = [True] * len(rows)
    for x in vectors:
        side = [cross(x, y) for y in vectors]
        if min(side) * max(side) == 0 and any(side):
            keep = [a and not b for a, b in zip(keep, side)]
    remaining = [x for x, active in zip(vectors, keep) if active and any(x)]
    if remaining and not any(cross(x, remaining[0]) for x in remaining):
        j = 0 if remaining[0][0] else 1
        if min(x[j] for x in remaining) * max(x[j] for x in remaining) > 0:
            keep = [a and not any(b) for a, b in zip(keep, vectors)]
    return [r for r, active in zip(rows, keep) if active]


def process(z, line=None):
    rows = [(t, r) for t, r in angle_rows(z) if sum(x * y for x, y in zip(z, r)) == t
            and (line is None or canonical((t, r)) in ((0, 0, 0), line))]
    rows = support(rows)
    if not any(t == 5 for t, _ in rows) or not any(t % 5 for t, _ in rows):
        return None
    assert line is None, ("Free family survived", line, rows)
    d = lcm(*((a / 20).denominator for a in z))
    if d % 20:
        return None
    return d, z


def cos(k):
    """Terms of twice the cosine as Laurent monomials."""
    return (k, 1), (-k, 1)


def sin(d, k):
    return cos(d // 4 - k)


def power_column(d, scalar, *factors):
    terms = [(0, scalar)]
    for factor in factors:
        terms = [((i + j) % d, b * c) for i, b in terms for j, c in factor]
    v = [0] * d
    for i, a in terms:
        v[i] += a
    return [F(x) for x in divide(v, phi(d))[1]]


def area(d, x, y, g):
    """Power-basis columns of F*a^2, 2F*ab, F*b^2, F*c^2, -c^2, abc/2.

    The common multiplier 32 sin(pi/5) gives integral polynomials in the root.
    """
    assert d in (40, 80, 120)
    a, b, c = [sin(d, j) for j in (x, y, g)]
    C, S = cos(d // 10), sin(d, d // 10)
    cols = [power_column(d, 5, C, a, a), power_column(d, 10, C, a, b),
            power_column(d, 5, C, b, b), power_column(d, 5, C, c, c),
            power_column(d, -4, S, c, c), power_column(d, 1, S, a, b, c)]
    matrix = [list(row) for row in zip(*cols)]
    i = 0
    for k in range(6):
        j = next((l for l in range(i, len(matrix)) if matrix[l][k]), None)
        if j is None:
            continue
        matrix[i], matrix[j] = matrix[j], matrix[i]
        matrix[i] = [v / matrix[i][k] for v in matrix[i]]
        for h, row in enumerate(matrix):
            if h != i:
                matrix[h] = [u - row[k] * v for u, v in zip(row, matrix[i])]
        i += 1
    row = matrix[3]
    assert row[:4] == [0, 0, 0, 1] and row[4] >= 0 and row[5] > 0
    original = list(zip(*cols))
    assert rank(original) == rank(original + [row]) == i
    return str(row[4]), str(row[5])


def classify(d, z):
    x, y, g = sorted((int(v * d / 20) for v in z), key=lambda k: k % 2, reverse=True)
    assert x % 2 == y % 2 == 1 and g % 2 == 0
    if 5 in z or ((F(45, 18) in z or F(45, 36) in z) and len(set(z)) == 3
                  and d % 8 == 0 and g < d // 4):
        # Extra check of the side independence used in the four-involution proof.
        sides = [power_column(d, 1, sin(d, k)) for k in (x, y, g)]
        assert rank(list(zip(*sides))) == 3
        return "right" if 5 in z else "dyadic"
    if d % 8:
        if z[-1] > 5:
            return "obtuse"
        assert z in ((F(1), F(13, 3), F(14, 3)), (F(5, 3), F(11, 3), F(14, 3)))
        return "acute"
    if g > d // 4:
        return "area " + str(area(d, x, y, g))
    assert z == (F(1), F(7, 2), F(11, 2))
    return "last"


def run():
    boundaries = [(1, 0, 0), (1, -1, 0), (1, 2, 10)]
    center = [F(10, 9), F(25, 9), F(55, 9)]
    lines = set(canonical(r) for r in angle_rows(center))
    intersections = set()
    for line in lines:
        endpoints = {solve(line, r) for r in boundaries} - {None}
        if not endpoints:
            continue
        mid = tuple(sum(a) / len(endpoints) for a in zip(*endpoints))
        if not mid[0]:
            continue
        process(mid, line)
        for row in angle_rows(mid):
            point = solve(line, canonical(row))
            if point and point[0]:
                intersections.add(point)
    assert (len(lines), len(intersections)) == (166, 2094)
    result = defaultdict(list)
    for z in intersections:
        v = process(z)
        if v:
            result[classify(*v)].append(tuple(18 * x for x in z))
    sizes = {label: len(rows) for label, rows in result.items()}
    assert sizes == {"right": 6, "dyadic": 4, "obtuse": 16, "acute": 2, "last": 1,
                     "area ('0', '1/5')": 5, "area ('0', '3/5')": 3, "area ('8/5', '3/5')": 1}
    for label, rows in sorted(result.items()):
        print(label, len(rows), " / ".join(" ".join(map(str, v)) for v in sorted(rows)))
    print("Verified", len(lines), len(intersections), sum(sizes.values()))


if __name__ == "__main__":
    run()
