# One missing center in a square or a rectangle

[Contents](README.md) · [Centers with no erasures](Centers.md) · [Many erasures in an odd square](Recovery.md)

If a single tile center disappears, a nearest surviving pair can point along a diagonal of the frame. In a rectangle it can even point along neither an axis nor a diagonal. We will recover the axes first and then locate the missing center from two diagonal measurements.

The frame and all seams have been erased. Only the exact positions of the other centers are known. We count reconstructions in the given plane. The tiles in this chapter are congruent rectangles, allowed to meet along partial edges. Their sides are parallel to the frame, since matching directions propagate from a wall through positive-length contacts along paths avoiding all vertices. When the number of tiles is odd we can start with arbitrary congruent compact convex pieces of positive area by [odd rigidity](../Odd-Congruent-Tilings/odd-rigidity.md).

**Theorem 1.** If the frame is known to be a square and the surviving centers are noncollinear, the whole tiling is unique. The number of rectangles can be even. Neither their aspect ratio nor the size of the square is given.

**Theorem 2.** For an unknown rectangular frame and an odd number of tiles, noncollinear survivors have at most two explanations. There are two exactly when the erased tile occupied two frame corners. In that case the survivors themselves are the full center set of a smaller tiled rectangle, and the missing tile can be added at either of two opposite ends.

For example the four points

$$
(1,1/2),\quad(1,3/2),\quad(5/2,1),\quad(7/2,1)
$$

are the centers in $[0,4]\times[0,2]$ of two stacked horizontal dominoes on the left and two upright dominoes on the right. One can add a fifth domino with center $(-1/2,1)$ or $(9/2,1)$. Only one completed picture has the horizontal pair against an end wall, so even up to congruence the two answers differ. Inserting more pairs of upright dominoes on the right gives examples at every odd count at least five.

## Reading a complete rectangular picture

Write $a\le b$ for the short and long tile sides, $W,H$ for the frame dimensions and $N$ for the number of tiles. A tile of width $b$ is horizontal and one of width $a<b$ is vertical.

If all the centers are collinear, the line goes through the frame center by equal areas. The lower left and upper left tile centers lie in the closed southwest and northwest quadrants relative to that point. Neither can be the frame center when $N>1$. A line with finite nonzero slope through the frame center cannot meet both quadrants away from the origin. Thus the line is axial. If horizontal, all tiles meet it through their interiors and their horizontal projections have disjoint interiors. Coverage forces them all to span the frame height. This gives a row of parallel strips with equally spaced centers. In a general rectangle their common height is arbitrary.

Assume the complete set is noncollinear, so $W,H>a$. The least separation is $a$ and every minimizing pair is axial. Here are details which we will need after an erasure. Disjoint interiors force separation of the open projections on at least one axis, proving the lower bound and the direction at equality. For attainment, square tiles are immediate. If the bottom wall is entirely vertical tiles, take two neighbors. Otherwise consider a maximal row of consecutive horizontal tiles there. It is blocked at both ends by walls or by vertical tiles extending above it. The next layer must start on its top and cover exactly its width.

* A horizontal tile at either end of that layer is directly over an end tile, giving a pair at distance $a$.
* Adjacent vertical tiles of the layer also give such a pair.
* In the remaining case both ends are vertical and an internal horizontal run is blocked at both ends. Repeat inside its strictly smaller width.

A run between taller neighbors always has space for the next layer and the process terminates. It applies equally well from the top.

Now set the origin at the mean of the centers, which is the frame center. Write $u=x+y$, $v=x-y$. The least $u$ identifies the lower left corner tile, with center $C$. In fact $u$ is the sum of the lower left tile coordinates plus $(a+b)/2$, independent of orientation. The next $u$ reading is exactly $a$ greater. Every other tile must start beyond the corner tile in at least one direction, and the immediate wall neighbor along a short dimension attains the bound. This also applies, by symmetry, at all four diagonal extremes.

For a square tile there are two such next readings. For a nonsquare tile there is just one. If its center is $D$ and the corner tile has width $a$, then

$$
D-C=(a,0)\quad\text{or}\quad ((a+b)/2,(a-b)/2).
$$

If its height is $a$ interchange the coordinates. The unique positive component therefore identifies the short direction.

