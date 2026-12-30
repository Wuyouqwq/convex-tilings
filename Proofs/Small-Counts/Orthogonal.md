# Orthogonal tiles at five and seven

**Theorem.** If $p=5$ or $7$ congruent orthogonal polygonal disks tile a unit square, they form $p$ parallel strips of equal width.

Use the [boundary lemmas](Foundations.md). Suppose the tile is nonrectangular. Adjacency propagates the square axes. Each corner belongs to one tile. An axis-parallel supporting line through an orthogonal vertex contains one incident edge, so contact with a wall is a single interval of positive length. A tile's **box** is its smallest axis-aligned bounding rectangle. At a box corner belonging to the tile the two incident edges are called arms.

## A denominator for total sections

It suffices to rule out a rational example. Fix one copy as prototype, the signed permutation matrices $B_i$ of the placements, the translation variables and all vertex-coordinate comparisons on each axis, including the walls. Equalities and strict orders form rational linear conditions, so approximate free parameters by rationals. Increasing piecewise linear maps on the two axes send the old coordinates to the new ones. Their product carries the entire dissection to the new one, preserving contacts and nonrectangularity.

Scale to an integer square of side $L$. For $Z^v=X^{v_1}Y^{v_2}$ let $P$ sum the monomials of the prototype cells indexed by their lower left corners. On cell indices placements act by $v\mapsto B_i v+t_i$, absorbing any unit offset into $t_i$. Put $S(X)=1+\cdots+X^{L-1}$, $H=\langle B_i\rangle$, and $r=8/|H|$. Applying each $g\in H$ to the exponents of the tiling identity gives

$$
\sum_{h\in H}M_{g,h}hP=g(S(X)S(Y)),\qquad
M_{g,h}=\sum_{i:gB_i=h} Z^{gt_i}.
$$

Let $\Delta=\det M$, $\Delta_0=\Delta(1,1)$ and $V=\sum_i B_i$. On all eight signed permutation matrices the operator $f(g)\mapsto\sum_i f(gB_i)$ splits into $r$ coset copies of $M(1,1)$. An orthogonal basis consists of the constant function, the determinant sign, the axis-interchange sign, their product and the four matrix entries. Each row of entries contributes a block of determinant $\det V$. If $c$ is the difference of the counts preserving and interchanging axes, and $a,b$ are the respective sums of determinant signs, then

$$
\Delta_0^r=p\,c(a^2-b^2)(\det V)^2. \tag{1}
$$

All factors are odd, since $V$ modulo two is an axis permutation. The right sides of the polynomial system differ only by Laurent monomials. The adjugate gives $S(X)S(Y)\mid\Delta P$. Set $G_X=\gcd(S(X),\Delta)$ and similarly $G_Y$, taking monic factors. Unique factorization gives

$$
 G_XG_Y\mid\Delta,\qquad
 \frac{S(X)}{G_X}\frac{S(Y)}{G_Y}\mid P .
$$

These are integral Laurent divisibilities by primitivity. Thus $\delta_X=|G_X(1)|$ and $\delta_Y=|G_Y(1)|$ are odd. Setting $X=1$ shows each row count is a multiple of $L/\delta_X$, and similarly for columns. Back at unit scale, the **total** length cut from each tile by an axis-parallel line avoiding vertices has odd denominator. Inside the box projection it is positive by connectedness. Just inside a supporting line it equals the total contact length there. In particular no wall arm has length $1/2$.

If some placement interchanges axes, $\Delta$ is invariant under that interchange with possible inversions of variables, by simultaneous permutation of rows and columns. Hence $\delta_X=\delta_Y=\delta$. Evaluating both divisibilities gives $\delta^2\mid\Delta_0$ and $(L/\delta)^2\mid L^2/p$, so $p\mid\delta$. Among the four sign functions in (1), a sum divisible by $p$ requires the function to be constant one on $H$, since the identity is present. At most $r$ orthogonal functions are constant on its cosets. Thus $p\mid\det V$ by (1). The group consisting only of the identity and a diagonal reflection is impossible, since then $\Delta_0=p c$ with $0<|c|<p$.

