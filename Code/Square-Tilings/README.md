# Exact examples for the square tiling paper

[Read the paper](../../Paper/Odd-Squares/README.md)

Run `python -B check.py` here with Python 3.10 or later and assertions enabled. The program needs only the standard library. Run `python -B check.py --draw` to regenerate the four SVG figures in [Figures](../../Figures/).

The checks use integer cells for tilings and doubled coordinates for centers. They reconstruct the example from its 27 points, compare both pairs of 351 squared distances with multiplicities, test all eight square symmetries, and test the additional projection equalities for the second pair. In the two 135-tile examples the program tests all integer positions and sizes for a proper square of whole tiles. The enumeration is exhaustive for these examples because their tile vertices are lattice points.

The general theorems and the minimality assertions are proved in the paper. Checking these particular pictures alone would give only existence.

## Through seams and crossings

Run `python -B seams.py` for [the enumeration of straight bars](../../Paper/Odd-Squares/Seams.md). Use `python -B seams.py --show` for the representatives, read from bottom to top. The script writes no files.

* In a $9\times9$ square, 37,160 arrangements of 27 straight trominoes include 16 with no through seam, in orbits of sizes 8, 4 and 4. The graph of turns preserving this restriction has two edges and twelve isolated vertices.
* In a $15\times15$ square, 32 arrangements of 75 such bars avoid both through seams and four-way junctions. Their orbit sizes are 4, 4, 8, 8 and 8.

The lower bound of 75 for general odd congruent convex tilings with both restrictions is proved in the chapter. The enumeration addresses the equality drawings.
