"""Area-polynomial degrees. Reproduce Chapters 7 and 9 with integer arithmetic.

An integer represents a polynomial over F_2. Its bit i is the coefficient of z^i.
No geometry is checked here. Run Python 3.10+ without optimization.
"""
from collections import Counter
from itertools import product
from math import comb

if not __debug__:
    raise SystemExit("Assertions are part of this check. Run without -O or -OO.")

# Degree distribution, u, L, P, largest order, its indices.
EXPECTED = {
    4: ({1: 3, 2: 24, 4: 31}, 19, 27, 64, 26, [63]),
    5: ({2: 30, 4: 165, 8: 271}, 173, 269, 512, 268, [510, 511]),
}


def multiply(a, b):
    """Carry-free multiplication over F_2, without truncation."""
    value = 0
    while a:
        if a & 1:
            value ^= b
        b <<= 1
        a >>= 1
    return value


def line_types(size):
    """Quotient unoriented line indices by translations and reflection."""
    for tail in product(range(4), repeat=size - 1):
        if tail <= tuple(-j % 4 for j in tail):
            yield (0,) + tail


def enumerate_factors(n):
    """Count retained components and specialize the denominator of (4)."""
    b = n - 3
    values = (1, 2, 4, 7, 0)[:n]  # 1, z, z^2, 1+z+z^2, optionally 0
    degrees = Counter({2 ** (n - 2): 1})  # The signed linear product.
    params = Counter()
    for tail in product((0, 1), repeat=n - 1):
        group = (0,) + tail
        if 1 not in group:
            continue
        blocks = [tuple(i for i, side in enumerate(group) if side == h)
                  for h in (0, 1)]
        for pair in product(*(line_types(len(block)) for block in blocks)):
            if all(len(set(a)) == 1 for a in pair):
                continue
            if n == 4 and all(len(a) == 2 and a[1] % 2 for a in pair):
                continue
            # Each block starts at line 0. Only {0, 2} splits in two.
            components = 2 + sum(set(a) == {0, 2} for a in pair)
            d = 2 ** (n - components)
            degrees[d] += 1
            p = 0
            for indices, axes in zip(blocks, pair):
                parity_sums = [0, 0]
                for i, a in zip(indices, axes):
                    parity_sums[a % 2] ^= values[i]
                p ^= multiply(*parity_sums)
            if p:
                assert d % (2 * b) == 0
                params[p] += d // (2 * b)
    return degrees, params


def predicted_degrees(n):
    """An independent count by the one-block orbit formula in Chapter 7."""
    def block(size):
        total = (4**size + 2 * 2**size) // 8
        split = 2 ** (size - 1) - 1
        return (total - split, split)

    numerators = Counter()
    for size in range(1, n):
        for i, x in enumerate(block(size)):
            for j, y in enumerate(block(n - size)):
                numerators[i + j] += comb(n, size) * x * y
        numerators[0] -= comb(n, size)
    assert all(v % 2 == 0 for v in numerators.values())
    degrees = Counter({2 ** (n - 2 - j): v // 2 for j, v in numerators.items()})
    degrees[2 ** (n - 2)] += 1 - 3 * (n == 4)
    return degrees


def divide_one_at_a_time(params, length, L):
    """Replace q by q/(1+pT) repeatedly, in ascending T degree."""
    mask = (1 << L) - 1
    q = [1] + [0] * (length - 1)
    for p, count in params.items():
        for _ in range(count):
            for i in range(1, length):
                q[i] ^= multiply(p, q[i - 1]) & mask
    return q


def inverse_by_denominator(params, length, L):
    """Build D by binary powers. Solve Dq=1 by convolution, independently."""
    mask = (1 << L) - 1

    def mul(a, b):
        # Shift by the set bits of the sparser input and discard z^L.
        if a.bit_count() > b.bit_count():
            a, b = b, a
        value = 0
        while a:
            bit = a & -a
            value ^= b << (bit.bit_length() - 1)
            a -= bit
        return value & mask

    D = [1] + [0] * (length - 1)
    for p, count in params.items():
        step = 1
        while count:
            if count & 1:
                for i in range(length - 1, step - 1, -1):
                    D[i] ^= mul(p, D[i - step])
            count >>= 1
            step *= 2
            p = mul(p, p)
    assert D[0] == 1
    terms = [(i, x) for i, x in enumerate(D) if i and x]
    q = [1]
    for i in range(1, length):
        value = 0
        for k, x in terms:
            if k > i:
                break
            value ^= mul(x, q[i - k])
        q.append(value)
    return q


def verify(n):
    expected, u0, L, P, max_order, positions = EXPECTED[n]
    degrees, params = enumerate_factors(n)
    assert degrees == predicted_degrees(n) == expected
    h = sum(d * count for d, count in degrees.items())
    assert h == {4: 175, 5: 2888}[n]
    u = sum(count for p, count in params.items() if p & 1)
    assert u == u0 and P & (P - 1) == 0 and P >= u + L - 1
    length = max(P, P - u + L)
    # Compute an additional full period for a check of the propagation bound.
    q = divide_one_at_a_time(params, length + P, L)
    assert q == inverse_by_denominator(params, length + P, L)
    assert q[length:] == q[length - P:length]
    assert all(q)
    orders = [(v & -v).bit_length() - 1 for v in q[:length]]
    assert max(orders) == max_order
    assert [i for i, v in enumerate(orders) if v == max_order] == positions
    print(f"N={n}: {sum(degrees.values())} components, h={h}, counts={dict(sorted(degrees.items()))}")
    print("  (parameter, multiplicity):", sorted(params.items()))
    print(f"  u={u}, L={L}, P={P}, no zero for 0..{length-1}")
    print(f"  largest order {max_order} at {positions}")
    print(f"  both inversions agree through {length+P-1}, extra period checked")


if __name__ == "__main__":
    for N in (4, 5):
        verify(N)
