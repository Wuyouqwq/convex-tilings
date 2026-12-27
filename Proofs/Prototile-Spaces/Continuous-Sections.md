# When can one choose the whole tiling continuously?

Fix a rectangle $F=[0,X]\times[0,Y]$ in the plane and a positive tile count $N$. Tiles are congruent compact convex sets with interior. Reflections and partial edge contacts are allowed. The distance between two tilings is the minimum, over bijections between their tiles, of the largest Hausdorff distance of matched tiles. We keep the positions in $F$. The map $\pi$ forgets the arrangement and retains just the congruence class of one tile, at its actual size. A **section** chooses a tiling continuously for each shape in a given set.

Here is a first obstruction. At $N=12$ in a $12\times6$ frame, write $R$ for a rectangle and $T$ for a right triangle specified by its legs. Consider the chain

$$
T(3,4)\;-\;R(3,2)\;-\;T(6,2)\;-\;R(6,1)\;-\;T(12,1).
$$

Each dash represents a continuous family of right trapezoids. There is a section near every point. A section on the entire chain would require a tiling of the frame by $12\times4$ rectangles, impossible even by area. We prove this criterion, including the claim that backtracking cannot help.

## The rectangle test

Write $u\mid X$ if $X/u$ is a positive integer and $\langle u,v\rangle$ for all nonnegative integral combinations. A rectangle $u\times v$ tiles $F$ precisely when

$$
X,Y\in\langle u,v\rangle,\qquad
\text{each of }u,v\text{ divides at least one of } X,Y.
$$

To see necessity, propagate the axes across positive-length contacts. The contact graph is connected by a transverse polygonal path avoiding all vertices. Read both walls to get the sums. For each $\ell=u,v$ set $f(t)=\mathbf 1_{\ell\mathbb Z}(t)$. Assign $[a,b]\times[c,d]$ the value $(f(b)-f(a))(f(d)-f(c))$. Refinement by grid lines through all vertices proves additivity. Every tile has value zero, so the frame does too. This gives the divisibility. Conversely, use a grid if the two divisibilities can be assigned to different walls. If both lengths divide one wall, use the sum on the other wall to form strips and fill each strip with the complementary length.

## The extremal rectangle theorem

Let $N=2M$. For each $M$-tile rectangle tiling with tile $u\times v$, bisect each tile by a line through its center joining the opposite sides of length $u$ at distances $u(1+z)/2$ and $u(1-z)/2$ from the same end, $0\le z\le1$. Interchanging the roles of $u,v$ gives the other arc in

$$
R(u/2,v)\;-\;T(u,v)\;-\;R(u,v/2).
$$

For $u=v$ the two arcs coincide. On an open arc the bases and height recover its parameters. Thus distinct arcs meet only at endpoints. Each vertex has degree at most two, and at a degree-two vertex one neighbor increases the absolute logarithm of the side ratio. The graph is finite by the rectangle test and fixed area, so it has no cycles.

Take any nonconstant simple subarc of this graph. Complete any end segment used for a positive distance. Order the two dimensions at each vertex along the walk so that $R\to T$ doubles the first coordinate and $T\to R$ halves the second. This is possible because a nonreversing walk changes alternate coordinates. Squares and isosceles triangles can only occur at ends. Write $U,V$ for the coordinatewise maxima, attained last and first respectively.

**Theorem.** The following are equivalent.

1. The original subarc admits a section.
2. A continuous path of tilings projects onto exactly this subarc, allowing stops and reversals.
3. The rectangle $U\times V$ tiles $F$.

**Proof.** Given the large rectangles, take the grid of the two indicated dimensions in each large rectangle at each vertex. At a triangle vertex bisect each grid cell along a chosen diagonal. Use this same diagonal for both adjoining arcs. The moving cuts give a section, which in turn yields a path.

For necessity take interior points of the first and last used segments, in traversal order after time reversal if necessary. Restrict to an excursion from the first to the last which does not revisit either in its interior. A single segment already satisfies the test by construction. Fix a wall of length $L$. While the shape lies on an open segment, the numbers $p,q,b,c$ of long bases, short bases, perpendicular legs and sloping legs on this wall are locally constant. Indeed, take a convergent sequence, match the limiting tiles and pass to a subsequence with fixed incidences and order. The wall edges survive with positive length and still fill the wall. No further wall edge can enter. The edge types are distinguished by their incident angles.

On each maximal time interval in such a segment the parameter varies over a nontrivial interval. With base sum $w$ and height $h$,

$$
L=pw(1+z)/2+qw(1-z)/2+bh+c\sqrt{h^2+w^2z^2}.
$$

