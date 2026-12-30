# A triple-angle proof of rectangular rigidity

[Odd area and rotational symmetry](README.md) · [The third edge moment](../../Proofs/Polygon-Constraints/Third-Moment.md)

Cut a regular hexagon into three congruent pentagons by joining its center to the midpoints of alternate sides. No two sides of one pentagon are parallel. Could we allow such pentagons as fillers in an odd dissection of a rectangle, even when they occur separately and never come together to make a hexagon?

The answer follows from a change of direction. Keep the length of every edge and replace its argument $\theta$ by $-3\theta$. The five directed edges of the pentagon now cancel in opposite directions. Its lack of actual parallel sides no longer matters.

## 1. The result

A tiling is a finite cover by compact convex pieces with nonempty, pairwise disjoint interiors. We allow reflections, partial edge contacts, T-junctions and any number of pieces at a vertex. Each piece is a polygon. Indeed, the intersection of two pieces lies on a line, since three noncollinear common points would give common interior. Every boundary point of a piece in the interior of the frame belongs to another piece, by finiteness and closedness. Thus finitely many lines cover its boundary. Merge adjacent collinear sides to obtain the **whole sides**, and subdivide at junctions when adding edge contributions.

**Theorem.** In a rectangular frame, designate a nonempty family of similar tiles. Suppose there is a unit of area in which their areas are positive integers of odd sum. Allow each remaining piece, called a filler, to be any of the following.

1. A rectangle, in any orientation.
2. A convex polygon invariant under rotation through $2\pi/r$ for some even $r\ge4$. In particular, every regular polygon with an even number of sides is allowed.
3. A convex polygon $P$ with no acute angle, all of whose side directions differ by multiples of $30^\circ$, satisfying $\sum_{\partial P}\ell e^{-3i\theta}=0$. Here $\ell$ is the side length and $\theta$ the direction in a counterclockwise traversal. The initial direction may be chosen independently for each filler.

Then **every piece is a rectangle parallel to the frame**.

The fillers may touch one another or the frame. Their sizes and the orders $r$ may vary. Only the areas of the designated tiles enter the arithmetic hypothesis. In particular, the theorem applies to an odd number of congruent tiles. It also applies if their linear scales can be normalized to positive integers $s_i$ of odd sum, since $\sum s_i^2\equiv\sum s_i\pmod2$. The area formulation also allows, for example, areas in ratio $1:2$, for which the two linear scales have irrational ratio.

For classes 1 and 2 alone, [the proof by recovering right angles](Rotation.md) gives this conclusion. For the larger class we will use the geometry of the hexagon twice. It suggests a change of direction under which every piece ought to close, and it tells us what to charge for a turn in the wrong sense. The point is to prove closure for each piece separately. For their sum it follows at once by cancellation.

## 2. A pentagon and the regions swept out by its translates

Use a regular hexagon of side two. One of the three pentagons in the opening construction has successive vertices

$$
(0,0),\quad (3/2,\sqrt3/2),\quad (1,\sqrt3),\quad
(-1,\sqrt3),\quad (-3/2,\sqrt3/2).
$$

Set $h=\sqrt3$. Its directions in degrees and lengths are

$$
\begin{array}{c|rrrrr}
\theta&30&120&180&240&330\\ \hline
\ell&h&1&2&1&h .
\end{array}
$$

The five directions are distinct modulo $180^\circ$. The pentagon has a mirror axis but no center of symmetry. Replacing $\theta$ by $-3\theta$ gives the walk

$$
\downarrow h,\quad \rightarrow 1,\quad \leftarrow 2,\quad
\rightarrow 1,\quad \uparrow h .
$$

It closes and its signed area is zero. Its original exterior turns consist of two right angles and three $60^\circ$ turns. Thus it belongs to class 3.

More generally, for $t\ge0$ let $P_t=\{p+(u,0)\mid p\in P,\ 0\le u\le t\}$, the region swept out by translating the pentagon a distance $t$ parallel to its base. For $t>0$ the lower vertex becomes a horizontal segment of length $t$ and the opposite horizontal side grows to length $2+t$. The other sides are unchanged up to translation. The transformed walk is now

