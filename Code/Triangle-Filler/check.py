"""Exact finite part of the quadrilateral proof for one equilateral triangle.

Run with Python 3.9 or newer. All decisions use integers or fractions.
No input files are required. The optional --list prints the surviving
row spaces of rank three and the cyclic orders entering the final tests.
"""

from argparse import ArgumentParser
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, permutations
from math import gcd, lcm


# An equation (x1,x2,x3,x4,c) stands for sum(x_j*v_j) = c.
START = ((1, 1, 1, 1, 1),)
FACETS = ((1, 0, 0, 0, 0), (1, -1, 0, 0, 0), (0, 1, -1, 0, 0),
          (0, 0, 1, -1, 0), (0, 0, 0, 2, 1))
# (a,b,n) means that the sum of at least n tile angles is b/a turns.
TYPES = ((1, 1, 3), (2, 1, 2), (4, 1, 1),
         (6, 5, 2), (3, 1, 1), (12, 1, 1))


def pivot(row):
    return next((i for i, x in enumerate(row) if x), 5)


def primitive(row):
    i = pivot(row)
    if i == 5:
        return row
    factor = gcd(*row)
    if row[i] < 0:
        factor = -factor
    return tuple(t // factor for t in row)


def clear(row, basis_row):
    i = pivot(basis_row)
    if not row[i]:
        return row
    a, b = row[i], basis_row[i]
    return primitive(tuple(b * x - a * y for x, y in zip(row, basis_row)))


def extend(system, row):
    """Canonical primitive echelon form, or None for inconsistency."""
    row = primitive(row)
    for eq in system:
        row = clear(row, eq)
    j = pivot(row)
    if j == 5:
        return system
    if j == 4:
        return None
    rows = [clear(eq, row) for eq in system]
    rows.append(row)
    return tuple(sorted(rows, key=pivot))


def vertices(system):
    """All vertices of the ordered, closed angle polytope."""
    out = set()
    for face in combinations(FACETS, 4 - len(system)):
        equations = system
        for eq in face:
            equations = extend(equations, eq)
            if equations is None:
                break
        if equations is None or len(equations) != 4:
            continue
        v = tuple(F(eq[4], eq[i]) for i, eq in enumerate(equations))
        if 0 <= v[0] <= v[1] <= v[2] <= v[3] <= F(1, 2):
            out.add(v)
    return out


def weights(v):
    den = lcm(12, *(x.denominator for x in v))
    return den, tuple(int(x * den) for x in v)


def candidates(v):
    """Generate all rows whose left side at v is at most the right side."""
    den, (r, s, t, u) = weights(v)
    for kind, (a, b, need) in enumerate(TYPES):
        cap = den * b // a
        for i in range(cap // r + 1):
            ci = cap - i * r
            for j in range(ci // s + 1):
                cj = ci - j * s
                for k in range(cj // t + 1):
                    ck = cj - k * t
                    for h in range(max(0, need - i - j - k), ck // u + 1):
                        row = (a*i, a*j, a*k, a*h, b)
                        yield row, kind, i + j + k + h, ck == h*u


def dot(a, b):
    return sum(x*y for x, y in zip(a, b))


def cross(a, b):
    x, y, z = a
    r, s, t = b
    return y*t - z*s, z*r - x*t, x*s - y*r


def centered(system, rows):
    """Test full relative dimension and the relative interior condition."""
    dim = len(system) - 1
    pts = set()
    for row, _, _ in rows:
        v = tuple(x - row[4] for x in row[:3])
        if any(v):
            pts.add(v)
    if dim == 0:
        return not pts
    if not pts:
        return False
    if dim == 1:
        normals = [next(iter(pts))]
    else:
        pairs = {cross(x, y) for x, y in combinations(pts, 2)}
        pairs.discard((0, 0, 0))
        if not pairs:
            return False
        if dim == 2:
            normal = next(iter(pairs))
            normals = (cross(x, normal) for x in pts)
        else:
            normals = pairs
    for n in normals:
        values = [dot(n, x) for x in pts]
        if min(values) >= 0 or max(values) <= 0:
            return False
    return True


def enumerate_systems():
    seen, accepted = set(), {}
    todo = [START]
    while todo:
        system = todo.pop()
        if system in seen:
            continue
        seen.add(system)
        verts = vertices(system)
        if not verts:
            continue
        z = tuple(sum(col)/len(verts) for col in zip(*verts))
        if z[0] <= 0 or z[3] >= F(1, 2):
            continue
        rows = []
        scaled = [weights(v) for v in verts]
        for row, kind, count, tight in candidates(z):
            # A full-rank space can only use rows tight at its unique point.
            if len(system) == 4:
                if tight:
                    rows.append((row, kind, count))
                continue
            if not tight and all(dot(row, w) < row[4]*d for d, w in scaled):
                continue
            larger = extend(system, row)
            if larger == system:
                rows.append((row, kind, count))
            elif larger is not None and larger not in seen:
                todo.append(larger)
        kinds = {kind for _, kind, _ in rows}
        if 2 in kinds and max(kinds) >= 3 and centered(system, rows):
            accepted[system] = z, rows
    return len(seen), accepted


def cyclic_orders(angles):
    def representative(w):
        return min(v[i:] + v[:i] for v in (w, w[::-1]) for i in range(4))
    return sorted({representative(w) for w in permutations(angles)})


def sums_up_to(angles, limit):
    """Semigroup of angle sums up to the specified integer bound."""
    sums = {0}
    for n in range(1, limit + 1):
        if any(n-x in sums for x in angles):
            sums.add(n)
    return sums


def wall_possible(d, v):
    sums = sums_up_to(v, d//2)
    pairs = {(v[i-1], v[i]) for i in range(4)}
    pairs |= {(y, x) for x, y in pairs}
    ends = {y for x, y in pairs if d//4 - x in sums}
    while True:
        new = {y for x, y in pairs if any(d//2 - x - t in sums for t in ends)}
        if new <= ends:
            return any(d//4 - y in sums for y in ends)
        ends |= new


def directions(d, v):
    # v[i] is between the incoming edge i and the outgoing edge i+1.
    steps = [0]
    for a in v[:-1]:
        steps.append((steps[-1] + d//2 - a) % d)
    return steps


def rational_wall(d, v, steps):
    """Relaxed wall test when the lengths modulo Q have rank two.

    For d=4m, m odd, a class is a parity of the direction index.
    Indices in that class have equal directed labels iff equal modulo 4.
    """
    sums = sums_up_to(v + (d//6,), d//2)
    for color in (0, 1):
        edges = [i for i, x in enumerate(steps) if x % 2 == color]
        if len({steps[i] % 4 for i in edges}) != 1:
            continue  # Both signs occur, so this class is absent on the wall.
        if not any(4*max(v[i-1], v[i]) <= d for i in edges):
            continue  # Every edge has an obtuse end.
        if all(4*a <= d or d//2 - a in sums
               for i in edges for a in (v[i-1], v[i])):
            return True
    return False


def long_order(d, v, steps):
    """Cubic direction lemma and the rational wall test, d=4m>12."""
    changes = [(steps[i] - steps[(i+1) % 4]) % 2 for i in range(4)]
    same = [i for i, x in enumerate(changes) if x == 0]
    if len(same) != 2:
        return 'unclassified'
    a, b = (v[i] for i in same)
    c, f = (v[i] for i in range(4) if i not in same)
    if (same[1]-same[0]) % 2:
        # Three consecutive sides in one class.
        if 2*(a+b) == d:
            return 'unclassified'
        multiples = sum((6*x) % d == 0 for x in (a, b, a+b))
        if not multiples:
            return 'triple, cubic'
        if multiples >= 2:
            return 'unclassified'
        tag = 'triple, rational wall'
    else:
        if a == b or 2*(a+b) == d or c == f:
            return 'unclassified'
        if all((6*x) % d for x in (a, b)):
            return 'pairs, cubic'
        tag = 'pairs, rational wall'
    return 'unclassified' if rational_wall(d, v, steps) else tag


def classify(d, v):
    if d % 12:
        return 'order'
    if any(4*v[i] == 4*v[i-1] == d for i in range(4)):
        return 'neighboring right angles'
    if not wall_possible(d, v):
        return 'wall'
    steps = directions(d, v)
    power = d & -d
    if len({x % (power//2) for x in steps}) != 2:
        return 'axis multiplicities'
    if power > 4 or d == 12:
        return 'individual'
    return long_order(d, v, steps)


def main(verbose):
    count, accepted = enumerate_systems()
    print('Row spaces visited', count)
    print('Accepted by rank', sorted(Counter(map(len, accepted)).items()))
    fixed = Counter()
    checks = Counter()
    single = []
    for system, (z, rows) in sorted(accepted.items()):
        if len(system) == 3:
            angles = tuple(sorted(F(360*r[4], sum(r[:4])) for r in system
                                  if sum(x != 0 for x in r[:4]) == 1))
            fixed[angles] += 1
            if verbose:
                print('Rank three', system)
            continue
        if len(system) != 4:
            raise RuntimeError(('Unexpected rank', system))
        d = lcm(*(x.denominator for x in z))
        w = tuple(int(x*d) for x in z)
        if d % 12:
            raise RuntimeError(('Unexpected common denominator', d, w))
        if (d//4 not in w
                and not any(kind == 0 and n == 3 for _, kind, n in rows)
                and not any(kind == 2 and n == 2 for _, kind, n in rows)):
            checks['split corners'] += len(cyclic_orders(w))
            continue
        for v in cyclic_orders(w):
            category = classify(d, v)
            checks[category] += 1
            if category in ('individual', 'unclassified'):
                single.append((category, d, v))
            if verbose and category not in ('wall', 'axis multiplicities',
                                            'neighboring right angles'):
                print(category, d, v)
    for angles, number in sorted(fixed.items()):
        print('Fixed angles in degrees', tuple(map(str, angles)), number)
    for name, hits in sorted(checks.items()):
        print(name, hits)
    for name, d, v in sorted(single):
        print(name, d, v, 'degrees', tuple(str(F(360*x, d)) for x in v))
    if checks['unclassified']:
        raise RuntimeError('An order remains outside the stated tests.')


if __name__ == '__main__':
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('--list', action='store_true', help='display the detailed tables')
    main(parser.parse_args().list)
