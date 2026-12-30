# Convex tilings

**You Wu**

Start with a rectangle cut into an odd number of congruent convex pieces. Which shapes can occur? Now allow the copies to have different sizes. How close can their areas be, and what arithmetic constraints survive? The papers below address these questions with different hypotheses. Each can be read independently.

Throughout, tiles cover the frame and have disjoint interiors. Reflections, partial edge contacts and T-junctions are allowed. Write $N$ for the number of tiles and $p_i$ for the area of tile $i$ divided by the frame area.

## Papers and companion chapters

1. [Odd congruent tilings and the prototile space of the square](Odd-Congruent-Tilings/README.md). Start with a short proof for a rectangle, or read the [parallelogram argument](Odd-Congruent-Tilings/parallelograms.md). Further chapters treat [Reid's tile](Odd-Congruent-Tilings/reid.md), the [closure over all orders](Odd-Congruent-Tilings/closure.md) and [oblique frames](Odd-Congruent-Tilings/oblique-frames.md).
2. [Area gaps](Area-Gaps/README.md). The general lower bound, nearly equal constructions, [fixed shapes](Area-Gaps/refinements.md), [equality and the Pell equation](Area-Gaps/pell.md), and [two prescribed areas](Area-Gaps/two-sizes.md).
3. [Dyadic areas](Dyadic-Areas/README.md). A [proof by hand](Dyadic-Areas/Hand/README.md), a [computer-assisted proof](Dyadic-Areas/00-theorem.md), [shorter finite checks](Dyadic-Areas/reductions.md) and the [different bounds for rectangles](Dyadic-Areas/rectangular-frames.md).
4. [Odd area and rotational symmetry](Odd-Area/README.md). How to allow unrelated fillers and why a [pentagon cut from a hexagon](Odd-Area/triple-angle.md) works.
5. [What can be recovered from an odd tiling of a square?](Odd-Squares/README.md) Grid orders, square turns, reconstruction from centers and a pair of tilings with identical distance lists.
6. [How reflections change the area gap in a rectangle](Filled-Area-Gaps/README.md). An inverse square becomes an inverse fourth power. See also the [law for actual directions](Filled-Area-Gaps/01-directions.md) and [two commensurable scales](Filled-Area-Gaps/03-two-scales.md).
7. [Odd tilings with centrally symmetric fillers](Central-Fillers/README.md). The sharp angle grid, the first counterexamples, a $120^\circ$ sufficient condition and [up to six separated interior holes](Central-Fillers/holes.md).
8. [Integer polynomials in the areas of similar tiles](Area-Polynomials/README.md). The cost of choosing one formula for every tiling. Compare [individual lists](Area-Polynomials/02-degrees.md), [uniform degrees](Area-Polynomials/09-uniform.md) and [four targets by hand](Area-Polynomials/10-four-by-hand.md).
9. [How many pairs of congruent rectangles can be merged?](Rectangle-Pairing/README.md) Positive density away from the domino ratio and matching bounds in the exceptional case.
10. [One regular polygon in a tiling of a rectangle](One-Regular-Polygon/README.md). Which regular polygon can share the frame with an odd number of congruent convex pieces? Includes the angle computations, the large-order exclusion and bounds with extra rectangles.

## Three basic theorems

| Start here | Frame and tiles | Main conclusion |
|---|---|---|
| [Odd congruent tilings](Odd-Congruent-Tilings/README.md) | Rectangle, congruent convex tiles | For odd $N$, every tile is a rectangle parallel to the frame. The paper also describes the continuous families of prototiles of a square at every fixed order. |
| [Area gaps](Area-Gaps/00-theorem.md) | Any parallelogram, similar convex tiles other than parallelograms | For odd $N\ge3$, the largest area divided by the smallest is at least $1+4/(N-1)^2$. Equality occurs only for three isosceles right triangles with shares $1/2,1/4,1/4$. |
| [Dyadic areas](Dyadic-Areas/00-theorem.md) | Nonrectangular parallelogram, similar convex tiles other than parallelograms | For every valuation $\nu$ of the area field above two with $\nu(2)=1$, some share satisfies $\nu(p_i)\le-1$. This is sharp for every $N\ge2$. |

**How the conclusions fit together.** Similar tiles of equal area are congruent. For equal shares $p_i=1/N$, the dyadic bound forces $N$ even in its range of frames. For rectangles, the odd rigidity theorem gives the shape and orientation of every surviving tile. The area gap quantifies the cost of departing from equal areas in both frame classes. Parallel strips explain why the last two papers exclude parallelogram tiles.

There are two distinct meanings of half the area. [Area gaps](Area-Gaps/00-theorem.md) proves $1/2\in\mathbb Z[p_1,\ldots,p_N]$ for every count under its shape hypothesis. A subset of whole tiles summing to $1/2$ is a stronger condition. For $N=2m+1$ such a subset already forces the ratio to be at least $1+1/m$. The [dyadic degree theorem](Dyadic-Areas/06-degree.md) gives a single integer polynomial for all admissible lists of a given length in the nonrectangular setting.

## Detailed route through the proofs

### 1. Congruence and the space of tile shapes

Read [the two proofs of odd rigidity](Odd-Congruent-Tilings/odd-rigidity.md) for the odd case alone. Neither requires the subsequent classification.

For the shape space, start with [the square at fixed order](Odd-Congruent-Tilings/square-space.md). Write $N=2^eM$ with $M$ odd. The unordered factor pairs of $M$ count all points when $e=0$ and all arc components when $e>0$, with finitely many isolated types in the latter case. A point records the shape of one tile up to congruence. A particular layout can remain isolated while its tile shape varies in other layouts.

Follow the classification through [straight seams](Odd-Congruent-Tilings/seams.md), [quadrilaterals](Odd-Congruent-Tilings/quadrilaterals.md) and [pentagons](Odd-Congruent-Tilings/pentagons.md), then [right trapezoids](Odd-Congruent-Tilings/trapezoids.md) and [opposite right angles](Odd-Congruent-Tilings/opposite-angles.md). The [twelve-copy conclusion](Odd-Congruent-Tilings/README.md#twelve-copies-for-a-variable-rectangle) permits the outer rectangle to depend on the shape. It does not prescribe a square.

### 2. Real area ratios and constructions

For the lower bound, begin with [boundary identities](Area-Gaps/01-boundary.md) and [the angular reduction](Area-Gaps/02-angles.md). They lead to separate estimates for [triangles](Area-Gaps/03-triangles.md), [eight directions](Area-Gaps/04-eight-directions.md), [sixteen directions](Area-Gaps/05-sixteen-directions.md) and [exceptional pentagons](Area-Gaps/06-pentagons.md). The [equality argument](Area-Gaps/07-equality.md) decides when the limiting algebraic pattern can occur in an actual tiling.

For the upper examples, go directly to [the long seam](Area-Gaps/08-diameter.md), [mirrored staircases](Area-Gaps/09-staircases.md) and [integer parameters](Area-Gaps/10-parameters.md). Along odd subsequences in both frame classes, two sizes of right triangle suffice for $N(R-1)\to0$, where $R$ is the extreme area ratio. The frames become thin and the triangle may vary. The optimal asymptotic order remains open.

### 3. Valuations and the remaining angle sequences

For the noncomputational route, start with the [five chapters and ten appendices of the hand proof](Dyadic-Areas/Hand/README.md). For the computational route, start with [the main theorem and valuation extension](Dyadic-Areas/00-theorem.md). Assuming the bound fails, [the angle reduction](Dyadic-Areas/01-angle-reduction.md) leaves three cyclic angle sequences, written in units of $\pi/8$.

- [The pentagon](Dyadic-Areas/02-pentagons.md) is excluded geometrically, even for a rectangular frame.
- [The common quadrilateral argument](Dyadic-Areas/03-quadrilaterals.md) supplies the restrictions used in both remaining branches. Read [the acute case](Dyadic-Areas/04-acute.md) with its [local checks](Dyadic-Areas/07-acute-checks.md), and [the seven case](Dyadic-Areas/05-seven.md) with its [finite checks](Dyadic-Areas/08-seven-checks.md). These branches rule out violations of the bound. They leave open whether the shapes can tile at other valuation levels.

The [verification programs](../Code/Dyadic-Areas/README.md) accompany the exact finite parts. Alternative hand arguments cover [parts of the angle reduction](Dyadic-Areas/A-hand-angle-reduction.md) and [three local lemmas](Dyadic-Areas/B-hand-acute-lemmas.md). After the main bound, [the polynomial consequence](Dyadic-Areas/06-degree.md) proves that the least uniform degree for the target $2^{-n}$ is $n+O_N(1)$.
