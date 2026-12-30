"""Regenerate two SVG figures and check their numerical geometry.

The coordinates use floating point. The contraction and sign proofs live
in separate scripts. With no arguments this program writes nothing.
"""
from argparse import ArgumentParser
from cmath import exp
from itertools import combinations
from math import cos, radians, sin, sqrt
from pathlib import Path

from thirteen import FRAME, PARAMS, position

if not __debug__:
    raise RuntimeError("Run Python without -O or -OO to enable the checks.")


def u(degrees):
    return exp(1j*radians(degrees))


def polygon(start, steps):
    points = [start]
    for a in steps:
        if a:
            points.append(points[-1] + a)
    assert abs(points[-1]-start) < 1e-9
    return points[:-1]


def neg(steps):
    return [-z for z in reversed(steps)]


def rect(lo, hi):
    return [lo, complex(hi.real, lo.imag), hi, complex(lo.real, hi.imag)]


def assemble(w, v, b, first, p0, side, corners):
    faces = [("corner", r) for r in corners]
    q = []
    start = p0
    for j in range(6):
        q.append(start+w[j])
        path = [w[j], -v[j-2], b[j], v[j], -w[(j+1) % 6]]
        d = sum(path)
        h = complex(d.real, 0)
        moves = [h, d-h] if first[j] % 2 == 0 else [d-h, h]
        faces.append(("outer"+str(j % 2), polygon(start, moves+neg(path))))
        start += d
    assert abs(start-p0) < 1e-9
    for j in range(6):
        a = v[j]
        origin = q[(j+1) % 6]-a
        for color, p, c in [("swap1", origin, -v[j-1]),
                            ("swap2", origin-v[j-1], b[(j+1) % 6])]:
            if a and c:
                faces.append((color, polygon(p, [a, c, -a, -c])))
    faces.append(("center", polygon(q[0]-v[4]-v[5], b)))
    return [(color, [z/side for z in face]) for color, face in faces]


def thirteen():
    arrows = {key: complex(*position(*params)[0]) for key, params in PARAMS.items()}
    w = [arrows["w"+str(j)] for j in range(6)]
    b = [arrows["b"+str(j)] for j in range(3)]
    b += [-z for z in b]
    v = [arrows.get("v"+str(j), 0j) for j in range(6)]
    d = [w[j]-v[j-2]+b[j]+v[j]-w[(j+1) % 6] for j in range(6)]
    p0 = complex(d[5].real, 0)
    side = (d[0]+d[1]+d[5]).real
    p1 = p0+d[0]
    p4 = p0+sum(d[:4])
    corners = [rect(complex(p1.real, 0), complex(side, p1.imag)),
               rect(complex(0, p4.imag), complex(p4.real, side))]
    return assemble(w, v, b, FRAME, p0, side, corners)


def twenty_one(m):
    rho = 1-cos(radians(12))
    length = 2-rho
    side = 2*length*cos(radians(15))
    h = length*sin(radians(15))

    def arrow(k):
        q, j = divmod(k, 3)
        return (1j)**q * (1, rho, 1)[j] * u(m*(3, 45, 87)[j])

    w = [arrow(2*j+1)/2 for j in range(6)]
    b = [arrow(2*j-1) for j in range(6)]
    v = [sqrt(3)/2 * arrow(2*j-2) for j in range(6)]
    p0 = h*(1+1j)
    corners = [rect(0j, p0), rect((side-h)*(1+1j), side*(1+1j))]
    return assemble(w, v, b, [3, 0, 1, 1, 2, 3], p0, side, corners)


def thirty_seven(m):
    a = 4.5*m
    q, h = 1+sqrt(2), 1/sqrt(2)
    b = sqrt(q*q+1)*(1-cos(radians(18)))/sqrt(2)
    A, B, C = q*u(a-90), b*u(-45), q*u(-a)
    D, E, F, G = q*u(a), b*u(45), q*u(90-a), sqrt(2)*b*u(45)
    arrows = dict(zip("ABCDEFG", (A, B, C, D, E, F, G)))
    S, K = [F/q, E, D, C, B, A/q], [1j*D/q, F, G, D, C/q]
    length = sum(S).real
    side = q*length
    sector = [("outer0", polygon(complex(-length/2, -side/2), [length]+neg(S))),
              ("outer1", polygon(complex(length/2, -side/2),
                                 [h*length, 1j*h*length]+neg(K)))]
    word = "AEDCBFG"
    for j, segment in enumerate(("AE", "AD", "BF", "ACF", "BG", "AG", "CG")):
        start = sum(arrows[t] for t in word)/(1j-1)
        i = word.index(segment)
        v = [arrows[t] for t in segment]
        p = start+sum(arrows[t] for t in word[:i])
        sector.append(("swap"+str(1+j % 2), polygon(p, v+[-z for z in v])))
        word = word.replace(segment, segment[::-1])
        if j >= 4:
            assert abs(arrows[word[-1]]+1j*arrows[word[0]]) < 1e-12
            word = word[1:-1]
    assert word == "G"
    faces = [(color, [(1j)**j*z for z in face]) for j in range(4)
             for color, face in sector]
    faces.append(("center", polygon(G/(1j-1), [G, 1j*G, -G, -1j*G])))
    return [(color, [z/side+complex(.5, .5) for z in face]) for color, face in faces]


