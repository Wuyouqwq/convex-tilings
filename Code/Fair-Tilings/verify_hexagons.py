"""Certify the four finite patches in the seven-sector construction.

All interval endpoints are integers in units of 10**(-36). The only inputs
besides the geometric formulas are 28 approximate pairs for the central patch.
Run directly with Python 3.10 or later. No data files or packages are needed.
"""

from collections import Counter, defaultdict
from dataclasses import dataclass
from fractions import Fraction
from itertools import combinations
from math import isqrt

UNIT = 10**36


def check(truth, message):
    if not truth:
        raise ArithmeticError(message)


def up(x, y):
    """Ceiling of x/y for positive y."""
    return -((-x) // y)


@dataclass(frozen=True, slots=True)
class Span:
    low: int
    high: int

    def __post_init__(self):
        check(type(self.low) is int and type(self.high) is int and self.low <= self.high,
              "Invalid interval endpoints")

    def __neg__(self):
        return Span(-self.high, -self.low)

    def __add__(self, other):
        if isinstance(other, int):
            other = exact(other)
        return Span(self.low + other.low, self.high + other.high)

    __radd__ = __add__

    def __sub__(self, other):
        return self + (-other)

    def __rsub__(self, other):
        return other + (-self)

    def __mul__(self, other):
        if isinstance(other, int):
            a, b = self.low * other, self.high * other
            return Span(min(a, b), max(a, b))
        products = [a * b for a in (self.low, self.high)
                    for b in (other.low, other.high)]
        return Span(min(products) // UNIT, up(max(products), UNIT))

    __rmul__ = __mul__

    def __truediv__(self, divisor):
        if isinstance(divisor, int):
            check(divisor > 0, "Nonpositive integral divisor")
            return Span(self.low // divisor, up(self.high, divisor))
        check(divisor.low > 0, "Division needs a strictly positive interval")
        reciprocal = Span(UNIT**2 // divisor.high, up(UNIT**2, divisor.low))
        return self * reciprocal

    def sqrt(self):
        check(self.low >= 0, "Square root of a possibly negative number")
        lower = isqrt(self.low * UNIT)
        upper = isqrt(self.high * UNIT)
        return Span(lower, upper + int(upper**2 < self.high * UNIT))

    def bound(self):
        """Upper bound on the absolute value, in scaled integer units."""
        return max(abs(self.low), abs(self.high))

    def expand(self, radius):
        return Span(self.low - radius, self.high + radius)


def exact(value):
    """Embed an integer or a terminating decimal, without binary rounding."""
    scaled = Fraction(value) * UNIT
    check(scaled.denominator == 1, "Input is outside the decimal grid")
    return Span(scaled.numerator, scaled.numerator)


ZERO = exact(0)
ONE = exact(1)


def cos_seventh():
    # Isolate the simple root on [4/5, 1] by exact integer bisection.
    def sign_at(n):
        return 8*n**3 - 4*n*n*UNIT - 4*n*UNIT**2 + UNIT**3

    a, b = 4*UNIT//5, UNIT
    check(sign_at(a) < 0 < sign_at(b), "Cosine not bracketed")
    while a + 1 < b:
        m = (a + b) // 2
        if sign_at(m) > 0:
            b = m
        else:
            a = m
    return Span(a, b)


def difference(p, q):
    return p[0] - q[0], p[1] - q[1]


def inner(p, q):
    return p[0]*q[0] + p[1]*q[1]


def determinant(p, q):
    return p[0]*q[1] - p[1]*q[0]


COS = cos_seventh()
SIN = (1 - COS*COS).sqrt()
RADIAL = 4*COS/7
LATERAL = (2*ONE/7 - RADIAL*RADIAL).sqrt()
check(LATERAL.low > 0 and (4*SIN/7 - LATERAL).low > 0, "Dual point outside triangle")
ROT_COS = COS*COS - SIN*SIN
ROT_SIN = 2*COS*SIN
AREA = 2*COS*SIN
DOUBLE_X = 2*RADIAL, 2*LATERAL
SIDE_VECTORS = [(COS, -SIN), (COS, SIN), (2*COS, ZERO)]
PERIMETER = 2*sum(inner(d, d).sqrt() for d in
                  (difference(DOUBLE_X, v) for v in SIDE_VECTORS))


def dual_point(triangle):
    k, i, j, upper = triangle
    a, b = (2*COS - RADIAL, -LATERAL) if upper else (RADIAL, LATERAL)
    a, b = a + (i + j)*COS, b + (j - i)*SIN
    for _ in range(k):
        a, b = ROT_COS*a - ROT_SIN*b, ROT_SIN*a + ROT_COS*b
    return a, b


def site(k, i, j):
    """A ray shared by two sectors has one label. The origin has only one."""
    if i:
        return k % 7, i, j
    return ((k + 1) % 7, j, 0) if j else (0, 0, 0)


def build_stars():
    # Collect the counterclockwise wedges around each primal vertex.
    # All requested centers have i+j <= 8. One extra ring suffices.
    links = defaultdict(dict)
    for k in range(7):
        for i in range(10):
            for j in range(10 - i):
                a = site(k, i, j)
                b = site(k, i+1, j)
                c = site(k, i, j+1)
                d = site(k, i+1, j+1)
                for upper, triple in enumerate(((a, b, c), (d, c, b))):
                    for h, p in enumerate(triple):
                        before = triple[(h+1) % 3]
                        after = triple[(h+2) % 3]
                        check(before not in links[p], "Duplicate primal wedge")
                        links[p][before] = (after, (k, i, j, upper))
    return links


STARS = build_stars()
ORIGIN = (0, 0, 0)
TARGET = (4, 0, 0, 0)


def polygon(center):
    """Walk the incident triangles instead of assuming a seam vertex order."""
    link = STARS[center]
    degree = 7 if center == ORIGIN else 6
    check(len(link) == degree, f"Incomplete star at {center}")
    start = current = min(link)
    face = []
    for _ in range(degree):
        current, key = link[current]
        face.append(key)
    check(current == start and len(set(face)) == degree, f"Broken star at {center}")
    return tuple(face)


def core_sites():
    return [ORIGIN] + [site(k, i, j) for k in range(7)
                       for i, j in [(1, 0), (2, 0), (1, 1)]]


def disk(i, j):
    result = []
    for a in range(-2, 3):
        for b in range(-2, 3):
            if abs(a + b) > 2:
                continue
            h, k = i+a, j+b
            p = site(0, h, k) if k >= 0 else site(-1, -k, h+k)
            check(p[1] + p[2] >= 3, "Outer patch entered the core")
            result.append(p)
    return result


def patch(centers):
    check(len(set(centers)) == len(centers), "Repeated center")
    faces = [polygon(center) for center in centers]
    multiplicity = Counter(v for poly in faces for v in poly)
    check(max(multiplicity.values()) == 3, "Unexpected vertex valence")
    free = sorted(v for v, count in multiplicity.items() if count == 3)
    # Each edge touching a movable vertex must occur twice in opposite senses.
    edges = Counter((poly[i-1], v) for poly in faces for i, v in enumerate(poly))
    for (u, v), count in edges.items():
        check(count == 1, "Repeated directed edge")
        if u in free or v in free:
            check(edges[v, u] == 1, "Moving the patch boundary")
    return faces, {v: dual_point(v) for v in multiplicity}, free


# Each sector contributes a00, b00, a01, a10 in that order. All entries are
# exact terminating decimals used as an approximate starting point.
CENTER_INPUT = """
0.465891893969107 0.197455179932635
1.237501788477833 -0.175733880742308
1.448976394300607 0.550703033800391
1.418321234033617 -0.289107023908654
0.220496674348318 0.465481252548891
0.927676343724563 0.942994408429414
0.426519265075457 1.455825340727838
1.107268986425633 0.899331781707607
-0.339020643767579 0.560436036673611
-0.076588665288985 1.311799177295433
-0.880627093714641 1.277747881714212
-0.010147506962135 1.425815150350601
-0.590923517846757 0.368960742553269
-1.186249278411685 0.391067912055704
-1.494237041893341 0.078726334440174
-1.189843510097441 0.869666360372625
-0.187641717747021 -0.315565233114728
-1.257879830753941 -0.457606699699721
-1.025962059639253 -1.121977160764159
-1.377331774869952 -0.304782130904444
0.013036692978622 -0.656194502433301
-0.522184100598511 -1.217079717957478
0.234643848217420 -1.531074927896355
-0.614735719014094 -1.276701531656605
0.374207927266025 -0.442685557162238
0.769599226418711 -1.023943100116717
1.332168524924106 -0.728509351235635
0.675490409107049 -1.293272208042838
"""


def center_input():
    values = [exact(word) for word in CENTER_INPUT.split()]
    check(len(values) == 56, "Expected 28 input pairs")
    return dict(zip(((k, i, j, e) for k in range(7)
                     for i, j, e in [(0, 0, 0), (0, 0, 1), (0, 1, 0), (1, 0, 0)]),
                    zip(values[::2], values[1::2]), strict=True))


def equations(faces, points, free, core):
    """Return the residual, its Jacobian, and the squared-length gradients."""
    column = {v: 2*j for j, v in enumerate(free)}
    size = 2*len(free)

    def accumulate(row, v, x, y):
        if v in column:
            k = column[v]
            row[k] += x
            row[k+1] += y

    def signed_double_area(poly):
        total = ZERO
        derivative = [ZERO]*size
        for i, v in enumerate(poly):
            u = poly[i-1]
            a, b = points[u], points[v]
            total += determinant(a, b)
            accumulate(derivative, u, b[1], -b[0])
            accumulate(derivative, v, -a[1], a[0])
        return total, derivative

    areas, lengths, shape = [], [], []
    for poly in faces:
        value, row = signed_double_area(poly)
        areas.append((value/2 - AREA, [x/2 for x in row]))
        perimeter = ZERO
        grad_p, grad_s = [ZERO]*size, [ZERO]*size
        for i, v in enumerate(poly):
            u = poly[i-1]
            delta = difference(points[v], points[u])
            length = inner(delta, delta).sqrt()
            perimeter += length
            for key, sign in ((v, 1), (u, -1)):
                dx, dy = sign*delta[0], sign*delta[1]
                accumulate(grad_p, key, dx/length, dy/length)
                accumulate(grad_s, key, 2*dx, 2*dy)
        lengths.append((perimeter - PERIMETER, grad_p))
        shape.append(grad_s)

    constraints = areas[1:] + lengths
    if core:
        face = faces[0]
        pos = face.index(TARGET)
        triple = (face[pos-1], TARGET, face[(pos+1) % len(face)])
        constraints.append(signed_double_area(triple))
    else:
        check(areas[0][0].bound() < UNIT//10**16, "First peripheral area")
    return ([val for val, _ in constraints], [row for _, row in constraints], shape)


def shapes(faces, points, core):
    """Check strict convexity and return true side-square sums."""
    result = []
    for index, poly in enumerate(faces):
        if core and index == 0:
            i = poly.index(TARGET)
            left, center, right = [points[poly[j]] for j in (i-1, i, i+1)]
            forward = inner(difference(center, left), difference(right, center))
            check(forward.low > 0, "Collinearity could cause a reversal")
            poly = poly[:i] + poly[i+1:]
        value = ZERO
        for i, v in enumerate(poly):
            u = poly[i-1]
            edge = difference(points[v], points[u])
            value += inner(edge, edge)
            for w in poly:
                if w == u or w == v:
                    continue
                turn = determinant(edge, difference(points[w], points[u]))
                check(turn.low > UNIT//1000, f"Convexity margin at {index}, {i}")
        result.append(value)
    return result


def integer_right_inverse(jac):
    """Construct a rational preconditioner using fraction-free elimination.

    With M the integer approximation to scale*jac, solve
        (M M^T) Y = scale M.
    The transpose of Y is a candidate only. It is rounded to a terminating
    decimal and checked against the original interval Jacobian below.
    """
    scale = 10**12
    precision = 10**20
    rows, cols = len(jac), len(jac[0])
    m = [[(v.low + v.high)*scale//(2*UNIT) for v in row] for row in jac]
    wide = [[sum(a*b for a, b in zip(row, other, strict=True)) for other in m]
            + [scale*a for a in row] for row in m]
    # Processed coefficient columns are no longer used. The right block
    # at completion is det(M M^T) times the solution.
    last = 1
    for k in range(rows):
        pivot_row = wide[k]
        pivot = pivot_row[k]
        check(pivot > 0, "Singular Gram matrix")
        for i, row in enumerate(wide):
            if i == k:
                continue
            factor = row[k]
            for j in range(k+1, rows+cols):
                top = pivot*row[j] - factor*pivot_row[j]
                row[j], rem = divmod(top, last)
                check(rem == 0, "Fraction-free division failed")
            row[k] = 0
        last = pivot

    def rounded(a):
        # Round the solution entry a/last to the nearest grid point.
        value = (a*precision + last//2)//last
        return exact(Fraction(value, precision))

    return [[rounded(row[rows+j]) for row in wide] for j in range(cols)]


def max_norm(values):
    return max(x.bound() for x in values)


def row_norm(matrix):
    return max(sum(x.bound() for x in row) for row in matrix)


def apply(matrix, vector):
    return [sum((x*y for x, y in zip(row, vector, strict=True)
                 if x.bound() and y.bound()), ZERO) for row in matrix]


def right_error(jac, inverse):
    cols = list(zip(*inverse, strict=True))
    check(len(cols) == len(jac), "Incompatible right inverse")
    error = []
    for i, row in enumerate(jac):
        values = apply(cols, row)
        values[i] -= ONE
        error.append(values)
    return row_norm(error)


def separated(values, gap, title):
    for (i, a), (j, b) in combinations(enumerate(values), 2):
        check(a.low - b.high > gap or b.low - a.high > gap,
              f"{title} failed for entries {i} and {j}")


def verify_center():
    faces, points, free = patch(core_sites())
    seed = center_input()
    check(len(faces) == 22 and set(free) == set(seed), "Core incidence")
    points.update(seed)
    f, jac, _ = equations(faces, points, free, True)
    check((len(jac), len(jac[0])) == (44, 56), "Core Jacobian size")
    check(max_norm(f) < UNIT//10**10, "Core residual")
    inv = integer_right_inverse(jac)
    check(row_norm(inv) < 64*UNIT, "Core preconditioner")
    for v in free:
        points[v] = tuple(x.expand(UNIT//10**7) for x in points[v])
    _, box, _ = equations(faces, points, free, True)
    check(right_error(box, inv) < UNIT//4, "Core contraction")
    values = shapes(faces, points, True)
    separated(values, UNIT//10000, "Core shape separation")
    print("Core: 22 tiles, 28 movable vertices, residual < 1e-10, "
          "inverse norm < 64, contraction bound < 1/4.")
    return values


def verify_periphery(title, i, j):
    faces, points, free = patch(disk(i, j))
    check((len(faces), len(free)) == (19, 24), "Outer incidence")
    values = shapes(faces, points, False)
    f, jac, shape = equations(faces, points, free, False)
    check((len(jac), len(jac[0])) == (37, 48), "Outer Jacobian size")
    check(max_norm(f) < UNIT//10**16, "Outer residual")
    inv = integer_right_inverse(jac)
    check(row_norm(inv) < 500*UNIT, "Outer preconditioner")
    check(right_error(jac, inv) < UNIT//10**8, "Outer rank certificate")
    check(row_norm(shape) < 100*UNIT, "Shape derivative norm")
    # Bound the correction from the approximate to the exact null vector.
    seed = [exact((k**3 + 7*k + 11) % 53 - 26) for k in range(48)]
    offset = apply(inv, apply(jac, seed))
    tangent = [a-b for a, b in zip(seed, offset, strict=True)]
    radius = 100000*max_norm(apply(jac, tangent))
    rates = [x.expand(radius) for x in apply(shape, tangent)]
    separated([ZERO] + rates, UNIT//10**6, "Corrected shape rates")
    print(f"{title}: 19 tiles, 24 movable vertices, right-inverse error < 1e-8, "
          "all 19 rates and zero separated by > 1e-6.")
    return values


def main():
    center = verify_center()
    for label, i, j in [("Interior", 3, 3), ("Touching a seam", 3, 2),
                        ("Centered on a seam", 5, 0)]:
        for outer in verify_periphery(label, i, j):
            separated(center + [outer], UNIT//10**6, "Core versus exterior")
    print("PASS. All four patch certificates and the core/exterior separation hold.")


if __name__ == "__main__":
    main()
