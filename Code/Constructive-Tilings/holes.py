"""Check the equilateral-hole constructions exactly in Q(sqrt(3))."""

from dataclasses import dataclass
from fractions import Fraction
from functools import total_ordering
from itertools import combinations, product

from geometry import (add, area2, check_partition, clearance, congruence_key,
                      edges, image, layout, polygon, require, scale, sub)


@total_ordering
@dataclass(frozen=True, eq=False)
class Q3:
    """u + v sqrt(3). The sign test uses only comparisons of rational numbers."""

    u: Fraction
    v: Fraction = Fraction(0)

    def __post_init__(self):
        object.__setattr__(self, "u", Fraction(self.u))
        object.__setattr__(self, "v", Fraction(self.v))

    def __neg__(self):
        return Q3(-self.u, -self.v)

    def __add__(self, other):
        z = number(other)
        return Q3(self.u + z.u, self.v + z.v)

    __radd__ = __add__

    def __sub__(self, other):
        return self + (-other)

    def __rsub__(self, other):
        return other + (-self)

    def __mul__(self, other):
        z = number(other)
        return Q3(self.u * z.u + 3 * self.v * z.v, self.u * z.v + self.v * z.u)

    __rmul__ = __mul__

    def __truediv__(self, rational):
        divisor = Fraction(rational)
        return Q3(self.u / divisor, self.v / divisor)

    def __pow__(self, exponent):
        if exponent != 2:
            return NotImplemented
        return self * self

    def __eq__(self, other):
        if not isinstance(other, (int, Fraction, Q3)):
            return NotImplemented
        z = number(other)
        return self.u == z.u and self.v == z.v

    def __hash__(self):
        return hash((self.u, self.v)) if self.v else hash(self.u)

    def __lt__(self, other):
        z = self - other
        if z.u < 0:
            return z.v <= 0 or z.u**2 > 3 * z.v**2
        return z.v < 0 and z.u**2 < 3 * z.v**2


def number(x):
    return x if isinstance(x, Q3) else Q3(x)


def point(x, y):
    return number(x), number(y)


def midpoint(p, q):
    return scale(Fraction(1, 2), add(p, q))


@dataclass(frozen=True)
class Diagram:
    box: tuple
    caps: tuple
    rings: tuple
    holes: tuple

    @property
    def faces(self):
        return self.caps + self.rings + self.holes


R = Q3(0, 1)
A, B = Q3(3), 2 * R - 3
X, Y = 4 - R, 2 + R
D = A - B
W = 6 + 2 * R
NARROW = 4 * R


def cap():
    o, p = point(0, 0), point(A, 0)
    t, q, top = point(A + B, R * B), point(B, 6), point(0, 6)
    u = point(0, X)
    m, l = midpoint(p, t), midpoint(t, q)
    return polygon(u, o, p, m), polygon(u, m, t, l), polygon(u, l, q, top)


def ring(triangle, reverse=False):
    """Use the CCW ordering of the parent triangle after any reflections."""
    arm, perpendicular = (Y, B) if reverse else (X, A)
    p, z = [], []
    for v, w in edges(triangle):
        e = scale(Fraction(1, 6), sub(w, v))
        p.append(add(v, scale(arm, e)))
        z.append(add(p[-1], scale(perpendicular, (-e[1], e[0]))))
    tiles = tuple(polygon(triangle[i], p[i], z[i], p[i-1]) for i in range(3))
    hole = polygon(*z)
    area_sum = sum(map(area2, tiles)) + area2(hole)
    require(area_sum == area2(triangle), "Ring area mismatch")
    return tiles, hole


def row(narrow=False):
    """Return six cap tiles, followed by the lower and upper openings."""
    left = cap()
    if narrow:
        t = point(A + B, R * B)
        right = image(left, lambda u, v: (NARROW - u, v))
        bottom = polygon(point(A, 0), point(NARROW - A, 0), t)
        top = polygon(point(B, 6), point(NARROW - B, 6), t)
    else:
        right = image(left, lambda u, v: (W - u, 6 - v))
        bottom = polygon(point(3, 0), point(9, 0), point(6, 3 * R))
        top = polygon(point(B, 6), point(6 + B, 6), point(3 + B, R * B))
    return left + right + (bottom, top)


def nine(narrow=False, reverse=False):
    pieces = row(narrow)
    tiles, hole = ring(pieces[-1], reverse)
    return Diagram((0, 0, NARROW if narrow else W, 6),
                   pieces[:-2], tiles, (pieces[-2], hole))


