"""Exact recovery from centroids of odd nonstrip square tilings, Python 3.10+.

python -B recovery.py           recovery examples and the lifted-point tests
python -B recovery.py --lists   also exhaust the 27-tile lists through five losses

No files are written. Use recover(N, points) for integer or rational input.
The geometric proofs and the limits of both enumerations are in the recovery
chapters of the square tiling paper. Run with assertions enabled.
"""

import argparse
from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from math import isqrt, lcm


def gaussian_gcd(z, w):
    """Euclidean division in Z[i], with both quotient coordinates rounded."""
    while w != (0, 0):
        x, y = z
        a, b = w
        d = a*a + b*b
        u = (2*(x*a + y*b) + d) // (2*d)
        v = (2*(y*a - x*b) + d) // (2*d)
        z, w = w, (x - u*a + v*b, y - u*b - v*a)
    return z


def lattice(points):
    """Return a mesh vector in the first quadrant and integer coordinates."""
    x0, y0 = points[0]
    diffs = [(x - x0, y - y0) for x, y in points]
    scale = lcm(*(v.denominator for p in diffs for v in p))
    vectors = [(int(x*scale), int(y*scale)) for x, y in diffs]
    a, b = 0, 0
    for z in vectors:
        a, b = gaussian_gcd((a, b), z)
    if not (a or b):
        raise ValueError("at least two distinct points are needed")
    while a <= 0 or b < 0:
        a, b = -b, a
    norm = a*a + b*b
    grid = []
    for x, y in vectors:
        i, r = divmod(a*x + b*y, norm)
        j, s = divmod(a*y - b*x, norm)
        assert r == s == 0
        grid.append((i, j))
    return (Fraction(a, scale), Fraction(b, scale)), grid


def complete(side, p, q, centers):
    """A placement is (i, j, width, height) in whole unit cells.

    The lower left unit cell has center (0,0). With the least remaining
    abscissa, test whether the cell just inside the proposed long left end
    is free. It has to be free for a horizontal tile. A vertical tile
    cannot have such a free cell, by the leftmost-center argument.
    """
    used = set()
    tiles = []
    for x, y in sorted(centers):
        test = x - q//2
        horizontal = test >= 0 and (test, y) not in used
        w, h = (q, p) if horizontal else (p, q)
        i, j = x - w//2, y - h//2
        if i < 0 or j < 0 or i+w > side or j+h > side:
            return None
        cells = set(product(range(i, i+w), range(j, j+h)))
        if used & cells:
            return None
        used.update(cells)
        tiles.append((i, j, w, h))
    if len(used) == side*side:
        return tuple(tiles)
    return None


def missing_centers(us, vs, visible):
    """Pair missing diagonal multisets. Equal readings are interchangeable."""
    if not us:
        yield ()
        return
    u = us[-1]
    for v in sorted(vs):
        point = (u+v)//2, (u-v)//2
        if not vs[v] or (u+v) % 2 or point in visible:
            continue
        vs[v] -= 1
        for others in missing_centers(us[:-1], vs, visible | {point}):
            yield (point,) + others
        vs[v] += 1


