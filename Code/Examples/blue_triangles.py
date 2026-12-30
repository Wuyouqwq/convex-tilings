"""Construct the 5, 8 and 9 blue-tile examples and check the illustration."""
from itertools import combinations
from math import sqrt
from pathlib import Path

H = sqrt(3) / 2
T = sqrt(2 - sqrt(3))
OUT = Path(__file__).resolve().parents[2] / "Figures" / "blue-triangles.svg"


def equilateral(a, b, toward):
    mid = (a + b) / 2
    return min((mid + s * 1j * H * (a - b) for s in (-1, 1)),
               key=lambda p: abs(p - toward))


def strip(m, flip=False):
    """Vertices in C, with the lower left corner at the origin."""
    peaks = [i + .5 + H * 1j for i in range(m)]
    top = [i + 1j for i in range(m + 1)]
    left, right = 1 - H + .5j, m - 1 + H + .5j
    blue = [(0, 1j, left), (m, m + 1j, right), (m, right, peaks[-1])]
    yellow = [(1j, left, peaks[0]), (m + 1j, right, peaks[-1])]
    for i, e in enumerate(peaks):
        blue.append((top[i], top[i+1], e))
        if i:
            blue.append((peaks[i-1], e, top[i]))
            yellow.extend([(peaks[i-1], e, i), (i, i+1, e)])
    if flip:
        for a in (0, peaks[0]):
            f = equilateral(left, a, 1)
            yellow.append((a, f, left))
            blue.extend([(a, f, 1), (left, f, 1)])
    else:
        blue.append((0, left, peaks[0]))
        yellow.append((0, 1, peaks[0]))
    return blue, yellow


def det(a, b):
    return (a.conjugate() * b).imag


def separated(p, q):
    for a, b in combinations(p, 2):
        c = next(z for z in p if z not in (a, b))
        if all(det(b-a, c-a) * det(b-a, z-a) < 1e-10 for z in q):
            return True
    return False


def verify(m, blue, yellow):
    for p in blue + yellow:
        a, b, c = sorted(abs(z-w) for z, w in combinations(p, 2))
        assert abs(a-b) < 1e-10
        if p in blue:
            assert abs(a-T) + abs(c-1) < 1e-10
        else:
            assert abs(a-c) < 1e-10
        assert all(0 <= z.real <= m and 0 <= z.imag <= 1 for z in p)
    for p, q in combinations(blue + yellow, 2):
        assert separated(p, q) or separated(q, p)
    assert abs(sum(abs(det(b-a, c-a))/2 for a, b, c in blue + yellow) - m) < 1e-10


def main():
    lines = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 980 246">',
             '<title>Five or eight congruent blue triangles in a square, and nine in a strip</title>',
             '<rect width="980" height="246" fill="#fcfbf7"/>']
    for m, flip, x, expected in [(1, False, 16, 5), (1, True, 220, 8), (3, False, 424, 9)]:
        blue, yellow = strip(m, flip)
        verify(m, blue, yellow)
        assert len(blue) == expected
        for group, color in ((blue, "#6faad7"), (yellow, "#ffdf85")):
            for face in group:
                pts = " ".join(f"{x+180*z.real:.4f},{196-180*z.imag:.4f}" for z in face)
                lines.append(f'<polygon points="{pts}" fill="{color}" stroke="#153554" '
                             'stroke-width="1.45" stroke-linejoin="round"/>')
        lines.append(f'<text x="{x+90*m}" y="226" font-family="serif" font-size="18" '
                     f'text-anchor="middle" fill="#153554">{expected} blue</text>')
    OUT.write_text("\n".join(lines + ["</svg>", ""]), encoding="utf-8", newline="\n")
    print("Three drawings checked numerically.")


if __name__ == "__main__":
    main()
