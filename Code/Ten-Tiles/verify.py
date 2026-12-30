"""Rebuild exceptional frame lists and check each one by exact sector completion."""

import argparse
from itertools import combinations_with_replacement, product as cartesian
from pathlib import Path

from corners import Search
from exact import Real, product, radical, roots
from frames import Frame, generate

FOUR = (10, 14, 22, 26)
FULL = tuple(range(2, 41, 2))
TABLE = Path(__file__).with_name('frames.tsv')
HEADER = 'family N z a b X Y wall_pairs visits leaves hits depth'.replace(' ', '\t')


def controls(plain):
    # This checks extraction of linear and quadratic factors, including singular
    # coefficient systems, repeated roots, zero roots and nonreal conjugate pairs.
    quadratics = list(cartesian(range(-3, 4), range(-3, 4), range(1, 4)))
    checks = 0
    for p, q in combinations_with_replacement(quadratics, 2):
        if roots(product(p, q)) != roots(p) | roots(q):
            raise ArithmeticError((p, q))
        checks += 1

    # Both families have small positive constructions. Force the same geometry
    # kernel used for the exclusions to find actual tilings in both fields.
    unit = Real(1)
    tests = [Frame('T', 6, z, unit, unit) for z in (Real(3), 6-2*radical(6))]
    for z in (unit/3, radical(5)-2):
        a, b, _ = Frame('U', 4, z, unit, unit).lengths()
        tests += [Frame('U', 4, z, a+b, 2*unit), Frame('Ur', 4, z, a+b, a+b)]
    for frame in tests:
        search = Search(frame, wall_filter=not plain, memoize=not plain)
        if not search.solve() or len(search.solution) != frame.order:
            raise RuntimeError(f'Missing positive control {frame}')
    print(f'Controls passed: {checks} polynomial products, {len(tests)} tilings.')


def check(orders, plain):
    print('family N pairs parameters frames visits leaves hits depth')
    rows = []
    total = 0
    for n in orders:
        for family in ('T', 'U', 'Ur'):
            if n % (6 if family == 'T' else 4) == 0:
                continue
            pairs, frames = generate(family, n)
            visits = leaves = hits = depth = 0
            for frame, witnesses in frames.items():
                search = Search(frame, wall_filter=not plain, memoize=not plain)
                if search.solve():
                    raise RuntimeError(f'Unexpected solution for {frame}: '
                                       f'{[t.v for t in search.solution]}')
                visits += search.nodes
                leaves += search.leaves
                hits += search.hits
                depth = max(depth, search.depth)
                fields = [*frame.display(), len(witnesses), search.nodes,
                          search.leaves, search.hits, search.depth]
                rows.append('\t'.join(map(str, fields)))
            total += visits
            print(family, n, pairs, len({f.z for f in frames}), len(frames),
                  visits, leaves, hits, depth, flush=True)
    print(f'Excluded all {len(rows)} frames in {total} visits.')
    return rows


def compare(rows, orders, plain):
    lines = TABLE.read_text(encoding='utf8').splitlines()
    if lines[0] != HEADER:
        raise ValueError('Unexpected header')
    reference = [s for s in lines[1:] if int(s.split('\t')[1]) in orders]
    if plain:
        # The unfiltered searches take different paths. Only the input fields
        # and multiplicity of the frame witnesses should agree in this case.
        rows, reference = ([s.split('\t')[:8] for s in table]
                           for table in (rows, reference))
    if rows != reference:
        raise ValueError('The generated records differ from frames.tsv')
    print('Frame records agree with frames.tsv.')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    size = parser.add_mutually_exclusive_group()
    size.add_argument('--through-40', action='store_true', help='check all even orders up to 40')
    size.add_argument('--order', type=int, choices=FULL, help='check just this even order')
    parser.add_argument('--plain', action='store_true',
                        help='disable the wall prefix filter and reuse of failed states')
    table = parser.add_mutually_exclusive_group()
    table.add_argument('--no-table', action='store_true', help='do not read or write frames.tsv')
    table.add_argument('--write', action='store_true', help='replace frames.tsv after a full run')
    args = parser.parse_args()
    if args.write and (not args.through_40 or args.plain):
        parser.error('--write requires --through-40 without --plain')
    orders = FULL if args.through_40 else (args.order,) if args.order else FOUR
    controls(args.plain)
    rows = check(orders, args.plain)
    if args.write:
        with TABLE.open('w', encoding='utf8', newline='\n') as output:
            output.write('\n'.join([HEADER, *rows])+'\n')
    elif not args.no_table:
        compare(rows, orders, args.plain)


if __name__ == '__main__':
    main()
