# Exact examples for the square tiling paper

[Read the paper](../../Paper/Odd-Squares/README.md)

Run `python -B check.py` here with Python 3.10 or later and assertions enabled. The program needs only the standard library. Run `python -B check.py --draw` to regenerate the four SVG figures in [Figures](../../Figures/).

The checks use integer cells for tilings and doubled coordinates for centers. They reconstruct the example from its 27 points, compare both pairs of 351 squared distances with multiplicities, test all eight square symmetries, and test the additional projection equalities for the second pair. In the two 135-tile examples the program tests all integer positions and sizes for a proper square of whole tiles. The enumeration is exhaustive for these examples because their tile vertices are lattice points.

The general theorems and the minimality assertions are proved in the paper. Checking these particular pictures alone would give only existence.
