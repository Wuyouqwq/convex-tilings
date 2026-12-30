# One equilateral triangle and congruent convex tiles

**You Wu**

Let a rectangle be tiled by a distinguished equilateral triangle and $N>0$ congruent convex tiles. We call the distinguished triangle the *filler* and count only the other tiles in $N$. All pieces are compact with nonempty interiors. Their interiors are pairwise disjoint and their union is the whole rectangle. Mirror images, partial side contacts, contacts at single points and T-junctions are allowed. The filler may meet the frame.

**Theorem.** The number $N$ is even.

We prove the following more precise statements.

* For triangular tiles the scale factors may be commensurable instead of equal. After normalization to relatively prime integers their sum is even. This holds with any nonempty family of regular polygons of a common odd order and mutually commensurable side lengths in place of the one filler. Section 4 proves this without enumeration.
* For quadrilaterals we use a [finite enumeration of angle equations](triangle-angles.md), followed by [a cubic direction test](triangle-moments.md), [eight individual orders](triangle-small.md) and [a pairing argument on a wall](triangle-pairing.md). The enumeration is exact and independent of $N$. The [checker](../../Code/Triangle-Filler/check.py) uses only integer and rational arithmetic. For the last order, $90^\circ,120^\circ,120^\circ,30^\circ$, the pairing argument proves impossibility for **every** $N>0$. A [supplement on several triangles](triangle-examples.md) gives a width divisibility theorem and examples at both exceptional ratios of the pairing lemma. The classification for general quadrilaterals at even counts is outside this argument.
* For pentagons there is a [classification without any parity assumption](triangle-pentagons.md). The possible shapes are exactly the genuine pentagons obtained by cutting a $30^\circ,60^\circ,90^\circ$ triangle from a corner of a rectangle. Each shape admits a two-tile example when the frame and the filler size can be chosen. A single component of a cubic direction sum proves evenness for all its tilings. This part is a hand proof.
* Six or more sides are impossible for any $N$.

There are no other fillers in these assertions. An intermediate reduction for triangular tiles will also allow extra rectangles. For the quadrilateral of cyclic angles $90^\circ,120^\circ,120^\circ,30^\circ$, a [separate argument with arbitrary additional rectangles](triangle-rectangles.md) shows that an odd count would have to be at least 41 and congruent to one modulo four.

## 1. The number of sides

Two different convex pieces meet in at most a line, since three noncollinear points of intersection would give them a triangle in common. By finiteness and closedness, every boundary point of a piece off the frame lies on another piece. Each boundary therefore lies on finitely many lines and each piece is a polygon. Count its whole sides after merging consecutive collinear segments. A genuine corner has interior angle strictly less than $\pi$.

Suppose the ordinary tile has $k$ sides and for a moment let the distinguished polygon have $n$ sides. At each junction with genuine corners omit straight sectors of pieces. The remaining angles sum to a quarter-turn, a half-turn or a full turn. There are four frame corners. Let $J,I$ be the numbers of half-turn and full-turn junctions respectively, and $E$ the total excess of the numbers of genuine angles over the corresponding minima $1,2,3$. Counting angles and then summing their measures in units of $\pi$ gives

$$
 kN+n=4+2J+3I+E,\qquad
 (k-2)N+n-2=2+J+2I .
$$

Consequently

$$
 J+2E=(6-k)N+4-n.
$$

For $n=3$ and $k\ge6$ we have $E=0$ and $J\le1$. A walk around the boundary can change its incident piece only at an open-wall division, since all frame corners are occupied singly. At most one such change on a circle forces the same piece all the way around. By convexity it fills the rectangle, impossible.

We shall repeatedly use two observations about the one triangular filler. If a side of a piece has a positive interval on the frame, the entire side lies on that wall, which is a supporting line. The triangle has at most one side on the frame, since two of its sides are neither parallel nor perpendicular. On a wall without a positive interval of the filler, $m$ whole tile sides give at most $m-1$ obtuse ends. Each division holds at most one and a frame corner holds none. Thus some side has two nonobtuse ends.

## 2. Signed lengths on direction classes

