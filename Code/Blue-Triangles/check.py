"""Audit the complete fan records, their two row spaces and every final case.

Python 3.10+, standard library. The file reader has no search routines.
For an audit that includes rejected prefixes, first run search.py.
"""

import argparse
from collections import Counter, defaultdict
from fractions import Fraction
from functools import cache
from itertools import combinations, product
from math import gcd
from pathlib import Path

if not __debug__:
    raise RuntimeError("Run without -O. The checks use assertions.")

HERE = Path(__file__).resolve().parent
REASONS = ("rank", "sign", "pentagon", "area", "equilateral",
           "picture_angles", "picture_isosceles")
HEADER = ("B", "H", "K", "states", "records") + REASONS


def cases(three=False):
    """Derive the branch set directly from the two problems."""
    return [(b, h, k)
            for b in range(2, 8) for h in range(1, 9 - b)
            if h == 3 or (not three and b % 2)
            for k in range(3, 1 + min(b + h + 3, 6 + (3*h - 5)//b))]


def primitive(row):
    g = gcd(*row) or 1
    if next((x for x in row if x), 1) < 0:
        g = -g
    return tuple(x // g for x in row)


def basis(rows):
    """Batch elimination with arbitrary precision. Return primitive pivot rows."""
    a = [primitive(r) for r in rows]
    rank = 0
    for j in range(len(a[0])):
        pivot = next((i for i in range(rank, len(a)) if a[i][j]), None)
        if pivot is None:
            continue
        a[rank], a[pivot] = a[pivot], a[rank]
        u = a[rank]
        for i, row in enumerate(a):
            if i != rank and row[j]:
                a[i] = primitive([u[j]*x - row[j]*y for x, y in zip(row, u, strict=True)])
        rank += 1
    assert not any(any(row) for row in a[rank:])
    return tuple(a[:rank])


def junctions(text):
    for sector in text.split(" | "):
        fan = []
        for entry in sector.split():
            straight = entry.endswith("*")
            i, s = map(int, entry.removesuffix("*").split("."))
            fan.append((i, s, straight))
        yield fan


def seam_rows(graph, b, h, k):
    """An alternative to tracking signed continuations during the search.

    Graph nodes are whole sides (tile, side index). Each positive contact
    joins opposite banks of a seam. Count each whole side exactly once.
    """
    bank = {}
    rows = []
    for start in graph:
        if start in bank:
            continue
        bank[start] = 1
        todo = [start]
        row = [0] * (k + h + 1)
        while todo:
            x = todo.pop()
            i, side = x
            column = side if i < b else k + min(i - b, h)
            row[column] += bank[x]
            for y in graph[x]:
                if y not in bank:
                    bank[y] = -bank[x]
                    todo.append(y)
                assert bank[y] == -bank[x]
        rows.append(row)
    return rows


def reconstruct(case, text, angles, lengths):
    b, h, k = case
    n = b + h
    signs, raw = text.split(" ", 1)
    assert len(signs) == b and signs[0] == "+" and set(signs) <= {"+", "-"}
    direction = [1 if s == "+" else -1 for s in signs] + [1]*h + [0]*4
    sides = [k]*b + [3]*h + [1]*4
    faces = list(junctions(raw))
    rotations = [dict() for _ in sides]
    contact = {}
    isolated = set()
    visits = Counter()
    equations = [[1]*k + [6*(k - 2)]]
    charge = 0
    for fan in faces:
        m = len(fan)
        assert m >= 3 and len({i for i, _, _ in fan}) == m
        walls = sum(i >= n for i, _, _ in fan)
        flat = sum(t for _, _, t in fan)
        assert (walls, flat) in ((2, 0), (1, 0), (0, 1), (0, 0))
        charge += 2*(m - 3) + int(walls == 1 or flat)
        row = [0]*k + [3 if walls == 2 else 6 if walls or flat else 12]
        for pos, (i, s, through) in enumerate(fan):
            assert 0 <= i < n+4 and 0 <= s < sides[i]
            assert not (i >= n and through)
            before = fan[pos - 1][0]
            j, t, _ = fan[(pos + 1) % m]
            assert before not in rotations[i]
            rotations[i][before] = j
            end = s if through else (s + direction[i]) % sides[i]
            if i < n and not through:
                index = s if direction[i] > 0 else end
                visits[i, index] += 1
                if i < b:
                    row[index] += 1
                else:
                    row[k] -= 2
            assert (i, j) not in contact
            contact[i, j] = (i, end), (j, t)
            if i >= n and j >= n:
                assert (j - i) % 4 == 1
        for i, j in combinations(range(m), 2):
            if j - i not in (1, m-1):
                key = tuple(sorted((fan[i][0], fan[j][0])))
                assert key not in isolated
                isolated.add(key)
        equations.append(row)
    assert charge == b*(6-k) + 3*h - 2
    assert visits == Counter((i, j) for i in range(n) for j in range(sides[i]))

    # Complete the outer face. Every oriented graph edge belongs to one
    # face, every vertex has a single cyclic link, and Euler gives a sphere.
    for w in range(4):
        i, before, after = n+w, n+(w+1) % 4, n+(w-1) % 4
        assert before not in rotations[i] and (i, after) not in contact
        rotations[i][before] = after
        contact[i, after] = (i, 0), (after, 0)
    for link in rotations:
        start = v = next(iter(link))
        seen = set()
        while v not in seen:
            seen.add(v)
            v = link[v]
        assert v == start and seen == set(link)
    reached = {0}
    for _ in sides:
        reached |= {j for i in reached for j in rotations[i]}
    assert len(reached) == n+4
    assert 2*(n+4 + len(faces) + 1 - 2) == len(contact)

    graph = defaultdict(set)
    for (i, j), (x, y) in contact.items():
        assert contact[j, i] == (y, x)
        assert tuple(sorted((i, j))) not in isolated
        if min(i, j) < n:
            graph[x].add(y)
    assert len(graph) == b*k + 3*h + 4
    assert basis(equations) == angles
    assert basis(seam_rows(graph, b, h, k)) == lengths
    return signs, faces

# Exact arithmetic in Z[sqrt(3)]. A coefficient (a,b) means a + b sqrt(3).
ZERO = (0, 0)


def sub(x, y):
    return x[0] - y[0], x[1] - y[1]


def mul(x, y):
    a, b = x
    c, d = y
    return a*c + 3*b*d, a*d + b*c


def sign(x):
    a, b = x
    if x == ZERO:
        return 0
    return 1 if (a if a*a > 3*b*b else b) > 0 else -1


def quadratic_basis(rows):
    """Make each pivot real by conjugation, then clear its column."""
    a = list(rows)
    rank = 0

    def reduce_content(row):
        g = gcd(*(v for x in row for v in x)) or 1
        return tuple((u//g, v//g) for u, v in row)

    for j in range(len(a[0])):
        pivot = next((i for i in range(rank, len(a)) if a[i][j] != ZERO), None)
        if pivot is None:
            continue
        a[rank], a[pivot] = a[pivot], a[rank]
        v, w = a[rank][j]
        u = a[rank] = reduce_content([mul(x, (v, -w)) for x in a[rank]])
        assert u[j][0] and not u[j][1]
        for i, row in enumerate(a):
            if i != rank and row[j] != ZERO:
                a[i] = reduce_content([sub(mul(u[j], x), mul(row[j], y))
                                       for x, y in zip(row, u, strict=True)])
        rank += 1
    return a[:rank]


def close_polygon(angles, lengths):
    # Twice cosine at successive multiples of thirty degrees.
    cos = [(2, 0), (0, 1), (1, 0), ZERO, (-1, 0), (0, -1),
           (-2, 0), (0, -1), (-1, 0), ZERO, (1, 0), (0, 1)]
    x, y, turn = [], [], 0
    for angle in angles:
        assert angle.denominator == 1 and 0 < angle < 6
        x.append(cos[turn % 12])
        y.append(cos[(turn - 3) % 12])
        turn += 6 - int(angle)
    assert turn == 12
    padding = [ZERO] * (len(lengths[0]) - len(angles))
    rows = [[(v, 0) for v in row] for row in lengths]
    return quadratic_basis(rows + [x + padding, y + padding])


@cache
def reason(case, angles, lengths):
    """Record a necessary contradiction or the candidate blue triangle."""
    b, h, k = case
    assert all(len(r) == k+1 for r in angles)
    assert all(len(r) == k+h+1 for r in lengths) and lengths

    def equal(i, j):
        row = [0]*(k+h+1)
        row[i] += 1
        row[j] -= 1
        return basis((*lengths, row)) == lengths

    def forced(i, value):
        row = [0]*k + [value]
        row[i] = 1
        return basis((*angles, row)) == angles

    if len(angles) < k:
        if case == (5, 2, 4) and any(forced(i, 1) and equal(i, -1) and
                                    equal((i+1) % k, -1) for i in range(k)):
            return "area"
        if case == (5, 3, 3) and any(forced(i, 5) and equal(i, (i+1) % k)
                                    for i in range(k)):
            return "picture_isosceles"
        raise AssertionError(("unresolved free angles", case, angles, lengths))
    assert len(angles) == k and all(row[i] for i, row in enumerate(angles))
    values = [Fraction(row[-1], row[i]) for i, row in enumerate(angles)]
    assert all(0 < x < 6 for x in values)
    if any(a.denominator != 1 for a in values):
        if case == (5, 3, 3) and sorted(values) == [Fraction(1, 2), Fraction(1, 2), 5]:
            return "picture_angles"
        if case == (7, 1, 3) and sorted(values) == [Fraction(1, 2), Fraction(3, 2), 4]:
            assert all(equal(i, -1) for i in range(k))
            return "equilateral"
        raise AssertionError(("unresolved nongrid angles", case, values))
    rows = close_polygon(values, lengths)
    if len(rows) == k+h+1:
        return "rank"
    if any(len({sign(x) for x in row} - {0}) == 1 for row in rows):
        return "sign"
    if case == (2, 3, 5):
        for j in range(k):
            if values[j-1] == values[j] == 3:
                claim = [ZERO]*(k+h+1)
                claim[(j-1) % k] = claim[(j+1) % k] = (6, 0)
                claim[-1] = (-6, 4)
                if len(quadratic_basis(rows + [claim])) == len(rows):
                    return "pentagon"
    raise AssertionError(("unresolved closed polygon", case, values, lengths))


BLUE = ("ACF", "AEF", "BDG", "BEG", "CDE")
YELLOW = ("ABE", "CEF", "DEG")


def layout(signs, faces):
    """Read junctions as the actual vertices of the eight triangles."""
    assert len(faces) == 7 and not any(t for f in faces for _, _, t in f)
    incidents = [{x for x, _, _ in f} for f in faces]
    at = [frozenset(j for j, s in enumerate(incidents) if x in s) for x in range(12)]
    assert all(len(t) == 3 for t in at[:8]) and all(len(w) == 2 for w in at[8:])

    # Choose AB to be the unique yellow wall. Read the other walls cyclically.
    wall, = [i for i in range(4) if any(at[8+i] < y for y in at[5:8])]
    bottom, right, top, left = [at[8+(wall+i) % 4] for i in range(4)]
    a, = bottom & left
    b, = bottom & right
    c, = top & left
    d, = top & right
    e, = at[5] & at[6] & at[7]
    yc, = [tri for tri in at[5:8] if c in tri]
    yd, = [tri for tri in at[5:8] if d in tri]
    f, = yc - {c, e}
    g, = yd - {d, e}
    names = dict(zip((a, b, c, d, e, f, g), "ABCDEFG", strict=True))
    assert len(names) == 7
    triples = ["".join(sorted(names[x] for x in t)) for t in at[:8]]
    assert sorted(triples[:5]) == list(BLUE)
    assert sorted(triples[5:]) == list(YELLOW)
    return wall, signs[1:]


def check_construction():
    """Verify the coordinates at W=2, including all 28 separating lines."""
    p = {
        "A": (ZERO, ZERO), "B": ((2, 0), ZERO),
        "C": (ZERO, (2, 0)), "D": ((2, 0), (2, 0)),
        "E": ((1, 0), (0, 1)), "F": ((2, -1), (1, 0)), "G": ((0, 1), (1, 0)),
    }
    assert all(sign(x) >= 0 and sign(sub((2, 0), x)) >= 0 for v in p.values() for x in v)

    def delta(a, b):
        return tuple(sub(x, y) for x, y in zip(p[a], p[b], strict=True))

    def orientation(a, b, c):
        x, y = delta(b, a)
        v, w = delta(c, a)
        return sub(mul(x, w), mul(y, v))

    def squared(a, b):
        x, y = delta(a, b)
        return sub(mul(x, x), mul((-1, 0), mul(y, y)))

    def separates(t, u):
        for i in range(3):
            a, b, c = t[i-2], t[i-1], t[i]
            inside = sign(orientation(a, b, c))
            if all(inside*sign(orientation(a, b, v)) <= 0 for v in u):
                return True
        return False

    pieces = BLUE + YELLOW
    total = ZERO
    for t in pieces:
        values = sorted(squared(i, j) for i, j in combinations(t, 2))
        if t in BLUE:
            assert values == [(4, 0), (8, -4), (8, -4)]
        else:
            assert values == ([(4, 0)]*3 if t == "ABE" else [(8, -4)]*3)
        det = orientation(*t)
        assert sign(det) != 0
        total = sub(total, mul((-sign(det), 0), det))
    assert total == (8, 0)
    assert all(separates(t, u) or separates(u, t) for t, u in combinations(pieces, 2))


def matrix(text):
    return tuple(tuple(map(int, row.split())) for row in text.split(" | "))


def records(directory):
    groups = {}
    current = angles = lengths = None
    for line in (directory / "faces.txt").read_text(encoding="ascii").splitlines():
        if line.startswith("case "):
            current = tuple(map(int, line[5:].split()))
            assert current not in groups
            groups[current] = []
            angles = lengths = None
        elif line.startswith("angles "):
            angles = matrix(line[7:])
            lengths = None
        elif line.startswith("lengths "):
            assert angles and lengths is None
            lengths = matrix(line[8:])
        else:
            assert angles and lengths and line.startswith("+")
            groups[current].append((angles, lengths, line))
    return groups


def ledger(directory):
    lines = (directory / "counts.tsv").read_text(encoding="ascii").splitlines()
    assert lines[0].split("\t") == list(HEADER)
    result = {}
    for line in lines[1:]:
        b, h, k, states, count, *parts = map(int, line.split("\t"))
        assert (b, h, k) not in result and states > 0
        assert count == sum(parts) and min(parts) >= 0
        result[b, h, k] = states, count, dict(zip(REASONS, parts, strict=True))
    return result


def parts(directory):
    """Reference counts for individually checking the largest branch."""
    lines = (directory / "parts.tsv").read_text(encoding="ascii").splitlines()
    assert lines[0] == "part\tstates\trecords" and len(lines) == 129
    result = []
    for expected, line in enumerate(lines[1:]):
        index, states, count = map(int, line.split("\t"))
        assert index == expected and states > 0 and count == 0
        result.append(states)
    return result


def analyze(groups, states):
    """Verify the data before comparing any reported totals."""
    check_construction()
    assert set(groups) == set(states)
    signatures = Counter()
    result = {}
    for case, entries in groups.items():
        tally = Counter()
        for i, (angles, lengths, text) in enumerate(entries):
            try:
                signs, fans = reconstruct(case, text, angles, lengths)
                why = reason(case, angles, lengths)
                tally[why] += 1
                if why.startswith("picture_"):
                    signatures[layout(signs, fans)] += 1
            except Exception as exc:
                raise ValueError(f"case {case}, record {i+1}") from exc
        result[case] = states[case], len(entries), {s: tally[s] for s in REASONS}
    expected = Counter((wall, "".join(signs)) for wall in range(4)
                       for signs in product("+-", repeat=4))
    assert signatures == expected
    return result


def verify(groups, states, three=False, claimed=None):
    scope = set(cases(three))
    assert scope <= set(groups) and set(groups) == set(states)
    assert set(groups) <= set(cases())
    selected = {c: groups[c] for c in sorted(scope)}
    observed = analyze(selected, {c: states[c] for c in selected})
    table = ledger(HERE)
    assert set(table) == set(cases())
    if not three:
        assert sum(parts(HERE)) == table[7, 1, 4][0]
    for case, row in observed.items():
        assert row == table[case], (case, row, table[case])
        if claimed is not None:
            assert row == claimed[case], (case, row, claimed[case])
    total = sum(row[0] for row in observed.values())
    retained = sum(row[1] for row in observed.values())
    assert (len(scope), total, retained) == ((20, 40779210, 720) if three
                                            else (50, 3624286077, 4528))
    print(f"Verified {retained} records in {len(scope)} branches, ledger states {total}.")
    for s in REASONS:
        print(f"{s:20} {sum(row[2][s] for row in observed.values()):5}")
    print("One incidence pattern. Four choices of wall, sixteen blue readings each.")
    print("Coordinates verified, including all 28 pairs of pieces.")
    return observed


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", nargs="?", type=Path, default=HERE)
    parser.add_argument("--three", action="store_true", help="only H = 3")
    args = parser.parse_args()
    table = ledger(args.directory)
    verify(records(args.directory), {c: r[0] for c, r in table.items()}, args.three, table)
    if not args.three and (args.directory / "parts.tsv").is_file():
        assert parts(args.directory) == parts(HERE)
    print("This is a record audit. Use search.py to regenerate the search tree.")
