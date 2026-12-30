# 4. The exceptional angles of a right triangle

[Theorems and contents](README.md) · [Two scales or two areas](03-two-scales.md) · [Five explicit tilings](05-constructions.md)

We now allow arbitrary positive scales. Our question concerns the actual rotations of [§1.1](01-directions.md). Which scalene right triangles can have unequal signed tables of angular differences in a tiling of a rectangle?

Take the counterclockwise prototile $P=(0,1,\mathrm i t)$ with $t>1$. Its smaller acute angle $\alpha$ is at $\mathrm i t$ and the larger one $\beta$ at $1$. Write

$$
 s=\sin\alpha,\qquad \ell=\cos\alpha,\qquad t=\ell/s,\qquad
 z=e^{\mathrm i\beta}=s+\mathrm i\ell,\qquad r=1/s .
$$

The hypotenuse has length $r$. Each target has an arrow from its right angle to the vertex of the larger acute angle. The length of that arrow is its linear scale and its direction its phase. With the algebra of §1.1 set

$$
 U=\sum_{i\in I}s_i[a_i],\qquad V=\sum_{i\in J}s_i[a_i],\qquad
 W=[\bar z]\bigl(s-\ell[\mathrm i]\bigr).
$$

We have $WW^*=1$, since $[\mathrm i]^2=-1$. For all angles outside the respective exceptional lists we will prove the stronger identity

$$
 V=-WU . \tag{23}
$$

This implies $UU^*=VV^*$, which is equivalent to equality of the two tables. No common scale field is assumed. The only fillers permitted in this section are rectangles.

## 4.1. A level on each elementary segment

Suppose first that at every vertex of the subdivided tiling the two acute angles occur equally often. Traverse each triangle counterclockwise and assign an increment of $+1$ on passing $\beta$, $-1$ on passing $\alpha$ and zero on passing a right or straight angle. At the corners of rectangular fillers all increments are zero.

These increments define an integer level on each unoriented elementary segment, with the frame at level zero. Indeed, in each tile join the midpoints of consecutive elementary segments by arcs just inside the tile. Use the same midpoint for the two sides of every seam. The total increment around each tile is zero, and around any interior vertex it is zero by the equal occurrence hypothesis, with all traversals taken consistently. These circuits bound the faces of the midpoint graph. It is connected because a path across the tiling can avoid all vertices. Thus the levels are single-valued up to an additive constant. Along the frame, traversal through the fan at each vertex also has zero net increment, so every frame segment has the same level.

The two legs of a triangle have a common level, say $b_i$. The hypotenuse is one level higher on a direct triangle and one lower on a reflected triangle. Multiply each term of $U,V$ by $X^{b_i}$ for its corresponding triangle, obtaining $U(X),V(X)$. Extend the star by $X^*=X^{-1}$. The four sides of a rectangle have the same level, so their contributions cancel. Comparing the weighted elementary segments gives

$$
 U(X)F(X)=V(X)F^*(X),\qquad
 F(X)=1-t[\mathrm i]-r[\bar z]X .
$$

Direct multiplication using $t=\ell/s$ gives

$$
 F^*(X)=-W^*X^{-1}F(X).
$$

The leading coefficient of $F(X)$ is a unit in the direction algebra. Thus its product with any nonzero finite Laurent polynomial is nonzero, by inspection of the highest exponent. Cancelling gives $V(X)=-XWU(X)$. At $X=1$ this is (23).

## 4.2. Five possible angles with rectangular fillers

Suppose now that the two acute-angle counts differ somewhere. Their totals over all vertices agree, so there is a vertex with more occurrences of $\beta$. Discard all right and straight angles, and remove pairs $\alpha,\beta$ of total angle $90^\circ$. The remaining angles satisfy

$$
 k\beta=m\cdot90^\circ,\qquad 1\le m\le4,\qquad m<k<2m .
$$

The strict bounds use $45^\circ<\beta<90^\circ$. The full list is

| $m$ | $k$ | Smaller angle $\alpha$ |
|---:|---|---|
| 1 | none | |
| 2 | 3 | $30^\circ$ |
| 3 | 4, 5 | $22.5^\circ,\ 36^\circ$ |
| 4 | 5, 6, 7 | $18^\circ,\ 30^\circ,\ 270^\circ/7$ |

