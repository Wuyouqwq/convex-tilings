# Dyadic areas in a nonrectangular parallelogram

**[Read the theorem and proof outline](00-theorem.md)** · [Programs and commands](../../Code/Dyadic-Areas/README.md) · [All papers](../README.md)

For a tiling by similar convex pieces other than parallelograms, let $p_i$ be the fractions of the total area. For every additive valuation above two with $\nu(2)=1$,

$$
-\min_i\nu(p_i)\ge1.
$$

The constant is sharp for each tile count $N\ge2$. With rational shares this forces an even denominator somewhere. The [last chapter](06-degree.md) gives a stronger uniform statement about polynomials with integer coefficients.

## How the proof fits together

The digits in an angle sequence give successive interior angles in units of $\pi/8$, up to cyclic shifts and reversal. The word *seven* refers to the angle $7\pi/8$ in a quadrilateral.

| Step | What it proves | Finite arithmetic |
| --- | --- | --- |
| [1. Reduction](01-angle-reduction.md) | Only $24756$, $1465$ and $2374$ survive under the contrary assumption. | [Integer slices](../../Code/Dyadic-Areas/angles.py) |
| [2. Pentagon](02-pentagons.md) | The order $24756$ cannot tile **any** parallelogram, even a rectangle. | Geometric argument |
| [3. Common quadrilateral argument](03-quadrilaterals.md) | One parameter controls both surviving orders and their real images. | Algebraic argument |
| [4. Acute case](04-acute.md) | The required paths for $1465$ cannot start and continue. | [Local checks](07-acute-checks.md) |
| [5. Seven case](05-seven.md) | The forced length relation for $2374$ leaves no admissible minimal polynomial. | [Finite checks](08-seven-checks.md) |
| [6. Degree](06-degree.md) | The least uniform degree for the target $2^{-n}$ is $n+O_N(1)$. | Commutative algebra and a sharp example |

The last two geometric branches use the strict inequality $\Delta<1$. The existence of tilings outside that range is a separate problem.

## Alternative arguments

[Appendix A](A-hand-angle-reduction.md) replaces the integer slice enumeration in §4 of Chapter 1. [Appendix B](B-hand-acute-lemmas.md) proves three local lemmas for the acute case by hand. The other finite checks remain part of the proof.

For two exact degree laws on individual ten-tile lists, see [One quadrilateral, two frames](../../Proofs/Area-Refinements/Area-Contrasts.md).
