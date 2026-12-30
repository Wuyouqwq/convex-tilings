# Verification of the odd-order polygon calculations

**You Wu** · [Paper](../../Paper/One-Regular-Polygon/odd-orders.md) · [Code index](../README.md) · [Several regular pentagons](../../Paper/One-Regular-Polygon/odd-several.md)

The full run regenerates all cyclic angle orders from the vertex equations for **every odd polygon order $n\ge5$ at once**. It checks the resulting table, performs the single-polygon algebra, and then runs the independent several-pentagon calculation. No upper limit on $n$, tile counts or denominators is supplied.

## Run from this directory

Use Python 3.10 or later with its standard library and a GNU C++20 compiler named `g++` on the search path, with support for signed `__int128`. On systems where the Python executable is called `python3`, substitute that name. Run

~~~sh
python -B -E -S -X utf8 check.py
~~~

The driver invokes `g++ -std=c++20 -O3 -ftrapv` for each of `-DDIMENSION=3`, `4` and `5`, retaining assertions and checked narrowing to signed 64-bit storage. Intermediate products in the rational row operations use signed 128-bit integers. Compilation and the raw candidate files use a temporary directory which is removed on exit. The source and table are read only. No Python packages, downloads or external data files are needed. Do not use Python optimization flags or define `NDEBUG`.

For a partial check choose one of the following modes.

| Command | Coverage | C++ required |
|---|---|---|
| `python -B -E -S -X utf8 check.py --angles-only` | Rebuild the full table and compare all 86 rows | Yes |
| `python -B -E -S -X utf8 check.py --from-table` | Check the single-polygon certificates assuming the supplied orders | No |
| `python -B -E -S -X utf8 check.py --many-only` | Generate the separate 38 triples for several pentagons and check their area and side ranks | No |

Successful completion returns status zero. The table-only mode does not establish exhaustiveness. The full run and the three individual modes were tested with GNU C++ 16.1 and Python 3.13.14.

## Angle input and output

The only search inputs in [orders.cpp](orders.cpp) are the number of tile angles $k$, the lower bound five for the polygon order, the closed angle inequalities, the angle sum, and the five vertex types of [§1](../../Paper/One-Regular-Polygon/odd-orders.md). It enumerates distinct reduced affine row spaces with variables $(v_1,\ldots,v_k,t)$, where angles are in turns and $t=1/n$. It prints per-rank statistics on standard error and writes one candidate per line on standard output. Each line has the following format.

~~~text
n rank  [rank blocks of k coefficients and a right side] | [blocks of type and k incidence counts]
~~~

Here `rank` omits the separated equation fixing $t$. The integer row types are 0 through 4 in the order of the table in §1.2. The driver sends these rows directly to [angles.py](angles.py), which checks balance and the endpoint inequalities. A surviving positive-dimensional family would fail an assertion. The file [orders.tsv](orders.tsv) is compared **after** generation and contains one order per row. The columns give the tile side count $k$, regular polygon order $n$, least angle denominator $d$ in turns and cyclic numerators. Cyclic shifts and reversal have been identified.

| $k$ | Row spaces | Candidates | After balance | Orders | Multiplicities by $n$ |
|---:|---:|---:|---:|---:|---|
| 3 | 10,434 | 87 | 37 | 37 | $5\mapsto12,\ 7\mapsto8,\ 9\mapsto6,\ 11\mapsto2,\ 13\mapsto2,\ 15\mapsto4,\ 21,25,35\mapsto1$ each |
| 4 | 39,296 | 432 | 93 | 31 | $5\mapsto15,\ 7\mapsto9,\ 9\mapsto6,\ 13\mapsto1$ |
| 5 | 398,283 | 1,549 | 72 | 18 | $5\mapsto8,\ 7\mapsto6,\ 9\mapsto4$ |

The driver checks every row-space total, the next three counts, and exact equality of all 86 generated rows with the supplied table.

## Single-polygon certificates

* [areas.py](areas.py) builds cyclotomic polynomials by exact division and checks the eleven rational-linear functionals in [§5.2](../../Paper/One-Regular-Polygon/odd-large.md). Their ranks in table order are $9,10,12,8,8,8,8,11,11,12,12$. The test includes the exceptional restriction $y=-x$ in the $(3,7,20)$ row.
* [check.py](check.py) checks that the 37 triangle rows are scalene and identifies six quadrilateral orders whose denominators have 2-part eight. [quad.py](quad.py) checks the 25 remaining orders in [§3](../../Paper/One-Regular-Polygon/odd-lengths.md). There are three singular matrices, three alternating orders and nineteen other nonsingular orders. It checks the two inverse columns, the area identities and ranks, and the six possibilities with nonobtuse endpoint pairs in both axis classes.
* [arms.py](arms.py) checks the pentagon vertex sums, residue scores and root orders of [§4](../../Paper/One-Regular-Polygon/odd-pentagon-tiles.md). The groups have sizes six outside the smaller field, eight inside for orders five and seven, and four for the nonagon.

The geometric and field arguments using these data are in the paper. The successful single-polygon calculation ends with `All single-polygon certificate checks passed.`

## Independent many-pentagon calculation

[many.py](many.py) starts from the seven vertex types for several pentagons and a common triangle type. It imports only elementary polynomial and rational-rank operations from [areas.py](areas.py). It does not read the single-polygon angle table. It enumerates 166 normalized first-stage candidates and 2,094 positive intersections, excludes free families by the incidence test and retains 38 triples. The program prints their angles in degrees as integers or reduced fractions. For nine rows it verifies the area obstruction by exact elimination and a separate row-span check. For ten rows it additionally checks that the three triangle sides are rationally independent.

The expected final line is `Verified 166 2094 38`. The [appendix](../../Paper/One-Regular-Polygon/odd-several.md) proves the frame arguments and the four-involution lemma. The program neither searches for actual placements nor imposes a bound on their number.

**Result entries.** [T250162–T250163](../../Results/Topics/G0095.md#t250162), [T250168](../../Results/Topics/G0095.md#t250168), [D250081–D250088](../../Results/Topics/G0095.md#d250081).
