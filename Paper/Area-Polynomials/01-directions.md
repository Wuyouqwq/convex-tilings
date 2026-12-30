# 1. A direction equation with at most five terms

[Area polynomials](README.md) · [Next. The degree bound](02-degrees.md)

We work with the square completions in the [statement of the theorems](README.md). The targets are mutually similar compact convex nonrectangles with interior. Fix a correspondence to the prototile for each target, including for a shape with an axis of symmetry. Let $I_+,I_-$ be the direct and reflected indices. Normalize the linear scales to $s_i=\sqrt{p_i}$, where $p_i$ is the area divided by the **sum of the target areas**.

**Direction lemma.** There is a power of two $m\ge2$ such that in the real algebra

$$
 \Lambda_m=\mathbb R[X]/(X^m+1),\qquad X^*=X^{-1},
$$

there are exponents $j_i$ and a nonzero $f$ with at most five nonzero coefficients in its representative of degree less than $m$, satisfying

$$
 L_+ f=L_- f^*,\qquad L_\pm=\sum_{i\in I_\pm}s_i X^{j_i}. \tag{1}
$$

The number of compass points is $2m$. The relation holds in the quotient ring, hence at *every* root of $X^m=-1$. Choosing just one root would lose information needed in Chapter 2.

## 1.1. Sides and small angles

Every target is a polygon. Two pieces with disjoint interiors have a separating line containing their intersection. Approach each interior boundary point of a piece from outside it. By finiteness and closedness another piece contains the point. Thus finitely many supporting lines, including the walls, cover its boundary. Their intersections with the piece are points or segments, whose endpoints have the piece as convex hull. Merge collinear consecutive sides.

Delete the rectangular fillers parallel to the frame, retaining the other fillers. The remaining union consists of closures of cells in a finite rectangular grid. On its highest horizontal line take a maximal nontrivial interval. Only targets can have sides there. At either end only the quadrant below the interval is available. Of the two end angles at each interior junction of the interval, at most one is obtuse. Thus if the interval comprises $p$ target sides it has at most $p-1$ obtuse ends. Some side has two nonobtuse ends.

Measure angles in right angles. At a vertex of the original subdivision discard straight angles, filler corners and the exterior sector. The remaining target angles have integer sum $h\le4$. With $l$ nonobtuse and $k$ obtuse angles there,

$$
 h\le l+\tfrac32 k.
$$

For $k=1,2$ use $h<l+2k$ and integrality. For $k\ge3$ use $h\le4$. Summing gives, for $n$ sides and $r$ nonobtuse angles per target,

$$
 2n-4\le r+\tfrac32(n-r),\qquad n+r\le8,\qquad r\ge2. \tag{2}
$$

In particular $n\le6$. At $n=6$ there is equality at every vertex. Replacing the two adjacent small angles by one each and all four obtuse angles by $3/2$ each preserves every vertex sum.

## 1.2. Assigning directions

Subdivide at every corner and endpoint of contact. Use one variable $x_j$ for the exterior turn at position $j$ of the prototile. Let $V$ be the set of assignments with total turn four and with the prescribed sum of interior angles $2-x_j$ at each vertex, keeping straight angles, filler corners and the exterior fixed. All targets use the same variables under their given correspondences. This affine system over the rationals has the true solution and therefore a rational solution. Formal turns may have either sign.

At each vertex $v$ label its outgoing rays in cyclic order by the accumulated formal sector angles modulo four, starting with any one ray labelled zero. Write $b_v(vw)$ for the label towards $w$. The increment

$$
 b_v(vw)+2-b_w(wv)
$$

changes sign on reversal and sums to zero modulo four around each face, by the total-turn equations. A simple circuit is a sum of the face boundaries it encloses. Thus the increment is a potential difference $u_w-u_v$. The directions $b_v(vw)+u_v$ reverse by adding two and are constant along a subdivided straight side. Fix the bottom wall pointing right at zero.

Choose a rational solution. Let $q\equiv1\bmod4$ be a positive odd integer clearing the odd parts of its denominators. Multiplication by $q$ modulo four puts all directions on a compass with $2m$ points for some power of two $m\ge2$. East, north, west and south are unchanged. Record a side of length $a$ at compass index $j$ as $aX^j$. Reversal negates it.

