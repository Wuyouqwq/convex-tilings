# Exact checks for fivefold and ninefold closure

[Main paper](../../Proofs/Polygon-Constraints/Five-and-Nine.md) · [Two squares](../../Proofs/Polygon-Constraints/Five-Nine-Constructions.md) · [Lower bound](../../Proofs/Polygon-Constraints/Five-Nine-Lower-Bound.md) · [Other frequencies](../../Proofs/Polygon-Constraints/Five-Nine-Other-Frequencies.md) · [Angular separation](../../Proofs/Polygon-Constraints/Five-Nine-Separation.md)

All four programs use only the Python standard library. Run the following from this directory with Python 3.8 or later. The programs use assertions and refuse optimized mode. The commands below do not write files.

~~~sh
python -B thirteen.py
python -B signs.py
python -B spectra.py
python -B figures.py
~~~

The checks were run with Python 3.13.14. A failed assertion or exception is a failed check. The first three programs use exact arithmetic throughout. Only the last program uses numerical coordinates.

## The isolated root

[thirteen.py](thirteen.py) builds the six chain rows from the signed steps, then constructs the Jacobian of the first five complex equations at both frequencies together with the frame equation. The 12 values of $t$ and nine free values of $p$ are rational at the box center. The other three signed parameters $p_5,p_6,p_8$ are fixed. The calculation inverts the $21\times21$ Jacobian by rational elimination, with no numerical root finder.

The run verifies

* maximum residual less than $10^{-13}$ and maximum absolute row sum of the inverse less than $33$,
* a self-map of the radius-$10^{-11}$ box with contraction constant below $0.001$ using the derivative estimates in the paper,
* all six displacement enclosures and all required strict angular comparisons, with outer faces of $6,6,6,5,7,6$ sides.

The contraction proof gives one exact tiling. This program does not enumerate combinatorial types or exclude any smaller count.

## Sign tables

[signs.py](signs.py) uses one hundred angular units per turn. The comparison with the continuous problem and the treatment of endpoints are in the [lower-bound proof](../../Proofs/Polygon-Constraints/Five-Nine-Lower-Bound.md). The three-step lists of pairs of total turn in units of $36^\circ$ and final interval are

~~~text
0  [(7, 1)]
1  [(3, 0), (7, 2)]
2  [(6, 0), (7, 3)]
3  [(4, 0), (6, 1), (7, 4)]
4  [(2, 0), (3, 3), (4, 1), (6, 2)]
~~~

The four-step calculation retains 63 of 5,636 low-to-low tuples and 26 of 7,956 low-to-high tuples. It checks all the inequalities used on these survivors. The tests are necessary conditions only.

The same program evaluates the signed minors of four sets of five integer columns and checks the dependence relations. The following prefix lengths are covered.

~~~text
01235  +++++  [0, 6, 7, 8, 9]
01238  ----+  [4, 5, 6, 7, 8]
01469  ++---  [2, 3, 4]
23479  -----  [0, 1, 2]
~~~

These columns certify the limitation of a scalar projection in the [angular separation problem](../../Proofs/Polygon-Constraints/Five-Nine-Separation.md). They do not give a geometric tiling.

## Odd spectra

[spectra.py](spectra.py) forms cyclotomic polynomials by monic integer division and reduces integer polynomials at primitive roots of orders 120 and 80. Multiplying a direction angle preserves the coefficients encoding its length. In particular those coefficients are never subjected to the same substitution as the direction. This matters even for multipliers that are units modulo the period.

In the 21-piece case the script checks all six transformed displacements, scaled by four to remove denominators. In the 37-piece case it uses eight times the half-displacement of the side chain, which determines the corner chain by cancellation. The elementary derivations in the [spectrum proof](../../Proofs/Polygon-Constraints/Five-Nine-Other-Frequencies.md) justify these tests. The exact output is

~~~text
21 pieces, residues modulo 120 [1, 5, 9, 111, 115, 119]
37 pieces, residues modulo 80 [1, 5, 9, 71, 75, 79]
~~~

## Reconstructing the figures

[figures.py](figures.py) builds polygons from the step formulas, using the rational center for the drawing of the 13-piece example. It checks convexity, frame containment, total area, pairwise separation, matching of whole edges, edge moments, and the correspondence of the two ninefold images with their originals. These are floating-point checks of the illustrations. The mathematical proof of coverage uses signed boundary cancellation and winding numbers.

| Drawing | Vertices | Pairs checked |
|---|---:|---:|
| 13 | 27 | 78 |
| 21 | 38 | 210 |
| 21 after redirection | 38 | 210 |
| 37 | 60 | 666 |
| 37 after redirection | 60 | 666 |

To regenerate and replace the two published SVG figures, run

~~~sh
python -B figures.py --write ../../Proofs/Polygon-Constraints
~~~

An existing directory of your choice may be supplied instead. The output names are `Five-Nine-Squares.svg` and `Five-Nine-Reversals.svg`.
