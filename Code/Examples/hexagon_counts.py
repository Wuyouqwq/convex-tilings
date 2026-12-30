"""Check all seven five-triangle drawings in Q x sqrt(3)Q, then draw them."""
from fractions import Fraction as F
from itertools import combinations
from math import sqrt
from pathlib import Path

OUT = Path(__file__).resolve().parents[2] / "Figures" / "hexagon-counts.svg"
h = F(1, 2)
HEX = [(1, 0), (h, h), (-h, h), (-1, 0), (-h, -h), (h, -h)]
RT = [(1, 0), (h, h), (1, h)]
RB = [(1, 0), (h, -h), (1, -h)]
L, P, Q, C0 = (-1, 0), (-h, h), (-h, -h), (-1, h)


def cases():
    for u in (0, F(1, 4), h, F(5, 2)):
        x = -1-u
        box = (x, -h, 1, h)
        c, d, v = (x, h), (x, -h), (-F(5, 4), -F(1, 4))
        if not u:
            foot = (-F(5, 8), F(3, 8))
            yield box, [RT, RB, [L, c, foot], [P, c, foot], [L, Q, d]], "8"
        elif u == h:
            for i, a in enumerate([L, Q, d]):
                b, e = [p for p in [L, Q, d] if p != a]
                mid = tuple(F(l+r, 2) for l, r in zip(b, e))
                yield box, [RT, RB, [P, c, d], [a, b, mid], [a, e, mid]], "10" + "abc"[i]
        else:
            f = v if u < h else c
            yield box, [RT, RB, [P, c, v], [L, Q, v], [d, f, Q]], "9" if u < h else "18"
    yield (-1, -2, 1, h), [RT, RB, [L, P, C0], [L, (-1, -2), (1, -2)],
                            [Q, (1, -h), (1, -2)]], "15"


def turn(a, b, c):
    return (b[0]-a[0])*(c[1]-a[1]) - (b[1]-a[1])*(c[0]-a[0])


def separates(p, q):
    for a, b in zip(p, p[1:]+p[:1]):
        if all(turn(a, b, x)*turn(a, b, y) <= 0 for x in p for y in q):
            return True
    return False


def verify(box, tiles):
    x, y, r, t = box
    for tri in tiles:
        a, b, c = sorted((i-k)**2 + 3*(j-l)**2 for (i, j), (k, l) in combinations(tri, 2))
        assert a > 0 and b == 3*a and c == 4*a
    faces = [HEX] + tiles
    assert all(x <= i <= r and y <= j <= t for p in faces for i, j in p)
    assert sum(abs(sum(turn((0, 0), a, b) for a, b in zip(p, p[1:]+p[:1])))
               for p in faces) == 2*(r-x)*(t-y)
    for p, q in combinations(faces, 2):
        assert separates(p, q) or separates(q, p)


def main():
    lines = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1040 500">',
             '<title>Seven ways to surround a regular hexagon with five similar triangles</title>',
             '<rect width="1040" height="500" fill="#fcfbf7"/>']
    for i, (box, tiles, label) in enumerate(cases()):
        verify(box, tiles)
        x, y, r, t = box
        scale = min(228/(r-x), 184/(sqrt(3)*(t-y)))
        center = [130, 390, 650, 910, 175, 525, 875][i]
        row = 108 if i < 4 else 358
        if i == 5:
            scale = 305/(r-x)
        for face, color in zip([HEX]+tiles, ["#ffe099", "#9fcfe8", "#76b4ca", "#8cbbdd",
                                              "#c5e0ef", "#68b2c1"]):
            pts = " ".join(f"{center+(a-(r+x)/2)*scale:.3f},{row+((t+y)/2-b)*scale*sqrt(3):.3f}"
                           for a, b in face)
            lines.append(f'<polygon points="{pts}" fill="{color}" stroke="#163856" '
                         'stroke-width="1.4" stroke-linejoin="round"/>')
        lines.append(f'<text x="{center}" y="{row+122}" font-family="serif" font-size="20" '
                     f'text-anchor="middle" fill="#163856">{label}</text>')
    OUT.write_text("\n".join(lines + ["</svg>", ""]), encoding="utf-8", newline="\n")
    print("All seven drawings passed the exact triangle, area, containment and separation tests.")


if __name__ == "__main__":
    main()