Sum the records on the prototile counterclockwise to get $f$. Use a prototile of area equal to the target area sum, and start its first side at index zero. Changing the initial direction multiplies by a monomial. Reflection conjugates the labels, and restoring counterclockwise traversal reverses the boundary. Thus the two kinds of target contribute $s_iX^{j_i}f$ and $-s_iX^{j_i}f^*$. Internal segments cancel in pairs. Opposite sides cancel on each rectangle and on the frame. This proves (1).

For $n=6$ use the replacement in §1.1. Starting with the side joining the nonobtuse angles, the directions are

$$
 0,\quad 1,\quad 3/2,\quad 2,\quad 5/2,\quad 3.
$$

The opposite of $3/2$ is missing, so $f\ne0$. There are at most four terms after reduction. For $n\le5$ only nonvanishing remains to be proved.

## 1.3. Why a choice with nonzero record exists

We give the argument for convex targets, adapting the [turn and signed-area argument](../Odd-Area/Rotation.md). Keep $q$ fixed. Among solutions with every $qx_j$ dyadic choose one minimizing the number of cyclic runs of corners on which $q\sum x_j$ is an integer. Include runs up to one circuit. Each sum counted is constant on $V$. Otherwise a homogeneous solution with integer coordinates changes it, by rational elimination. Adding a sufficiently small dyadic multiple loses that run and gains none. Enlarge the compass to fit the chosen solution.

Assume $f=0$. On every piece retain just steps with integer labels modulo four, sending them in the indicated cardinal directions with their true lengths. Set the remaining steps to zero. Each walk closes by the coefficient equalities, including after an arbitrary compass shift of a zero record. The walks integrate to consistent vertex coordinates by cancellation around faces. Write $J$ for signed area in these coordinates and $A$ for true area. Shoelace sums cancel along interior segments, even with backtracking. The frame stays fixed and each filler contributes either its true area or zero. Consequently

$$
 \sum_{\rm pieces} J=\sum_{\rm pieces} A. \tag{3}
$$

First suppose four target sides have labels east, north, west, south in cyclic order, with possible intervening sides. We show that the true turns on the four intervening runs are each one. On the circle of circumference four put

$$
 C(t)=\min\{t,(4-t)/3\}\quad(0\le t\le4)
$$

and extend periodically. It is subadditive, as the minimum travel time at speed one forward and three backward. Also $0\le C\le1$ and $C(t)+C(1-t)=1$.

Replace each formal turn by $C(qx_j)$. At a junction with $b$ genuine corners of all pieces and angle sum $h$ after omitting straight and exterior sectors, the total new turn is at most $2b-h$. For $b\ge h$ this follows from $C\le1$. If $b<h$ then $h\in\{1,2,4\}$ and $h<2b$, so the only possibility is $b=3,h=4$. Then the three label increments $u,v,w$ sum to two modulo four, so

$$
 C(w)\le C(1-u)+C(1-v)=2-C(u)-C(v).
$$

Conversely each of our four runs has total cost at least $C(1)=1$. The same holds on every target by correspondence, and fillers still have four right turns. The vertex upper bounds and piece lower bounds sum to the same number, as seen from the true turns. All are equalities. The replacement belongs to $V$, and each of the four run sums is one. By minimality these sums have the same values at the true solution. This works for every choice of the four sides.

Now consider a target with $J>0$. Put a leftmost southbound step at horizontal coordinate zero. The formula $J=\sum_{\rm north}X\ell-\sum_{\rm south}X\ell$ requires a northbound step at $X=d>0$. There must be an eastbound step on the way out and a westbound step on the way back. Each such selection is a four-side pattern as above. Fixing the southbound step fixes the three other true directions. A convex polygon has at most one genuine side in each directed direction. Hence there is exactly one northbound step at positive $X$, exactly one eastbound step on the outward arc, and exactly one westbound step on the return arc. Both horizontal steps have length at least $d$.

Rotate the true tile so that the chosen northbound side points up. The two selected horizontal sides are supporting segments at the vertical extremes. By convexity, every intermediate horizontal section has length at least $d$. At each height spanned by the northbound side this section ends at that side. The rectangle swept by translating the side left through distance $d$ is therefore contained in the tile. Thus $J\le d\ell_{\rm north}\le A$ with equality only for a rectangle. The inequality is strict also if $J\le0$. All targets are nonrectangular, contradicting (3). This proves the lemma.

In particular there is no completion with just one target, since a nonzero monomial is a unit in $\Lambda_m$.

**Result references.** The direction equation in [T230059](../../Results/Topics/G0073.md#t230059) for convex square completions, used in [T410036](../../Results/Topics/G0265.md#t410036). The separate numerical bound on compass size is unnecessary here.
