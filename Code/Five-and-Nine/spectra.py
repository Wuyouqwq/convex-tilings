"""Two full odd spectra by integer arithmetic in cyclotomic rings.

Angles are counted in turns divided by 120 or 80. The scale factors of
the arrows remain fixed when the direction exponents are multiplied.
"""
from functools import lru_cache

if not __debug__:
    raise RuntimeError("Run Python without -O or -OO to enable the checks.")


@lru_cache(None)
def cyclotomic(n):
    """Coefficients in ascending order, obtained by monic exact division."""
    f = [-1] + [0]*(n-1) + [1]
    for d in range(1, n):
        if n % d:
            continue
        g = cyclotomic(d)
        q = [0]*(len(f)-len(g)+1)
        for j in reversed(range(len(q))):
            q[j] = f[j+len(g)-1]
            for k, c in enumerate(g):
                f[j+k] -= q[j]*c
        assert not any(f)
        f = q
    return tuple(f)


# Store an integer polynomial as a list of (coefficient, exponent) monomials.
# Concatenation is addition, including when exponents are repeated.
def mul(a, b):
    return [(c*d, i+j) for c, i in a for d, j in b]


def scale(t, a):
    return [(t*c, i) for c, i in a]


def twice_cos(j):
    return [(1, j), (1, -j)]


def twice_sin(j, n):
    return [(1, j-n//4), (-1, -j-n//4)]


def value(a, n):
    """Canonical value at a primitive nth root of unity."""
    f = [0]*n
    for c, j in a:
        f[j % n] += c
    g = cyclotomic(n)
    degree = len(g)-1
    for j in reversed(range(degree, n)):
        c = f[j]
        for k, b in enumerate(g):
            f[j-degree+k] -= c*b
    return tuple(f[:degree])


def displacement21(j, m):
    """Four times the displacement of chain j after multiplying by m."""
    rho2 = [(2, 0)] + scale(-1, twice_cos(4))
    lengths2 = ([(2, 0)], rho2, [(2, 0)])
    weights2 = ([(1, 0)], twice_cos(10), [(2, 0)], twice_cos(10), [(1, 0)])
    total = []
    for offset, weight in enumerate(weights2):
        turns, i = divmod(2*j+1-offset, 3)
        theta = (1, 15, 29)[i] + 30*turns
        total += mul(mul(lengths2[i], weight), [(1, m*theta)])
    return value(total, 120)


def displacement37(m):
    """Eight times the real half-displacement of the side word."""
    q = [(1, 0)] + twice_cos(10)

    def main(j):
        return mul(q, twice_cos(j)) + twice_sin(j, 80)

    # 4 b = sqrt(2) times twice (R - R cos(4a)).
    b4 = mul(twice_cos(10), main(5) + scale(-1, main(1)))
    return value(scale(4, main(m)) + mul(b4, twice_cos(10*m)), 80)


def check():
    for j in range(6):
        L4 = [(4, 0)] + scale(2, twice_cos(4))
        assert displacement21(j, 1) == value(mul(L4, [(1, 20*j-5)]), 120)
    for count, n in [(21, 120), (37, 80)]:
        spectrum = []
        for m in range(1, n, 2):
            k = m if m % 4 == 1 else -m
            if count == 21:
                ok = all(displacement21(j, k) == displacement21(j, 1)
                         for j in range(6))
            else:
                ok = displacement37(k) == displacement37(1)
            if ok:
                spectrum.append(m)
        assert spectrum == [1, 5, 9, n-9, n-5, n-1]
        print(count, "pieces, residues modulo", n, spectrum)


if __name__ == "__main__":
    check()
