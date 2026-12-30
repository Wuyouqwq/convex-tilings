# Computations and constructions

**You Wu** · [Papers](../Paper/README.md) · [Scope and corrections](../Guide/Scope-and-corrections.md)

The programs use the Python standard library. Each directory gives the commands to run from that directory and identifies the corresponding mathematical argument. Keep assertions enabled.

## Two classification calculations

| Question | Reproduction guide | What is checked |
| --- | --- | --- |
| Can the dyadic bound fail? | [Original calculations](Dyadic-Areas/README.md) | Angle sequences and the remaining arithmetic tests in the acute and seven cases. |
| Can the last two sets of calculations be shortened? | [Reduced calculations](Dyadic-Areas/Reductions/README.md) | Endpoint, neighbor and product conditions for the acute case and 24 final candidates for the seven case. These programs share arithmetic routines with the original calculations. |
| Which quadrilaterals without parallel sides tile a parallelogram? | [Oblique frames](Oblique-Frames/README.md) | Angle rows, 401 noncyclic pairs, 323 cells in continuous parameter space, endpoint checks and control cases. |

The [hand proof of the dyadic bound](../Paper/Dyadic-Areas/Hand/README.md) is self-contained with respect to these programs. In the [quadrilateral classification](../Paper/Odd-Congruent-Tilings/oblique-frames.md), the geometric arguments establish why the finite tests suffice. Rerunning a program verifies its output on the specified inputs. A shared geometric routine can affect more than one check.

## Examples you can draw

| Construction | What the program does |
| --- | --- |
| [Square tilings](Square-Tilings/README.md) | Reconstructs a square from 27 centers, compares distance multisets and tests the 135-piece examples for smaller squares. |
| [Equilateral holes and Pell equality cases](Constructive-Tilings/README.md) | Checks coordinates in quadratic fields and generates drawings of the nine- and 21-piece constructions, an eleven-piece example and equality at 17. |
| [Other examples](Examples/README.md) | Checks Reid's rectangle and the seven equal-area trapezoids exactly, checks the four- and six-piece hexagon completions and draws the five-piece example for the fifth moment. The latter drawing uses numerical coordinates. |

The drawing scripts regenerate files in [Figures](../Figures/). The programs do not require network access.
