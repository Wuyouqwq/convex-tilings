"""Recompute all odd orders or inspect the certificates on the included table."""
import argparse
import os
import re
import subprocess
import sys
from collections import Counter
from itertools import accumulate
from pathlib import Path
from tempfile import TemporaryDirectory

if not __debug__:
    raise SystemExit("Run with assertions enabled. Do not use -O or -OO.")
sys.dont_write_bytecode = True

import angles
import areas
import arms
import quad

ROOT = Path(__file__).resolve().parent
EXPECTED = {3: 10434, 4: 39296, 5: 398283}


def reference():
    """The table is compared after generation. It is never a search bound."""
    rows = {k: [] for k in EXPECTED}
    with (ROOT / "orders.tsv").open(encoding="utf-8") as stream:
        assert next(stream).split() == ["k", "n", "d", "cyclic_indices"]
        for line in stream:
            k, n, d, angles_csv = line.split()
            t = tuple(map(int, angles_csv.split(",")))
            assert len(t) == int(k) and angles.canonical(t) == t
            rows[int(k)].append((int(n), int(d), t))
    assert [len(rows[k]) for k in EXPECTED] == [37, 31, 18]
    return rows


def generate(k, folder):
    exe = folder / (f"orders{k}" + (".exe" if os.name == "nt" else ""))
    data = folder / f"k{k}.dat"
    print(f"Compiling and enumerating k={k}", flush=True)
    subprocess.run(["g++", "-std=c++20", "-O3", "-ftrapv", f"-DDIMENSION={k}",
                    str(ROOT / "orders.cpp"), "-o", str(exe)], check=True)
    with data.open("wb") as dst:
        result = subprocess.run([str(exe)], stdout=dst, stderr=subprocess.PIPE,
                                text=True, check=True)
    print(result.stderr, end="")
    spaces = [int(x) for x in re.findall(r"spaces=(\d+)", result.stderr)]
    assert len(spaces) == k + 1 and sum(spaces) == EXPECTED[k]
    return angles.screen(k, data)


def verify(tables):
    tri, quadrilaterals, pent = (tables[k] for k in EXPECTED)
    for n, d, t in tri:
        assert len(set(t)) == 3 and (d & -d) in (4, 8)
    assert {(n, d, *t) for n, d, t in tri if n >= 11} == set(areas.TABLE)
    areas.run()

    two_classes, four_classes = [], []
    for n, d, t in quadrilaterals:
        w = d & -d
        if w == 4:
            two_classes.append((n, d, t))
            continue
        assert w == 8
        counts = Counter(x % 4 for x in accumulate([0] + [d // 2 - i for i in t[:-1]]))
        assert sorted(counts.values()) == [1, 1, 2]
        j, = [x for x in counts if counts[x] == 2]
        assert counts[(j + 2) % 4] == 1
        four_classes.append((n, d, t))
    assert len(four_classes) == 6
    assert [(n, d, t) for n, d, t in quadrilaterals if n >= 11] == [(13, 52, (6, 13, 10, 23))]
    quad.run(two_classes)
    arms.run(pent)
    print("All single-polygon certificate checks passed.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    modes = parser.add_mutually_exclusive_group()
    modes.add_argument("--angles-only", action="store_true",
                       help="regenerate the order table and stop after the exact comparison")
    modes.add_argument("--from-table", action="store_true",
                       help="skip enumeration and check single-polygon certificates only")
    modes.add_argument("--many-only", action="store_true",
                       help="run the independent many-pentagon appendix only")
    args = parser.parse_args()
    if args.from_table:
        print("Using the included table. The angle enumeration is skipped.")
        verify(reference())
        return
    if not args.many_only:
        with TemporaryDirectory(prefix="regular-polygon-") as tmp:
            generated = {k: generate(k, Path(tmp)) for k in EXPECTED}
        assert generated == reference()
        print("All 86 orders agree with orders.tsv.")
        if args.angles_only:
            return
        verify(generated)
    import many
    many.run()


if __name__ == "__main__":
    main()
