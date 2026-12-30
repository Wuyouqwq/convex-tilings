"""Small exact witnesses for the paper on odd square tilings. Python 3.10+."""

from collections import Counter, defaultdict
from itertools import combinations, product
from pathlib import Path
import sys

# Coordinates increase to the right and UP. A tile is (left, bottom, width,
# height). Centers are doubled in numerical checks, never rounded.
A = ("VHH", "VHH", "VVH")
B = ("VHH", "VVH", "VVH")
C = ("HHV", "VVH", "VVH")
D = ("VHH", "VVH", "HVV")


def blocks(rows):
    tiles = []
    for j, row in enumerate(reversed(rows)):
        for i, letter in enumerate(row):
            assert letter in "HV"
            for k in range(3):
                if letter == "H":
                    tiles.append((3*i, 3*j+k, 3, 1))
                else:
                    tiles.append((3*i+k, 3*j, 1, 3))
    return tiles


def puzzle():
    # Equal letters denote the three cells of one bar.
    rows = ("TZZZVW000", "TXXXVWYYY", "TUUUVWOPQ",
            "RRRSSSOPQ", "HIJNNNOPQ", "HIJLLLMMM",
            "HIJBKKKDE", "FFFBGGGDE", "AAABCCCDE")
    cells = defaultdict(list)
    for y, row in enumerate(reversed(rows)):
        for x, name in enumerate(row):
            cells[name].append((x, y))
    result = []
    for points in cells.values():
        xs, ys = zip(*points)
        result.append((min(xs), min(ys), max(xs)-min(xs)+1, max(ys)-min(ys)+1))
    return result