def recover(N, points):
    """List all nonstrip tilings compatible with at most floor(sqrt(N)) losses.

    Input points are pairs of integers or Fractions, in arbitrary order.
    Each output is (origin, mesh, side, p, q, tiles). Origin is the physical
    center of the lower left unit cell. Mesh is the physical vector for a
    unit step to the right. Turn it counterclockwise by 90 degrees for an
    upward step. Side and tile dimensions are counts of these steps.
    Each tile is encoded as in complete(). Suitable for modest exact examples.
    """
    if not isinstance(N, int) or N < 9 or N % 2 == 0:
        raise ValueError("expected an odd count of at least nine")
    points = list(points)
    if not 0 <= N - len(points) <= isqrt(N):
        raise ValueError("the erasure budget must lie in [0, floor(sqrt(N))]")
    if not all(isinstance(z, (int, Fraction)) for point in points for z in point):
        raise TypeError("use integers or Fraction coordinates")
    points = [(Fraction(x), Fraction(y)) for x, y in points]
    if len(set(points)) != len(points):
        raise ValueError("observations must be distinct")
    step, grid = lattice(points)
    dx, dy = step
    first = points[0]
    xs, ys = zip(*grid)
    u = Counter(x+y for x, y in grid)
    v = Counter(x-y for x, y in grid)
    peak = max(u.values())
    k = next((t for t in range(peak, isqrt(N)+1) if N % (t*t) == 0), None)
    if k is None:
        return
    side = N//k
    tile_area = N//(k*k)
    for p in range(1, isqrt(tile_area)+1):
        q, r = divmod(tile_area, p)
        if r or k*p == 1 or lcm(p, q) != tile_area:
            continue
        # Both diagonal lists have this profile up to translation.
        profile = Counter(i*p + j*q for i in range(k*q) for j in range(k*p))
        offset = (p+q)//2 - 1
        for x0 in range(max(xs)-side+1, min(xs)+1):
            for y0 in range(max(ys)-side+1, min(ys)+1):
                lower = x0 + y0 + offset
                other = x0 - y0 - (side-1) + offset
                rest_u = Counter({a+lower: b for a, b in profile.items()})
                rest_v = Counter({a+other: b for a, b in profile.items()})
                if not (u <= rest_u and v <= rest_v):
                    continue
                rest_u.subtract(u)
                rest_v.subtract(v)
                visible = set(grid)
                seen = set()
                for extra in missing_centers(list(rest_u.elements()), rest_v, visible):
                    full = frozenset(visible.union(extra))
                    if full in seen:
                        continue
                    seen.add(full)
                    drawing = complete(side, p, q, [(x-x0, y-y0) for x, y in full])
                    if drawing is not None:
                        origin = (first[0]+dx*x0-dy*y0, first[1]+dy*x0+dx*y0)
                        yield origin, step, side, p, q, drawing


def recovery_examples():
    # A 9 by 9 grid of bars with up to five erasures on a single row.
    # Apply a rational translation and a rotation combined with dilation.
    for count, expected in enumerate((1, 1, 2, 3, 5, 8)):
        lost = {0, 2, 4, 6, 8}
        erased = set(sorted(lost)[:count])
        points = [(Fraction(1, 7)+2*x-y, Fraction(1, 3)+x+2*y)
                  for x in range(9) for y in (1, 4, 7)
                  if y != 4 or x not in erased]
        answers = list(recover(27, points))
        assert len(answers) == expected, (count, len(answers))
        assert all(a[1:5] == ((2, 1), 9, 1, 3) for a in answers)
    # Removing a whole column allows the frame to shift one unit.
    points = [(x, y) for x in range(1, 9) for y in (1, 4, 7)]
    assert {a[0] for a in recover(27, points)} == {(0, 0), (1, 0)}
    # A grid in which the greatest common measure is smaller than both sides.
    points = [(x, y) for x in range(1, 15, 3) for y in range(2, 15, 5)]
    unique, = recover(15, [p for j, p in enumerate(points) if j not in {0, 4, 8}])
    assert unique[1:5] == ((1, 0), 15, 3, 5)
    print("Recovery examples: 1, 1, 2, 3, 5, 8 completions. Frame and mesh tests passed.")


def tetrahedron_data():
    """The three orbits of one loss from a 3 by 3 square grid."""
    for loss, zeros, counts in [((0, 0), 10, ({12}, {20})),
                                ((0, 1), 7, ({11, 12}, {18})),
                                ((1, 1), 8, ({15}, {23, 24}))]:
        points = set(product(range(-1, 2), repeat=2)) - {loss}
        volumes = {}
        for four in combinations(sorted(points), 4):
            a, b = four[0]
            (x, y, z), (u, v, w), (r, s, t) = [
                (i-a, j-b, i*i+j*j-a*a-b*b) for i, j in four[1:]]
            volumes[four] = abs(x*(v*t-w*s)-y*(u*t-w*r)+z*(u*s-v*r))
        assert sum(d == 0 for d in volumes.values()) == zeros
        assert min(d for d in volumes.values() if d) == 2
        h = Counter(p for four, d in volumes.items() if d == 2 for p in four)
        classes = [{p for p in points if h[p] in group} for group in counts]
        assert all({h[p] for p in cls} == grp for cls, grp in zip(classes, counts))
        def average(cls):
            return tuple(Fraction(sum(row[j] for row in
                         [(x, y, x*x+y*y) for x, y in cls]), len(cls))
                         for j in range(3))
        a, b = map(average, classes)
        assert a[:2] == b[:2] and a[2] != b[2]
        print("Missing point", loss, "coplanar quadruples", zeros,
              "heights", str(a[2]), str(b[2]))


