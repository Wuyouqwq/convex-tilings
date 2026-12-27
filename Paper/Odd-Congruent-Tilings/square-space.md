[Contents](README.md) · [Odd rigidity](odd-rigidity.md) · [Right trapezoids](trapezoids.md)

# The square at fixed order

Throughout this chapter the frame is $[0,1]^2$ unless specified otherwise. The prototile space $\mathcal P_N$ carries the Hausdorff metric modulo isometries defined in the [introduction](README.md).

**Theorem 2.** Write $N=2^eM$ with $M$ odd, and let

$$
c(M)=\#\{(s,t)\in\mathbb Z_{>0}^2:s\le t,\ st=M\}=\lceil\tau(M)/2\rceil,
$$

where $\tau$ counts positive divisors.

- For $e=0$ the space consists of the $c(M)$ rectangles of side lengths $1/s,1/t$.
- For $e>0$ it consists of $c(M)$ disjoint closed arcs and finitely many isolated points. Each arc is a connected component. Two rectangles belong to the same component exactly when removing all powers of two from their reciprocal side lengths gives the same unordered pair.
- The isolated points admit an effective finite determination with $O(N^4)$ candidate shapes. Each isolated prototile has a real number field of degree at most two containing all its side lengths and every vertex coordinate of every tiling by that prototile.

The count concerns candidate shapes. The time needed to decide which candidates tile can be much larger.

## Whole edges and two colors

Use the graph whose vertices are distinct tile corners and whose edges join the two endpoints of each **whole** tile edge. Keep overlapping whole edges separate, even if part of one lies inside another. Do not split an edge where a different tile ends on it.

**Location lemma.** For a fixed convex $n$-gon, frame and number $N$, only finitely many tilings exist. Every tile corner can be reached from a frame corner in fewer than $nN$ whole edges.

