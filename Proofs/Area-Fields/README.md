# Area fields, prescribed areas and common angles

These papers address three different kinds of input. A **share** is the area of a tile divided by the area of the entire frame. An **area ratio list** specifies only the relative areas of the designated tiles. A **common angle sequence** matches corners in cyclic order, allowing reversal and independent side lengths.

## From the frame to the shape

[The shape field is a linear span](Shape-Fields.md) treats arbitrary convex polygonal frames tiled by similar convex polygons. The extension degree is the linear rank of the scales. For a rectangle, [how many independent areas can there be?](Dimension.md) Combining the field identity with the angle equations yields a sharp two-parameter bound from five pieces on, with the frame ratio allowed to vary.

For a different use of area data, [integer polynomials in the areas](../../Paper/Area-Polynomials/README.md) distinguishes choosing one formula per list of shares from choosing the same formula for every tiling.

## Similar rectangles, with no fillers

| Question | Result and proof |
|---|---|
| What can be recovered from arbitrary real shares? | [Coordinate fields](Coordinate-Fields.md) proves that the normalized coordinates have degree at most two over the area field. The square roots of all area ratios generate an extension of degree at most four. |
| Which area fields occur for a fixed shape in a square? | [The two possible fields](Square-Fields.md) gives a polynomial test and constructs every prescribed pair of real-embedded number fields of relative degree at most two. |
| Given a frame and a shape, can both orientations occur with rational shares? | [Rational shares](Rational-Shares.md) gives the exact criterion, explicit tile coordinates, a finite test for each proposed least denominator, and a nine-tile example with four square classes. |
| Which least denominators are possible in a square? | [The denominator spectrum](Square-Denominators.md) gives closed formulas for rational and irrational tile ratios, including a construction attaining every value. |

The normalized coordinates use separate scalings on the two axes. Only after undoing that scaling must the rectangles be physically similar. The square is special because a common scaling suffices there.

## Other convex tiles

- [From an area list to a tiling](Triangle-Construction.md) constructs right triangles and rectangular fillers. The eighth-root zero-sum test is exact for right isosceles triangles. The fourth-root equal-modulus test is sufficient when the right triangle can be chosen freely.
- [Common angles and signed lengths](Common-Angles.md) gives a sufficient rigidity test for convex tiles in a rectangle. It takes at most 121 signed length comparisons and includes the odd congruent case.

## Scope and remaining questions

The exact-denominator test for a general rectangular frame decides one proposed integer at a time. A closed description of all exceptional small denominators for arbitrary quadratic normalized ratios remains outside the formulas here. The triangle constructions allow a common rescaling of the targets. They do not decide whether a prescribed absolute area list fits a fixed square. The common-angle test is sufficient, and failure of a comparison alone does not establish the existence of a tiling.
