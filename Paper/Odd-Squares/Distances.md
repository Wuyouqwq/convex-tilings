# Twenty-seven centers and 351 distances

[Contents](README.md) · [Reconstruction from centers](Centers.md) · [Exact checks](../../Code/Square-Tilings/README.md)

**Theorem.** The smallest odd $N>1$ for which two noncongruent tilings of a square by $N$ congruent convex tiles can have identical multisets of distances between their centroids is $27$. The two tilings can have the same frame, the same tile and all but two centers in common.

Divide a square of side nine into nine squares of side three. In each small square put three horizontal bars ($H$) or three vertical bars ($V$). Rows in the diagram are read from top to bottom.

$$
A=\begin{pmatrix} V&H&H\\ V&H&H\\ V&V&H\end{pmatrix},
\qquad
B=\begin{pmatrix} V&H&H\\ V&V&H\\ V&V&H\end{pmatrix}.
$$

![Two diagrams differing by a quarter-turn of the central three bars. The dots show all the centers.](../../Figures/same-distances.svg)

The two arrays have different numbers of horizontal bars. A congruence would have to interchange the axes. But both arrays have constant columns and neither has a constant row.

Place the origin at the center of the frame. Turning the central square replaces $(0,\pm1)$ by $(\pm1,0)$. All other centers stay put. Fold those common points into the first quadrant by taking $(|x|,|y|)$, keeping multiplicities. The resulting multiset is invariant under interchange of the coordinates.

To see this, the four corner squares give two copies of each orientation after folding. The two squares just to the left and right of the middle contribute one of each orientation, as do the two just above and below. These two pairs of squares are interchanged by reflection in the diagonal after folding. The origin stays put.

For a common point $(x,y)$ the two squared distances to the old pair are

$$
x^2+y^2+1\pm2|y|.
$$

For the new pair replace $|y|$ by $|x|$. The folded symmetry therefore preserves the combined multiset. The distance within the changing pair is two in both pictures. This accounts for every distance, including repetitions.

## Why no smaller odd example works

For odd $1<N<27$, the [grid criterion](Grids.md) gives a grid with $r$ columns and $s$ rows, $r\le s$ and $rs=N$. Let $d$ be the smallest distance and $M$ its multiplicity. If $r<s$, the nearest pairs are precisely consecutive centers in a column, so

$$
d=S/s,\qquad M=r(s-1)=N-r,
$$

where $S$ is the side of the square. For $r=s$ there are $2r(r-1)>N-1$ nearest pairs. Thus we can recognize the square grid and otherwise read off $r=N-M$. In either case the distance list determines the two grid dimensions and $S$.

## A different ambiguity with four extra projections

Here is a second pair of arrays.

$$
C=\begin{pmatrix} H&H&V\\ V&V&H\\ V&V&H\end{pmatrix},
\qquad
D=\begin{pmatrix} V&H&H\\ V&V&H\\ H&V&V\end{pmatrix}.
$$

Both have four $H$ squares, so a congruence must preserve the axes. In both, the top row and the right column are the unique row and column containing two $H$ squares. Only the identity remains, and the pictures differ.

Either horizontal or vertical reflection carries the four corner squares of $C$ to those of $D$. The other five squares agree in place. For pairs joining a corner square to the middle row, reflect in the horizontal axis. For pairs joining a corner square to the upper or lower square of the middle column, reflect in the vertical axis. Pairs within the four corner squares use either one reflection throughout. Pairs within the common cross stay put. This bijection preserves even the ordered pair of absolute coordinate differences.

The numbers of $H$ squares in each row and column agree, giving identical horizontal and vertical projections of the centers with multiplicity. The two diagonal projections of the three points in any small square do not depend on its orientation. Thus all four projections can be supplied along with the distance multiset and still fail to identify the tiling. Both examples survive deletion of the common center of the frame.