$$
\rightarrow t,\quad \downarrow h,\quad \rightarrow 1,\quad
\leftarrow(2+t),\quad \rightarrow 1,\quad \uparrow h .
$$

It still closes. Its signed area is $-th$, as the downward side has abscissa $t$ and the upward side has abscissa zero. One original $60^\circ$ turn has split into two $30^\circ$ turns. Hence each $P_t$ belongs to class 3. Rotating, reflecting or rescaling preserves the closure condition. In the theorem **a single copy of any of these shapes already prevents a tiling**, since none is a rectangle.

There is also a direct dissection of $P$. Join its lower vertex to both endpoints and the midpoint of its upper horizontal side. This gives four congruent right triangles with legs $1,\sqrt3$. They fit exactly into the four gaps of the tight rectangular bounding box of the original hexagon.

## 3. What the triple-angle change detects

We need two facts about this change. The first is local to a single polygon. The second uses the entire tiling.

**Area comparison.** If a convex polygon closes after the change $\theta\mapsto-3\theta$, the signed area of the transformed walk, in its original traversal order, is at most the original area.

**Proof.** For a closed walk with consecutive edge vectors $v_i$, twice the signed area is

$$
\sum_{i<j}\det(v_i,v_j).
$$

This follows by writing each vertex as the sum of preceding steps in the shoelace formula. Cut the direction circle by a diameter avoiding all side directions. Convexity puts the sides in each open semicircle in one consecutive run. Start the cyclic traversal at the beginning of one run. The two run sums are opposite, so the mixed terms between the runs total zero. This holds in both walks, since both close and the same two runs are used.

For two sides in the same run in traversal order, let $\delta\in[0,\pi)$ be their original angular difference. The old determinant minus the new one is

$$
\ell_i\ell_j(\sin\delta+\sin3\delta)
=4\ell_i\ell_j\sin\delta\cos^2\delta\ge0.
$$

Summing proves the comparison even if the transformed walk crosses itself or doubles back. $\square$

**Closure criterion.** A rectangular tiling by convex polygons consists entirely of frame-parallel rectangles if and only if every piece closes under $\theta\mapsto-3\theta$.

**Proof.** Choose axes parallel to the frame. For a directed elementary segment of length $\ell$, the original vertical displacement minus the transformed one is

$$
d=\ell(\sin\theta+\sin3\theta)
 =4\ell\sin\theta\cos^2\theta .
$$

Reversing a segment negates $d$. Under the closure hypothesis $d$ sums to zero around each piece, hence around every cycle of the tiling graph. For a simple cycle sum the boundaries of the enclosed pieces and cancel the internal edges. Every closed walk decomposes into simple cycles and backtracking steps. Integrating from a frame vertex gives a well-defined potential $H$ on the vertices. It is zero along the frame.

At an interior vertex some outgoing segment goes up or horizontally to the right. Otherwise the finite fan of rays would leave a gap greater than a straight angle, contrary to convexity. Each such step strictly increases the lexicographic pair $(y,x)$, so a path following this rule must reach the frame. On the path $H$ is nondecreasing, hence the initial value is at most zero. Going down or horizontally to the left gives the reverse inequality. Thus $H$ is zero everywhere, and no sloping segment can occur since it would have $d\ne0$. Convexity makes each piece a rectangle. Conversely the transformation fixes the four frame directions. $\square$

The proof uses only one scalar equation per tile. In fact, it suffices that the quantities $\sum_{\partial P}(\Delta y)^3/\ell^2$ all have the same weak sign. They sum to zero by cancellation across seams and opposite frame sides, so each vanishes. Subtracting from $\sum_{\partial P}\Delta y=0$ gives the required equation $\sum_{\partial P}\Delta y\cos^2\theta=0$. A [quantitative version](../../Proofs/Polygon-Constraints/Third-Moment.md) bounds the length of any sloping side by the third moments of the pieces.