Consequently all other angles give (23) even in the presence of rectangular fillers.

## 4.3. Why the seventh-denominator angle requires fillers

Let $\theta=\pi/14$ and $\alpha=3\theta=270^\circ/7$. Assume the tiling consists entirely of the triangles. With the frame axis-parallel every side direction is an integral multiple of $\theta$. This follows from a boundary side by propagation across positive-length contacts. The graph of such contacts is connected, as one sees by joining interior points by paths avoiding the finitely many vertices.

The sines and cosines of all multiples of $\theta$, and $t=\cot(3\theta)$, belong to the real field $K=\mathbb Q(2\cos\theta)$. The sevenfold angle formula shows that $2\cos\theta$ and $2\cos3\theta$ are both roots of

$$
 X^6-7X^4+14X^2-7.
$$

This polynomial is Eisenstein at seven. There is a real embedding $\sigma$ mapping the first number to the second. Since $\sin j\theta=\cos((7-j)\theta)$, we have

$$
 \sigma(\cos j\theta)=\cos(3j\theta),\qquad
 \sigma(\sin j\theta)=-\sin(3j\theta),\qquad
 \sigma(t)=-\cot(9\theta)=\cot(5\theta)>0 .
$$

The scales and vertex coordinates need not be algebraic. Take their finite-dimensional $K$-linear span, including the frame dimensions, after placing a frame corner at the origin. Choose a $K$-linear map $L$ from this span to $K$ nonzero on every scale and on both frame dimensions. Each forbidden zero excludes a proper hyperplane in the dual, and the field is infinite. Apply $\sigma L$ to each real coordinate of each vertex.

Each pair of leg vectors is a common scale times the images of $(1,0),(0,t)$ under an orthogonal matrix over $K$. Its conjugate matrix is still orthogonal with the same determinant $1$ or $-1$. A change in the sign of the scale reverses both leg vectors and preserves their orientation. Since $\sigma(t)>0$, every triangle with its original counterclockwise boundary still has positive orientation and is nondegenerate. The place that originally carried $\alpha$ now carries $5\pi/14$.

Subdivision points on any side remain collinear because the side direction can be represented over $K$. They may change order. As oriented paths on a line, forward and backward portions cancel, so the sum of all image triangle boundaries is the image frame boundary. For any point off the finitely many image edges, the sum of the winding numbers of the image triangles is therefore the winding number of the image rectangle. Every triangle contributes zero or one and the frame contributes at most one. Thus no two image triangles have overlapping interiors.

If the original counts differed, some vertex would have more occurrences of the smaller angle. Cancelling pairs as before leaves $k\alpha=m\cdot90^\circ$ with $1\le m\le4$. The only solution is $k=7,m=3$. The seven images at the same vertex would have total angle $7\cdot5\pi/14>2\pi$, impossible without overlap. The counts are equal at every vertex and §4.1 proves (23).

This argument uses the absence of fillers. The two dimensions of a rectangular filler may acquire different signs under $\sigma L$, in which case its image contributes a negative winding number. [Section 5](05-constructions.md) gives an example with exactly two fillers and proves sufficiency for all the exceptional angles.

## 4.4. Testing a single tiling by two vector sums

The following criterion also applies to triangles that are not right-angled. Fix one directed side of the reference triangle. In each handedness class sum the corresponding directed vectors, always using the prescribed correspondence from the same starting vertex of the prototile.

**Proposition.** For a rectangle tiled by similar triangles and arbitrary rectangular fillers, the two signed tables of angular differences agree if and only if the two vector sums have equal length.

**Proof.** For the chosen side of length $b$ and unit direction $u$, the two sums are $buU(1)$ and $b\bar uV(1)$, where the parenthesized argument denotes the odd-power evaluation of §1.1. Put

$$
 M=UU^*-VV^*,\qquad \Delta=\lvert U(1)\rvert^2-\lvert V(1)\rvert^2 .
$$

Thus $\Delta=M(1)$, and (1) gives $MF=0$ for the triangle's boundary record $F$. Here $\Delta$ measures the imbalance of the two vector sums.