**Proof.** Whole edges along the frame join all four frame corners. If another component existed, maximize on that component a linear function taking distinct values on the finite vertex set. Both arms of each tile corner there point strictly downhill. The angles together occupy strictly less than a half turn, contrary to the absence of a frame corner. This is the whole-edge argument of [Butler, Chung, Graham and Laczkovich, proof of Theorem 2](https://doi.org/10.1007/s00454-010-9249-0).

There are at most $nN$ vertices. Starting at a frame edge and following a simple path of positive-length tile contacts, one obtains all possible directions in at most $N$ tiles, allowing either orientation. The bounded whole-edge walks then give a finite list of possible positions. $\square$

Color unoriented edge directions with two colors, the frame axes receiving different colors. Suppose that on each tile one can select edges whose endpoints are precisely the corners where the two arms differ in color, each counted once. Around an interior point the number of color changes is even. Straight sectors cause no change. On an open frame side the two extreme rays agree in color, while at a frame corner they differ. Thus the selected edges have exactly four odd-degree vertices. Every component has even total odd-degree count, so a path of selected edges joins distinct frame corners.

**Rectangles.** All tiles in a rectangular tiling by congruent rectangles have axial edges, by contact propagation. Fix either side length $l$ and select a pair of opposite edges of length $l$ on each tile. The path just found has displacements in $l\mathbb Z^2$, so $1/l$ is an integer. Conversely the grid gives a tiling for every rectangle with sides $1/u,1/v$ and positive integers $uv=N$. Together with [Theorem 1](odd-rigidity.md) this proves the odd case. In particular an odd prime admits only equal strips, all parallel since perpendicular full-length strips would overlap.

## Triangle orders

By [Laczkovich, Theorem 3.6 and Corollary 3.7](https://doi.org/10.1007/s00454-012-9404-x), a triangle tiles a square by congruent copies precisely when it is right with rational leg ratio. Take the legs to be coprime integers $p,q$ and put $D=p^2+q^2$, $L=\sqrt D$. In these units all pairs of square side $S$ and tile count $N$ are

$$
\begin{aligned}
(S,N)&=(pqk,\,2pqk^2),\\
(S,N)&=(pqLk,\,2pqDk^2),
\end{aligned}
\qquad k=1,2,\ldots.
$$

The minimum is $2pq$. The second family is contained in the first for square $D$ and otherwise disjoint from it.

**Necessity.** A frame side is a concatenation of tile edges, so $S=x+yL$ for nonnegative integers $x,y$. Since $S^2=Npq/2$ is rational, $xy=0$ if $L$ is irrational. Otherwise $L$ is integral. Thus $S=h$ or $hL$ with $h$ a positive integer.

We prove $p\mid h$, assuming $p>1$. Reduce the ring $\mathbb Z[L,1/D]$ modulo $p$. When $L$ is an integer use its ordinary residue. Otherwise send $L$ to $q$, which satisfies $q^2\equiv D\pmod p$. In either case $D,q,L$ map to units of $\mathbb Z/p\mathbb Z$.

Unit direction vectors have components in this ring. Passing from edge to edge within a tile uses sines and cosines of absolute values $0,1$ or $p/L,q/L$ in either order. Starting at the frame, reduction therefore leaves one coordinate zero and the other a unit. Color a direction by the position of the nonzero coordinate. Reversal preserves color, and perpendicular directions differ. The length-$p$ vector disappears in the reduced triangle closure equation, so the other two edges have the same color. Hence the mixed corners are precisely the ends of the length-$p$ edge.

Selecting these edges gives a path between distinct frame corners all of whose steps vanish under reduction. The image of $S$ is zero and $p\mid h$. Exchanging the legs gives $pq\mid h$. Area now gives both displayed orders.

**Constructions.** Cut a grid of $p\times q$ rectangles along diagonals in the square of side $pqk$. For the second family, dilate this tiling by $L$. In each enlarged triangle drop the altitude to the hypotenuse. The smaller similar triangles have hypotenuses $pL,qL$, hence scales $p,q$ relative to the original tile. Subdivide a scale-$j$ triangle into $j^2$ copies by equally spaced parallels to its sides. Each enlarged tile now yields $D$ tiles. For this subdivision see [Snover, Waiveris and Williams](https://doi.org/10.1016/0012-365X(91)90110-N) and [Beeson, Theorem 6(i)](https://arxiv.org/abs/1206.2231v1).

**Coordinates.** After rescaling to the unit square all vertices are rational. All edges are parallel to rational vectors since the tangents of the direction changes are rational or infinite. On the rational span of the vertex coordinates and $1$, take any rational-linear real functional $\phi$ with $\phi(1)=0$. Replace each point $(x,y)$ by $(\phi(x),\phi(y))$. Each edge stays parallel to its former direction or collapses, and collinear subdivision points remain collinear. The three directed edges of each triangle must be multiplied by a common real scalar by closure. Their signed area is thus nonnegative. The frame collapses and the [area identity](odd-rigidity.md#two-integration-rules) forces every triangle to collapse. Connectivity then makes every transformed coordinate zero. All such functionals annihilate the original coordinates, proving rationality.

## Two kinds of arcs

Let $R(u,v)$ denote the rectangle with sides $1/u,1/v$ and $T(u,v)$ the right triangle with legs $1/u,1/v$. Both symbols allow the two arguments to be interchanged.

For even $N$ take an **ordered** pair $ij=N/2$. Vary $z$ from zero to one in the right trapezoid of height $1/i$ with bases

$$
\frac{1+z}{2j},\qquad \frac{1-z}{2j}.
$$

Two copies related by a half turn about the sloping side's midpoint make a $1/j$ by $1/i$ rectangle. A grid realizes all parameters. Interchanging $i,j$ gives the second part of

$$
R(i,2j)\longleftrightarrow T(i,j)\longleftrightarrow R(2i,j).
$$

The two parts coincide exactly when $i=j$. An interior trapezoid determines its height, sum of bases and difference of bases from its unique pair of parallel sides.

A second kind of arc occurs only for $N=4m^2$. Put

$$
a=\frac{1+z}{2m},\quad b=\frac{1-z}{2m},\quad s=a+b,\qquad 0\le z\le1.
$$

Take the convex hull of $(a,0),(0,0),(0,b),(s/2,s/2)$. Successive quarter turns about the last point give four tiles of a square of side $s$. Repeat in an $m\times m$ grid. The endpoints are

$$
R(2m,2m)\longleftrightarrow T(m\sqrt2,m\sqrt2).
$$

The triangle endpoint has irrational reciprocal legs and differs from all first-kind endpoints. The interior has precisely two opposite right angles, one with unequal arms that determine $a,b$. This distinguishes the interior points from one another and from all proper trapezoids.

At $z=1$ a short side vanishes but area is preserved. Moving finitely many points moves their convex hull in Hausdorff distance by at most the largest point displacement, by using the same convex combinations. Thus both constructions are continuous through their endpoints.

## Gluing by the odd factors

For $st=M$ with $s\le t$, write

$$
\begin{aligned}
R_r&=R(2^rs,2^{e-r}t) &&(0\le r\le e),\\
T_r&=T(2^rs,2^{e-1-r}t) &&(0\le r<e).
\end{aligned}
$$

The first kind of arc gives the chain

$$
R_0 - T_0 - R_1 - T_1 - \cdots - T_{e-1} - R_e.
$$

Indeed, if the odd parts of $i,j$ are $s,t$, put $r=v_2(i)$ to find the segment from $R_r$ to $T_r$. Reverse their order for the segment from $T_r$ to $R_{r+1}$. Every rectangle appears because one factor of $N$ must be even. Different unordered odd pairs cannot meet.

For $s<t$ the two odd parts distinguish the parameters, so no vertex repeats. For $s=t$ the identifications $R_r=R_{e-r}$ and $T_r=T_{e-1-r}$ fold the chain about its midpoint. Mirror segments have identical ordered trapezoid data. One half is a nontrivial interval, ending in a square if $e$ is even and in an isosceles right triangle if $e$ is odd. When $N=4m^2$ the second kind of arc extends precisely the square end of this folded chain. Each resulting parametrization is a continuous injection of a closed interval into a metric space, hence a homeomorphism onto its image.

The [polygon bound](odd-rigidity.md#preliminaries), [quadrilateral restriction](quadrilaterals.md) and [pentagon exclusion](pentagons.md) leave only the cases considered here and in the next two chapters. [Chapter 3](trapezoids.md) supplies the finite exceptional set and the coordinate bound for proper right trapezoids. [Chapter 4](opposite-angles.md) leaves at most one further quadrilateral, the Reid tile. Its square has integer side $S$ in the indicated units, so $2S^2=7N$ gives $S=7k$, $N=14k^2$. This is a necessary condition. Its side lengths and propagated unit directions lie in $\mathbb Q(\sqrt2)$ after normalization. Apply the location lemma and the finite test of Chapter 3.

Triangles need only coprime $p,q$ with $pq\mid N/2$. Their side lengths lie in $\mathbb Q(\sqrt D)$ and their coordinates are rational. Thus only finitely many points remain outside finitely many pairwise disjoint compact arcs. Those points are isolated and every arc is a component. This proves Theorem 2. $\square$

### Examples

A right triangle with reduced leg ratio $p:q$, $p\le q$, is isolated exactly when

$$
p<q,\qquad p^2+q^2=D\text{ is nonsquare},\qquad N=2pqDk^2.
$$

In the first family the reciprocal legs $qk,pk$ give a trapezoid endpoint. In the second family nonsquare $D$ makes them irrational, leaving only $p=q=1$ as a possible second-kind endpoint.

The first isolated triangle occurs at $N=20$ with legs in ratio $1:2$. The unique arc visits

$$
R(1,20),\quad T(1,10),\quad R(2,10),\quad T(2,5),\quad R(4,5).
$$

At $N=36$ the pairs $(1,9),(3,3)$ give two arcs. The latter includes $R(6,6)$. For an isolated quadrilateral, take the Reid tile in a $21\times21$ square built from twenty-one six-piece rectangles. Its two right angles both have unequal arms. Repetition gives examples at $126k^2$.

## A sharp multiplicity bound

**Corollary.** Within one component, a specified perimeter or a specified diameter is attained by at most six prototiles. Both bounds are attained. A continuous motion of a tiling in the fixed square that keeps either quantity constant is constant.

**Proof.** Scale all tiles to area one. On a segment traversed from rectangle to triangle both perimeter $P$ and diameter $D$ increase strictly. For the trapezoid write $w=2/h$ for its base sum. The formulas for the two kinds of segments are

$$
\begin{aligned}
P_1&=h+w+\sqrt{h^2+w^2 z^2}, &D_1^2&=h^2+w^2(1+z)^2/4,\\
P_2&=2+2\sqrt{1+z^2}, &D_2^2&=2(1+z^2).
\end{aligned}
$$

Write $B(x)$ for the rectangle with sides $x,1/x$, and $C(x)$ for the triangle with legs $2x,1/x$. The unfolded chain consists of groups $B(x)\to C(x)\leftarrow B(2x)$ with $x$ doubling at each step. From a rectangle nearest to square move outward on either side. For reverse traversal replace $x$ by $1/(2x)$. In both directions the first step has $x\ge1/\sqrt2$. For $L=P$ or $D$,

$$
L(B(x))\le L(B(2x))<L(C(x))<L(B(4x)).
$$

The first comparison follows from aspect ratio and the second from strict monotonicity. For the last, $1/x\le2x$ gives triangle perimeter less than $8x$ and diameter at most $2\sqrt2 x$.

A value on one side meets at most two successive groups. If both are met, the value lies strictly below the far rectangle of the later group. That group contributes at most once, the earlier at most twice. Thus the two sides contribute at most six. Folding only identifies points, and when the second-kind segment is present the total is at most three plus one.

For sharpness take close distinct odd integers $s<t$, $N=16st$ and $x=\sqrt{t/s}$. The five successive rectangles on the corresponding component are $B(x/4), B(x/2), B(x), B(2x), B(4x)$. Pick a value strictly between $L(B(2))$ and $L(C(1))$. For $x$ sufficiently close to one it lies between $L(B(2y))$ and $L(C(y))$ for both $y=x$ and $y=1/x$. Each side contributes twice in its first group and once in its second, with all six distinct.

Finally, fixing the reading leaves only finitely many prototiles in the whole space. The location lemma gives only finitely many actual tilings, so an interval cannot move continuously through more than one of them. $\square$
