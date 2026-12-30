# Extensions of convex tiling problems

Each note states its own hypotheses. Side counts ignore collinear subdivisions. Congruence allows reflection. The fixed-axis problem further restricts the permitted placements. The plane tiling results specify separately whether T-junctions are permitted.

## Finite regions

- [Coordinate reflections in boxes](Fixed-Axes.md) gives the odd-prime and nine-piece classification for regular closed tiles with interval projections.
- [Regular polygons](Regular-polygons.md) classifies all dissections of a regular polygon into mutually similar convex polygons with at least seven sides. All cuts meet at the center. An explicit nine-pentagon construction shows how this can fail at five sides. The six-sided case is outside the argument.
- [A common direction in box dissections](Box-directions.md) bounds the number of similar convex tiles at an extreme corner in any dimension. For a cube, a prime number of congruent pieces forces equal parallel slabs exactly when the prime exceeds the largest multiplicity among the absolute coordinates of the fixed vector. Every coordinate of that vector must be nonzero.
- [Fixed tiles and holes](Fixed-tiles-and-holes.md) first classifies two congruent nonrectangular targets with rectangular fillers. It then derives an exact corner count for orthogonal regions with holes and characterizes the congruent hexagons that tile some one-hole region without fillers.
- [Rectangular L-trominoes](L-trominoes.md) allows one reflex corner. It gives the exact square sizes for a family made of three equal rectangles, a fifteen-piece example and a rational endpoint bound for the aspect ratios attainable by a fixed odd number of general Ls.

## Infinite tilings

- [Fair hexagons with one exception](Fair-Hexagons.md) gives a whole-plane tiling with one T-junction and another with a single heptagon. The [patch verifier](../../Code/Fair-Tilings/README.md) handles the finite calculations.
- [Cyclic quadrilaterals](Cyclic-Quadrilaterals.md) forces a repeated tile in a patch of 21 cells and gives necessary conditions for a fair edge-to-edge plane tiling. General existence remains open.
- [Fair quadrilateral tilings](Fair-quadrilaterals.md) constructs pairwise noncongruent strictly convex quadrilaterals of common area $A$ and perimeter $P$ for $8+16/\sqrt3<P^2/A<4\sqrt3(1+2/\sqrt3)^2$. It also proves the strict lower bound for the method of grouping three pieces into a triangle.
- [Conditional extensions of the ratio range](Fair-ratio-conditions.md) describes the algebraic and interval inequalities needed to cover the two remaining ranges. The full range $P^2/A>16$ is conditional on those checks in this collection.
