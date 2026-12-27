"""Polynomials at a split prime. Coefficients are in ascending degree and [] denotes zero."""
from collections import Counter
from random import Random


def trim(a):
    while a and not a[-1]:
        a.pop()
    return a


def sub(a, b, p):
    n = max(len(a), len(b))
    return trim([(x-y) % p for x, y in zip(a+[0]*(n-len(a)), b+[0]*(n-len(b)))])


def mul(a, b, p):
    out = [0]*(len(a)+len(b)-1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i+j] += x*y
    return trim([x % p for x in out])


def monic(a, p):
    if not a:
        return []
    u = pow(a[-1], -1, p)
    return [x*u % p for x in a]


def divide(a, b, p):
    """The divisor must be monic. Reduce only the new quotient coefficient when eliminating each leading term."""
    assert b[-1] == 1
    a = list(a)
    q = []
    while len(a) >= len(b):
        d = len(a)-len(b)
        u = a.pop() % p
        q.append(u)
        if u:
            for j in range(len(b)-1):
                a[d+j] -= u*b[j]
    return trim(q[::-1]), trim([x % p for x in a])


def rem(a, b, p):
    return divide(a, b, p)[1]


def div(a, b, p):
    q, r = divide(a, b, p)
    assert not r
    return q


def pgcd(a, b, p):
    while b:
        v = monic(b, p)
        a, b = v, rem(a, v, p)
    return monic(a, p)


def power(a, d, b, p):
    out = [1]
    while d:
        if d % 2:
            out = rem(mul(a, out, p), b, p)
        d //= 2
        if d:
            a = rem(mul(a, a, p), b, p)
    return out


def split(v, d, p):
    """v is a product of distinct irreducibles of degree d. Use fixed trial seeds and stop if no split is found."""
    if len(v) <= 1:
        return []
    if len(v) == d+1:
        return [v]
    assert (len(v)-1) % d == 0
    rng = Random(p+d)
    for _ in range(300):
        a = [rng.randrange(p) for _ in range(len(v)-1)]
        g = power(a, (p**d-1)//2, v, p)
        m = pgcd(v, sub(g, [1], p), p)
        if 1 < len(m) < len(v):
            return split(m, d, p) + split(div(v, m, p), d, p)
    raise ArithmeticError("Could not separate equal-degree factors")


def factors(f, p):
    """Separate factors by degree using X^(p^d)-X. Count multiplicities by repeated division."""
    x = [0, 1]
    d = 1
    while 2*d <= len(f)-1:
        x = power(x, p, f, p)
        v = pgcd(sub(x, [0, 1], p), f, p)
        for h in split(v, d, p):
            while len(h) <= len(f) and not rem(f, h, p):
                yield tuple(h)
                f = div(f, h, p)
        if len(f) == 1:
            return
        x = rem(x, f, p)
        d += 1
    if len(f) > 1:
        yield tuple(f)


def divisors(poly, p, r, degrees):
    """List all monic divisors with nonzero constant term by degree in the image c=r."""
    assert (r*r-2) % p == 0
    f = monic([(a+b*r) % p for a, b in poly], p)
    fs = Counter(factors(f, p))
    assert sum((len(h)-1)*e for h, e in fs.items()) == len(poly)-1
    m = max(degrees)
    out = [set() for _ in range(m+1)]
    out[0].add((1,))
    for h, count in fs.items():
        if not h[0]:
            continue
        n = len(h)-1
        for _ in range(count):
            for i in range(m-n, -1, -1):
                for t in out[i]:
                    out[i+n].add(tuple(mul(h, t, p)))
    return out
