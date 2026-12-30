# 8. Realizing open sets of every retained component

[Area polynomials](README.md) · [Previous. The components](07-components.md) · [Next. Uniform degrees](09-uniform.md)

We prove that **every retained factor** in Chapter 7 has a relatively open smooth real patch of actual target areas. The prototile may vary along the patch. Moreover actual rational areas are dense in such a patch. In the construction $s_i$ denote convenient relative lengths. A common rescaling at the end gives the desired actual areas.

## 8.1. Signed sums and perpendicular directions

For $F_L$ take $s_N=\sum_{i<N}s_i$ with all lengths positive. The isosceles right triangles on opposite sides of a subdivided segment in [§3.1](03-examples.md) work for every such list. The diameter is bounded on a small bounded neighborhood and the areas are $s_i^2/4$. Rational lengths give rational areas.

For a quadratic type in which both groups use only perpendicular or coincident lines, we may take every phase in each group to be $1$ or $i$. At least one group uses both. Choose positive lengths so that the two sums $U,V$ make distinct angles strictly less than a quarter turn apart. This is possible by varying the relative weights on the two lines. Multiply the lengths in one group by a common positive factor to give $|U|=|V|$. On a neighborhood in this relation one may use the same fourth root to rotate the phases of $V$ so that

$$
 U+(\sigma+i\gamma)V=0,\qquad \sigma,\gamma>0,\quad \sigma^2+\gamma^2=1.
$$

The two available directions in each group are still adjacent. We give the construction for this case of the [right-triangle construction](../../Proofs/Area-Fields/Triangle-Construction.md).

Write the nonnegative length totals as $U=p-r+i(q-s)$ and $V=a-c+i(d-b)$, in the four axial directions. Thus among $a,b,c,d$ no two opposite positions have positive totals. The two coordinates of the equation give

$$
 W=\sigma a+\gamma b+p=\sigma c+\gamma d+r,\qquad
 H=\gamma a+\sigma d+q=\gamma c+\sigma b+s .
$$

Both are positive because $V\ne0$. At the corners of a $W$ by $H$ rectangle place boxes with the following dimensions.

| Corner | Width | Height |
|---|---:|---:|
| Upper right | $\sigma a$ | $\gamma a$ |
| Upper left | $\gamma b$ | $\sigma b$ |
| Lower left | $\sigma c$ | $\gamma c$ |
| Lower right | $\gamma d$ | $\sigma d$ |

Omit zero boxes. Adjacent boxes separate by the equations for $W,H$, and opposite boxes never both occur. Cut each along the diagonal missing the frame corner. Subdivide that diagonal into the prescribed hypotenuse lengths of its group. Put a right triangle with axial legs on each segment toward the inside of the large rectangle. They fit in the inner half of the box and have disjoint open horizontal projections. The remainder of that half is an axial staircase. Fill it and the region outside the boxes within the rectangle by a rectangular grid. The outer halves of the boxes are left outside this assembly.

The diagonals are parallel to $g=(\gamma,\sigma)$ or $g^\perp=(-\sigma,\gamma)$. The still uncovered intervals along the top, right, bottom and left sides have lengths $p,q,r,s$. Subdivide each by its prescribed lengths and erect a right triangle **outward** on each segment, using legs parallel to $g,g^\perp$. Projection onto these axes gives lengths $\sigma s_i,\gamma s_i$ in some order, as for the first triangles. The altitude meets the open segment, so these triangles stay in their own exterior strips. The entire exposed boundary is now parallel to $g,g^\perp$. Enclose it in a square with those axes and fill the unused grid cells.

Every target has area $\sigma\gamma s_i^2/2$. The construction remains bounded with $\sigma,\gamma$ bounded away from zero on a sufficiently small neighborhood. Rational points are dense in the following sense. First approximate both groups' lengths independently by positive rationals, then equalize the moduli again. The square of this correcting factor is rational. The product $\sigma\gamma$ is also rational since it is the product of the coordinates of a normalized nonzero rational complex number, after a quarter turn if required. Hence the areas can be made rational on a dense subset.

