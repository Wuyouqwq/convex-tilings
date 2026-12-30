"""Generate the complete necessary frame lists for the two moving prototiles."""

from dataclasses import dataclass
from functools import cache
from itertools import combinations_with_replacement

from exact import Real, product, roots


@dataclass(frozen=True)
class Frame:
    family: str
    order: int
    z: Real
    x: Real
    y: Real

    def key(self):
        return (self.family, self.order, self.z.key(), self.x.key(), self.y.key())

    def lengths(self):
        if self.family == 'T':
            # z = 12*(a+b-1/2)
            return ((12+self.z)/24 - 1/(2*self.z),
                    self.z/24 + 1/(2*self.z),
                    (12-self.z)/24 + 1/(2*self.z))
        # Long black arm, short black arm, white arm
        z = self.z
        return (1+2*z-z*z)/(1+z*z), (1-2*z-z*z)/(1+z*z), Real(1)

    def display(self):
        a, b, _ = self.lengths()
        return [self.family, self.order, self.z, a, b, self.x, self.y]


@cache
def walls(family, bound):
    """(half edge count, counts by length class, quadratic numerator of wall length)."""
    output = []
    for h in range(1, bound+1):
        for i in range(h+1):
            for j in range(h+1):
                if family == 'T':
                    # i modules a+b, j modules d+b, h-i-j modules a+d
                    if i+j > h:
                        continue
                    counts = (h-j, i+j, h-i)
                    poly = (12*j, 12*h-6*(i+j), i)
                else:
                    counts = (i, j, 2*h-i-j)
                    poly = (2*h, 2*(i-j), 2*h-2*(i+j))
                output.append((h, counts, poly))
    return tuple(output)


def length(counts, values):
    return sum(a*x for a, x in zip(counts, values))


def generate(family, order):
    """Return the necessary frames with all paired wall count witnesses."""
    if order <= 0 or family not in ('T', 'U', 'Ur'):
        raise ValueError((family, order))
    if order % (6 if family == 'T' else 4) == 0:
        raise ValueError("This finite reduction is for exceptional orders")
    target = {
        'T': (0, 0, 24*order, 0, 0),
        'U': (order, 0, 0, 0, -order),
        'Ur': (order, 0, -2*order, 0, order),
    }[family]
    bound = (order+4)//4
    frames = {}
    pairs = 0
    for (h, u, p), (k, v, q) in combinations_with_replacement(walls(family, bound-1), 2):
        if h+k > bound:
            continue
        pairs += 1
        poly = tuple(m-n for m, n in zip(product(p, q), target))
        for z in roots(poly):
            if not (0 < z < (4 if family == 'T' else 1)):
                continue
            values = Frame(family, order, z, Real(), Real()).lengths()
            a, b, d = values
            if family == 'T':
                if not (a > 0 and 2*a < 1 and 3*a != 1):
                    continue
                if 3*b*b != 3*a*a-3*a+1 or a+d != 1 or b <= 0:
                    raise ArithmeticError("Bad three-rotation parameter")
            else:
                if not (0 < b < 1 < a) or (a-b == 1):
                    continue
                if a*a+b*b != 2:
                    raise ArithmeticError("Bad equal-arm parameter")
            x, y = length(u, values), length(v, values)
            if (6*x*y != order if family == 'T' else
                2*x*y != order*(a+b) if family == 'U' else
                4*x*y != order*(a+b)*(a+b)):
                raise ArithmeticError("Bad root or area")
            if x > y:
                frame, pair = Frame(family, order, z, y, x), (v, u)
            else:
                frame, pair = Frame(family, order, z, x, y), (u, v)
            frames.setdefault(frame, []).append(pair)
    return pairs, dict(sorted(frames.items(), key=lambda item: item[0].key()))


def representations(f):
    """All wall counts allowed at either length, before imposing the other walls."""
    tables = {f.x: [], f.y: []}
    values = f.lengths()
    # Four walls, at least two edges on each of the other three.
    for h, u, _ in walls(f.family, (f.order-2)//2):
        x = length(u, values)
        if x in tables:
            tables[x].append((h, u))
    return tables


def positions(f):
    """Necessary positions of contacts measured from either end of a wall."""
    pos = {}
    values = f.lengths()
    for x, reps in representations(f).items():
        choices = set()
        for _, (i, j, k) in reps:
            for p in range(i+1):
                for q in range(j+1):
                    for r in range(k+1):
                        choices.add(length((p, q, r), values))
        pos[x] = choices
    return pos


if __name__ == '__main__':
    for family in ('T', 'U', 'Ur'):
        for n in (10, 14, 22, 26):
            pairs, frames = generate(family, n)
            print(family, n, pairs, len({f.z for f in frames}), len(frames))
            if n == 10:
                for f, pairs in frames.items():
                    print(*f.display(), pairs)