def twenty_one(flip_top=False, flip_bottom=False, large_below=False,
               reverse_top=False, reverse_bottom=False, reverse_seam=False):
    pieces = row()
    top = image(pieces, lambda u, v: (W - u if flip_top else u, v))
    bottom = image(pieces, lambda u, v: (W - u if flip_bottom else u, -v))
    seam = (top[-2], bottom[-2])
    rings = ()
    holes = (seam[int(large_below)],)
    for opening, reverse in ((top[-1], reverse_top), (bottom[-1], reverse_bottom),
                             (seam[int(not large_below)], reverse_seam)):
        tiles, hole = ring(opening, reverse)
        rings += tiles
        holes += (hole,)
    return Diagram((0, -6, W, 6), top[:-2] + bottom[:-2], rings, holes)


def six(g):
    """A separate family of pentagons, sampled at rational values of g."""
    require(0 < g < 1, "Expected 0 < g < 1")
    t = (1 - g) * R / 3
    l, m, right = point(0, 0), point(2, 0), point(4, 0)
    p, q = point(0, R), point(4, R)
    a = point(2, t)
    b, c = point(2 - g/2, t + R*g/2), point(2 + g/2, t + R*g/2)
    x, y = point(Fraction(5, 2), R/2), point(Fraction(3, 2), 3*R/2)
    tiles = (polygon(p, l, m, a, b), polygon(q, right, m, a, c), polygon(p, y, x, c, b))
    holes = (polygon(a, b, c),)

    def paired(faces):
        return faces + image(faces, lambda u, v: (4 - u, 2 * R - v))

    return Diagram((0, 0, 4, 2 * R), paired(tiles), (), paired(holes))


def wall_gap(hole, box):
    x0, y0, x1, y1 = box
    return min(min(x - x0, y - y0, x1 - x, y1 - y) for x, y in hole)


def check(diagram, count, hole_sides):
    check_partition(diagram.faces, diagram.box)
    tiles = diagram.caps + diagram.rings
    require(len(tiles) == count, "Unexpected number of tiles")
    require(len(set(map(congruence_key, tiles))) == 1, "Tiles are not congruent")
    if count in (9, 21):
        require(congruence_key(tiles[0]) == congruence_key(cap()[0])
                and area2(tiles[0]) == 2 * (6 - R), "Unexpected quadrilateral")
    require(len(diagram.holes) == len(hole_sides), "Unexpected number of holes")
    for h, length in zip(diagram.holes, hole_sides):
        require(congruence_key(h) == (length**2,) * 3, "Incorrect triangle")
    if count == 6:
        require(all(wall_gap(h, diagram.box) > 0 for h in diagram.holes)
                and max(y for x, y in diagram.holes[0]) < R
                and min(y for x, y in diagram.holes[1]) > R, "Holes not strict")
        return
    first, *small = diagram.holes
    require(wall_gap(first, diagram.box) == (B if count == 21 else 0),
            "Unexpected distance of first triangle to wall")
    require(all(wall_gap(h, diagram.box) >= B for h in small),
            "Insufficient clearance at wall")
    for p, q in combinations(diagram.holes, 2):
        require(clearance(p, q, B**2), "Insufficient clearance between holes")


def orbit(diagram):
    x0, y0, x1, y1 = diagram.box
    return frozenset(
        layout(tuple((x0 + x1 - x if i else x, y0 + y1 - y if j else y)
                     for x, y in face) for face in diagram.faces)
        for i, j in product(range(2), repeat=2)
    )


def verify():
    for g in (Fraction(1, 5), Fraction(1, 2), Fraction(4, 5)):
        check(six(g), 6, (g, g))
    print("6 tiles   | strict holes verified at g = 1/5, 1/2, 4/5")
    for narrow in (True, False):
        orbits = set()
        for reverse in (False, True):
            diagram = nine(narrow, reverse)
            check(diagram, 9, (2 * B if narrow else 6, D))
            orbits.add(orbit(diagram))
        require(len(orbits) == (1 if narrow else 2), "Incorrect nine-tile count")
        width = "narrow" if narrow else "wide"
        classes = "1 symmetry class" if narrow else "2 symmetry classes"
        print(f"9 tiles   | {width} frame, 2 choices, {classes}")

    drawings, holes, orbits = set(), set(), set()
    for bits in product((False, True), repeat=6):
        diagram = twenty_one(*bits)
        check(diagram, 21, (6, D, D, D))
        drawings.add(layout(diagram.faces))
        holes.add(layout(diagram.holes))
        orbits.add(orbit(diagram))
    require(len(drawings) == len(holes) == 64, "Coincident settings")
    require(len(orbits) == 16 and all(len(o) == 4 for o in orbits)
            and set().union(*orbits) == drawings, "Symmetry check failed")
    print("21 tiles  | 64 drawings, 64 hole sets, 16 symmetry classes")
    print("          | 19,200 face pairs checked, minimum clearance 2 sqrt(3) - 3")


if __name__ == "__main__":
    verify()