Two derivatives force $c=0$, then one gives $p=q$. The two contributions are $pw$ and $bh$. At the rectangle end each pair of bases becomes two edges of length $w/2$. At the triangle end the long base contributes $w$ and the short base disappears. Thus the contributions extend continuously across every internal vertex, with the coordinate order fixed above. The dimensions there are distinct. During a pause the same compactness argument for fixed edges applies. Each contribution takes only finitely many values, hence stays constant. Reading the first coordinate on the last segment and the second on the first gives $L\in\langle U,V\rangle$. Each extremal length divides a wall because it is a side of a tileable parent rectangle. The rectangle test finishes the proof. $\square$

## A sharp arithmetic version

For irrational $X/Y$ every such chain lifts. Otherwise both extremal lengths would have to divide the same wall. All intermediate lengths would then be rational multiples of that wall, contradicting the sum on the other wall.

For rational aspect ratio rescale and turn the frame to coprime integer sides $X=2^aP$, $Y=Q$, where $P,Q$ are odd. Write $N=2^e m$ with $m$ odd. All vertex dimensions are rational. Let $\nu$ be the exponent of two on rationals, with $\nu(0)=+\infty$. Then

$$
\text{a section exists}\quad\Longleftrightarrow\quad
\min\{\nu(U),\nu(V)\}\le0.
$$

Indeed two positive valuations exclude the odd wall. Conversely assume $\nu(U)\ge\nu(V)=b$ with $b\le0$. At the last vertex either wall has a representation $L=iU+jV/2^d$ with nonnegative integers $i,j$. The inequality $\nu(L-iU)\ge b$ forces $2^d\mid j$. Use the first vertex in the reversed case. If a chain fails, cut where the second valuation first drops from one to zero. The other valuation is still nonpositive, since both could not have been positive at the preceding vertex. Both resulting subchains lift, possibly to different tilings at the cut.

**Counting obstructions.** Define $E_m$ to count positive odd pairs $h<k$ such that

$$
hk=mP/Q,\qquad m\in\langle h,2k\rangle\cap\langle 2h,k\rangle .
$$

There are $\mathbf1_{e\ge a\ge1} E_m$ maximal chains without a section and $\mathbf1_{e=a\ge1} E_m$ points without a local section.

To verify the count put $S=a-e$. Stripping powers of two from the two ordered coordinates leaves $x,y$ with $xy=PQ/m$. The chain follows the sequence

$$
T_i=(2^i x,2^{S+1-i}y),\qquad
R_i=(2^i x,2^{S-i}y),\qquad T_i-R_i-T_{i+1}.
$$

Failure requires positive second valuation early and positive first valuation late. Both positive powers must divide $X$, so $a\ge1$. No vertex can have two positive valuations. The chain must therefore contain the minimal obstruction from $T_S$ through $R_S,\ldots,R_0$ to $T_1$, with $S\le0$. Its length in segments is $2(1-S)$. If $x=y$ a square or isosceles vertex would fold this walk back on itself.

Now $2x,2y$ divide $X$, so $h=P/x,k=P/y$ are odd integers. Reverse the walk to arrange $h<k$. At $T_1$ multiply the sum for $Q$ by $hk/P$ to obtain $m\in\langle 2k,2^S h\rangle$. Since $h$ is odd the coefficient of $2^S h$ is divisible by $2^{-S}$. This gives the first required sum, and the other endpoint gives the second. Conversely set $x=P/h,y=P/k$. Those sums supply both endpoint parents by the rectangle test. All intermediate triangle dimensions divide $X$ and are dyadic subdivisions of $x,y$, with $Q\in\langle x,y\rangle$. The neighboring rectangle vertices follow by bisection. The unequal odd parts prevent folding and uniquely specify this obstruction. Only a two-segment obstruction can fail locally.

The two representations of $m$ have opposite coefficient parities. Subtraction exchanges at least $\operatorname{lcm}(h,k)$ units of length, so $m\ge3$, with equality forcing $(h,k)=(1,3)$ and $P=Q=1$. The first local failure is at six tiles in a $6\times3$ frame on $T(3,2)-R(3,1)-T(6,1)$. The first everywhere locally liftable failure occurs at twelve tiles in the opening example. Both minima force aspect ratio $2$ up to rotation.

## Scope

The [fixed-layer classification](../../Paper/Odd-Congruent-Tilings/) supplies finiteness outside the moving families for a square. To pass to the entire prototile space in another rectangle one needs the analogous finiteness statement there. The other moving family itself causes no new obstruction. If $X=bs,Y=cs,N=4bc$ for positive integers $b,c$, it uses four quarter-turn copies in each square of side $s$. It admits an explicit section and attaches at the unique square-tile grid. Its other endpoint is an isosceles triangle whose putative square parent would have side $s/\sqrt2$, which does not divide the walls. An isolated shape admits a section by choosing any one tiling.
