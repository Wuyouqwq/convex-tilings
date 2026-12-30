"""Check and draw the examples in the notes on moments, Reid's tile and trapezoids."""
from cmath import exp
from fractions import Fraction
from math import pi, sqrt
from pathlib import Path
from collections import Counter
from itertools import combinations

ROOT = Path(__file__).resolve().parents[2] / "Figures"
INK = "#163449"
COLORS = ("#9bd7d4", "#f3e2bd", "#bfcfea", "#f1b9a7", "#cbe0bd", "#eed3a8")


def pairs(poly):
    return zip(poly, poly[1:] + poly[:1])


def cross(a, b):
    return (a.conjugate()*b).imag


def area(poly):
    return sum(cross(a, b) for a, b in pairs(poly))/2


def check_convex(poly):
    for a, b in pairs(poly):
        for c in poly:
            if c != a and c != b:
                assert cross(b-a, c-a) > 0


def fifth():
    # Draw the symmetric case t=7.5 degrees. Floating-point comparisons
    # here only check the illustration. The proof uses exact angles.
    v, w = exp(1j*pi*5/24), exp(1j*pi/24)
    b = v+w
    a = b.real
    c = a*(1+1j)
    def tiles(p):
        return [[1j**i*p for i in range(4)]] + [
            [1j**i*z for z in [p, b, c, 1j*b, 1j*p]] for i in range(4)]
    left, right = tiles(v), tiles(w)
    for first, second in zip(left, right):
        check_convex(first)
        check_convex(second)
        for (x, y), (s, t) in zip(pairs(first), pairs(second)):
            edge = y-x
            assert abs(edge**5/abs(edge)**4 - (t-s)) < 1e-12
        assert abs(area(first)-area(second)) < 1e-12
    assert abs(sum(map(area, left))-4*a*a) < 1e-12
    return left, right


reid = [[(0,3),(0,0),(1,0),(2,1)],
        [(1,0),(4,0),(4,1),(3,2)],
        [(0,3),(3,3),(3,2),(2,1)],
        [(6,3),(3,3),(3,2),(4,1)],
        [(7,0),(4,0),(4,1),(5,2)],
        [(7,0),(7,3),(6,3),(5,2)]]
trap = [[(0,0),(14,0),(10,4),(0,4)],
        [(0,4),(2,4),(10,12),(0,12)],
        [(2,4),(10,4),(15,9),(9,11)],
        [(9,11),(21,7),(26,12),(10,12)],
        [(18,4),(28,4),(28,12),(26,12)],
        [(10,4),(14,0),(21,7),(15,9)],
        [(14,0),(28,0),(28,4),(18,4)]]


def determinant(a, b, c):
    return (b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])


def exact(tiles, width, height, weight):
    # The coordinates (x,y) stand for (x, sqrt(weight)*y).
    signs = Counter()
    total = Fraction(0)
    tiles = [t if determinant(*t[:3]) > 0 else t[::-1] for t in tiles]
    for tile in tiles:
        assert all(0 <= x <= width and 0 <= y <= height for x, y in tile)
        for a, b in pairs(tile):
            assert all(determinant(a, b, c) > 0 for c in tile if c not in (a, b))
        # Canonicalize cyclic shifts and reflection, retaining incidence.
        sq = min(tuple((x-u)**2 + weight*(y-v)**2
                       for (x, y), (u, v) in combinations(order[k:]+order[:k], 2))
                 for order in (tile, tile[::-1]) for k in range(4))
        signs[sq] += 1
        twice = sum(determinant((0,0), a, b) for a, b in pairs(tile))
        ar = Fraction(twice, 2)
        assert ar*len(tiles) == width*height
        total += ar
    assert total == width*height
    for t, u in combinations(tiles, 2):
        assert any(all(determinant(a, b, c) <= 0 for c in other)
                   for this, other in [(t, u), (u, t)] for a, b in pairs(this))
    assert sorted(signs.values()) == ([6] if weight == 1 else [3, 4])
    return [[x + 1j*sqrt(weight)*y for x, y in corners] for corners in tiles]


def draw(name, panels, caption, labels=None, palette=None):
    w, h = (365, 365) if len(panels) == 2 else (660, 310 if name=="reid" else 510)
    width = w*len(panels)
    lines = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{h}" viewBox="0 0 {width} {h}">',
             f'<title>{caption}</title>', '<rect width="100%" height="100%" fill="#fcfbf7"/>']
    for i, group in enumerate(panels):
        xs = [z.real for t in group for z in t]
        ys = [z.imag for t in group for z in t]
        mid = (min(xs)+max(xs)+1j*(min(ys)+max(ys)))/2
        factor = min((w-36)/(max(xs)-min(xs)), (h-36)/(max(ys)-min(ys)))
        for j, poly in enumerate(group):
            pts = [(z-mid).conjugate()*factor + w*(i+.5) + 1j*h/2 for z in poly]
            data = " ".join(f"{z.real:.5f},{z.imag:.5f}" for z in pts)
            shade = COLORS[palette[j] if palette else j%6]
            lines.append(f'<polygon points="{data}" stroke="{INK}" fill="{shade}" stroke-width="1.8" stroke-linejoin="round"/>')
            if labels:
                c = sum(pts)/len(pts)
                lines.append(f'<text x="{c.real:.3f}" y="{c.imag+7:.3f}" text-anchor="middle" font-size="24" font-family="Georgia,serif" fill="{INK}">{labels[j]}</text>')
    lines.append('</svg>')
    (ROOT/(name+'.svg')).write_text('\n'.join(lines)+'\n', encoding='utf-8')


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    draw("fifth-moment", fifth(), "Corresponding edges have direction angles related by a factor of five", palette=[3,0,1,0,1])
    draw("reid", [exact(reid, 7, 3, 1)], "One unit edge forces six copies of Reid's tile", "123456")
    draw("seven-trapezoids", [exact(trap, 28, 12, 3)], "Seven equal-area right trapezoids of two shapes", "1234567", [0,1,0,1,1,0,0])
    print("Verified both coordinate tilings and the two five-piece illustrations.")
