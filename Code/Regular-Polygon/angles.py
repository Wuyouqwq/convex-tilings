"""Exact incidence balance and the eight edges leaving the frame corners."""
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import permutations
from math import gcd, lcm

if not __debug__:
    raise SystemExit("Run with assertions enabled.")


def systems(k, path):
    """Read the angle systems and their possible vertex incidences."""
    with path.open(encoding="utf-8") as stream:
        for line in stream:
            before, after = line.split("|")
            n, rank, *basis = map(int, before.split())
            flat = tuple(map(int, after.split()))
            assert len(basis) == rank * (k + 1) and len(flat) % (k + 1) == 0
            rows = [flat[i:i + k + 1] for i in range(0, len(flat), k + 1)]
            space = [basis[i:i + k + 1] for i in range(0, len(basis), k + 1)]
            yield n, space, rows


def primitive(v):
    """Identify positive multiples, never opposite rays."""
    factor = gcd(*v)
    return tuple(x // factor for x in v) if factor > 1 else tuple(v)


def supports(k, rows, n, score=lambda row: 0):
    """Find every column usable with positive coefficient in a nonnegative zero sum."""
    columns = defaultdict(int)
    for i, row in enumerate(rows):
        kind, *v = row
        hole, corner = int(kind >= 3), int(kind == 2)
        col = [x - v[-1] for x in v[:-1]] + [4 * hole - n * corner, score(row)]
        columns[primitive(col)] |= 1 << i
    # The last coordinate is a lower bound on available slack. The extra
    # negative unit column has no source bit and can absorb any surplus.
    columns[(0,) * k + (-1,)] |= 0
    for dim in range(k + 1, 0, -1):
        def cost(j):
            a = sum(v[j] > 0 for v in columns)
            b = sum(v[j] < 0 for v in columns)
            return a * b - a - b
        j = min(range(dim), key=cost)
        reduced = defaultdict(int)
        pos, neg = [], []
        for v, bits in columns.items():
            tail = v[:j] + v[j + 1:]
            if v[j] > 0:
                pos.append((tail, v[j], bits))
            elif v[j] < 0:
                neg.append((tail, -v[j], bits))
            else:
                reduced[tail] |= bits
        for x, a, x_bits in pos:
            for y, b, y_bits in neg:
                col = primitive([u * b + v * a for u, v in zip(x, y)])
                reduced[col] |= x_bits | y_bits
        columns = reduced
    used = columns[()]
    return [r for i, r in enumerate(rows) if used & (1 << i)]


def trim(order, rows, n):
    """Impose the necessary endpoint inequalities one subset at a time."""
    k = len(order)
    neighbors = {i: {order[j - 1], order[(j + 1) % k]}
                 for j, i in enumerate(order)}
    while True:
        previous = len(rows)
        for mask in range(1, (1 << k) - 1):
            subset = {i for i in range(k) if mask & (1 << i)}

            def capacity(row):
                kind, *v = row
                if kind == 2 and sum(v) == 1:
                    i = v.index(1)
                    return 2 * int(i in subset) - len(neighbors[i] & subset)
                if kind not in (1, 2, 4):
                    return 0
                arrivals = min(2, sum(v[i] for i in subset))
                if kind != 2:
                    return arrivals
                escapes = sum(x for i, x in enumerate(v) if neighbors[i] - subset)
                return arrivals - max(0, 2 - escapes)

            rows = supports(k, rows, n, capacity)
            if not any(row[0] == 2 for row in rows):
                return []
        if len(rows) == previous:
            return rows


def canonical(order):
    """Quotient by cyclic shift and reversal only."""
    return min(row[i:] + row[:i] for row in (order, order[::-1])
               for i in range(len(row)))


def screen(k, path):
    permutations_to_check = sorted({canonical(t) for t in permutations(range(k))})
    stats = Counter()
    answer = set()
    for n, space, rows in systems(k, path):
        stats["input"] += 1
        rows = supports(k, rows, n)
        if not any(p[0] == 2 for p in rows) or not any(p[0] >= 3 for p in rows):
            continue
        stats["balance"] += 1
        for order in permutations_to_check:
            if not trim(order, rows, n):
                continue
            # A surviving family with a free angle would require separate proof.
            assert len(space) == k, (n, space, order)
            v = [Fraction(a[k], a[j]) for j, a in enumerate(space)]
            assert all(0 < x < Fraction(1, 2) for x in v)
            assert v == sorted(v) and sum(v) == Fraction(k - 2, 2)
            if not any(4 * max(v[order[j]], v[order[j - 1]]) <= 1 for j in range(k)):
                continue
            d = lcm(*(x.denominator for x in v))
            assert d % (4 * n) == 0
            angles = tuple(int(v[i] * d) for i in order)
            answer.add((n, d, canonical(angles)))
    counts = stats["input"], stats["balance"], len(answer)
    assert counts == {3: (87, 37, 37), 4: (432, 93, 31), 5: (1549, 72, 18)}[k]
    by_order = dict(sorted(Counter(n for n, _, _ in answer).items()))
    print(f"k={k} candidates={counts[0]} balanced={counts[1]} orders={counts[2]} {by_order}")
    return sorted(answer)
