# Exact checks for two families of tilings

These programs accompany [Equilateral fillers and four interior holes](../../Paper/Odd-Area/triangular-holes.md) and [The sharp area gap for isosceles right triangles in a rectangle](../../Paper/Area-Gaps/pell.md). They use Python 3.10 or later and the standard library. Run the commands from this directory.

```sh
python -B holes.py
python -B pell.py
python -B figures.py --check
```

The first two commands check the constructions separately. The last one runs both checks, regenerates four SVGs in memory and compares them with the files in [Figures](../../Figures/). A failed check raises an exception. To write the four figures again, run `python -B figures.py` without `--check`. This overwrites just the four named plates.

## Equilateral holes

[holes.py](holes.py) stores every coordinate as $u+v\sqrt3$ with rational $u,v$. Comparisons of terms of opposite sign reduce to comparing $u^2$ and $3v^2$. The functions `nine` and `twenty_one` return the exact frame, cap tiles, ring tiles and holes.

* [Nine tiles](../../Figures/triangular-holes-nine.svg) use two choices of ring orientation in each of two widths. The narrow rectangle gives one class under frame symmetries and the wide one gives two.
* [Twenty-one tiles](../../Figures/triangular-holes-21.svg) use two independent row reflections, two choices of the large hole and three independent ring orientations. All 64 settings have distinct hole sets. The program checks 19,200 pairs of faces across these drawings, the four-element orbits under frame symmetry and the resulting 16 classes. For each drawing it proves the minimum clearance is $2\sqrt3-3$ by testing every hole against all four walls and all pairs of holes against each other. A vertex of the large triangle attains the bound.
* Six pentagons with two equal holes are tested at $g=1/5,1/2,4/5$. The continuous family is proved in the chapter.

For example, `twenty_one(False, True, True, False, True, False)` reflects just the lower row, puts the large hole below the seam and reverses just the ring next to the bottom wall. The order of arguments is top row, bottom row, large hole below, top ring, bottom ring, seam ring. Ring choices refer to the counterclockwise vertex order **after** the row transformations.

This program checks the stated constructions. It does not search arbitrary convex tiles or certify unrestricted minima.

## Pell equality cases

[pell.py](pell.py) takes the frame height to be $2pq$, so every vertex has integer coordinates. It checks the list of solutions of $|p^2-2q^2|=1$ through $p^2+2q^2=577$ by a bounded scan as well as by the Pell recurrence. Diagonals of complete grid cells can be chosen independently. A bit in `mask` selects the diagonal of one cell. Changing `orientation` moves the separating diagonal or V.

| Tiles | Square | Rectangle of ratio two | Verification |
|---:|---:|---:|---|
| 3 | 4 | 2 | Every drawing |
| 17 | 128 | 64 | Every drawing |
| 99 | $2^{43}$ | $2^{42}$ | Count free cells and check both uniform diagonal choices per frame |
| 577 | $2^{270}$ | $2^{269}$ | Count free cells and check both uniform diagonal choices per frame |

Here a drawing is an unlabeled set of triangles in a fixed frame. The [seventeen-tile plate](../../Figures/pell-seventeen.svg) uses `drawing(3, 2, rectangle, mask=10)` with `rectangle` set first to `False` and then to `True`. The proof that these grids capture *every* equality tiling is in the chapter.

For the [eleven-tile example](../../Figures/pell-eleven.svg), the program checks all 55 pairs of triangles, their individual areas, the sum of 196 and all 2,048 subset sums. None of the sums is 98.

## How the geometric checks work

[geometry.py](geometry.py) orders the vertices counterclockwise and tests strict convexity. Every face lies in the given rectangle. For every pair, either the bounding boxes already separate their interiors or the program finds an edge line with the other polygon in the closed exterior half-plane. The exact sum of the areas equals the area of the frame. The union is closed, so any uncovered point of the frame would leave positive area uncovered. This also handles partial edge contacts and T-junctions.

For congruence the program compares the full list of squared distances between vertices under cyclic shifts and reversal. After separation, the distance between two polygons is attained by a vertex and a point on an edge of the other polygon. A perpendicular foot in the interior of a segment permits a squared cross-product test. Otherwise the nearer endpoint suffices.

[figures.py](figures.py) rounds coordinates only for the SVG viewports. The figures contain vector geometry and text, with titles and descriptions for accessibility.
