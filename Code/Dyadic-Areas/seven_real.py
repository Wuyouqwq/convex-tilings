"""Integer arithmetic for the seven-angle case at both real embeddings and the prime over two.

(a, b) denotes a+b*c with c²=2. Coefficients start at degree zero. The empty sequence denotes zero.
Only convex hull slopes use standard-library fractions. All real sign tests compare integers.
"""
from fractions import Fraction
from math import comb, gcd

ZERO = (0, 0)
C = (0, 1)
R = (2, -1)


def add(x, y):
    return x[0] + y[0], x[1] + y[1]


def mul(x, y):
    a, b = x
    u, v = y
    return a*u + 2*b*v, a*v + b*u


def scale(x, n):
    return x[0]*n, x[1]*n


def norm(x):
    a, b = x
    return a*a - 2*b*b


def conjugate(x):
    return x[0], -x[1]


def sign(x, s=1):
    """Sign of a+s*b*sqrt(2) for s equal to 1 or -1."""
    a, b = x[0], s*x[1]
    if a >= 0 and b >= 0:
        return int(a+b != 0)
    if a <= 0 and b <= 0:
        return -1
    return 1 if (a > 0) == (norm(x) > 0) else -1


def canonical(p):
    """Choose a primitive integral representative up to a nonzero base-field scalar, with positive integer leading coefficient."""
    assert p and p[-1] != ZERO
    u = conjugate(p[-1])
    v = [mul(a, u) for a in p]
    g = gcd(*(x for pair in v for x in pair))
    if v[-1][0] < 0:
        g = -g
    return tuple((a//g, b//g) for a, b in v)


def primitive(p):
    """Divide out only positive common integer factors to preserve signs in both real embeddings."""
    while p and p[-1] == ZERO:
        p.pop()
    if not p:
        return []
    g = gcd(*(x for pair in p for x in pair))
    return [(a//g, b//g) for a, b in p]


def shift(p, x):
    """Return p(X+x)."""
    h = []
    for a in reversed(p):
        t = [a] + h
        for j, u in enumerate(h):
            t[j] = add(t[j], mul(x, u))
        h = t
    return h


def pos(p, s, k, q):
    """Test for sign changes in the coefficients of p(X+k/q) for a positive integer q."""
    n = len(p) - 1
    last = sign(p[-1], s)
    assert last and q > 0
    for j in range(n-1, -1, -1):
        a = b = 0
        for i in range(j, n+1):
            x, y = p[i]
            t = comb(i, j) * k**(i-j) * q**(n-i)
            a += x*t
            b += y*t
        if sign((a, b), s) == -last:
            return True
    return False


def negrem(p, q):
    """Negative remainder for the Sturm chain. Scale only by the positive absolute norm of the leading coefficient."""
    n = norm(q[-1])
    assert n
    c = scale(conjugate(q[-1]), 1 if n > 0 else -1)
    while len(p) >= len(q):
        d = len(p) - len(q)
        t = mul(c, p[-1])
        p = [scale(x, abs(n)) for x in p]
        for i, y in enumerate(q):
            p[d+i] = add(p[d+i], scale(mul(t, y), -1))
        p = primitive(p)
    return [scale(x, -1) for x in p]


def boundary(p, s):
    """Evaluate at sqrt(2-c)-c with c=s*sqrt(2) and determine the sign in the form a+b*sqrt(2-c)."""
    a = b = ZERO
    for x in reversed(p):
        a, b = (add(add(x, mul(b, R)), mul(a, (0, -1))),
                add(a, mul(b, (0, -1))))
    u, v = sign(a, s), sign(b, s)
    if u*v >= 0:
        return u or v
    return u * sign(add(mul(a, a), scale(mul(R, mul(b, b)), -1)), s)


def changes(signs):
    last = count = 0
    for x in signs:
        if x:
            count += int(last == -x)
            last = x
    return count


def roots(p):
    """Count roots on each side of the boundary in both embeddings. In the first, also count (0,c] and (c,+∞)."""
    chain = [p, [scale(x, i) for i, x in enumerate(p) if i]]
    while len(chain[-1]) > 1:
        r = negrem(chain[-2], chain[-1])
        if not r:
            return None
        chain.append(r)
    counts = []
    for s in (1, -1):
        left = changes(sign(t[-1], s)*(-1)**(len(t)-1) for t in chain)
        mid = changes(boundary(t, s) for t in chain)
        right = changes(sign(t[-1], s) for t in chain)
        counts.extend((left-mid, mid-right))
        if s > 0:
            zero = changes(sign(t[0]) for t in chain)
            cut = changes(sign(shift(t, C)[0]) for t in chain)
            counts.extend((zero-cut, cut-right))
    return tuple(counts)


def v2(n):
    assert n
    return (n & -n).bit_length() - 1


def val(x):
    """Normalize the valuation above two by V(2)=4. The two nonzero coordinate terms have distinct valuations modulo four."""
    a, b = x
    assert a or b
    if not a:
        return 4*v2(b) + 2
    if not b:
        return 4*v2(a)
    return min(4*v2(a), 4*v2(b) + 2)


def oddok(p, x):
    """All coefficients of p/x are integral away from two."""
    n = abs(norm(x))
    if not n:
        return False
    n >>= v2(n)
    return all(a % n == 0 for t in p for a in mul(t, conjugate(x)))


def annex(p):
    """Use Y=z²-(2-c) and return lower hull edges whose negative slopes lie strictly between 2 and 4."""
    hull = []
    for i in range((len(p)+1)//2):
        opts = []
        for k in (0, 1):
            # Sum the coefficients of each Y^i z^k before taking its valuation.
            x = ZERO
            for j in reversed(range(i, (len(p)+1-k)//2)):
                x = add(mul(x, R), scale(p[2*j+k], comb(j, i)))
            if x != ZERO:
                opts.append(val(x) + k)
        if not opts:
            continue
        h = min(opts)
        while len(hull) > 1:
            a, b = hull[-2]
            u, v = hull[-1]
            if (v-b)*(i-u) < (h-v)*(u-a):
                break
            hull.pop()
        hull.append((i, h))
    edges = ((Fraction(b-v, u-a), u-a) for (a, b), (u, v) in zip(hull, hull[1:]))
    return tuple((t, n) for t, n in edges if 2 < t < 4)
