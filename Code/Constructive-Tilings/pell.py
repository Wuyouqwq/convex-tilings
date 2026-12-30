"""Construct the first four Pell examples and check the eleven-tile obstruction."""

from collections import Counter
from dataclasses import dataclass
from fractions import Fraction
from functools import lru_cache
from itertools import product
from math import isqrt

from geometry import (add, area2, check_partition, edges, image, layout,
                      norm2, polygon, require, scale, sub)


@dataclass(frozen=True)
class Diagram:
    box: tuple
    triangles: tuple
    seam: tuple


def pell_pairs():
    """Successive powers of 1 + sqrt(2)."""
    p, q = 1, 0
    while True:
        p, q = p + 2*q, p + q
        yield p, q


def lattice(origin, e, f, order, double=False):
    """List boundary half-cells and the two triangulations of each full cell."""
    fixed, free = [], []

    def vertex(i, j):
        return add(origin, add(scale(i, e), scale(j, f)))

    def cell(i, j):
        a, b = vertex(i, j), vertex(i + 1, j)
        c, d = vertex(i + 1, j + 1), vertex(i, j + 1)
        free.append(((polygon(a, b, c), polygon(a, c, d)),
                     (polygon(a, b, d), polygon(b, c, d))))

    for i in range(order):
        if double:
            # (0,0), (order,-order), (order,order) in this basis.
            fixed.append(polygon(vertex(i, -i), vertex(i+1, -i-1), vertex(i+1, -i)))
            fixed.append(polygon(vertex(i, i), vertex(i+1, i), vertex(i+1, i+1)))
            for j in range(-i, i):
                cell(i, j)
        else:
            # (0,0), (order,0), (0,order) in this basis.
            j = order - 1 - i
            fixed.append(polygon(vertex(i, j), vertex(i+1, j), vertex(i, j+1)))
            for k in range(j):
                cell(i, k)
    return fixed, free


@lru_cache(maxsize=8)
def template(p, q, rectangle):
    """Scale the height to 2pq so every vertex is integral."""
    h = 2*p*q
    if rectangle:
        regions = (
            lattice((h, h), (-2*q, -2*q), (2*q, -2*q), p),
            lattice((0, h), (0, -2*p), (2*p, 0), q),
            lattice((2*h, h), (-2*p, 0), (0, -2*p), q),
        )
        seam = ((0, 0), (h, h), (2*h, 0))
    else:
        regions = (
            lattice((0, 0), (2*q, 0), (0, 2*q), p),
            lattice((h, h), (-p, -p), (-p, p), q, double=True),
        )
        seam = ((0, h), (h, 0))
    fixed = tuple(triangle for triangles, _ in regions for triangle in triangles)
    free = tuple(cell for _, cells in regions for cell in cells)
    return fixed, free, seam


def drawing(p, q, rectangle=False, mask=0, orientation=0):
    """Choose the diagonal in each full cell and the position of the seam."""
    fixed, free, seam = template(p, q, rectangle)
    require(0 <= mask < 2**len(free), "Invalid diagonal mask")
    require(0 <= orientation < (2 if rectangle else 4), "Invalid orientation")
    triangles = fixed + tuple(t for i, pair in enumerate(free)
                              for t in pair[(mask >> i) & 1])
    h = 2*p*q
    w = 2*h if rectangle else h
    if orientation:
        def transform(x, y):
            if rectangle:
                return x, h-y
            for _ in range(orientation):
                x, y = h-y, x
            return x, y

        triangles = image(triangles, transform)
        seam = tuple(transform(*v) for v in seam)
    return Diagram((0, 0, w, h), triangles, seam)


@lru_cache(maxsize=8192)
def right_isosceles(triangle):
    a, b, c = sorted(norm2(sub(p, q)) for p, q in edges(triangle))
    return a == b and c == 2*a


def check(diagram, p, q):
    check_partition(diagram.triangles, diagram.box)
    require(all(map(right_isosceles, diagram.triangles)), "Wrong triangle shape")
    frame = diagram.box[2] * diagram.box[3]
    areas = Counter(map(area2, diagram.triangles))
    n = p*p + 2*q*q
    expected = {Fraction(frame, k): k for k in (p*p, 2*q*q)}
    require(areas == expected, "Incorrect area multiplicities")
    require(Fraction(max(areas), min(areas)) == Fraction(n+1, n-1),
            "Equality ratio failed")


def check_count(p, q, rectangle):
    fixed, free, _ = template(p, q, rectangle)
    k = p*(p-1)//2 + q*(q-1)
    require(len(free) == k and len(fixed) + 2*k == p*p + 2*q*q,
            "Incorrect number of lattice cells")
    orientations = 2 if rectangle else 4
    count = orientations * 2**k
    if p*p + 2*q*q <= 17:
        drawings = set()
        for orientation, mask in product(range(orientations), range(2**k)):
            diagram = drawing(p, q, rectangle, mask, orientation)
            check(diagram, p, q)
            drawings.add(layout(diagram.triangles))
        require(len(drawings) == count, "Coincident Pell drawings")
        return str(count)
    # The full enumeration is enormous. Check both uniform diagonal choices.
    for mask in (0, 2**k - 1):
        check(drawing(p, q, rectangle, mask), p, q)
    return f"2^{count.bit_length()-1}"


def eleven():
    return tuple(polygon(*vertices) for vertices in (
        ((0, 0), (8, 0), (0, 8)),
        ((8, 0), (14, 6), (2, 6)),
        ((14, 0), (14, 6), (8, 0)),
        ((14, 6), (14, 14), (6, 6)),
        ((7, 7), (14, 14), (0, 14)),
        ((0, 8), (6, 8), (0, 14)),
        ((7, 7), (6, 8), (6, 6)),
        ((6, 6), (6, 8), (4, 6)),
        ((4, 6), (6, 8), (2, 8)),
        ((2, 6), (4, 6), (2, 8)),
        ((2, 6), (2, 8), (0, 8)),
    ))


def verify_eleven():
    triangles = eleven()
    check_partition(triangles, (0, 0, 14, 14))
    require(all(map(right_isosceles, triangles)), "Wrong shape in counterexample")
    areas = tuple(Fraction(area2(t), 2) for t in triangles)
    require(areas == (32, 36, 18, 32, 49, 18, 1, 2, 4, 2, 2),
            "Incorrect areas in counterexample")
    sums = [0]
    for a in areas:
        sums += [s + a for s in sums]
    require(len(sums) == 2048 and 98 not in sums, "Subset check failed")
    print("11-tile example verified. None of the 2,048 subsets has area 98.")


def verify():
    units = pell_pairs()
    first = [next(units) for _ in range(4)]
    # Independent bounded check of the list of pairs.
    pairs = [(p, q) for p in range(1, isqrt(577) + 1)
             for q in range(1, isqrt(577//2) + 1)
             if abs(p*p - 2*q*q) == 1 and p*p + 2*q*q <= 577]
    require(first == pairs, "Unexpected Pell solutions through N = 577")
    print("  p   q    N          R    K   square      2:1    method")
    for p, q in first:
        n = p*p + 2*q*q
        ratio = Fraction(n+1, n-1)
        k = p*(p-1)//2 + q*(q-1)
        square = check_count(p, q, False)
        rect = check_count(p, q, True)
        method = "all drawings" if n <= 17 else "cell count and two samples per frame"
        print(f"{p:3} {q:3} {n:4} {str(ratio):>10} {k:4} {square:>8} {rect:>8}    {method}")
    verify_eleven()


if __name__ == "__main__":
    verify()
