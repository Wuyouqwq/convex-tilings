"""Verify the angle sums, residue scores and root orders in the pentagon proof."""
from collections import Counter
from fractions import Fraction as F
from itertools import product

if not __debug__:
    raise SystemExit("Run with assertions enabled.")


def split(v, n):
    """Write the angle v in turns as j/4 plus a fraction with denominator dividing n."""
    j, = [j for j in range(4) if (n * (v - F(j, 4))).denominator == 1]
    return j, (v - F(j, 4)).denominator


def run(records):
    counts = Counter()
    for n, d, t in records:
        angles = tuple(F(360 * i, d) for i in t)
        A, B, C, D, E = angles
        assert B == 90 and A < 90 < min(C, D, E)
        assert A + C == 180 and D + E == 270
        values = angles + (180 - F(360, n),)
        bounds = [range(int(360 // x) + 1) for x in angles] + [range(2)]
        points = {90: [], 180: [], 360: []}
        for p in product(*bounds):
            total = sum(x * y for x, y in zip(values, p))
            if total in points:
                points[total].append(p)

        def score(p):
            unit = 9 if A == 18 else 18
            residues = [(x / unit + 2) % 5 - 2 for x in values]
            assert all(x.denominator == 1 for x in residues)
            assert not sum(residues[:5])
            return sum(x * y for x, y in zip(residues, p))

        if n == 5 and A in (18, 36):
            assert all(score(p) >= 0 for rows in points.values() for p in rows)
            assert all(score(p) == 10 for p in points[90] if sum(p) > 1)
            if A == 36:
                j = angles.index(108)
                assert all(score(p) == 5 for p in points[180] if p[j] or p[5])
        # Entries count the five tile positions and then the regular polygon.
        assert all(p == (0, 1, 0, 0, 0, 0) for p in points[90] if A != 18)
        if n in (7, 9):
            assert all(not p[5] for p in points[180])
        assert all(p == (1, 0, 1, 0, 0, 0) for p in points[180] if p[2])
        assert all(not p[j] for p in points[180] for j in (3, 4)
                   if not (A == 36 and angles[j] == 108))
        if A in (36, 72, F(540, 7), 70):
            assert all(p in ((1, 0, 1, 0, 0, 0), (0, 2, 0, 0, 0, 0))
                       or (A == 36 and score(p) > 0) or (A == 72 and p[5])
                       for p in points[180])
        i, order = split(C / 360, n)
        eta = (90 - D) / 360
        if (4 * n * eta).denominator != 1:
            assert (8 * n * eta).denominator == 1 and n in (5, 7)
            assert i in (1, 3) and order == n
            counts["outside"] += 1
            continue
        _, alt = split(eta, n)
        if n == 9:
            assert (A, i, order, alt) in ((60, 0, 3, 9), (70, 3, 9, 3))
            counts["degree3"] += 1
        else:
            assert i in (0, 2) and order == n and A in (36, 72, F(540, 7))
            counts["inside"] += 1
    assert counts == dict(degree3=4, inside=8, outside=6)
    print("Pentagon orders", dict(sorted(counts.items())))