**An alternative proof by area.** If all the transformed walks close, integrate their vectors on the tiling graph to assign a new position to each vertex. As before, the sum around any cycle is zero. The frame is fixed and the internal edges cancel in the sum of the signed areas. Hence the area comparison is an equality on each piece, for every choice of the cutting diameter. Any two nonparallel sides of a piece fit in some open semicircle. Their determinant difference must vanish, so $\cos\delta=0$ and they are perpendicular. Each piece is a rectangle. A positive-length contact propagates its two axes to its neighbor. Every piece is reached from the boundary by crossing such contacts along a path avoiding vertices. This gives the required alignment. $\square$

## 4. Cancellation on a circle of directions

We give the [square-root cancellation argument](Directions.md) here to make the proof self-contained.

**Weighted cancellation lemma.** Let $P_1,\ldots,P_N$ be permutation matrices on $2^k$ equally spaced points of a circle induced by rotations or reflections, and let $a_1,\ldots,a_N$ be positive integers with odd sum. The real matrix

$$
\sum_i\sqrt{a_i}\,P_i
$$

is invertible.

**Proof.** Work first over $\mathbb F_2$ and keep just the matrices with odd $a_i$. There are an odd number of them. If a nonzero vector lies in the kernel of their sum, add entries at opposite points to obtain a vector on a circle of half the size. Rotations and reflections preserve antipodal pairs, so the new vector lies in the kernel of the sum of the induced permutations. If the new vector is zero, the entries within each opposite pair were equal. Taking their common values instead gives a nonzero vector with the same cancellation. Iterating gives a nonzero entry killed by an odd sum of identity maps, a contradiction.

For the square-root weights put $F(X)=\det(\sum_i X_iP_i)$. The product

$$
\prod_{\epsilon\in\{-1,1\}^N}
 F(\epsilon_1X_1,\ldots,\epsilon_NX_N)
$$

is an integer polynomial in the $X_i^2$, by invariance under each sign change. Modulo two it equals $F(X)^{2^N}$. On setting $X_i^2=a_i$ the product is therefore an odd integer, since modulo two we can evaluate at $X_i=a_i\bmod2$ and use the preceding paragraph. Its all-positive factor is nonzero. $\square$

For integer linear scales with odd sum there is an elementary shortcut. Replace each permutation by as many copies as its scale, then apply ordinary odd cancellation. Indeed, a singular integer matrix has a nonzero rational kernel vector, which scales to a primitive integral one and remains nonzero modulo two. The repetition is used in the length equations only. Each physical tile contributes its area just once.

## 5. The angle equations and their labels

In §§5–8 use a right angle as unit, so directions lie in $\mathbb R/4\mathbb Z$. Write $\alpha_j$ for the true exterior turns at the genuine corners of all pieces, and $x_j$ for formal turns at those corners. At a straight subdivision point use zero. Call the designated tiles *targets*. Fix a similarity from the prototile to each target, specifying the correspondence even for repeated angles.

Let $V$ be the affine space defined by the following equations.

* The turns around each piece sum to four.
* At a junction omit straight angles. If the remaining $b$ interior angles sum to $h$, their formal exterior turns must sum to $2b-h$. Here $h=1$ at a frame corner, $h=2$ on an open wall or at an interior T-junction, and $h=4$ at an ordinary interior vertex.
* Identify corresponding target turns. Fix all turns of rectangles and class 3 fillers at their actual values. On a class 2 filler identify corresponding turns under its specified rotation.

If a filler fits more than one class, choose one description and use it throughout. The system is rational, since class 3 turns are $1/3,2/3,1$ and no actual angle of a class 2 filler need be specified. The true vector $\alpha$ solves it, so a rational solution exists by elimination. Formal turns are allowed to have either sign.

