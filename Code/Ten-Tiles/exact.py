"""Real quadratic numbers and all real roots of degree at most two of small integer quartics."""

from functools import cache, total_ordering
from math import gcd, isqrt


@total_ordering
class Real:
    """The canonical value (a + b sqrt(d))/c. Use a squarefree d > 1 when b != 0."""

    __slots__ = ('a', 'b', 'd', 'c')

    def __init__(self, a=0, b=0, d=0, c=1):
        if c == 0:
            raise ZeroDivisionError()
        g = gcd(a, b, c) if c != 1 else 1
        if c < 0:
            g = -g
        self.a, self.b, self.c = a // g, b // g, c // g
        self.d = d if b else 0

    def __hash__(self):
        if not self.d and self.c == 1:
            return hash(self.a)
        return hash((self.a, self.b, self.c, self.d))

    def __eq__(self, o):
        if isinstance(o, int):
            return self.d == 0 and self.c == 1 and self.a == o
        if not isinstance(o, Real):
            return NotImplemented
        return self.a == o.a and self.b == o.b and self.c == o.c and self.d == o.d

    def __bool__(self):
        return bool(self.a or self.b)

    @staticmethod
    def _sign(a, b, d):
        if not b:
            return (a > 0) - (a < 0)
        if b < 0:
            return -Real._sign(-a, -b, d)
        return 1 if a >= 0 or b*b*d > a*a else -1

    def sign(self):
        return self._sign(self.a, self.b, self.d)

    def _field(self, o):
        if self.d and o.d and self.d != o.d:
            raise ValueError("Unrelated quadratic fields")
        return self.d or o.d

    def __lt__(self, o):
        if isinstance(o, int):
            return self._sign(self.a-o*self.c, self.b, self.d) < 0
        return self._sign(self.a*o.c - o.a*self.c, self.b*o.c - o.b*self.c,
                          self._field(o)) < 0

    def __neg__(self):
        return Real(-self.a, -self.b, self.d, self.c)

    def __add__(self, o):
        if isinstance(o, int):
            return Real(self.a + o*self.c, self.b, self.d, self.c)
        return Real(self.a*o.c + o.a*self.c, self.b*o.c + o.b*self.c,
                    self._field(o), self.c*o.c)

    __radd__ = __add__

    def __sub__(self, o):
        if isinstance(o, int):
            return self + (-o)
        return Real(self.a*o.c - o.a*self.c, self.b*o.c - o.b*self.c,
                    self._field(o), self.c*o.c)

    def __rsub__(self, o):
        return -self + o

    def __mul__(self, o):
        if isinstance(o, int):
            return Real(self.a*o, self.b*o, self.d, self.c)
        d = self._field(o)
        return Real(self.a*o.a + self.b*o.b*d, self.a*o.b + self.b*o.a,
                    d, self.c*o.c)

    __rmul__ = __mul__

    def __truediv__(self, o):
        if isinstance(o, int):
            return Real(self.a, self.b, self.d, self.c*o)
        d = self._field(o)
        return Real((self.a*o.a - self.b*o.b*d)*o.c, (self.b*o.a - self.a*o.b)*o.c,
                    d, self.c*(o.a*o.a-d*o.b*o.b))

    def __rtruediv__(self, o):
        return Real(o) / self

    def key(self):
        """Sort by representation, never by a numerical comparison between fields."""
        return self.d, self.c, self.a, self.b

    def __repr__(self):
        s = str(self.a)
        if self.b:
            term = ('' if abs(self.b) == 1 else str(abs(self.b))+'*') + f'sqrt({self.d})'
            s = (s if self.a else '') + ('-' if self.b < 0 else '+' if self.a else '') + term
        if self.c == 1:
            return s
        return (f'({s})' if self.a and self.b else s) + '/' + str(self.c)


@cache
def radical(v):
    if v < 0:
        raise ValueError(v)
    m = isqrt(v)
    if m*m == v:
        return Real(m)
    k, m = 2, 1
    while k*k <= v:
        while v % (k*k) == 0:
            v //= k*k
            m *= k
        k += 1
    return Real(0, m, v)


@cache
def divisors(v):
    v = abs(v)
    if not v:
        raise ValueError("Divisors of zero")
    return sorted({x for i in range(1, isqrt(v)+1) if v % i == 0 for x in (i, v//i)})


def product(u, v):
    ans = [0]*(len(u)+len(v)-1)
    for i, a in enumerate(u):
        for j, b in enumerate(v):
            ans[i+j] += a*b
    return tuple(ans)


def integer_roots(a, b, c):
    # a*x^2+b*x+c = 0 with nonzero a
    disc = b*b-4*a*c
    if disc >= 0 and isqrt(disc)**2 == disc:
        for v in {-b+isqrt(disc), -b-isqrt(disc)}:
            if v % (2*a) == 0:
                yield v // (2*a)


def split_quartic(p):
    """Try (v + u*x + w*x^2)(r + s*x + t*x^2) over Z, allowing a repeated factor."""
    c0, c1, c2, c3, c4 = p
    for magnitude in divisors(c0):
        for v in (magnitude, -magnitude):
            r = c0 // v
            for w in divisors(c4):
                t = c4 // w
                det = r*w-t*v
                if det:
                    trial = [(w*c1-v*c3) // det]
                else:
                    trial = integer_roots(r, -c1, v*(c2-v*t-w*r))
                for u in trial:
                    s = (c1-r*u) // v
                    f, g = (v, u, w), (r, s, t)
                    if product(f, g) == p:
                        return f, g
    return None


def roots(p):
    """Get distinct real roots of degree <= 2. Coefficients are constant first."""
    while p and not p[-1]:
        p = p[:-1]
    if not p or len(p) > 5:
        raise ValueError("Expected a nonzero polynomial of degree at most four")
    g = gcd(*p)*(1 if p[-1] > 0 else -1)
    return _roots(tuple(x//g for x in p))


@cache
def _roots(p):
    n = len(p)-1
    if n == 0:
        return frozenset()
    if p[0] == 0:
        return frozenset((Real(0),)) | roots(p[1:])
    if n == 1:
        return frozenset((Real(-p[0], c=p[1]),))
    if n == 2:
        c, b, a = p
        disc = b*b-4*a*c
        if disc < 0:
            return frozenset()
        return frozenset((-b+e*radical(disc))/(2*a) for e in (-1, 1))
    for r in divisors(p[0]):
        for q in divisors(p[-1]):
            if gcd(r, q) != 1:
                continue
            for h in (r, -r):
                # Exact division by q*x-h, checking the resulting polynomial product.
                quot = [0]*n
                carry = 0
                for j in range(n, 0, -1):
                    quot[j-1] = (p[j]+h*carry)//q
                    carry = quot[j-1]
                if product((-h, q), quot) == p:
                    return frozenset((Real(h, c=q),)) | roots(quot)
    if n == 4:
        split = split_quartic(p)
        if split:
            return roots(split[0]) | roots(split[1])
    return frozenset()
