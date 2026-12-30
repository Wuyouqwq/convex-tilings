"""Rational contraction certificate for the thirteen-piece square.

All comparisons in this module use integers or fractions. The numerical
drawing in figures.py is independent of this proof.
"""
from fractions import Fraction as Q
from math import comb

if not __debug__:
    raise RuntimeError("Run Python without -O or -OO to enable the checks.")

# Entries are (name, quarter-turn, t, p). Decimal strings denote rationals.
DATA = """
w0 1 -0.2445554512910356  0.4470406667571069
w1 1  0.6105209709881670 -0.1194037691263227
w2 2  0.2185978392766064  0.5073664135651931
w3 3 -0.3133232095079503  0.4490257472312426
w4 4 -0.7105838063358072 -0.0921133790290265
w5 4  0.1070404197884865  1
b0 0  0.0105249912337619  0.385
b1 1 -0.0267187772588706  1.1407527537991471
b2 2 -0.0164349605979633 -1.374
v2 1  0.1556144795593859 -0.8318947942909904
v4 3 -0.9898863828846721  0.0490936730042538
v5 3  0.0102020423610133 -0.8071490622766445
"""
PARAMS = {name: (int(k), Q(t), Q(p))
          for name, k, t, p in (line.split() for line in DATA.strip().splitlines())}
NAMES = list(PARAMS)
FIXED = {"w5", "b0", "b2"}
FREE = [(name, a) for name in PARAMS for a in (0, 1)
        if a == 0 or name not in FIXED]
RADIUS = Q(1, 10**11)
FRAME = [0, 0, 1, 2, 2, 3]  # E, E, N, W, W, S
TARGETS = [(19169, 1379), (1355, 61636), (-43376, 4366),
           (-18957, -998), (-5048, -25490), (46857, -40892)]


def chain(j):
    """Use the chain formula itself to generate each matrix row."""
    terms = [("w" + str(j), 1), ("v" + str((j - 2) % 6), -1),
             ("b" + str(j % 3), 1 if j < 3 else -1),
             ("v" + str(j), 1), ("w" + str((j + 1) % 6), -1)]
    return [(a, c) for a, c in terms if a in PARAMS]


M = [dict(chain(j)) for j in range(6)]


def rotate(x, y, k):
    """Multiply x + iy by (-i)^k."""
    return ((x, y), (y, -x), (-x, -y), (-y, x))[k % 4]


def position(k, t, p):
    """Pairs of coordinates for z, z_t and z_p."""
    g = (1 + t*t)**4 / (2*t)
    h = g * (8*t/(1+t*t) - 1/t)
    return (rotate(p*g, p*t*g, k), rotate(p*h, p*(g+t*h), k),
            rotate(g, t*g, k))


def polynomial(k, t, p, m, part):
    """One real component of U_m, with the two partial derivatives."""
    h = (7 - m)//2
    coeffs = [0]*8
    for j in range(m+1):
        for b in range(h+1):
            phase = (1, 0, -1, 0)[(j-k-part) % 4]
            coeffs[j + 2*b] += phase * comb(m, j)*comb(h, b)
    assert sum(map(abs, coeffs)) <= 128
    value = derivative = Q(0)
    for a in reversed(coeffs):
        derivative = derivative*t + value
        value = value*t + a
    return p*value, p*derivative, value


def frame_entry(name, pair):
    cx = sum(M[i].get(name, 0) for i in [0, 1, 5])
    cy = sum(M[i].get(name, 0) for i in [0, 1, 2])
    assert abs(cx) <= 1 and abs(cy) <= 1
    x, y = pair
    return (cx*x - cy*y)/1000


def system(z):
    f, jac = [], []
    for m in (3, 7):
        for part in (0, 1):
            data = {name: polynomial(*val, m, part) for name, val in PARAMS.items()}
            for row in M[:5]:
                f.append(sum(c*data[name][0] for name, c in row.items()))
                jac.append([row.get(name, 0)*data[name][a+1] for name, a in FREE])
    f.append(sum(frame_entry(name, z[name][0]) for name in PARAMS))
    jac.append([frame_entry(name, z[name][a+1]) for name, a in FREE])
    return f, jac