For a positive integer $d$, write $\mu_d$ for the complex $d$th roots of unity and $\Omega$ for the group of all roots of odd order. Identify the plane with $\mathbb C$. Directed unit vectors have the same **label** if their ratio belongs to $\Omega$. The opposite label is obtained by negation. The corresponding **axis class** identifies a label and its opposite. In each axis class choose a positive label. Traverse each polygon counterclockwise, recording in every class the sum of lengths with positive label minus the sum with negative label.

**Signed length lemma.** Suppose the ordinary tiles are similar copies of a prototile with positive integer scales $s_i$ of odd sum. The other pieces are regular polygons of the same odd order $n$, with side lengths integral multiples of $h>0$, and possibly arbitrary rectangles. Then the signed sums of the prototile, divided by $h$, are rational numbers with odd denominators. For a single regular polygon of side $h$ their sum is one modulo two.

**Proof.** A regular $n$-gon contributes in just one class, since consecutive directions have ratio in $\mu_n$. Rectangles contribute zero. Subdivide at all junctions. The two traversals of each inner segment cancel and the outer boundary contributes zero. Thus for the finite signed table $f$ of the prototile, in units of $h$, we have $Tf=g$ with an integral right side. Each term of $T$ is the integer scale times a signed permutation of the classes. In the additive notation for the group of axis classes it acts on indices by $x\mapsto a+x$ or $x\mapsto a-x$. Reversal of traversal for a mirror copy only changes signs.

Modulo two the signs disappear and an odd number of terms remain. This operator is injective on finitely supported tables over $\mathbb F_2$. Indeed in $T^*T$ the products between terms of different types cancel in pairs since $x\mapsto b-x$ is its own inverse. The surviving translations commute and occur in an odd total number. Iterated squaring therefore gives a sum of translations by $2^r b$ with the same multiplicities. The group of axis classes has no nonzero element of odd order. If an odd power of a unit vector belongs to $\pm\Omega$, then the vector itself belongs to $\pm\Omega$. Consequently the successive doubles of any difference of translation parameters either eventually vanish or never repeat. For large $r$, distinct translated copies of a fixed finite support are disjoint, since all their nonzero differences avoid the finite difference set of the support. An odd number of copies of a nonzero table cannot cancel, proving injectivity.

On the finitely many columns used by $f$, this gives a square minor of odd determinant. Solving using that minor proves the assertion on denominators. In the one-filler case summing the rows modulo two gives the last assertion, since the filler contributes $\pm n$ and the total scale is odd. $\square$

**Formal angles.** In this lemma for congruent tiles, the lengths may also be read using formal directions. Fix a correspondence of corners of every tile with its prototile. Replace the prototile interior angles by any values preserving their sum and every junction angle sum, with the same values at corresponding corners. Keep filler angles and straight sectors unchanged. If a right angle is imposed by a frame corner its equation remains in force. There is no requirement that formal directions close with the original lengths.

To verify this extension, join successive elementary edge midpoints inside each face in a cycle. In counterclockwise traversal give each connecting arc increment equal to the change in the exterior turn, with reversed sign on reversing the arc. The bounded faces of the midpoint graph surround pieces or interior vertices. Their sums are zero by the piece and junction equations. The graph is connected, since paths between pieces can be chosen to cross seams transversely and avoid vertices. Integrating gives a real change of direction attached to each undirected elementary segment. All frame changes agree by the boundary junction equations and may be set to zero. Changes are constant on whole sides, and on the filler the change is a single rotation. Shared directions thus remain opposite, and the tiles are still related by rotation or reflection of their formal lists. This is all the signed length proof uses.

## 3. Subdivisions in area arguments

We will also assign new vector increments to the oriented elementary segments of a tiling. If reversing an edge reverses its increment and every piece boundary sums to zero, the increments integrate to coordinates on the vertices. In fact a simple closed walk is the sum of the oriented boundaries of the enclosed faces, and arbitrary closed walks split into simple ones. The signed areas in any two coordinates add to the signed area of the frame by cancellation of the inner edges in the shoelace formula.

When the images of subdivisions of one straight side are collinear, even if they backtrack, they can be merged when computing signed area in those coordinates. For a closed list of increments $v_1,\ldots,v_s$ in a plane the formula is

