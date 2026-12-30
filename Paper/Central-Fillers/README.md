# Odd tilings with centrally symmetric fillers

**You Wu**

Let a rectangle contain an odd number of congruent convex pieces, called the *targets*. Fill all the remaining space with centrally symmetric convex pieces, called *fillers*. One arbitrary filler preserves [rectangular rigidity](../Odd-Area/One-Filler.md). What happens with several?

Even parallelograms suffice to change the answer. There are square tilings with an odd number of congruent convex pentagons and only parallelograms as fillers. Yet the possible angles of the targets impose a sharp obstruction, and a lower bound on the angles of the fillers restores rigidity with no restriction on the target angles.

## Conventions

All tilings are finite. The pieces are compact, have nonempty interiors, have disjoint interiors in pairs and cover the whole frame. Reflections, T-junctions, partial side contacts and contacts at single points are allowed. Unless stated otherwise fillers may touch one another and the frame. They may have different shapes, sizes and orientations. Their number can be zero. Only the targets are counted for oddness.

The pieces are polygons. Two different pieces meet in at most a line, since three noncollinear points of contact would give them a triangle in common. Every point of a piece boundary inside the frame belongs to another piece by finiteness and closedness. The finitely many contact lines and four wall lines thus cover each piece boundary. A *side* means a whole side after merging consecutive collinear segments. We subdivide sides at all junctions when summing contributions. A *corner* of a piece is a genuine corner, with interior angle strictly less than a straight angle.

Call a tiling **rigid** if every piece is a rectangle with sides parallel to the frame. This use of the word places no restriction on the lengths of the sides or on continuous motions of the seams.

## Theorems

**Theorem A. The angle grid.** Let $q$ be a positive integer. Restrict every target angle to be an integer multiple of $90^\circ/q$. Leave the filler angles unrestricted. Every such tiling is rigid if and only if the odd part of $q$ is at most seven.

Thus among odd $q$ the first failure occurs at $q=9$, with a grid of $10^\circ$. The same threshold holds if one asks for a square frame and allows only parallelogram fillers. The prototile may vary with $q$.

**Theorem B. The least denominator.** Fix the correspondence of target corners by choosing a congruence from the prototile onto each target. Measure exterior turns in right angles. Keep the sums of the turns around each piece and at each junction. Identify corresponding target turns. On each filler identify opposite turns and require each half of the cyclic list to have sum two. In these linear equations we impose no positivity condition. Write $d$ for the least common denominator of a rational solution, minimized over all solutions.

As the tiling and fixed correspondences vary, the possible values of $d$ are exactly

$$
\{1\}\ \cup\ \{2^s n:s\in\mathbb Z_{\ge 0},\ n\ge9\text{ odd}\}.
$$

The value one occurs precisely for rigid tilings. Every other value occurs in a square with congruent convex pentagons as targets and parallelograms as fillers. Five is the minimum number of sides of a target in a nonrigid example. With direct congruences only, heptagons suffice for every value greater than one.

**Fixed prototile for odd denominators.** For each odd $q\ge9$ one can choose a single reflection-symmetric pentagon so that every sufficiently large odd number of copies, using only rotations and translations, admits a square tiling with parallelogram fillers and least denominator exactly $q$.

**Theorem C. Large filler angles.** Allow arbitrary rectangular fillers in any orientation. For every other filler require central symmetry and all interior angles at least $120^\circ$. Then the tiling is rigid.

In particular, any number of centrally symmetric equiangular polygons can be allowed together, with independent side counts and arbitrary lengths of the opposite pairs. A genuine equiangular $2k$-gon has interior angles $180^\circ-180^\circ/k$. It is a rectangle for $k=2$, and the angle bound applies for $k\ge3$. The presence of even one such polygon with more than four sides therefore makes the tiling impossible.

**Theorem D. Separated holes.** Allow at most six centrally symmetric convex fillers of arbitrary angles. Suppose that each has positive distance from the frame boundary and that any two have positive distance from one another. Then the tiling is rigid.

**Theorem E. Two interior holes.** With exactly two centrally symmetric convex fillers at positive distance from the frame boundary, rigidity persists even if they meet at a point or along a segment.

In D and E one can remove the fillers and view them as holes in the rectangle. The positive distance from the frame is used to ensure that all wall segments come from the congruent targets.

**Theorem F. Two fillers in a square.** In a square, two centrally symmetric convex fillers may meet one another and the boundary. The targets may even be similar with positive integer linear scales of odd sum. Every piece is a rectangle parallel to the frame.

For a $W\times H$ rectangle with $W\ge H$, the conclusion of F holds if the two fillers admit a weak separating line with normal $(\nu_x,\nu_y)$ satisfying $3|\nu_y|\le4|\nu_x|$, where the first coordinate is along the longer side. Either choice of axes is available in a square.

## Proofs

1. [Directions, the least denominator and two sweeps](denominators.md) proves the obstruction in A and B and the lower bound of five sides. The sweeps may start with different targets.
2. [Constructing every denominator in a square](construction.md) proves sharpness. For $q=2^s n$ with $n$ odd and at least nine, the middle of the construction uses $n$ targets. The two outer regions each use the same further number of targets. [One symmetric pentagon for all sufficiently large odd counts](fixed-pentagon.md) modifies the construction for a fixed prototile.
3. [A sweep for the angle bound](scan.md) proves C. The sweep keeps track of the lengths and the order of the segments separating the pieces already visited from the other pieces.
4. [Centrally symmetric holes inside a rectangle](holes.md) proves the common reductions for D and E. For D we exclude [hexagons](hexagonal-targets.md), then pentagons with [two consecutive runs](pentagon-classes.md) or [alternating classes](alternating.md). The proof ends with [a rank bound and the last two cases](area-rank.md).
5. [Two interior holes that may meet](touching.md) gives the argument for E, using the pentagon reductions, winding numbers and the integer case of B.
6. [Positive winding](contact-winding.md) and [a sharp perimeter estimate](contact-perimeters.md) prove F. This proof allows boundary contact and needs no classification of pentagonal targets.

For the different hypothesis of rotational symmetry of even order at least four, see [Odd area and rotational symmetry](../Odd-Area/README.md). The results there also allow unequal scales under an area hypothesis. The sweeps for Theorem C use congruence in comparisons of individual side lengths.