## 8.2. Starting a mixed type with four chords

Now at least one group contains two axes separated by an odd number of eighth turns. For fixed phases set

$$
 U=\sum_{i\in I}\omega^{k_i}s_i,\qquad
 V=\sum_{j\in J}\omega^{k_j}s_j,\qquad Q=|U|^2-|V|^2 .
$$

Take $\tau=e^{ia}$, $0<a<\pi/4$. Chords $\tau\omega^{k_i}s_i$ on $I$ and $\bar\tau\omega^{k_j}s_j$ on $J$ close if and only if $\tau^2U=-V$. First choose four terms with one chord in each quadrant. Use $w_j,h_j,m_j,p,q,t,v$ as in [§6.3](06-two-axes.md), and write $w_2=x,w_4=y$. The closure equations are

$$
 \begin{aligned}
 (m_3+m_4)y&=(m_1+m_2)x+(m_1-m_3)p,\\
 (m_3+m_4)q&=(m_1m_3-m_2m_4)x+m_3(m_1+m_4)p.
 \end{aligned} \tag{1}
$$

If $m_1m_3\ne m_2m_4$, take $x=1$ and $p$ sufficiently small, nonzero and of sign opposite that difference. All four widths $x+p,x,y+p,y$ are then positive and $pq<0$. The lengths are $w_j\sqrt{1+m_j^2}$.

The table gives exponents separated into the two groups. In the first column the entries are unoriented line indices modulo four, up to the two independent symmetries from §7.2. In the second they specify actual directions modulo eight. The last column follows from the slope rule in §6.3.

| Lines | Directed exponents | Quadrants | $m_1m_3/(m_2m_4)$ |
|---|---|---|---|
| $012\mid 0$ | $0,5,2\mid7$ | $1,3,2\mid4$ | $t^2$ |
| $010\mid 0$ | $1,2,5\mid0$ | $1,2,3\mid4$ | $v^{-2}$ |
| $01\mid 02$ | $1,2\mid5,7$ | $1,2\mid3,4$ | $tv$ |
| $01\mid 00$ | $0,5\mid4,0$ | $1,3\mid2,4$ | $(tv)^{-1}$ |

All four quotients differ from one. Neither sum vanishes since one group is a singleton or a pair of noncollinear terms. The table exhausts the retained mixed four-term types up to label positions. Three distinct lines can always be carried to $0,1,2$, and in a split into two pairs the second pair must be parallel or perpendicular.

For five terms choose a pair of odd difference in $I$. If $J$ has two parallel or perpendicular terms, use these with the chosen pair. Otherwise $J$ has at most two terms, and one can use a third term of $I$ and a singleton of $J$. Apply the same rotations and conjugations to the omitted term, initially giving it zero length.

Since $\sum_{i\in I}s_i\partial_iQ=2|U|^2>0$, some previously used length can be solved for locally on $Q=0$. Vary all other lengths freely nearby, taking the omitted term small and positive. Choose the continuous square root of $-V/U$ near $\tau$. The chord directions avoid the axial and diagonal lines. Define $w_j,h_j$ now as the sums of the absolute projections **within** quadrant $j$. All four quadrants remain occupied and the strict inequality $pq<0$ persists. This gives a relatively open smooth patch with all lengths positive.

## 8.3. Turning a closed chain into tiles

Arrange the chords by increasing polar angle, keeping subdivisions of parallel directions. This is the boundary of a convex polygon. Indeed, starting at any one chord, its cross products with the successive vectors are first nonnegative and then nonpositive, with total zero. Their partial sums are nonnegative, so its line supports the chain. Occupation of every open quadrant and the cyclic ordering give one circuit with no reversal.

On each chord put a right triangle inward with axial legs, and another outward with legs on axes turned by $45^\circ$. The two right-angle vertices lie on opposite semicircles of the same diameter. Their union is a strictly convex cyclic quadrilateral with angles $45^\circ,90^\circ,135^\circ,90^\circ$. All are similar. The unit chords differ by eighth-root rotations and reflections, which preserve or exchange the two pairs of axes. If the sides need to be interchanged, a half turn about the chord midpoint does this while reversing its ends.