With a square tile the dimensions are $W=a-2x_C$ and $H=a-2y_C$. Otherwise take the short direction just identified to be horizontal. Then $W=a-2x_C$ and $h=-2y_C=H-b$. When $h>0$ area gives

$$
W(b+h)=Nab,\qquad b=\frac{Wh}{Na-W}.
$$

When $h=0$ there is a tile spanning the height $b$. Noncollinearity guarantees some tile of height $a$. A generic vertical line through it cannot meet a height-spanning tile, so it is covered from top to bottom by height-$a$ tiles. Thus $H=b=a+2\max |y_i|$. This recovers both the frame and the tile. The [leftmost-center test](Centers.md#drawing-one-tile-at-a-time) recovers each orientation and verifies a proposed input by checking containment, disjoint interiors and area.

## The end of a diagonal list

Consider one erasure and suppose for the moment that we know the axes. In the complete picture both $u,v$ have span

$$
T=W+H-a-b .
$$

Their extreme midpoints equal the corresponding frame-center readings, which also equal the complete means. The four extremes are precisely the corner centers. If just one corner is lost, one span shortens by $a$ and the other stays $T$. If no corner is lost, neither span changes. If a tile occupies two corners it is an end strip spanning the frame in one direction. Its erasure shortens both spans by $a$. The last possibility gives a complete, smaller rectangle, and the preceding section applies to its noncollinear centers.

Suppose the surviving spans differ. They give $T$ and $a$ directly. In the shorter list let $\mu$ be the surviving mean and $h$ the surviving extreme midpoint. When the maximum is lost the true midpoint is $h+a/2$, and removing a value $T/2$ above the true mean gives

$$
2(\mu-h)=a-\frac{T}{N-1}.
\tag{1}
$$

Losing the minimum negates the right side. Area gives

$$
(N-1)a-T=\frac{(W-b)(H-b)}b.
\tag{2}
$$

Unless this is zero we know which end to restore, even if the right side of (1) is negative. The unshortened list supplies its midpoint directly. Once both frame-center readings are known, invert $u,v$ to get the center $O$. The missing point is

$$
NO-\sum_{\mathrm{surviving}\ P}P .
\tag{3}
$$

We can now use complete reconstruction.

## The square, including even orders

In a nonstrip square $S=W=H$, both $a,b$ divide $S$ by [the whole-side argument](Grids.md#a-graph-of-whole-sides). Thus $S\ge2b$. The four corner tiles are distinct, and (2) is positive. Knowing the axes is therefore enough. Equal spans give both midpoints directly, and unequal spans use (1).

We show that a surviving closest line gives either an axis or a diagonal. A grid has at least two rows and columns and retains a pair of distance $a$. In a mixed tiling suppose every pair of distance $a$ is broken by the erasure of a tile $X$. Rotate so $X$ is horizontal. No two vertical tiles can be aligned side by side with the same base. Start at a horizontal bottom run as in the complete proof. If the next layer begins and ends with vertical tiles, every intervening horizontal run yields an aligned pair by the same descending-width argument. Two such runs would yield disjoint pairs, impossible. With exactly one run there are exactly two vertical tiles, and the layer width equation forces $2a$ to be a positive integer multiple of $b$. Thus $b=2a$.

For $b\ne2a$, both the bottom and top must immediately yield an aligned pair of horizontal tiles. These pairs must share $X$, so their common column fills the height with two or three horizontal tiles. This would give $S\le3a$. But $S/a$ and $S/b$ are distinct integers with $S/b\ge2$, forcing $S/a=3$, $S/b=2$. The ratio is then $3/2$ and these counts are coprime, so [the grid criterion](Grids.md#turning-one-cell) excludes a mixed tiling.

**The domino exception.** Let $b=2a$ and use units $a=1$. The side is $2k$ with $k\ge2$, and all tile corners have integer coordinates. Make the erased tile horizontal and in the upper half. The bottom has a horizontal run, since two adjacent vertical tiles would survive. Above this run neither end can be horizontal, since this would give an aligned pair in the first two rows, both intact. The upper layer must start with a vertical tile followed by a horizontal one, since adjacent verticals are forbidden and a single vertical tile has insufficient width. That horizontal tile is shifted by one unit from its lower neighbor. Both centers survive at distance $\sqrt2$.

Centers of equal orientations have integer differences. Opposite orientations have both differences half-integral and some absolute coordinate difference at least $3/2$, hence separation at least $\sqrt{5/2}$. Thus the new minimum is precisely $\sqrt2$ and every minimizing line is diagonal.

**Choosing between the two directions.** For a shortest line and its perpendicular take the larger of the two spans of orthogonal projections. Repeat for the two bisectors. The pair with the smaller answer gives the axes. Indeed the maximum axial span is at most $S-a$. The maximum diagonal span is

$$
\frac{2S-a-b}{\sqrt2}>S-a ,
$$

since at least one diagonal list stays complete at both ends, and $S\ge2b$. Thus a nearest line giving an axis yields $a$ directly. When it gives a diagonal the minimum is $\sqrt2a$. Equations (1)–(3) finish Theorem 1. $\square$

### The unique picture losing every shortest pair

For each domino square of side $2k\ge4$ there is exactly one tiling up to frame symmetry in which one erasure can destroy all pairs of distance one. In bottom row $j$, $0\le j<k$, leave $j$ cells at each end and fill the middle with horizontal dominoes. Reflect those rows in the horizontal centerline. Fill the side gaps by vertical dominoes. The only aligned pair is the middle pair of horizontal dominoes, so either one can be erased. Here is the first case, with equal letters denoting one tile.

```text
A A B B
C D D E
C F F E
G G H H
```

To prove necessity, keep $X$ horizontal in the upper half. Start from any maximal horizontal run on the bottom wall. Until an aligned end pair occurs, exactly two vertical tiles flank a single horizontal run in the next layer, as proved above. The width drops by two at each step. To reach a pair containing $X$ requires at least $k-1$ such drops, since the upper tile of the pair must have row index at least $k$. The starting width is at most $2k$ and the final width at least two. Equality forces the full bottom row, then all the prescribed lower runs, ending with one central domino and $X$ immediately above it in row $k$. The two flanking vertical dominoes of row $k-1$ extend into row $k$.

Repeat from the top. An aligned pair made of $X$ and a tile immediately above it is impossible. In that case $X$ would lie at an end of the newly read layer, aligned with the end of the preceding run. Since $X$ is central, that end is blocked by a vertical domino extending into its row, colliding with one of the two just forced from below. The descent must therefore continue until the pair with the tile below $X$ is reached. The upper runs are forced by the same width count.

In the remaining side regions the heights of the lowest unfilled cells in neighboring columns differ by one. A lowest horizontal domino there would require vertical dominoes beneath it to bring both columns to the same level, impossible by parity. The side regions are forced to be vertical. Their adjacent columns start at alternating heights, and the horizontal runs in consecutive rows are offset by one except at the center. This also verifies the construction.

## The odd rectangular case with known axes

For Theorem 2 assume $N$ odd and the survivors noncollinear, so $N\ge5$. We still have to settle the zero in (2) and the case of equal surviving spans.

**A dimension equal to $b$.** If, say, $H=b$, take $a=1$. Area gives $W=N$. Noncollinearity implies there is some tile of height one. On a generic vertical line through it all tiles have height one since a height-$b$ tile would fill the whole line. Thus $q=b$ is an integer. The picture consists of single columns of width one occupied by a spanning vertical tile and stacks of width $q$ containing $q$ horizontal tiles. Indeed between consecutive singles or walls there can only be the horizontal grid. At least one stack occurs, $2\le q<N$, since a single stack alone or only single columns gives collinear data. A frame with $W=b$ is described by rotating this one.

**Unequal surviving spans when (1) gives zero.** The erased tile occupied just one corner. We know $a$ from the difference of the spans, so again take $a=1$. Suppose two answers choose opposite ends of the shortened $u$ list, taking the maximum in picture $A$ and the minimum in picture $B$. We may reflect and interchange coordinates so $A$ has height $q_A=b_A$ and width $N$. Write $O_A,O_B$ for the frame centers and $P_A,P_B$ for the lost points. By the known midpoints and (3),

$$
O_A-O_B=(1/2,1/2),\qquad P_A-P_B=(N/2,N/2).
\tag{4}
$$

The corner in each picture must belong to a stack, since a single spanning tile would remove two corners. In particular the surviving part of the rightmost stack of $A$ has $q_A-1$ points on a vertical line strictly right of both frame centers.

If $B$ has height $q_B$ and width $N$, the lost points relative to their centers are

$$
\frac12(N-q_A,q_A-1),\qquad
-\frac12(N-q_B,q_B-1).
$$

Equation (4) gives $q_A+q_B=N+1$, so the two integers have the same parity. In $B$ the vertical line just described is away from its lost leftmost stack. It has either one point or $q_B$ points. Since $q_A-1$ cannot equal $q_B$, it must be one. Applying the symmetric argument at the leftmost stack of $B$ gives $q_A=q_B=2$, hence $N=3$, impossible.

If $B$ instead has width $q_B$ and height $N$, two or more surviving points in that stack of $A$ would include a vertical pair one unit apart. In $B$ those two tiles must be horizontal, so they span its width and the line is its central vertical line, a contradiction. Thus $q_A=2$ and the same reasoning with axes interchanged gives $q_B=2$. But the surviving point of the rightmost stack in $A$ is then $(N-1)/2$ units right of the center of $B$, outside its width two. This also contradicts (4). Consequently just one choice of end can succeed even at zero bias.

**Equal surviving spans.** With no corner erased, both frame-center readings are already known, and (3) gives a unique completion if valid. If instead the missing tile spans two corners, the survivors form a complete smaller rectangular tiling. The reconstruction at the start of the chapter fixes this rectangle and the tile. One side equals $b$, so a tile can be added at either end. The smaller frame cannot be a square, since at dimensions $b\times b$ only a single stack or only spanning singles fit, giving collinear survivors.

We show that these two answers cannot coexist with a third in which no corner was erased. Write the smaller rectangle in short-side units as $n\times q$ with $n=N-1$ and $q=b$ integral. It has at least one stack and $n>q$. Translate the minimum $u$ to zero. The complete $u$ readings are

$$
0,1,\ldots,n-1 .
$$

Indeed each single contributes one term and each stack $q$ consecutive terms, starting at the horizontal offset of that column from the left wall. The same holds for $v$ after its own translation.

A no-corner candidate would have the same frame center as the smaller rectangle by the two extreme midpoints. By equal areas its missing center must be this very point, inserting $(n-1)/2$ in the translated $u$ list. The first gap remains one since $n\ge4$. Thus its short side is one by the corner rule. Its span is $n-1$, and (2) shows both frame dimensions exceed its long side $b'$. Indeed the product on the right is positive and at least one dimension must be at least $b'$. It has four distinct corner centers. The first and last columns of the smaller rectangle must therefore both be stacks, since a single would make two diagonal extremes coincide at one point. Hence $2q\le n$.

The lower left center and the next center in increasing $u$ in the smaller frame are one unit apart vertically. Both are unchanged in the proposed picture. Thus its corner tile still has height one. As the frame center is the same, its height is still $q$ and its width $n-q+b'$. Area gives

$$
b'=\frac{q(n-q)}{n+1-q}=q-\frac{q}{n+1-q}.
$$

Since $2q\le n$, this lies strictly between $q-1$ and $q$ and is less than $(n-1)/2$. But the next tile along the lower wall after the corner tile would have translated $u$ reading $b'$. The only possible nonintegral reading was $(n-1)/2$. This rules out a third answer.

We have proved the asserted classification provided the axes are identified. In practice both the complete smaller-rectangle test and the midpoint completion can be tried, checking all proposed tilings.

## Finding the axes in the odd rectangle

The generic situation is a surviving pair at distance $a$. It gives the axes directly. We must distinguish this from the exceptional cases using the observations alone. A pure grid with noncollinear survivors retains a closest pair. In a mixed picture let $X$ be the erased tile and suppose it meets every distance-$a$ pair.

**A frame dimension equals $b$.** In the column description above, every stack contains a pair and two different stacks give disjoint pairs. There can therefore be just one stack, with at most three tiles. The single columns cannot be adjacent, since the missing tile must be in the stack. Thus at most one single occurs on either side of it. For odd $N\ge5$ only the three-tile stack between two singles remains, with the middle tile erased. In short-side units the survivors are $(0,\pm1),(\pm2,0)$ up to a rigid motion. Their least distance is two, still along a frame axis.

**Both dimensions exceed $b$, and $b\ne2a$.** Make $X$ horizontal. The blocked-run argument for the square again forces aligned horizontal pairs at the bottom and top, both containing $X$. Thus $H=2a$ or $3a$. A vertical line through any vertical tile must have total length at least $b+a>2a$ since $H>b$, so $H=3a$. Such a line cannot contain just one vertical tile, as $3a=b+ja$ with $j\ge1$ and $b>a$ would force $b=2a$. It must contain two, with $b=3a/2$ and no horizontal tiles.

Consequently each vertical line avoiding edges sees either three horizontal tiles or two vertical ones. Each band of one type is a grid since the tiles stack from the bottom of the frame. The stack of three horizontal tiles must be unique and $X$ its middle tile. Two adjacent stacks of vertical tiles would leave a closest pair, so only one such stack is possible on each side. With $X$ at zero and $a=1$ we have

$$
(0,\pm1),\qquad(5/4,\pm3/4),\qquad
\text{possibly also }(-5/4,\pm3/4)
$$

up to reflection. The two closest directions have slopes $1/5,-1/5$. They are neither parallel nor perpendicular. Their angle bisectors give the frame axes. These pictures have $N=5$ or $7$.

**Both dimensions exceed $b$, and $b=2a$.** Take $a=1$. The sides of the frame are integers with product $2N$. Exactly one is even and is twice an odd integer. Since both dimensions exceed two, the even side is at least six and $N\ge9$. We claim the least remaining distance is $\sqrt2$. As in the square, opposite orientations have distance at least $\sqrt{5/2}$, and equal orientations have integral coordinate differences.

Choose a wall of length at least six which does not touch $X$ and call it the bottom. We allow $X$ to have either orientation in these axes. Suppose no distance-$\sqrt2$ pair survives either. Bottom vertical tiles cannot be adjacent. Above each maximal bottom run of horizontal tiles, any horizontal tile of the next layer is aligned with a lower tile or offset by one. Thus it must be $X$. A layer all of verticals would also have to contain $X$ because it has at least two neighboring tiles. The blocked widths are disjoint, so there is just one bottom run. Its width is at least four since at most one vertical tile can occur at either end. A layer all of verticals would now give two disjoint neighboring pairs. Therefore the next layer contains just one horizontal tile $X$, with at most one vertical at either end. Width forces the bottom order vertical, horizontal, horizontal, vertical, and above the central run the order vertical, $X$, vertical. The adjacent inner and outer vertical tiles at the left differ in center coordinates by one in each direction, a contradiction. This proves the claim.

To separate this diagonal case from the generic axial case, first try the closest line and its perpendicular as axes. Let $\delta$ be the observed least distance. Inspect the first gaps at both ends of each diagonal list, counting ties as zero gaps.

* In the diagonal domino case $\delta=\sqrt2$ in short-side units. The trial diagonal readings are the original $\sqrt2x,\sqrt2y$ up to signs and interchange. At least two walls avoid $X$, each with at least two tiles along it. At such a wall the two nearest tile centers have distances from the wall differing by at most $1/2$, since the wall tiles themselves have distances $1/2$ or one and no tile can lie closer than $1/2$. Thus at least two of the four gaps are less than $\delta$.
* In the generic case $\delta=a$. Each preserved corner gives a first gap at least $a$ after erasure. If at most one corner is lost this covers at least three of the four ends. If two are lost, the smaller complete rectangle has all four gaps equal to $a$.

Thus nonperpendicular distinct shortest directions give the bisectors. Otherwise, for $N\ge9$ rotate the trial axes by $45^\circ$ exactly when at least two first gaps are below the shortest distance. In all other cases use the trial axes directly. With the axes fixed the preceding section proves Theorem 2. $\square$

## Collinear survivors

If parallel strips were allowed in an unknown rectangle, their common span would remain a free parameter. Exclude strips and take odd $N\ge5$. If the four corner tiles were distinct, three distinct exposed centers would remain after one erasure and could not be collinear. Thus a spanning tile occurs. Again take the short side as unit and use single columns and stacks.

If a stack retains two centers, the entire surviving line must be its column. There was exactly one stack and one single column, the latter erased. Otherwise every stack retains at most one center. There must then have been one stack of size two, with one of its centers erased, and at least three singles. The single centers lie on the horizontal midline while the remaining stack center is off it, impossible. Conversely the one-stack picture gives $N-1$ equally spaced centers in a square of side $N-1$. A spanning tile can be added along either of its two walls parallel to the stack. These are exactly the two nonstrip reconstructions.
