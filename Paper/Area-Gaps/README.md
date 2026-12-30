# How close can an odd tiling come to equal areas?

**You Wu**

A parallelogram is cut into $N$ similar convex pieces. Let $R$ be the area of the largest divided by that of the smallest. Reflections and partial edge contacts are allowed. We exclude parallelogram tiles, which admit equal strips.

For $N=2m+1$ the first obstruction is $R-1\ge 1/m^2$. Equality occurs for three isosceles right triangles. At the other end, actual tilings of rectangles and of oblique parallelograms have $N(R-1)\to0$ along odd subsequences. Each tiling uses two sizes of a single right triangle. The triangle and the frame may vary along the sequence.

**[Read the paper from the beginning](00-theorem.md)**

| Part | Question |
| --- | --- |
| [1. Statements and elementary constructions](00-theorem.md) | What changes if whole tiles can make half the area? |
| [2. Boundary identities](01-boundary.md) | How do lengths produce an integer polynomial in areas? |
| [3. The angular reduction](02-angles.md) | Which shapes escape a direct sum-of-squares argument? |
| [4. Triangle estimates](03-triangles.md) | How can two different seam directions be used even in a thin frame? |
| [5. Eight directed edge directions](04-eight-directions.md) | What happens to the quadrilateral with angles $45°,90°,135°,90°$? |
| [6. Sixteen directed edge directions](05-sixteen-directions.md) | How are the six remaining quadrilateral orders separated? |
| [7. The exceptional pentagons](06-pentagons.md) | How do endpoints constrain the short edges? |
| [8. Equality](07-equality.md) | Why does the algebraic pattern fail for five or more tiles? |
| [9. The long seam](08-diameter.md) | Which two-size tilings have a sharp diameter bound? |
| [10. Mirrored staircases](09-staircases.md) | How are nearly equal triangles fitted to an actual parallelogram and rectangle? |
| [11. Choosing the integers](10-parameters.md) | Where does the logarithmic improvement come from? |
| [12. Fixed right triangles and the role of the frame](refinements.md) | Which estimates survive when the shape is fixed? What can one do at every odd order if the aspect ratio may vary in a bounded interval? |
| [13. Isosceles right triangles](pell.md) | For which rectangles and which odd orders can equality hold? How many equality tilings are there? |
| [Supplement. Two prescribed areas](two-sizes.md) | For area ratios $1:2$, $1:3$ and $1:5$, exactly which pairs of multiplicities occur when the rectangle and the tile shape are free? |

For the construction alone, start with [Part 9](08-diameter.md). For the stronger valuation theorem specific to oblique frames, see [Dyadic Areas](../Dyadic-Areas/00-theorem.md).

## Three refinements

* [Beyond the Pell counts](beyond-pell.md) determines the exact lower limit $4\sqrt2$ of the scaled excess for isosceles right triangles in squares, and exhibits another subsequence along which that excess tends to infinity.
* [Four orientations](four-orientations.md) force an inverse-linear gap for triangles in any parallelogram. A half-turn counts as a change of orientation.
* [Rectangles with fillers](../Filled-Area-Gaps/README.md) have different optimal orders with and without reflections. The ratio uses only the designated tiles. The whole rectangle need no longer be covered by those tiles alone.
