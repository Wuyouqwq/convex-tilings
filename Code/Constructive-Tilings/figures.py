"""Regenerate the four SVG plates or compare them with the published files."""

import argparse
from html import escape
from math import sqrt
from pathlib import Path
from xml.etree import ElementTree

import holes
import pell
from geometry import area2, polygon, require

DEST = Path(__file__).resolve().parents[2] / "Figures"
PAPER, INK, TEXT = "#fcfbf7", "#163449", "#38536a"
CAP = ("#bcd1e5", "#d4e2ef", "#bfd5e7")
RING = ("#87cec4", "#adddd1", "#96d1bf")
GOLD, RUST, GUIDE = "#f7d68f", "#a74425", "#ced8db"
SERIF, SANS = "Georgia, 'Times New Roman', serif", "Arial, Helvetica, sans-serif"


def value(z):
    """Only the renderer rounds, after all geometry has been checked."""
    if isinstance(z, holes.Q3):
        return float(z.u) + sqrt(3) * float(z.v)
    return float(z)


class SVG:
    def __init__(self, width, height, title, description):
        self.items = [
            f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
            f'viewBox="0 0 {width} {height}" role="img" aria-labelledby="title description">',
            f'<title id="title">{escape(title)}</title>',
            f'<desc id="description">{escape(description)}</desc>',
            f'<rect width="{width}" height="{height}" fill="{PAPER}"/>',
        ]

    def text(self, x, y, content, size=20, anchor="start", color=INK,
             font=SERIF, italic=False, bold=False):
        self.items.append(
            f'<text x="{x:.3f}" y="{y:.3f}" font-size="{size}" font-family="{font}" '
            f'font-style="{"italic" if italic else "normal"}" '
            f'font-weight="{"bold" if bold else "normal"}" fill="{color}" '
            f'text-anchor="{anchor}">{escape(content)}</text>'
        )

    def line(self, a, b, color=INK, width=2, dashed=False):
        dash = ' stroke-dasharray="9 6"' if dashed else ""
        self.items.append(
            f'<line x1="{a[0]:.4f}" y1="{a[1]:.4f}" x2="{b[0]:.4f}" y2="{b[1]:.4f}" '
            f'stroke="{color}" stroke-width="{width}"{dash}/>'
        )

    def dot(self, p, radius=3.5, color=INK):
        self.items.append(
            f'<circle cx="{p[0]:.4f}" cy="{p[1]:.4f}" r="{radius}" fill="{color}"/>'
        )

    def shape(self, points, fill, width=2):
        data = " ".join(f"{x:.4f},{y:.4f}" for x, y in points)
        self.items.append(f'<polygon points="{data}" fill="{fill}" stroke="{INK}" '
                          f'stroke-width="{width}" stroke-linejoin="round"/>')

    def heading(self, x, y, letter, title):
        self.text(x, y, letter, 19, color=RUST, font=SANS, bold=True)
        self.text(x+30, y+1, title, 25)

    def key(self, x, y, color, label):
        if color == RUST:
            self.line((x, y-6), (x+30, y-6), RUST, 3.6, True)
        else:
            self.shape(((x, y-20), (x+28, y-20), (x+28, y+1), (x, y+1)), color, 1.5)
        self.text(x+41, y-2, label, 19, color=TEXT, font=SANS)

    def finish(self):
        content = "\n".join(self.items + ["</svg>", ""])
        ElementTree.fromstring(content)
        return content


class View:
    """Map a mathematical box to a viewport, preserving the aspect ratio."""
    def __init__(self, svg, box, left, top, height):
        x0, y0, x1, y1 = map(value, box)
        self.svg = svg
        self.k = height / (y1 - y0)
        self.dx, self.dy = left - self.k*x0, top + self.k*y1
        self.left, self.right = left, left + self.k*(x1-x0)
        self.top, self.bottom = top, top + height

    def xy(self, p):
        return self.dx + self.k*value(p[0]), self.dy - self.k*value(p[1])

    def face(self, poly, fill):
        self.svg.shape(map(self.xy, poly), fill)

    def frame(self):
        self.svg.shape(((self.left, self.top), (self.right, self.top),
                        (self.right, self.bottom), (self.left, self.bottom)), "none", 3)

    def diagram(self, drawing):
        for group, colors in ((drawing.caps, CAP), (drawing.rings, RING)):
            for i, face in enumerate(group):
                self.face(face, colors[i % 3])
        for face in drawing.holes:
            self.face(face, GOLD)
        self.frame()


def nine_plate():
    s = SVG(1000, 473, "Two widths for nine congruent quadrilaterals",
            "The caps are blue and the ring is green. Each amber triangle at the "
            "bottom touches the wall on a red dashed interval. The two rows "
            "have equal height. Their widths are 4 sqrt(3) and 6 + 2 sqrt(3).")
    for narrow, left, letter, title, width in (
        (True, 44, "A", "Reflected cap", "4√3"),
        (False, 455, "B", "Half-turned cap", "6 + 2√3"),
    ):
        drawing = holes.nine(narrow)
        v = View(s, drawing.box, left, 72, 318)
        s.heading(left, 44, letter, title)
        s.text(v.right, 45, width, 23, "end", color=TEXT)
        v.diagram(drawing)
        contact = [v.xy(p) for p in drawing.holes[0] if p[1] == 0]
        s.line(*contact, RUST, 4.5, True)
        for p in contact:
            s.dot(p, 4.5, RUST)
    s.key(113, 445, CAP[0], "End caps")
    s.key(316, 445, RING[0], "Ring")
    s.key(478, 445, GOLD, "Equilateral fillers")
    s.key(745, 445, RUST, "Wall contact")
    return s.finish()