$$
 \mathcal A=\frac12\sum_{j<k}\det(v_j,v_k).
 \tag{1}
$$

It is enough to have collinearity in each plane whose area we take. We check this condition when changing lengths. No planar embedding is required after the change.

## 4. Triangular tiles and regular polygons of a common odd order

Let a nonempty family of regular $n$-gons, $n\ge3$ odd, have side lengths commensurable with one another. The remaining tiles are triangles similar to one prototile, with mutually commensurable positive linear scales. Normalize these scales to integers with greatest common divisor one. The two commensurability assumptions are separate. We claim that the sum of the integer scales is even.

Assume it is odd. In the reduction to an isosceles triangle we allow arbitrary additional rectangular pieces. Let $G$ be the group generated by $-1$, $\mu_n$ and the ratios of the directed sides of the prototile, taking unit directions throughout.

### Forcing a right-angle direction ratio

We must have $i\in G$. Otherwise keep only increments whose actual directions belong to the coset of $G$ containing one chosen triangular tile, setting all other increments to zero. Each triangle and regular polygon is retained or erased as a whole. Each rectangle retains complete opposite pairs and has nonnegative new area. Each straight side still maps to a line. The frame retains at most one of its two directions up to sign and has zero area, while the chosen tile has positive area. This contradicts Section 3. In particular the prototile cannot have all three sides in one axis class, since $\pm\Omega$ excludes $i$.

Once $i\in G$, all directions belong to $G$ after putting the frame axes along the real and imaginary axes. Propagate from the frame across positive-length contacts, using that ratios in each piece belong to $G$. This also handles rectangular pieces in arbitrary orientations.

### Three distinct classes are impossible

By the signed length lemma the three lengths are commensurable. Rescale the model to have rational sides. Its area $\Delta$ has rational square by Heron's formula. The cosines of its angles are rational and the sines are rational multiples of $\Delta$, so the side direction ratios belong to $K=\mathbb Q(i\Delta)$. Since $i\in G$, raising the expression for $i$ in the generators to the $n$th power gives $i^n\in K$. Thus $K=\mathbb Q(i)$.

Every direction now has a unique expression $z\xi$ with $z$ a Gaussian rational of modulus one and $\xi\in\mu_n$. Indeed the only roots of unity in $\mathbb Q(i)$ are $\pm1,\pm i$, and $n$ is odd. Replace $z\xi$ by $z\overline{\xi}$ without changing lengths. All sides of any one triangular tile or rectangle undergo a common rotation, while on each regular polygon this transformation reverses orientation by a reflection followed by a rotation. Each face closes and every straight subdivision remains collinear. The frame is unchanged. Compared to the original area identity, a positive sum of polygon areas has changed sign and all other areas agree. This is impossible.

### The two-class case is isosceles

Rotate the triangle and write its directed vectors as

$$
 a,\qquad \varepsilon b\zeta,\qquad cw,\qquad
 a,b,c>0,\quad \varepsilon=\pm1,\quad \zeta\in\Omega,\quad |w|=1 .
$$

Here the first two share an axis class. By the signed length lemma $R=(a+\varepsilon b)/c$ is rational. The fact that $i\in G$ forces $w$ to be a root of unity of order divisible by four, since all the other generators belong to $\pm\Omega$. Let $\tau$ be the odd-order square root of $\zeta$. Multiply closure by $\bar\tau/c$ and take real parts to get

$$
 R\operatorname{Re}\tau+\operatorname{Re}(w\bar\tau)=0 .
$$

For $D$ the least common multiple of the orders of $\tau,w$, the cyclotomic automorphism with exponent $1+D/2$ fixes $\tau$ and negates $w$. Both terms must vanish separately. An odd-order root has nonzero real part, so $\varepsilon=-1$ and $a=b$.

In particular **a right triangular prototile is impossible even with the extra rectangles**. Its apex between the equal legs would be right, but the ratio of the two outward leg rays at that apex is an odd-order root. This observation will eliminate adjacent right angles on a quadrilateral.

### Two separate area calculations