def inverse(matrix):
    n = len(matrix)
    aug = [list(row) + [Q(i == j) for j in range(n)]
           for i, row in enumerate(matrix)]
    for i in range(n):
        pivot = next((j for j in range(i, n) if aug[j][i]), None)
        assert pivot is not None, ("singular Jacobian", i)
        aug[i], aug[pivot] = aug[pivot], aug[i]
        aug[i] = [x / aug[i][i] for x in aug[i]]
        for j in range(n):
            if i != j and aug[j][i]:
                coeff = aug[j][i]
                aug[j] = [x - coeff*y for x, y in zip(aug[j], aug[i])]
    return [row[n:] for row in aug]


def angle(token, sign=1):
    k, t, _ = PARAMS[token]
    return ((k + (2 if sign == -1 else 0)) % 4, t)


def unwrap(a, ref):
    """First lift of a strictly above ref in the ordered (k,t) system."""
    k, t = a
    while (k, t) <= ref:
        k += 4
    return k, t


def check_angles():
    slopes = [Q(0)] + [t for _, t, _ in PARAMS.values()]
    assert min(abs(x-y) for i, x in enumerate(slopes) for y in slopes[:i]) > Q(1, 10**5)

    def left_turn(a, b):
        c = unwrap(b, a)
        assert c < (a[0]+2, a[1]), ("bad turn", a, b)
        return c

    sides = []
    for j, first in enumerate(FRAME):
        current = (first+1, 0)
        for name, sign in reversed(chain(j)):
            current = left_turn(current, angle(name, -sign))
        assert left_turn(current, (first, 0)) == (first+4, 0)
        sides.append(len(chain(j))+2)
    assert sides == [6, 6, 6, 5, 7, 6]
    for j in range(6):
        a, c = "v" + str(j), "v" + str((j-1) % 6)
        if a not in PARAMS:
            continue
        if c in PARAMS:
            left_turn(angle(a), angle(c, -1))
        left_turn(angle(a), angle("b" + str((j+1) % 3),
                                  -1 if 3 <= j+1 < 6 else 1))
    assert angle("b0") < angle("b1") < angle("b2") < angle("b0", -1)
    return sides


def check():
    for k, t, p in PARAMS.values():
        assert Q(1, 100)+RADIUS < abs(t) < 1-RADIUS
        assert RADIUS < abs(p) < 2-RADIUS and (-1)**k*t*p > 0
    assert all(sum(row.get(name, 0) for row in M) == 0 for name in PARAMS)
    assert all(len(row) == len(chain(j)) <= 5 for j, row in enumerate(M))
    z = {name: position(*params) for name, params in PARAMS.items()}
    f, jac = system(z)
    assert len(f) == len(FREE) == len(jac) == 21
    assert max(map(abs, f)) < Q(1, 10**13)
    inv = inverse(jac)
    assert max(sum(map(abs, row)) for row in inv) < 33
    print("21 equations: residual < 1e-13, inverse row-sum norm < 33")
    # Uniform derivative estimates on the box. For z = p R(t)/(2t),
    # use |t| > 1/100, |p| < 2, and coefficient norm of R at most 32.
    ztt = 2304*100 + 2*288*100**2 + 2*32*100**3
    ztp = (288*100 + 32*100**2)//2
    zt_zp = 288*100 + 32*100**2 + 32*100//2
    assert ztt < 70_000_000 and ztp < 175_000 and zt_zp < 10**6
    mu = 5*(2*5376 + 2*896)
    assert mu == 62720
    assert max(mu, Q(24*(ztt + 2*ztp), 1000)) < 2*10**6
    contraction = 33*2*10**6*RADIUS
    assert contraction < Q(1, 1000)
    assert Q(33, 10**13) + contraction*RADIUS < RADIUS
    for row, target in zip(M, TARGETS):
        for axis in (0, 1):
            d = sum(c*z[name][0][axis] for name, c in row.items())
            assert abs(d*1000-target[axis]) < 1
    assert 5*zt_zp*RADIUS < Q(5, 10**5)
    sides = check_angles()
    print("Box maps inside itself, contraction < 0.001")
    print("Displacements and strict turns certified. Outer side counts:", sides)


if __name__ == "__main__":
    check()