We need two short refinements. Write $s$ for the smaller axis count.

* For seven mixed copies $|\det V|=7$. The absolute products of the two entry sums in a group of $j$ copies belong to $\{uv:0\le u,v\le j,\ u\equiv v\equiv j\bmod2\}$. The determinant is the signed difference of the two products. For counts $(6,1),(5,2),(4,3)$ the only possible positive multiples of seven are respectively $\{7,35\},\{7,21\},\{7\}$. Either exceptional value requires constant matrices within both groups, with the products of their two signs equal. With the identity present this is the excluded diagonal-reflection group. No entry of $V$ vanishes, since seven cannot factor into two integers at most six. If $s=2$ the two minority matrices are identical.
* For either prime, if the counts differ by one then $\delta=p$. At five the products have absolute values $1,3,9$ and $0,4$, so $|\det V|=5$. In (1) the possible absolute values of $a^2-b^2$ are $1,3,5,9$ at five and $1,3,5,7,9,15$ at seven. At five a value nine would require the two interchanging or preserving minority matrices to have opposite determinants, forcing a zero entry and ruling out determinant five. At seven a value nine requires the four signs to sum to zero and the three to agree. The corresponding entry products are then $0,\pm4$ and $\pm1,\pm9$, which cannot differ by seven. A value $p$ forces a nonconstant sign character of the full group to be trivial on $H$, so $r\ge2$. In all cases $\delta^{2r}\mid p^3|a^2-b^2|$ gives $\delta=p$.

## Walls with two pieces

If a tile spans the square, a corner tile does too. Say the bottom left tile spans horizontally with height $q$. Unless it includes the bottom right corner, an interior arc from its corner to the interior of its right-wall contact, of maximum height less than $q$, traps the bottom right tile below that height. Every tile has height at least $q$. Thus the bottom is entire. All copies have unit edges, necessarily parallel since a vertical one would meet the occupied bottom or force a tile to contain opposite corners. Cut along all spanning edges. Each tile lies in one band and supplies a whole bordering edge, so each band holds at most two tiles. Oddness forces a rectangular singleton. The same band argument works in a rectangle when every tile has a vertical edge spanning its height.

Both spans are therefore less than one. The four corner tiles are distinct. Each other tile meets at most one wall. If it met adjacent walls an interior arc between interior points of the two contacts would have both coordinate maxima strictly below the far sides of its box, measuring from the common corner. It traps a corner tile in a smaller box area. Thus at least $8-p$ walls consist of just the two corner arms.

We show that a two-piece wall always uses **different prototype axes**. Temporarily scale the square to side $p$. Suppose the bottom tiles have the same horizontal prototype axis, with box width $w$ and height $q$. The arms differ, so $w>p/2$. The sources are distinct and cannot lie on one horizontal box side, since contact would then fill it. Nor are they opposite box corners. Otherwise arcs from $(0,0)$ to $(w,q)$ and $(p,0)$ to $(p-w,q)$ alternate on the boundary of the bottom band. We reuse this crossing test below.

The sources thus share a vertical box side, which is full. The tiles are half-turn images and the opposite arms also fill the width at height $q$. The upper band must have room for a tile since $q<p$, so $\min(w,q)\le p-q$ and $q<p/2$ by the half-length exclusion. Every tile in the lower band must touch bottom. The two tiles exhaust it, so area gives $q=2$.

For five the remaining rectangle is $5\times3$. Some tile has two corners and must fill a vertical wall, hence $w=3$. Say it is the left wall. If the two right corners have different tiles, neither reaches $x<2$, forcing the left tile to fill its box. If the right wall is entire, the third tile covers the whole open strip $2<x<3$ and has height three. All three therefore have a spanning vertical edge and the band argument applies.

