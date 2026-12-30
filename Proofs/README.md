# A guide to the proofs

Start with the [main papers](../Paper/README.md) for the central theorems. The questions below lead to individual proofs, constructions and open cases. A **prototile** specifies the shape of a piece. **Congruent** copies have a common size, while **similar** copies may have different scales. A **frame** is the region to be tiled.

[All statements and proof ideas](../Results/README.md) · [Qualifications and corrections](../Guide/Scope-and-corrections.md) · [Longer papers](../Paper/README.md)

For a short proof that does not assume congruence, see [the third edge moment](Polygon-Constraints/Third-Moment.md). Its [odd-multiplier counterpart](Polygon-Constraints/Odd-Multipliers.md) includes the sharp five-piece example.

| Question | Where to start |
|---|---|
| How far must labelled tiles travel? | [Shortest motions](Prototile-Spaces/Shortest-Motions.md) compares two grids. |
| Can a pentagon tile a quadrilateral in congruent copies? | [The full exclusion](Polygon-Constraints/All-Quadrilaterals.md) applies to all convex quadrilateral and triangular frames. |
| When do angle tests alone suffice? | [Neighboring odd multipliers](Polygon-Constraints/Adjacent-Multipliers.md) and [the sharp $135^\circ$ threshold](Polygon-Constraints/Obtuse.md) assume no similarity. |
| How many independent quantities can the geometry encode? | [The shape field](Area-Fields/Shape-Fields.md) and [two parameters for area lists](Area-Fields/Dimension.md). |
| When are coordinate reflections enough to force a box? | [Odd primes and nine](Extensions/Fixed-Axes.md). |
| Can an entire plane tiling have just one exception? | [One T-junction or one heptagon](Extensions/Fair-Hexagons.md), and a separate [local obstruction for cyclic quadrilaterals](Extensions/Cyclic-Quadrilaterals.md). |

## Can a changing shape be realized by continuously moving the tiles?

[Prototile spaces](Prototile-Spaces/README.md) studies the difference between choosing a shape and choosing an arrangement of its copies. In a $12\times6$ rectangle with twelve tiles, a chain of shapes admits a continuous choice of tiling near every point, yet no choice works on the entire chain. The [continuous selection criterion](Prototile-Spaces/Continuous-Sections.md) reduces the question on these chains to tiling by a rectangle. For a different notion of freedom, [local retilings](Prototile-Spaces/Local-Retilings.md) counts exactly $2^k$ arrangements of a finite patch containing $k$ complete cells in the specified equal-arm grid. The patch count assumes that grid.

## Which dimensions and tile counts are possible?

[Tiling spectra](Tiling-Spectra/README.md) separates existence at a given size from the structure of an individual tiling.

- For a fixed triangle and frame ratio, [the count spectrum](Tiling-Spectra/Triangles.md) needs at most eight sequences $Ck^2$ with finitely many deletions, or four at an irrational ratio. Both bounds are sharp. With a primitive Pythagorean triangle, [a finite graph](Tiling-Spectra/Pythagorean.md) decides all heights at fixed width. Two simpler conjectural criteria remain open.
- In a square, [three versions of sloping-side pairing](Tiling-Spectra/Trapezoids.md) for right trapezoids first fail at four, six and twelve tiles. The twelve-tile shape also admits a fully paired arrangement.
- For congruent rectangles, [the orientation formulas](Tiling-Spectra/Rectangles.md) give every attainable vertical count. The polynomial that counts arrangements applies when this count is fixed and both frame parameters are large.

## What do five or seven copies force without convexity?

[Small counts](Small-Counts/README.md) allows simple polygonal tiles with reflex corners. The [orthogonal argument](Small-Counts/Orthogonal.md) gives strips for five and seven copies. For general simple polygons the proposed strip proofs now include the [five-copy argument](Small-Counts/Five.md) and both the [single](Small-Counts/Seven-Single.md) and [double](Small-Counts/Seven-Double.md) junction cases at seven. These general arguments are under review. See also [section denominators](Small-Counts/Section-Denominators.md) and [a band of two tiles](Small-Counts/Two-Tile-Bands.md).

## How far do junctions and polygon sides determine a dissection?

[Polygon constraints](Polygon-Constraints/README.md) ranges from shared cyclic angle lists to similarity and congruence. A [contact-graph argument](Polygon-Constraints/Small-Dissections.md) shows that cutting a convex quadrilateral into convex pentagons requires at least eight pieces. An eight-piece construction attains the bound, and only two contact graphs survive at nine. The minimum ranges over shapes and does not promise an eight-piece dissection of every prescribed frame. [Net angles](Polygon-Constraints/Net-Angles.md) explains which corner variables can disappear from the junction equations when reflex corners are allowed.

## What arithmetic information survives in the tile areas?

[Area fields](Area-Fields/README.md) starts with the **shares**, the individual areas divided by the area of the frame. For a rectangle tiled entirely by similar rectangles, the [coordinate-field theorem](Area-Fields/Coordinate-Fields.md) bounds the degree of normalized coordinates over the field of shares by two. Adjoining square roots of all area ratios gives degree at most four. The normalization scales the two axes separately. [Prescribed triangle areas](Area-Fields/Triangle-Construction.md) allows rectangular fillers and a common rescaling of the target areas, so its existence test addresses a different problem.

## How close to equal can the areas be at odd counts?

[Area refinements](Area-Refinements/README.md) compares upper constructions and lower bounds for $R$, the largest area divided by the smallest. In [one fixed nonsquare rectangle](Area-Refinements/Fixed-Frames.md), a fixed right triangle admits infinitely many odd counts $N$ with exactly two areas and $R-1<2/(N-1)$. For [a specified family of strictly convex pentagons](Area-Refinements/Odd-Pentagons.md) in a parallelogram, odd tilings satisfy $R-1>1/(8N+160)$. The pentagon estimate has explicit angle restrictions. The two bounds apply to different tile families.

## What changes for other frames, higher dimensions or the whole plane?

[Extensions](Extensions/README.md) includes finite dissections and infinite tilings. For [regular polygon frames](Extensions/Regular-polygons.md), all cuts meet at the center when the similar convex pieces have at least seven sides. A nine-pentagon example breaks this conclusion at five sides, and the argument leaves six sides undecided. In the plane, the [fair quadrilateral construction](Extensions/Fair-quadrilaterals.md) produces pairwise noncongruent strictly convex pieces with common area and perimeter over an explicit interval of $P^2/A$. [The proposed larger range](Extensions/Fair-ratio-conditions.md) depends on additional inequalities.
