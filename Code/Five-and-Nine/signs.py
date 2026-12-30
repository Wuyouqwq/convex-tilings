"""Integer sign tests for the short chains and the ten-line obstruction."""
from itertools import combinations_with_replacement, product

if not __debug__:
    raise RuntimeError("Run Python without -O or -OO to enable the checks.")


def sine(x):
    """Sign of sin(2 pi x/100). One unit is 18/5 degrees."""
    x %= 100
    if x == 0 or x == 50:
        return 0
    return 1 if x < 50 else -1


def triples():
    price = (0, 2, 1, 1, 3)
    expected = [
        [(7, 1)],
        [(3, 0), (7, 2)],
        [(6, 0), (7, 3)],
        [(4, 0), (6, 1), (7, 4)],
        [(2, 0), (3, 3), (4, 1), (6, 2)],
    ]
    for j in range(5):
        t = 5*j + 2
        rows = set()
        for x, y in product((10, 20, 30, 40), repeat=2):
            total = x + y
            a = sine(2*t)*sine(3*y)
            b = -sine(2*(t-x))*sine(3*total)
            c = sine(2*(t-total))*sine(3*x)
            if a and a == b == c:
                end = ((t-total) % 25)//5
                assert 50-total + 10*(price[end]-price[j]) <= 0
                if total == 30:
                    assert j == 4 or end == 0
                rows.add((total//10, end))
        assert sorted(rows) == expected[j]
        print("Three steps, interval", j, sorted(rows))


def admissible(angles):
    """Reject an arrangement if a tested functional has only one strict sign."""
    tests = set(angles) | {0, 1}
    for a, b in product(tests, repeat=2):
        values = {sine(2*t)*sine(5*(t-a))*sine(2*(t-b)) for t in angles}
        if len(values - {0}) == 1:
            return False
    return True


def quadruples():
    for high, expected in [(False, 63), (True, 26)]:
        tried = kept = 0
        for a, b in product(range(1, 5), repeat=2):
            d = b - 25 - 5*high
            for v, w in combinations_with_replacement(range(d, a+1), 2):
                tried += 1
                if not admissible((d, v, w, a)):
                    continue
                kept += 1
                x, y, z = a-w, w-v, v-d
                if high:
                    assert a-d > 30 and y > 20 and max(x, z) < 10
                else:
                    assert 10 < z < 20 and y+z > 20 and x < 10
        assert kept == expected
        print("Four steps, low to", "high:" if high else "low:", kept, "of", tried)


def column(a, b):
    x, y = 1, 0
    for power in range(1, 8):
        x, y = a*x - b*y, b*x + a*y
        if power == 3:
            s = (a*a+b*b)**2
            first = (s*x, s*y)
    return tuple(t if a > 0 else -t for t in first + (x, y))


def determinant(cols):
    if not cols:
        return 1
    return sum((-1)**j * c[0] * determinant([u[1:] for u in cols[:j]+cols[j+1:]])
               for j, c in enumerate(cols))


def directions():
    rays = [(25, 4), (4, 3), (3, 4), (4, 25), (-4, 25),
            (-3, 5), (-5, 6), (-6, 5), (-5, 3), (-25, 4)]
    assert all(x*v > y*u for (x, y), (u, v) in zip(rays, rays[1:]))
    assert all(25*min(abs(a), b) >= 4*max(abs(a), b) for a, b in rays)
    # cos(2 arctan(4/25))^2 < (5 + sqrt(5))/8.
    assert (8*609**2 - 5*641**2)**2 < 5*641**4
    columns = [column(*r) for r in rays]
    seen = set()
    for digits in ("01235", "01238", "01469", "23479"):
        indices = list(map(int, digits))
        subset = [columns[i] for i in indices]
        cof = [(-1)**j * determinant(subset[:j] + subset[j+1:]) for j in range(5)]
        assert all(cof)
        assert all(sum(c*v[d] for c, v in zip(cof, subset)) == 0 for d in range(4))
        cuts = [k for k in range(10)
                if len({(j < k) == (d > 0) for j, d in zip(indices, cof)}) == 1]
        seen.update(cuts)
        print("Five columns", digits, "".join("+" if c > 0 else "-" for c in cof), cuts)
    assert seen == set(range(10))


if __name__ == "__main__":
    triples()
    quadruples()
    directions()