If the triangle has an angle irrational in units of $\pi$, take the finitely generated subgroup of unit complex numbers containing all edge directions, phases and $-1$. It is a product of a finite cyclic group of even order and a free abelian group. In the direction algebra over $\mathbb C$, evaluating the torsion generator at all odd powers of a primitive root of its order separates records. Indeed, collect terms first by their free exponents and use polynomial interpolation on the cyclic part with antipodes identified by a sign. After each such evaluation the records become Laurent polynomials in the free generators. At least two free exponents of the three sides of the triangle differ, since the quotient of two directions has infinite order. At least one exponent occurs just once, so the image of $F$ is nonzero in every evaluation. Laurent polynomials over $\mathbb C$ form an integral domain. Hence every image of $M$ vanishes and $M=0$.

If the angles are rational multiples of $\pi$, set the chosen prototile side horizontal and directed to the right. Let the finite cyclic group generated by the three prototile directions and $-1$ have order $n$. It contains $\mathrm i$. To see this, remove all frame-parallel rectangular fillers and take a highest horizontal interval as in §1.5. At an extreme endpoint the occupied sector is one quadrant. An oblique rectangle cannot fit there with a right angle, so true triangle corners sum to a right angle. Their rotations are products of quotients of side directions and signs. This proves the assertion. Consequently $n=4d$, and propagation from the frame across seams shows that all target phases lie in this group, even across rotated rectangles.

Put $\xi=e^{2\pi\mathrm i/(4d)}$ and use the basis $[\xi^j]$, $0\le j<2d$. If $F(k)=0$ for an odd integer $k$, raising the three directions to the $k$th power preserves closure and the three side lengths while fixing the first side. A triangle with those labeled lengths has only two choices once that side is fixed. Its directions are the original ones or their simultaneous conjugates. Since those directions together with $-1$ generate the group, $k\equiv\pm1\bmod 4d$. Thus $M(k)=0$ at every other odd power. The two remaining evaluations are both $\Delta$. Fourier inversion over the odd powers gives the full coefficient table

$$
 M_j=\frac1{2d}\sum_{\substack{1\le k<4d\\ k\text{ odd}}} M(k)\xi^{-jk}
     =\frac{\Delta}{d}\cos\frac{\pi j}{2d}. \tag{24}
$$

In particular $\Delta=0$ suffices. The converse follows from evaluation at one. $\square$

For $\Delta\ne0$ equation (24) also shows that the rational span of the products $s_i s_j$ contains $\Delta\,\mathbb Q(\cos(\pi/(2d)))$. The coefficients $M_j$ are integer combinations of those products and the cosine recurrence spans the indicated real cyclotomic field.

## 4.5. The stronger linear relation and two centroids

Return to the right triangle. For each geometric vertex $v$, let $a_v,b_v$ count the occurrences of the smaller and larger acute angles there. Then (23) is equivalent to equality of the centroids of these two multisets of vertices, with each occurrence counted once, regardless of area.

Indeed put $R_0=V+WU$. Setting $X=1$ in the prototile identity of §4.1 gives $F^*=-W^*F$. This identity is valid without any angle-count hypothesis. Thus $R_0F=0$ by (1). For rational angles the same inversion as in (24) gives

$$
 (R_0)_j=\frac1d\operatorname{Re}\bigl(R_0(1)\xi^{-j}\bigr) .
$$

For irrational angles §4.2 already implies (23). Since $W(1)=\bar z^2$, summing the arrows from the larger acute vertex to the smaller gives

$$
 \sum_v(a_v-b_v)v=-r\bigl(\bar z U(1)+z V(1)\bigr)=-rzR_0(1).
$$

The two multisets have the same cardinality, proving the criterion.

Equality of the angular-difference tables alone can hold without (23). Start with any of the imbalanced examples of §5, so $R_0\ne0$. Join the rectangle to its reflection across a horizontal side or across a vertical side. The two possible pairs of records are $U'=U\pm V^*$ and $V'=V\pm U^*$, respectively. Expanding shows $U'U'^*=V'V'^*$ in both cases. The two linear remainders are $R_0\pm WR_0^*$, which cannot both vanish. At least one joined tiling therefore has equal angular-difference tables but distinct centroids.

[Next section. Five explicit tilings](05-constructions.md)
