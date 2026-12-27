# Tiling spectra

For a fixed tile, which rectangles can it fill? For a fixed aspect ratio, which tile counts occur? Even when the dimensions are known, different tilings can behave differently along the same kind of edge.

Throughout these notes the pieces are congruent, with disjoint interiors and a finite union equal to the closed box. Rotations, reflections, T-junctions and partial edge contacts are allowed. Counting a diagram in fixed coordinates means that tiles carry no labels and that the symmetries of the box have yet to be factored out.

| Question | Result and proof |
|---|---|
| Must the sloping sides of right trapezoids pair in a square? | [Three notions of pairing](Trapezoids.md) first fail at 4, 6 and 12 tiles. The 304 twelve-tile diagrams with unmatched sides form 42 symmetry classes. Section 7 gives a separate ten-tile rectangular example. |
| Which tile counts occur for a triangle and a given aspect ratio? | [Triangle spectra](Triangles.md) need at most eight sequences of square multiples with finitely many deletions, or four at an irrational ratio. Both bounds are sharp. |
| What happens when one leg and the hypotenuse are commensurable? | [The irrational-leg case](Irrational-Leg.md) gives a sharp width in each residue class, the minimum height, and a construction attaining both. |
| Can one decide all heights for a given Pythagorean triangle? | [A finite graph of horizontal sections](Pythagorean.md) gives an exact test, a rational counting series, a 76-tile example and two open conjectures. |
| How many congruent rectangles can stand vertically? | [Orientation counts](Rectangles.md) gives the attainable counts in every box, the structure at a prime tile count, and an eventual counting polynomial for a fixed vertical count. |

The distinction between a particular tiling and the existence of another tiling of the same box matters throughout. For example, the twelve-trapezoid square admits both a fully paired tiling and one in which every sloping side lacks a mate.
