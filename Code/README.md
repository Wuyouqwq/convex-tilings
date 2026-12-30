# Computations and constructions

**You Wu** · [Papers](../Paper/README.md) · [Scope and corrections](../Guide/Scope-and-corrections.md)

The programs use the Python standard library. Each directory gives the commands to run from that directory and identifies the corresponding mathematical argument. Keep assertions enabled.

## Finite calculations

| Question | Reproduction guide | What is checked |
| --- | --- | --- |
| Why does a uniform polynomial require degree 2888 for five areas? | [Contact graphs and reciprocal coefficients](Area-Polynomials/README.md) | The finite contact reduction and two inversions in a finite ring, including the longer sequences for reciprocal powers of two. |
| How many square tilings avoid both through seams and crossings? | [Straight bars](Square-Tilings/README.md) | Enumeration at 27 and 75 pieces and orbit sizes under all eight symmetries. |
| Can a fair tiling of the plane have just one exception? | [Four finite patches](Fair-Tilings/README.md) | Rational interval certificates for a central configuration and three exterior placements. The passage to the plane is analytic. |
| Can the dyadic bound fail? | [Original calculations](Dyadic-Areas/README.md) | Angle sequences and the remaining arithmetic tests in the acute and seven cases. |
| Can the last two sets of calculations be shortened? | [Reduced calculations](Dyadic-Areas/Reductions/README.md) | Endpoint, neighbor and product conditions for the acute case and 24 final candidates for the seven case. These programs share arithmetic routines with the original calculations. |
| Which quadrilaterals without parallel sides tile a parallelogram? | [Oblique frames](Oblique-Frames/README.md) | Angle rows, 401 noncyclic pairs, 323 cells in continuous parameter space, endpoint checks and control cases. |

The [hand proof of the dyadic bound](../Paper/Dyadic-Areas/Hand/README.md) is self-contained with respect to these programs. In the [quadrilateral classification](../Paper/Odd-Congruent-Tilings/oblique-frames.md), the geometric arguments establish why the finite tests suffice. Rerunning a program verifies its output on the specified inputs. A shared geometric routine can affect more than one check.

## Examples you can draw

| Construction | What the program does |
| --- | --- |
| [Square tilings](Square-Tilings/README.md) | Reconstructs a square from 27 centers, compares distance multisets and tests the 135-piece examples for smaller squares. |
| [Equilateral holes and Pell equality cases](Constructive-Tilings/README.md) | Checks coordinates in quadratic fields and generates drawings of the nine- and 21-piece constructions, an eleven-piece example and equality at 17. |
| [Other examples](Examples/README.md) | Checks Reid's rectangle and the seven equal-area trapezoids exactly, checks the four- and six-piece hexagon completions and draws the five-piece example for the fifth moment. The fifth-moment drawing uses numerical coordinates. The [blue triangles](Examples/blue_triangles.py) are checked numerically and [the seven five-tile completions](Examples/hexagon_counts.py) by rational arithmetic. |

The drawing scripts regenerate files in [Figures](../Figures/). The programs do not require network access.