**Consistent directions.** For each $x\in V$, correct the actual directions of the elementary segments so that traversing a piece counterclockwise now turns by $x_j$ at each corner. One way to construct the corrections is to join the midpoints of successive segments inside each piece by arcs forming a simple cycle. Write $x_j-\alpha_j$ on the arc across the corner in counterclockwise traversal, with the negative increment in reverse. Use zero at a subdivision point. Arcs within each piece have disjoint interiors.

The bounded faces of this midpoint graph surround pieces and interior junctions. Their sums are zero by the first two sets of equations. The graph is connected, since interior points of two pieces can be joined by a path avoiding the finitely many vertices and crossing seams transversely. Hence integrating the arc increments gives a single correction at each midpoint. The junction equations along the boundary make the corrections at successive frame midpoints equal. Normalize them all to zero. Adding this correction to either directed angle of its segment preserves the difference of two on reversal, gives the required turns and leaves the frame fixed.

**Length balance.** Take any $x\in V$ and any integer $q$ with

$$
q\equiv1\pmod4,\qquad 3\mid q,\qquad qx_j\in\mathbb Z[1/2]\quad\text{for every }j.
$$

The multiplier may be negative. Multiply the corrected directions by $q$ modulo four and call the resulting values labels. The dyadic rationals $\mathbb Z[1/2]$ are the fractions with power-of-two denominators. Starting from a horizontal frame edge, we reach each label by adding finitely many dyadic turns and half-turns. Hence all labels lie on one circle of $2^k$ equally spaced points for some $k$. Reversal adds two and the four frame labels remain $0,1,2,3$.

For a piece $P$ traversed counterclockwise, put

$$
f_P(s)=\sum_{\text{label }s}\ell-
        \sum_{\text{label }s+2}\ell .
$$

The sum of the arrays $f_P$ over all pieces is zero. Every internal segment cancels against its reverse, and the opposite walls cancel. In fact **every filler has zero array on its own**.

For a rectangle or a class 2 filler, opposite sides have equal lengths and their labels differ by two. Indeed the two halves of the turn sequence agree and each has sum two. For class 3, write $q=-3+12j$ with $j\in\mathbb Z$. All its turns are fixed multiples of $1/3$, so $q$ acts on the differences of successive directions exactly as $-3$ does modulo four. The labeled directions are the triple-angle directions up to a common rotation. They lie on two perpendicular axes. By the assumed vector closure the length sums on each axis must balance separately. This is the step that allows a filler with no parallel sides.

Now normalize the similar prototile to unit area in the chosen area units, so the linear scales are $\sqrt{a_i}$. The arrays of the designated tiles are one common array multiplied by these scales and permuted by rotations or reflections. For a reflected copy the reversal of traversal adds another half-turn, still a circle symmetry. Whole sides have constant labels, so the subdivisions need not correspond between copies. Applying the weighted cancellation lemma to the remaining sum gives

$$
f_P(s)=0\quad\text{for every piece and every label }s.
\tag{1}
$$

This identity holds for **every** admissible pair $(x,q)$.

## 6. Four distinguished sides

Which multiplier should we use? We want $q=-3$, but we do not yet know that there is an $x$ for which this choice works. Take the **least** positive integer $d$ such that

$$
d\equiv3\pmod{12},\qquad d x\in\mathbb Z[1/2]^s
\quad\text{for some } x\in V,
$$

where $s$ is the number of turns. Such integers exist. If $u$ is the odd part of a common denominator of a rational solution, $3u^2$ will do. Set $q=-d$.

For this fixed $d$ we may choose $x$ as close to the true turns $\alpha$ as we please. Indeed, the vector space parallel to $V$ has a basis of integral vectors. Starting with any solution allowed above, write the difference to $\alpha$ in this basis and approximate the coefficients by dyadic rationals.

Here is how close we want to be. For each pair of sides of a piece, let $L$ denote the sum of the intervening turns, read in boundary order. Choose $x$ so that

$$
-3L(x)\equiv2\pmod4\quad\Longrightarrow\quad
-3L(\alpha)\equiv2\pmod4 .
$$

