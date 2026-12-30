"""Three extremal angle drawings. Coordinates in C, y increasing upwards."""
from itertools import combinations
from math import acos, degrees, sqrt
from pathlib import Path

OUT = Path(__file__).resolve().parents[2] / "Figures" / "extremal-angles.svg"
H = sqrt(3) / 2
BLUE, PALE, GOLD = "#87bedb", "#d1e9ef", "#ffdf85"


def examples():
    a, b, c, d = 0j, 1+0j, 1j, 1+1j
    t = (3-sqrt(3))/6
    f, g = 1-t+t*1j, t+(1-t)*1j
    yield 1, 120, [(BLUE, (u, v, w)) for u, v, w in
                  ((a, b, f), (b, d, f), (d, a, f), (a, g, c), (g, d, c), (g, a, d))], (
                      ("", f), ("", g))

    b, d = 2+0j, 2+1j
    p, q = .5+H*1j, 1.5+H*1j
    f, g = 1-H+.5j, 1+H+.5j
    yield 2, 150, [
        (BLUE, (a, f, c)), (BLUE, (a, p, f)), (BLUE, (b, g, q)),
        (BLUE, (b, d, g)), (PALE, (c, p, q, d)), (GOLD, (c, f, p)),
        (GOLD, (d, q, g)), (GOLD, (a, 1, p)), (GOLD, (1, q, p)), (GOLD, (1, b, q))
    ], (("P", p), ("Q", q), ("F", f), ("G", g))

    b, d = 4.5+0j, 4.5+1j
    u, v = H+.5j, b-H+.5j
    s, t = 1.6+.5j, 2.9+.5j
    yield 4.5, 150, [
        (GOLD, (a, u, c)), (GOLD, (b, d, v)), (PALE, (a, s, u)),
        (BLUE, (a, b, s)), (PALE, (b, v, s)), (PALE, (c, u, t)),
        (BLUE, (c, t, d)), (PALE, (d, t, v))
    ], (("U", u), ("V", v), ("S", s), ("T", t))


def det(a, b):
    return (a.conjugate()*b).imag


def edges(p):
    return zip(p, p[1:]+p[:1])


def separates(p, q):
    return any(all(det(b-a, c-a) <= 1e-9 for c in q) for a, b in edges(p))


def angles(p):
    for a, b, c in zip(p[-1:]+p[:-1], p, p[1:]+p[:1]):
        z = (c-b)/(a-b)
        assert det(b-a, c-b) > 0
        yield degrees(acos(z.real/abs(z)))


def check(w, target, faces):
    area = 0
    for color, p in faces:
        assert all(0 <= z.real <= w and 0 <= z.imag <= 1 for z in p)
        area += sum(det(a, b) for a, b in edges(p))/2
        aa = sorted(angles(p))
        if color == GOLD:
            assert all(abs(a-60) < 1e-8 for a in aa)
        elif len(p) == 4:
            assert all(abs(a-b) < 1e-8 for a, b in zip(aa, (15, 15, 165, 165)))
        elif target == 120:
            assert abs(aa[-1]-120) < 1e-8
        else:
            assert aa[-1] >= 150-1e-8
    assert abs(area-w) < 1e-8
    for (_, p), (_, q) in combinations(faces, 2):
        assert separates(p, q) or separates(q, p)


def main():
    lines = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 950 360">',
             '<title>Six triangles at 120 degrees, five blue polygons and an eight-triangle strip</title>',
             '<rect width="950" height="360" fill="#fcfbf7"/>']
    layouts = [(190, 16, 146, "Six triangles"),
               (470, 16, 146, "Five blue tiles"),
               (218.5, 204, 114, "Six blue triangles and two equilateral triangles")]
    for (w, target, faces, notes), (origin, base, scale, caption) in zip(examples(), layouts):
        check(w, target, faces)
        y = base+scale+24

        def pos(z):
            return origin+z.real*scale, base+(1-z.imag)*scale
        for color, p in faces:
            pts = " ".join("%.4f,%.4f" % pos(z) for z in p)
            lines.append(f'<polygon points="{pts}" fill="{color}" stroke="#173957" '
                         'stroke-width="1.55" stroke-linejoin="round"/>')
        for label, z in notes:
            u, v = pos(z)
            lines.append(f'<circle cx="{u:.3f}" cy="{v:.3f}" r="2.85" fill="#133550"/>')
            if label:
                dx = -11 if label in ("F", "V") else 10 if label in ("G", "U") else 0
                dy = 17 if label in ("P", "Q", "S") else -8
                lines.append(f'<text x="{u+dx:.3f}" y="{v+dy:.3f}" text-anchor="middle" '
                             f'font-family="serif" font-style="italic" font-size="15">{label}</text>')
        lines.append(f'<text x="{origin+w*scale/2}" y="{y}" text-anchor="middle" '
                     f'fill="#173957" font-family="serif" font-size="18">{caption}</text>')
    OUT.write_text("\n".join(lines+["</svg>", ""]), encoding="utf8", newline="\n")
    print("Three frames checked numerically: 6, 10 and 8 tiles.")


if __name__ == "__main__":
    main()