def layers(p, q, k, short=False):
    assert 3 <= p < q and p % 2 and q % 2 and k >= 3 and k % 2
    length = p*q
    if short:
        assert (p, q, k) == (3, 5, 3)
        first = "BA"*5+"A"
        words = first, first[::-1]
    else:
        inner = ("A"*(p-2) + "B" + "A"*(p-1) + "B"*(q-3) + "ABA"
                 + ("B"*(q-1) + "A"*(p-1) + "BA")*((k-3)//2))
        words = "A"+inner+"B", "B"+inner+"A"
    tiles = []
    for i in range(k):
        y = 0
        for letter in words[i % 2]:
            w, h = (p, q) if letter == "A" else (q, p)
            for x in range(i*length, (i+1)*length, w):
                tiles.append((x, y, w, h))
            y += h
        assert y == k*length
    return tiles


def check(tiles, side, p, q):
    assert len(tiles)*p*q == side**2
    cells = set()
    for x, y, w, h in tiles:
        assert sorted((w, h)) == [p, q]
        assert 0 <= x < x+w <= side and 0 <= y < y+h <= side
        for pos in product(range(x, x+w), range(y, y+h)):
            assert pos not in cells
            cells.add(pos)
    assert len(cells) == side**2


def proper_squares(tiles, side):
    # All corners of a square of whole tiles are lattice points here.
    # It suffices to test all integer positions and sizes. A tile meeting
    # the open square must lie wholly inside it.
    for size in range(1, side):
        for x, y in product(range(side-size+1), repeat=2):
            for a, b, w, h in tiles:
                if x >= a+w or y >= b+h or a >= x+size or b >= y+size:
                    continue
                if a < x or b < y or a+w > x+size or b+h > y+size:
                    break
            else:
                yield x, y, size


def centers(tiles):
    return {(2*x+w-9, 2*y+h-9) for x, y, w, h in tiles}


def distances(points):
    return Counter((x-u)**2+(y-v)**2 for (x, y), (u, v) in combinations(points, 2))


def images(points):
    for sx, sy in product((-1, 1), repeat=2):
        yield {(sx*x, sy*y) for x, y in points}
        yield {(sx*y, sy*x) for x, y in points}


def recover(points):
    # Specialized to the displayed 9 by 9 example, with frame and
    # dimensions inferred from the doubled coordinates as in the paper.
    assert min(distances(points)) == 4
    assert sum(x for x, _ in points) == sum(y for _, y in points) == 0
    side = 1 + max(max(abs(x), abs(y)) for x, y in points)
    assert side == 9 and side**2 == len(points)*3
    cells = set(product(range(side), repeat=2))
    for x, y in sorted(points):
        cx, cy = x+side, y+side
        probe = cx-3, cy
        wide = any(2*i <= probe[0] <= 2*i+2 and 2*j <= probe[1] <= 2*j+2
                   for i, j in cells)
        w, h = (3, 1) if wide else (1, 3)
        left, bottom = (cx-w)//2, (cy-h)//2
        for cell in product(range(left, left+w), range(bottom, bottom+h)):
            cells.remove(cell)
        yield left, bottom, w, h
    assert not cells


def verify():
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    tiles = puzzle()
    check(tiles, 9, 1, 3)
    assert sorted(recover(centers(tiles))) == sorted(tiles)
    for line in range(1, 9):
        assert any(x < line < x+w for x, y, w, h in tiles)
        assert any(y < line < y+h for x, y, w, h in tiles)
    print("Recovered 27 bars. No straight cut crosses the frame along seams.")
    for first, second in ((A, B), (C, D)):
        for rows in (first, second):
            check(blocks(rows), 9, 1, 3)
        s, t = centers(blocks(first)), centers(blocks(second))
        assert t not in images(s)
        assert distances(s) == distances(t) and sum(distances(s).values()) == 351
        assert distances(s-{(0, 0)}) == distances(t-{(0, 0)})
        if first == A:
            assert len(s & t) == 25
        else:
            for a, b in ((1, 0), (0, 1), (1, 1), (1, -1)):
                assert sorted(a*x+b*y for x, y in s) == sorted(a*x+b*y for x, y in t)
    print("Both pairs are incongruent. Each pair agrees in all 351 distances.")
    print("The second pair also agrees in four projection multisets.")
    for short in (True, False):
        tiles = layers(3, 5, 3, short)
        check(tiles, 45, 3, 5)
        assert not any(proper_squares(tiles, 45))
    print("Both 135-tile constructions have no proper square of whole tiles.")


def diagram(name, panels, caption):
    """Render the proof diagrams as ordinary vector geometry."""
    width = 320*len(panels)
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} 326" width="{width}" height="326">',
           f'<title>{caption}</title>', '<rect width="100%" height="100%" fill="#fcfbf7"/>']
    for i, (tiles, side, mode, label) in enumerate(panels):
        unit = 270/side
        out.append(f'<g transform="translate({320*i+25},18)">')
        if mode != "dots":
            for x, y, w, h in tiles:
                fill = "#f3e2bd" if w > h else "#9bd7d4"
                out.append(f'<rect x="{x*unit:g}" y="{(side-y-h)*unit:g}" width="{w*unit:g}" height="{h*unit:g}" stroke="#193749" fill="{fill}" stroke-width="1.1"/>')
            out.append('<rect width="270" height="270" fill="none" stroke="#162e3d" stroke-width="2.3"/>')
        if mode != "plain":
            for x, y, w, h in tiles:
                out.append(f'<circle cx="{(x+w/2)*unit:g}" cy="{(side-y-h/2)*unit:g}" r="3.8" fill="#162e3d"/>')
        out.append(f'<text x="135" y="295" text-anchor="middle" font-size="16" font-family="Georgia,serif" fill="#132f42">{label}</text></g>')
    out.append('</svg>')
    path = Path(__file__).resolve().parents[2]/"Figures"/(name+".svg")
    path.write_text("\n".join(out)+"\n", encoding="utf-8")


def draw():
    diagram("square-questions", [
        (blocks(("HHH",)*3), 9, "plain", "A grid"),
        (blocks(("HHH", "HVH", "HHH")), 9, "plain", "One square turned"),
        (puzzle(), 9, "dots", "Only the centers remain")], "Three questions about 27 bars")
    diagram("reconstruction", [(puzzle(), 9, "dots", "The data"),
                               (puzzle(), 9, "both", "The unique tiling")], "Recovery from 27 points")
    diagram("same-distances", [(blocks(A), 9, "both", "A"),
                               (blocks(B), 9, "both", "B")], "A pair with the same distance multiset")
    diagram("locked-135", [(layers(3, 5, 3, True), 45, "plain", "135 tiles, no square to turn")],
            "A 45 by 45 square tiled with 135 rectangles")


if __name__ == "__main__":
    verify()
    if "--draw" in sys.argv:
        draw()
