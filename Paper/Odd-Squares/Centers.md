# Finding the square from the centers

[Contents](README.md) · [Square turns](Turns.md) · [Next: the distance multiset](Distances.md)

**Reconstruction theorem.** A square has been tiled by an odd number $N>1$ of congruent compact convex pieces. Mark their area centroids and erase everything else. The resulting unlabeled set of points determines the square in its original position and every tile in it.

By [odd rigidity](../Odd-Congruent-Tilings/odd-rigidity.md) we may assume that the pieces are rectangles. From here on, the proof works for congruent rectangles regardless of parity. Write $a\le b$ for their side lengths and $S$ for the side of the square.

## The closest pair

Two tiles have disjoint open projections on at least one axis. Their centers are at least $a$ apart, and equality forces the segment between them to be parallel to a side of the square. Why must equality occur?

Square tiles are immediate. For $a<b$, call a tile of width $b$ horizontal. If the bottom edge meets only vertical tiles along intervals, two neighbors there give equality. Otherwise take a maximal row of horizontal tiles on the bottom edge. Both ends of the row are blocked by the frame or by vertical tiles extending above the row.

Among all rows of horizontal tiles with a common base, with room above and with both ends blocked in this way, choose a shortest one. The tiles resting on it cover exactly its width. If either end tile on top is horizontal it is directly above the end tile below, giving equality. If both end tiles are vertical, any intervening horizontal run gives a shorter blocked row. Indeed, the two vertical neighbors extend higher than that run. Thus all the tiles on top are vertical. Since the width is at least $b>a$, two of them are adjacent. Again their centers are $a$ apart.

A closest pair now gives both $a$ and the two perpendicular axes, up to interchange and sign.

## Recovering the frame

The mean of the centers is the center of the square, since all tiles have equal area. Take it as origin. No center is closer than $a/2$ to the boundary, and a tile in a corner realizes that distance on at least one of its two outer sides. Therefore

$$
S=a+2\max_i\max\{|x_i|,|y_i|\},\qquad b=\frac{S^2}{Na}.
$$

This determines all the tiles if $a=b$.

## Drawing one tile at a time

Take a remaining center $P$ of least horizontal coordinate, breaking ties arbitrarily. Test the point $Q=P-(b/2,0)$ in the remaining closed region. This region is the closure of the part of the square left after deleting the previously drawn closed tiles.

If the tile centered at $P$ is horizontal, it contains $Q$. If it is vertical, it misses $Q$. Could a different undrawn tile cover $Q$? A center strictly farther right cannot reach it, nor can a vertical tile tied with $P$. A horizontal tile tied with $P$ would have to meet the horizontal line through $P$, contradicting disjoint interiors since the two tiles overlap in horizontal projection and their centers must be separated vertically by at least $a$.

Thus membership of $Q$ determines the orientation at $P$. Repeat until all the tiles have been drawn.

![A set of 27 centers on the left and the unique reconstruction on the right.](../../Figures/reconstruction.svg)

In the example the least distance is one, $S=9$ and $b=3$. No straight cut across the square separates whole tiles. The procedure never needed one.

If the input is an arbitrary point set, check at the end that the proposed tiles have the prescribed centers, lie in the recovered frame and have disjoint interiors. Equality of total area then proves coverage. The assumption $N>1$ is essential. A single center gives neither a side length nor a direction.