def det(a, b):
    return (a.conjugate()*b).imag


def edges(face):
    return zip(face, face[1:]+face[:1])


def separated(a, b):
    return any(max(det(q-p, r-p) for r in right) <= 1e-10
               for left, right in [(a, b), (b, a)] for p, q in edges(left))


def check(faces, count, frequencies):
    assert len(faces) == count
    area, coordinates, incidence = 0, [], {}

    def index(z):
        for j, coord in enumerate(coordinates):
            if abs(coord-z) < 1e-9:
                return j
        coordinates.append(z)
        return len(coordinates)-1

    for j, (_, face) in enumerate(faces):
        for p, q in edges(face):
            assert min(p.real, p.imag) >= -1e-9 and max(p.real, p.imag) <= 1+1e-9
            assert all(det(q-p, r-p) > 1e-14 for r in face if r != p and r != q)
            area += det(p, q)/2
            a, b = index(p), index(q)
            assert a != b and (a, b) not in incidence
            incidence[a, b] = j
        for m in frequencies:
            error = sum(abs(q-p)*((q-p)/abs(q-p))**m for p, q in edges(face))
            assert abs(error) < 1e-9
    for a, b in incidence:
        if (b, a) in incidence:
            continue
        z = (coordinates[a]+coordinates[b])/2
        assert min(abs(z.real), abs(z.imag), abs(z.real-1), abs(z.imag-1)) < 1e-9
    assert abs(area-1) < 1e-9
    assert all(separated(a, b) for (_, a), (_, b) in combinations(faces, 2))
    print("Numerical check:", count, "faces,", len(coordinates), "vertices,",
          count*(count-1)//2, "separated pairs")
    return incidence


COLORS = {"outer0": "#d5e8f4", "outer1": "#b0d7de", "corner": "#f4eada",
          "swap1": "#f6ca83", "swap2": "#ee9572", "center": "#397f9e"}


def svg(panels):
    width = 600*len(panels)
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="630" '
           f'viewBox="0 0 {width} 630" role="img" aria-labelledby="title">',
           '<title id="title">' + ' · '.join(name for name, _ in panels) + '</title>',
           f'<rect width="{width}" height="630" fill="white"/>']
    for n, (name, faces) in enumerate(panels):
        x0 = 600*n+22
        out.append(f'<text x="{x0+278}" y="40" text-anchor="middle" '
                   'font-family="Cambria,Georgia,serif" font-size="31" '
                   f'fill="#17334c">{name}</text>')
        out.append('<g stroke="#19354d" stroke-width="1.25" stroke-linejoin="round">')
        for color, face in faces:
            points = " ".join(f"{x0+556*p.real:.5f},{612-556*p.imag:.5f}" for p in face)
            out.append(f'  <polygon fill="{COLORS[color]}" points="{points}"/>')
        out += ['</g>', f'<rect x="{x0}" y="56" width="556" height="556" '
                'fill="none" stroke="#19354d" stroke-width="2.25"/>']
    return "\n".join(out+['</svg>', ''])


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--write", type=Path, metavar="DIRECTORY",
                        help="Write the two figures to an existing directory.")
    args = parser.parse_args()
    a, b, c = thirteen(), twenty_one(1), twenty_one(9)
    d, e = thirty_seven(1), thirty_seven(9)
    check(a, 13, (1, 5, 9))
    for original, image, count in [(b, c, 21), (d, e, 37)]:
        i = check(original, count, (1, 5, 9))
        j = check(image, count, (1,))
        assert i == j
        for (_, old), (_, new) in zip(original, image):
            for (p, q), (x, y) in zip(edges(old), edges(new)):
                z = q-p
                assert abs(abs(z)*(z/abs(z))**9-(y-x)) < 1e-9
    if args.write is not None:
        if not args.write.is_dir():
            parser.error("The output directory does not exist.")
        for suffix, panels in [
                ("Squares", [("13 pieces", a), ("21 pieces", b),
                             ("21 pieces after ×9", c)]),
                ("Reversals", [("37 pieces", d), ("37 pieces after ×9", e)])]:
            path = args.write / ("Five-Nine-"+suffix+".svg")
            path.write_bytes(svg(panels).encode("utf-8"))
            print("Wrote", path.name)


if __name__ == "__main__":
    main()