def bits(mask):
    while mask:
        lsb = mask & -mask
        yield lsb.bit_length()-1
        mask ^= lsb


def all_centers():
    """Place a bar at the first unfilled cell in row order, lowest row first."""
    whole = (1 << 81)-1
    def visit(empty, centers):
        if not empty:
            yield centers
            return
        first = empty & -empty
        t = first.bit_length()-1
        for step, allowed in ((1, t % 9 <= 6), (9, t < 63)):
            bar = first | (first << step) | (first << (2*step))
            if allowed and (empty & bar) == bar:
                yield from visit(empty ^ bar, centers | (first << step))
    yield from visit(whole, 0)


def line_tests(centers):
    """Classify the 27-tile drawings and each of their single erasures."""
    lines = [[sum(1 << (9*y+x) for x in range(9)) for y in range(9)],
             [sum(1 << (9*y+x) for y in range(9)) for x in range(9)]]
    all_lines = lines[0] + lines[1]
    cases = Counter()
    for full in centers:
        assert full.bit_count() == 27
        assert any((full & s).bit_count() >= 5 for s in all_lines)
        for lost in bits(full):
            mask = full ^ (1 << lost)
            if any((mask & s).bit_count() >= 5 for s in all_lines):
                cases[1] += 1
                continue
            for axis, parallel in enumerate(lines):
                sums = {sum(j % 9 if axis == 0 else j // 9 for j in bits(mask & s))
                        for s in parallel if (mask & s).bit_count() == 4}
                if len(sums) >= 2:
                    cases[2] += 1
                    break
            else:
                raise AssertionError((full, lost))
    assert cases == {1: 999404, 2: 3916}, cases
    print("27 tiles:", len(centers), "full drawings. Single losses:",
          cases[1], "five on a line,", cases[2], "two four-point sums.")

def list_maxima(centers):
    """Unknown-frame lists of 27 bars, through five erasures.

    Coordinates in a second frame can be displaced one unit to the right.
    For each base drawing only larger indices in its own frame and drawings
    of the translated frame need to be considered.
    """
    n = len(centers)
    first_eight = sum(255 << (9*j) for j in range(9))
    copies = centers + [(m & first_eight) << 1 for m in centers]
    table = [bytearray((2*n+7)//8) for _ in range(81)]
    for i, mask in enumerate(copies):
        for pt in bits(mask):
            table[pt][i//8] |= 1 << (i % 8)
    incidence = [int.from_bytes(row, "little") for row in table]
    maxima = [1]*6
    later = (1 << (2*n))-1
    for i, base in enumerate(centers):
        later ^= 1 << i
        # feasible[j] retains the drawings missing at most j points read so far.
        feasible = [later]*6
        for pt in bits(base):
            z = incidence[pt]
            for j in range(5, 0, -1):
                feasible[j] = (feasible[j] & z) | feasible[j-1]
            feasible[0] &= z
        assert feasible[1] == 0
        freq = Counter(base & ~copies[j] for j in bits(feasible[5]))
        unions = {0}
        for diff in freq:
            if diff.bit_count() < 5:
                unions.update({u | diff for u in unions if (u | diff).bit_count() <= 5})
        unions.update(freq)
        for mask in unions:
            sub = mask
            count = 1
            while sub:
                count += freq.get(sub, 0)
                sub = (sub-1) & mask
            size = mask.bit_count()
            maxima[size] = max(maxima[size], count)
    for j in range(1, 6):
        maxima[j] = max(maxima[j], maxima[j-1])
    print("27 tiles: maximum list sizes for zero to five losses:", maxima)
    assert maxima == [1, 1, 2, 3, 5, 8]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--lists", action="store_true", help="also run the list enumeration")
    options = parser.parse_args()
    if not __debug__:
        parser.error("enable assertions by removing -O")
    recovery_examples()
    tetrahedron_data()
    centers = list(all_centers())
    assert len(centers) == len(set(centers)) == 37160
    line_tests(centers)
    if options.lists:
        list_maxima(centers)


if __name__ == "__main__":
    main()
