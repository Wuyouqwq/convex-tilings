# Prototile spaces, continuous choices and isolated shapes

A prototile records one tile up to congruence. An actual tiling records the positions of all its tiles in the frame. A labelled tiling also remembers which tile is which. These distinctions change the answers even in a square with six tiles.

All tilings here use finitely many congruent compact convex tiles with disjoint interiors. Reflections, T-junctions and partial edge contacts are allowed. Positions related by a frame symmetry remain distinct unless a quotient is specified. For limits across different counts each tile is scaled to diameter one. The [main paper](../../Paper/Odd-Congruent-Tilings/) supplies the fixed-square classification, the polygon restrictions and the variable-rectangle shape list.

## From shapes to actual tilings

1. [Continuous sections](Continuous-Sections.md) reduces lifting a whole chain of shapes to a single rectangle test. Six tiles give the first local obstruction. Twelve give the first failure with a section near every point.
2. [The tiling graph and labels](Labelled-Motions.md) computes the cycle rank and proves that permanent seams determine the loop permutation group. An explicit outward and return trip realizes all permutations within each prescribed large cell.
3. [Twice a prime](Twice-a-Prime.md) studies an entire layer by looking at one prescribed corner. It recovers the strip tilings, the sixteen exceptions at six pieces and the labelled graph. [The dimension reduction](Prime-Dimensions.md) uses [two trapezoid criteria](Two-Trapezoid-Lemmas.md) and the arithmetic at 45 degrees below. The composite construction needs none of them.
4. [Four-tile cells and local retilings](Local-Retilings.md) proves that an arbitrary finite patch of a standard equal-arm grid admits exactly $2^k$ retilings when it contains $k$ complete cells.

## Comparing different counts

1. [Common approximation and two frames](Joint-Approximation.md) describes a sphere with an attached arc and an isolated point. The two-frame test is a condition on rational square classes.
2. [All limits of the nonisolated part](Moving-Limits.md) realizes arbitrary closed symmetric parameter sets using squarefree multipliers and gives the Hausdorff dimension of each limit.
3. [Isolated shapes](Isolated-Shapes.md) constructs many isolated trapezoids at a single count, proves that increasing component counts force a whole limit arc, and separates the behavior of isolated and moving shapes. [Arithmetic at 45 degrees](Forty-Five-Degrees.md) proves the pairing, minimum count and lower bound on the number of L pieces used for the upper estimate.
4. [Restricted Reid components](Reid-Components.md) gives a boundary-word obstruction for stars and straight chains. The general divisibility of Reid rectangle areas by three remains open.

## Dependence on the shape classification

The section criterion is intrinsic to the indicated ordinary arcs. The graph argument identifies the complete moving part whenever only finitely many shapes lie outside the two arc families. For squares this is the [fixed-order theorem](../../Paper/Odd-Congruent-Tilings/square-space.md). For arbitrary rectangular frames this finiteness is an additional input when passing from the indicated families to all convex tilings. The explicit changes of cuts, loop constructions, and arithmetic realization of normalized arc limits can also be read on their own.

## Distances in the labelled space

[Shortest motions](Shortest-Motions.md) compares the cost of exchanging two labels with the diameter after labels are forgotten. It gives two candidate lengths in a square and an exact minimum in a rectangular family.
