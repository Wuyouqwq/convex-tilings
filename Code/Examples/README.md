# Examples for the geometric arguments

Run `python -B figures.py` with Python 3.10 or later. The script regenerates three vector drawings in [Figures](../../Figures/).

* The [Reid rectangle](../../Paper/Odd-Congruent-Tilings/reid.md) uses integer coordinates. The [seven trapezoids](../../Guide/Scope-and-corrections.md#a-seven-piece-counterexample) use the coordinates $(x,\sqrt3\,y)$ with integers $x,y$. In each case the script verifies strict convexity, dimensions of the frame, area, the full list of six squared distances within each quadrilateral, and separation of every pair by a supporting line. These checks use exact arithmetic. The vertex tables specify the individual shapes.
* The [fifth moment example](../../Proofs/Polygon-Constraints/Odd-Multipliers.md) is evaluated numerically to check the illustration. The exact proof appears in the note.

## Four and six copies around a regular hexagon

Run `python -B hexagon.py` to draw [the repeatable strip](../../Paper/Odd-Area/hexagon.md). Computation in $\mathbb Q(\sqrt3)$ checks the four- and six-piece constructions. The code compares squared distances and triangle areas, subdivides edges at junctions and cancels the two oriented boundaries. Only the final conversion to drawing coordinates uses floating point.

## Two illustrations with several panels

* `python -B blue_triangles.py` draws [the five-, eight- and nine-blue examples](../../Figures/blue-triangles.svg). It checks side lengths, containment, area and pairwise separation numerically. The [proof](../../Paper/Odd-Area/Blue-Triangles.md) uses the exact angles.
* `python -B hexagon_counts.py` draws [all seven completions by five similar triangles](../../Figures/hexagon-counts.svg). It works with rational pairs $(x,y)$ representing $(x,\sqrt3\,y)$ and checks the triangle shapes, areas, containment and separation by exact arithmetic. The [classification](../../Paper/Odd-Area/hexagon-counts.md) explains why the list is exhaustive.

## Angle bounds

Run `python -B extremal_angles.py` to regenerate [three equality drawings](../../Figures/extremal-angles.svg) and check their coordinates numerically. The [proof](../../Paper/Odd-Area/Blue-Angles.md) uses exact angles and lengths.