def twenty_one_plate():
    s = SVG(1000, 760, "Twenty-one quadrilaterals and four separated holes",
            "Four blue end caps and three green rings surround four amber holes. "
            "The large hole has a horizontal side on the internal seam. At right "
            "are the labelled end cap and the three-tile ring with arms x and y.")
    s.heading(42, 43, "A", "Four separated holes")
    drawing = holes.twenty_one()
    v = View(s, drawing.box, 42, 74, 606)
    v.diagram(drawing)
    s.line(v.xy((0, 0)), v.xy((holes.W, 0)), RUST, 3.8, True)
    s.line((562, 25), (562, 687), GUIDE, 1.6)
    s.line((598, 359), (960, 359), GUIDE, 1.6)

    s.heading(600, 43, "B", "Three-tile end cap")
    cap = holes.cap()
    v = View(s, (0, 0, 4, 6), 697, 80, 237)
    for i, tile in enumerate(cap):
        v.face(tile, CAP[i])
    u, o, p, m = cap[0]
    _, _, t, l = cap[1]
    _, _, q, b = cap[2]
    for pt, label, dx, dy in (
        (b, "B", -16, 3), (q, "Q", 13, -2), (l, "L", 17, 1),
        (t, "T", 18, 4), (m, "M", 19, 14), (p, "P", 3, 25),
        (o, "O", -15, 17), (u, "U", -18, 6),
    ):
        x, y = v.xy(pt)
        s.dot((x, y), 3.3)
        s.text(x+dx, y+dy, label, 20, "middle", italic=True)

    s.heading(600, 401, "C", "Three-tile ring")
    big = polygon(holes.point(0, 0), holes.point(6, 0), holes.point(3, 3*holes.R))
    tiles, center = holes.ring(big)
    v = View(s, (0, 0, 6, 3*holes.R), 650, 426, 224)
    for i, tile in enumerate(tiles):
        v.face(tile, RING[i])
    v.face(center, GOLD)
    split, bottom = v.xy((holes.X, 0))
    for x in (v.left, split, v.right):
        s.dot((x, bottom), 3.2)
    s.text((v.left + split)/2, bottom+27, "x", 22, "middle", italic=True)
    s.text((v.right + split)/2, bottom+27, "y", 22, "middle", italic=True)
    s.text(split+14, v.xy((0, (holes.A+holes.B)/2))[1]+6, "d", 21, italic=True)

    s.key(122, 733, CAP[0], "End caps")
    s.key(327, 733, RING[0], "Rings")
    s.key(501, 733, GOLD, "Holes")
    s.key(682, 733, RUST, "Internal seam")
    return s.finish()


def pell_plate():
    s = SVG(1000, 439, "Seventeen triangles in each of two frames",
            "For p = 3 and q = 2 the nine blue triangles and eight amber triangles "
            "each occupy half the frame. The seam is a diagonal in the square and "
            "a V in the rectangle.")
    for rect, left, letter, title in ((False, 43, "A", "Square"), (True, 385, "B", "Rectangle of ratio 2 to 1")):
        drawing = pell.drawing(3, 2, rect, mask=10)
        s.heading(left, 42, letter, title)
        v = View(s, drawing.box, left, 68, 286)
        smaller = min(map(area2, drawing.triangles))
        for triangle in drawing.triangles:
            v.face(triangle, CAP[0] if area2(triangle) == smaller else GOLD)
        for p, q in zip(drawing.seam, drawing.seam[1:]):
            s.line(v.xy(p), v.xy(q), RUST, 3.7)
        v.frame()
    s.key(137, 413, CAP[0], "9 smaller triangles")
    s.key(439, 413, GOLD, "8 larger triangles")
    s.text(823, 411, "R = 9/8", 24, "middle", italic=True)
    return s.finish()


def eleven_plate():
    s = SVG(530, 530, "Eleven isosceles right triangles",
            "Labels match the coordinates in the table. The last five triangles, "
            "in amber, occupy the small pentagon at the left of the square.")
    v = View(s, (0, 0, 14, 14), 12, 12, 506)
    for i, tile in enumerate(pell.eleven(), 1):
        v.face(tile, CAP[(i-1) % 3] if i <= 6 else (GOLD if i % 2 else "#f9e6bb"))
        x = sum(value(u) for u, _ in tile)/3
        y = sum(value(w) for _, w in tile)/3
        size = 24 if i <= 6 else 17
        cx, cy = v.xy((x, y))
        s.text(cx, cy+size*0.34, str(i), size, "middle")
    v.frame()
    return s.finish()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true",
                        help="check published SVGs without writing files")
    args = parser.parse_args()
    holes.verify()
    pell.verify()
    plates = {
        "triangular-holes-nine.svg": nine_plate(),
        "triangular-holes-21.svg": twenty_one_plate(),
        "pell-seventeen.svg": pell_plate(),
        "pell-eleven.svg": eleven_plate(),
    }
    if not args.check:
        DEST.mkdir(exist_ok=True)
    for name, content in plates.items():
        path = DEST / name
        if args.check:
            require(path.read_text(encoding="utf-8") == content, f"Stale SVG {name}")
            print("Verified", name)
        else:
            path.write_text(content, encoding="utf-8", newline="\n")
            print("Wrote", name)


if __name__ == "__main__":
    main()