For seven the remaining rectangle is $7\times5$. Call a tile horizontal when its width is $w$. If all are horizontal, or $w<5$, the corners have distinct tiles and the fifth meets at most one wall. One horizontal wall has two pieces, both horizontal since a vertical and a horizontal tile then cannot span seven when $w<5$. This again cuts off a band of height two, leaving three horizontal tiles unable to occupy four corners in the $7\times3$ remainder.

Hence $w=5$ and some vertical tile spans the height in a box $[d,d+2]\times[0,5]$. An arc in it joining the horizontal walls separates the sides. Horizontal tiles touching both vertical walls would require $d+2\ge5$ and $7-d\ge5$, impossible. One wall thus uses only vertical tiles, whose coincident boxes have area ten, less than two tile areas. It is entire. The prototype now has a full long arm of five, the other long arm of two from the original bottom pair, and exactly three occupied box corners.

If all tiles are vertical use the band argument. Otherwise a full vertical edge of five cannot be internal. A horizontal tile needs width five on one side and a vertical tile needs at least two on the other, leaving a region of area ten, not divisible by seven. Thus only one or two vertical tiles occur, along the outer walls. Each horizontal wall needs at least three units from horizontal tiles. Their contributions are five or two. Two contributions of two force overlapping full arms on the opposite sides of their boxes, while five plus two leaves no space for a vertical tile. So horizontal tiles give five per wall. The vertical tiles must give four in total, but each gives two plus a positive amount strictly less than two. This finishes the two-piece assertion.

## Five copies

At most one wall has a gap between corner arms. Since each corner uses both axes, the counts of walls with two arms of either same axis agree. Thus all walls use different axes. Call a wall *filled* when its two corner arms alone cover it. Choose the fifth tile $T$ anew as prototype, with the identity as its placement. Rotate the square so that the width $w$ of $T$ is at least its height $h$. Even when $w=h$, keep the two prototype axes distinct. After reflection if necessary the outgoing arm at each corner in counterclockwise order uses the width axis. Number corners from zero at bottom left. Odd corners interchange axes, giving counts three and two. Apply (1) with this choice of prototype. We have $|\det V|=5$ by the preceding product test. Neither off-diagonal entry can vanish, since a product of two members of $\{\pm1,\pm3\}$ cannot have absolute value five. Thus the two interchanging matrices coincide and $b^2=4$. Now $|a^2-b^2|$ is three or five. In the latter case all five determinant signs agree, so $H$ consists of rotations and $r\ge2$. Together with $5\mid\delta$ and $\delta^{2r}\mid5^3|a^2-b^2|$ this gives $\delta=5$ in either case.

The odd corners therefore use opposite box corners. Every box side has been placed on a wall and has connected contact. Denote horizontal and vertical contact lengths by $A_\pm,B_\pm$. A filled wall gives $w+h\ge1$. At equality a pair of opposite filled walls forces the two odd tiles to supply parallel full box sides. All box corners then belong to the tile, forcing the rectangle by connected contact on all sides.

Hence $w+h>1$. Take the two vertical sections at $x=h-\varepsilon$ and $x=1-h+\varepsilon$, with $\varepsilon>0$ sufficiently small and generic. Both lie in $(1-w,w)$. Each cuts the bottom left tile, the top right tile and $T$, since all three project onto intervals of length $w$. Each contributes at least $1/5$. The sections also cut the odd corner tiles just inside their respective far supports. Since those two placements have identical matrices, we obtain the two different contact lengths $A_+,A_-$, each at most $2/5$.

Write $[u,u+w]$ for the horizontal projection of $T$. The lines at $u+\varepsilon$ and $u+w-\varepsilon$ are within $1-w+\varepsilon<h$ of the left and right walls respectively. Each meets both corners on the nearer wall. Hence $B_\pm\le3/5$. On a filled wall an $A$ and a $B$ sum to one, forcing $h\ge3/5$. Now both of our first two sections cut both odd corner tiles as well. All five contributions must be $1/5$. Thus $A_\pm=1/5$, impossible on a filled wall.

This completes the five-copy case. For the remaining three box-corner configurations at seven continue to [Seven](Seven.md).
