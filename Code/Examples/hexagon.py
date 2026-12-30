"""Draw and check the common four- and six-piece construction."""

from collections import Counter
from fractions import Fraction as F
from math import sqrt
from pathlib import Path
from typing import NamedTuple


class Length(NamedTuple):
    """The real number a + b sqrt(3)."""

    a: F
    b: F = F(0)

    def __add__(self, other):
        return Length(self.a + other.a, self.b + other.b)

    def __neg__(self):
        return Length(-self.a, -self.b)

    def __sub__(self, other):
        return self + (-other)

    def __mul__(self, other):
        return Length(self.a * other.a + 3 * self.b * other.b,
                      self.a * other.b + self.b * other.a)

    def __float__(self):
        return float(self.a) + float(self.b) * sqrt(3)


zero, half, one, two, r = Length(0), Length(F(1, 2)), Length(1), Length(2), Length(0, 1)
s = r - half
wall = two + s
end = wall + r
hexagon = [(-one, -r), (one, -r), (two, zero), (one, r), (-one, r), (-two, zero)]
corner = [(two, zero), (wall, zero), (wall, r), (one, r)]
strip = [(wall, -r), (end, -r), (end, -half), (wall, half)]


def mirror(points, fx, fy):
    vertices = [(fx * x, fy * y) for x, y in points]
    return vertices if fx == fy else vertices[::-1]


four = [mirror(corner, u, v) for u in (one, -one) for v in (one, -one)]
six = four + [strip, [(wall + end - x, -y) for x, y in strip]]


def edges(poly):
    return zip(poly, poly[1:] + poly[:1])


def double_area(poly):
    return sum((x * v - y * u for (x, y), (u, v) in edges(poly)), zero)


def distances(poly):
    def square(x):
        return x * x
    return sorted(square(x - u) + square(y - v)
                  for j, (x, y) in enumerate(poly) for u, v in poly[:j])


def check(trapezoids, right):
    # A convex right trapezoid is determined here by its four side
    # lengths in cyclic order. Check the diagonals as well.
    assert double_area(hexagon) == Length(0, 12)
    for poly in trapezoids:
        assert double_area(poly) == Length(6)
        assert distances(poly) == distances(corner)
        for i in range(4):
            assert double_area([poly[i-2], poly[i-1], poly[i]]) in (
                r * s, r * (s + one))
    # Subdivide vertical and horizontal edges at all junctions. The
    # oriented boundary sum then proves coverage by winding number.
    xs = [-wall, -two, -one, one, two, wall, end]
    ys = [-r, -half, zero, half, r]

    def boundary(poly):
        for a, b in edges(poly):
            x, y = a
            u, v = b
            if x == u or y == v:
                values = xs if y == v else ys
                i, j = (values.index(x), values.index(u)) if y == v else (
                    values.index(y), values.index(v))
                step = 1 if i < j else -1
                for k in range(i, j, step):
                    p, q = values[k], values[k+step]
                    yield ((p, y), (q, y)) if y == v else ((x, p), (x, q))
            else:
                yield a, b

    box = [(-wall, -r), (right, -r), (right, r), (-wall, r)]
    all_edges = Counter(edge for poly in [hexagon, *trapezoids, box[::-1]]
                        for edge in boundary(poly))
    assert all(all_edges[b, a] == count for (a, b), count in all_edges.items())


def drawing():
    def pt(x, y):
        return f"{48+100*float(x+wall):.3f},{212-100*float(y):.3f}"

    def polygon(poly, color):
        coords = " ".join(pt(x, y) for x, y in poly)
        return f'<polygon points="{coords}" fill="{color}"/>'

    out = [
        '<svg xmlns="http://www.w3.org/2000/svg" width="920" height="474" viewBox="0 0 920 474">',
        '<title>Four congruent trapezoids and a repeatable pair</title>',
        '<rect width="920" height="474" fill="#fcfcf9"/>',
        '<g stroke="#193e4a" stroke-width="2.5" stroke-linejoin="round">',
        polygon(hexagon, "#f9faf5"),
    ]
    colors = ["#91c6c4", "#c2e2dc", "#c2e2dc", "#91c6c4", "#edbd78", "#f7dab0"]
    out.extend(polygon(p, c) for p, c in zip(six, colors))
    out.append('</g>')
    out.append('<g fill="#193e4a" font-family="Georgia,serif" text-anchor="middle" font-size="22">')
    out.append(f'<text x="{48+100*float(wall):.3f}" y="220">side 2</text>')
    for l, h, title in [(-wall, wall, "four congruent trapezoids"), (wall, end, "two more")]:
        left, right = 48+100*float(l+wall), 48+100*float(h+wall)
        out.append(f'<path d="M{left+3:.3f},399 v8 H{right-3:.3f} v-8" fill="none" stroke="#193e4a" stroke-width="1.4"/>')
        out.append(f'<text x="{(left+right)/2:.3f}" y="440">{title}</text>')
    return "\n".join(out + ["</g>", "</svg>"]) + "\n"


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O or -OO to keep the checks enabled.")
    check(four, wall)
    check(six, end)
    output = Path(__file__).resolve().parents[2] / "Figures" / "hexagon.svg"
    output.write_text(drawing(), encoding="utf-8", newline="\n")
    print("Verified the four- and six-piece constructions.")