This merely avoids new coincidences. Whenever the congruence fails at $\alpha$, it fails throughout a neighborhood of $\alpha$, and there are only finitely many pairs. The condition will come into play once we know that $d=3$.

Retain just the integer labels, replacing $0,1,2,3$ by steps of their actual lengths pointing east, north, west and south. Replace other steps by zero. Equation (1) closes each walk.

Integrating the steps on the tiling graph gives single-valued coordinates $(X,Y)$ by the same cycle argument as in §3. The frame stays fixed. The signed area of each resulting walk is

$$
J(P)=\sum_{\text{north}}X\ell-\sum_{\text{south}}X\ell .
$$

The formula is the integral of $X\,dY$ and remains valid for walks with crossings and retraced segments. Cancellation at seams gives

$$
\sum_P J(P)=\operatorname{area}(\text{frame})=\sum_P A(P),
$$

where $A(P)$ is the actual area. We show $J(P)\le A(P)$ for every filler.

* For a rectangle either every step survives or none does. Thus $J=A$ or $J=0$.
* On a class 3 filler the labels differ by integers, so again either all survive or none do. When all survive, the walk is the triple-angle walk up to rotation. The area comparison of §3 applies.
* Let a class 2 filler have perimeter $P_0$. Denote the total eastward and northward lengths by $a$ and $b$. By (1) the opposite totals are the same, so $2(a+b)\le P_0$. The horizontal span of the walk is at most $a$. Taking its leftmost abscissa as zero gives $J\le ab\le P_0^2/16$.

For the last case, let $\rho$ be the least distance of the rotation center from a supporting side line. The $r$ rotations of a minimizing line bound a regular circumscribed $r$-gon containing the filler. Cutting a convex polygon by a half-plane replaces a boundary arc by a chord and cannot increase the perimeter. Hence

$$
P_0\le2r\rho\tan(\pi/r)\le8\rho,
$$

since $\tan x$ lies below its chord on $[0,\pi/4]$. Triangulating from the rotation center gives $A\ge\rho P_0/2\ge P_0^2/16$. This proves the comparison for the last class as well.

The designated family has positive total actual area. Thus some designated tile has $J>0$. Since total northward and southward lengths agree, some northward step has larger $X$ than some southward step. Going from that southward step to that northward one around the boundary, we encounter an eastward step. Returning, we encounter a westward one. We have found four whole sides in cyclic order

$$
\text{east},\quad\text{north},\quad\text{west},\quad\text{south}.
$$

Only their labels matter. At this stage their actual directions could still be oblique. The four runs of turns between these sides each advance the label by one modulo four.

## 7. The one-third cost

On a circle of circumference four charge one per unit of forward motion and one third per unit of backward motion. The least cost of displacement $t$ is

$$
c(t)=\min\{t,(4-t)/3\}\qquad(0\le t\le4),
$$

extended with period four. Concatenating routes gives subadditivity. In particular $0\le c\le1$, $c(1)=1$ and $c(2)=2/3$. Put $y_j=c(qx_j)$.

**Lower bounds on pieces.** Each of the four runs just found costs at least $c(1)=1$. The same four runs on the prototile give the same lower bound on every designated tile, since corresponding formal turns agree, with the order reversed if necessary. Thus each designated tile costs at least four.

A rectangle costs four. On a class 3 filler the increments for turns $1/3,2/3,1$ are $3,2,1$ modulo four respectively, because $q\equiv-3\pmod{12}$. Their costs are precisely $1/3,2/3,1$. Each such filler therefore costs four, with its individual angles preserved.

For a class 2 filler, the $r$ repeated blocks of turns each have formal sum $4/r$. If $4\mid r$, group them into four quarters, each of label increment one and cost at least one. Otherwise $r=2m$ with $m\ge3$ odd. The label increment $2q/m$ of one block is dyadic, so $m\mid q$. Since $q/m$ is odd the increment is two modulo four. The whole filler costs at least $2m\,c(2)=4m/3\ge4$.