We now remove the allowance for extra rectangles. Set the common leg of the triangular model equal to one, put $d=\operatorname{ord}\zeta$ and write the base length as $L=|1-\zeta|$. Here $d>1$ is odd. We have $L\notin\mathbb Q$. Indeed $L^2=2-\zeta-\bar\zeta$ is an algebraic integer, so $L$ is one too. A rational $L$ strictly between zero and two must equal one, forcing $\zeta$ to have order six. Since the base is the only member of its class on the prototile, the signed length lemma makes every regular polygon side length a rational multiple of $L$.

Put $m=\operatorname{lcm}(d,n)$, $a_j=e^{2\pi i j/m}$ and $b_j=ia_j$ with indices modulo $m$. Choose $r$ so that $a_r^2$ is $\zeta$ or $\bar\zeta$ and $\phi=2\pi r/m\in(0,\pi)$. Thus $a_r$ has order $d$ and

$$
 L=2\sin\phi,\qquad L b_j=a_{j+r}-a_{j-r},\qquad
 L a_j=b_{j-r}-b_{j+r}.
 \tag{2}
$$

All directions are now of the form $\pm a_j,\pm b_j$ by the generators and propagation above. Define

$$
 q=\begin{cases}m&d\mid n,\\ m/n&d\nmid n.\end{cases}
$$

This is odd and greater than one, and $r\not\equiv0\pmod q$. In the second case divisibility by $q$ would put $a_r$ in $\mu_n$. Let $h_j$ be zero for $j\equiv0\pmod q$ and one otherwise.

Choose two rational-linear coefficient functions $x,y$ on the rational span of the segment lengths and $1,L$, with $x(1)=y(L)=1,\ x(L)=y(1)=0$. Extend from $1,L$ on a basis. For a segment of length $\ell$ abbreviate $x=x(\ell),\ y=y(\ell)$. Give its two plane increments by the following rules, with opposite signs for reversed directions.

$$
 \begin{aligned}
 \ell a_j&\longmapsto
 \bigl(xh_j a_j,\; y(h_{j-r}b_{j-r}-h_{j+r}b_{j+r})\bigr),\\
 \ell b_j&\longmapsto
 \bigl(y(h_{j+r}a_{j+r}-h_{j-r}a_{j-r}),\; xh_j b_j\bigr).
 \end{aligned}
 \tag{3}
$$

In either plane separately a fixed actual direction maps to multiples of a fixed vector. Thus all subdivisions can be merged in each area calculation. A triangle closes by (2). Its two unit leg directions, up to signs, are precisely the pair on the right of one of those two identities for its base direction. In one plane it has zero area, and in the other it has its actual area multiplied by the two corresponding weights. This is nonnegative, including for reflected tiles.

A regular polygon has all its steps in one family, up to a common sign, with indices increasing by $m/n$. Only the $y$ term of (3) contributes. We check closure and strict positivity of its area in that plane.

* If $d\nmid n$, the indices agree modulo $q=m/n$. The weights at $j+r,j-r$ are constant along the polygon and cannot both vanish because $2r\not\equiv0\pmod q$. The two shifted vectors have different directions. Their weighted difference is nonzero and rotates by $2\pi/n$ at every step. We get a positively oriented regular polygon.
* If $d\mid n$, then $m=q=n$. Each shifted index list runs once through all indices, so the two sums in the difference agree for arbitrary weights. For weights all one, (2) gives the original polygon. Regard the new area as a homogeneous quadratic in the $n$ weights. No square term occurs since all terms of one index are multiples of a single direction. By cyclic symmetry the total coefficient of terms incident with each index is the same. Summing over indices counts every product twice. Changing $h_0$ from one to zero therefore removes exactly $2/n$ of the area, leaving a positive area.

Finally both frame directions have index zero. In the first plane the horizontal frame step vanishes and in the second plane the vertical one vanishes. Both frame areas are zero. Adding the two area identities of Section 3 contradicts strict positivity from the regular polygons. This proves the triangular assertion. $\square$

[Quadrilateral tiles](triangle-angles.md) · [Pentagonal tiles](triangle-pentagons.md)