For the exterior triangles the nearest point in the convex polygon to an interior point of the triangle is its perpendicular projection onto the open chord. This follows from the supporting line and the fact that the altitude foot is internal. The projection is unique, so distinct exterior triangles have disjoint interiors.

For the interior triangles, take the axial bounding rectangle of the polygon. Its width and height are

$$
 W=w_1+w_4=w_2+w_3,\qquad H=h_1+h_2=h_3+h_4 .
$$

The chains in quadrants $1,2,3,4$ occupy corner rectangles of dimensions $w_j,h_j$, respectively lower right, upper right, upper left and lower left. Within each corner, both coordinates vary monotonically along its chain. The inward triangle of a segment stays within its coordinate projections and on the polygon side of that segment. The horizontal projection intervals of successive segments have disjoint interiors. Thus the triangles avoid the region cut off by their own chain. The cut-off regions also lie entirely in the four corner rectangles.

Adjacent corner rectangles separate along one axis. For opposite corners $1,3$ the width and height sums are $W+p,H+q$, and for $2,4$ they are $W-p,H-q$. Thus $pq\le0$ separates opposite rectangles along at least one axis too. All interior triangles lie inside the polygon and are mutually interior-disjoint.

The unfilled interior regions have axial boundaries and can be filled by the grid through their vertices. The outer boundary now follows the diagonal axes. Use a second grid on those axes to complete to a square. A segment of length $s_i$ at angle $\theta_i$ contributes triangle areas $s_i^2|\sin2\theta_i|/4$ and $s_i^2|\cos2\theta_i|/4$. Thus each quadrilateral area is

$$
 c_as_i^2,\qquad c_a=(|\sin2a|+|\cos2a|)/4\ge1/4 .
$$

## 8.4. Actual areas, rational points and density

In every case the common area factor is bounded away from zero on a small bounded neighborhood. Rescale the assembly by the inverse square root of this factor. Its diameter stays bounded. A single further small rational scale makes the whole neighborhood fit in a unit square. Fill all remaining grid cells as above. Thus the actual areas range over a common constant multiple of the squared-length patch, and the constant may be rational.

For the mixed case choose $t=\tan a$ as a parameter and use direction vectors $(1+it)\omega^{k_i}$ or $(1-it)\omega^{k_i}$. Multiply these by $x_i$ for an even exponent and $\sqrt2\,x_i$ for an odd exponent. Both coordinates now have coefficients rational in $t$. Solve the two real closure equations for two $x_i$ with nonparallel directions, leaving $t$ and the other $N-2$ lengths free locally. To see that this parametrizes the patch, recover $t$ continuously from

$$
 \frac{1+it}{1-it}=-V/U,
$$

then recovers the lengths. Rational free parameters give rational $t,x_i$ and rational squared lengths $(1+t^2)x_i^2$ or $2(1+t^2)x_i^2$. All the strict conditions persist. This proves the required rational density also for mixed types.

Finally avoid the intersections with the finitely many different sign translates of the defining irreducible form. Each intersection is a proper algebraic subset and cannot contain a relatively open smooth patch. Coordinatewise squaring is a local diffeomorphism on the positive orthant. The resulting patch is therefore relatively open in the real smooth locus of the corresponding irreducible area hypersurface. It is Zariski dense there over $\mathbb C$. For example, projecting at a regular point to $N-1$ free coordinates gives an open ball, whereas any additional equation independent of the irreducible factor would give a set of complex dimension at most $N-2$, whose projection satisfies a nonzero polynomial relation.

The dimension drops by one on normalizing by $S$. The patch still gives density in the section $S=1$, since the original equation is homogeneous. This proves the required density for both real and rational actual areas. It makes no assertion that every positive point of a retained hypersurface is realizable.

**Result references.** [T130300](../../Results/Topics/G0022.md#t130300), [D130216–D130219](../../Results/Topics/G0022.md#d130216), [D130222](../../Results/Topics/G0022.md#d130222).