**Upper bounds at junctions.** If $b\ge h$, the cost is at most $b\le2b-h$. Because all genuine interior angles are less than two, the only remaining possibility is a full turn with $b=3,h=4$. Write the three label increments as representatives in $[0,4)$. Their sum is two modulo four. If it is two, charge all three by traveling forward. If it is at least six, charge all three backward for a total at most $(12-6)/3=2$. In either case the upper bound is again $2b-h$.

The total of the piecewise lower bounds equals the total of the junction upper bounds, since both equal the sum of the true exterior turns. Every bound is therefore attained. Corresponding target positions still agree, and each class 2 filler retains its prescribed repetitions. The other fillers retain their individual turns. Consequently

$$
y\in V,\qquad y_j\in\mathcal D:=\tfrac13\mathbb Z[1/2]
\quad\text{for every }j.
\tag{2}
$$

The factor three has two roles. It allows a half-turn label to cost $2/3$, which gives four on six equal blocks, and it clears the only possible odd factor in the denominators of the new solution.

## 8. Return to the actual directions

Equation (2) exhibits a solution for which $d=3$ works. By minimality we have been using $q=-3$ all along.

On any one piece, split sides if necessary and match equal lengths in opposite labels by (1). For each matched pair, the intervening turns satisfy $-3L(x)\equiv2\pmod4$. Our choice of $x$ in §6 ensures that the same is true of the actual turns. Thus the matched lengths cancel when the true directions are multiplied by $-3$. Every piece closes, and the criterion of §3 finishes the proof. $\square$

There is another way to arrange the argument. Begin with any admissible pair. Once (2) is known, approximate $\alpha$ by points of $V$ with coordinates in $\mathcal D$, using the integral basis as in §6 and starting at $y$. Apply (1) anew with $q=-3$ at each of these points. Rotate each closed walk so that its first side has the desired direction. In the limit the successive turns are the true turns multiplied by $-3$, and closure persists. Choosing the least $d$ saves this second application of the cancellation lemma.

## 9. Four changes to the hypotheses

The same hexagon illustrates why several superficially similar tiling questions have different answers. Use a unit-side regular hexagon centered at $(1,\sqrt3/2)$ in its tight frame $[0,2]\times[0,\sqrt3]$, with horizontal top and bottom sides.

**Change the frame.** The three pentagons of §2, now at half the scale, tile this hexagon by rotations through $120^\circ$. Thus an odd number of congruent convex pieces in a hexagonal frame need not have even a single pair of parallel sides per piece.

**Change the parity.** Use the rectangle as frame and keep the hexagon intact as a filler. The four remaining pieces are congruent right triangles with legs $1/2,\sqrt3/2$ and hypotenuse one. Here the designated family has even cardinality.

**Keep an odd count but change the scales.** Move the left wall to $x=-1/2$. Join the new lower left corner to $(1/2,\sqrt3)$ through the leftmost hexagon vertex $(0,\sqrt3/2)$. This cuts off at the upper left a right triangle with legs $1,\sqrt3$ and hypotenuse two. The lower left remainder is a unit equilateral triangle. Bisect it by an altitude, obtaining two right triangles of hypotenuse one. With the two unchanged triangles on the right we now have five similar tiles with scales $1:1:1:1:2$. Their primitive integral scale sum is six and their primitive integral area sum is eight. No common normalization to integers can make either sum odd.

**Allow odd-sided regular fillers.** Remove the hexagon from the original tight frame. Join $(1/2,\sqrt3/2)$ to the four corners and the midpoints of the top and bottom sides. Of the six resulting triangles, three are equilateral, of respective sides $1,1,\sqrt3$. The other three are congruent obtuse triangles with side lengths $1,1,\sqrt3$. Thus three congruent targets can coexist with equilateral triangular fillers.

The [hexagon completion problem](hexagon.md) asks which counts actually occur and when the same shape works at more than one count.

**Acknowledgment.** I thank Yubei Xiang for our collaboration on the related problem of tilings by an odd number of congruent pieces.
