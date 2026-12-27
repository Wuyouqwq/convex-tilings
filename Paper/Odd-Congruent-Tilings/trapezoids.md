[Contents](README.md) · [Square prototiles](square-space.md) · [Opposite angles](opposite-angles.md)

# Right trapezoids and exceptional tilings

**Theorem 3.** For fixed $N$, all but finitely many proper right trapezoids tiling the unit square with $N$ copies belong to the families

$$
h=1/i,\qquad W=1/j,\qquad 0<d<W,\qquad 2ij=N,
$$

where $h$ is height, $W$ the sum of the bases and $d$ their positive difference. The exceptional shapes are effectively determinable from $O(N^4)$ candidates. Their side lengths and all vertex coordinates in all their tilings lie in a real field of degree at most two for each shape.

Every indicated family works by pairing across the sloping edge and using a grid. To prove necessity away from finitely many shapes, we fix an actual tiling. Write $b>a>0$ for the bases, $W=a+b$, $d=b-a$, and $L$ for the sloping edge. Its acute and obtuse corners are $A=\alpha$ and $B=\pi-\alpha$.

## Linear equations from seams

Choose a congruence from the prototile onto each tile. Distinguish the four edge positions even when lengths agree. Follow a straight interior seam as long as some whole edge passes through the current point. Cut it wherever whole edges terminate on both sides simultaneously. Each resulting **seam segment** has a string of whole edges on each side.

Take the difference of their two edge-count rows, and also take differences between the rows for pairs of frame sides. Denote all these difference rows by $n$ and one frame row by $\ell$. The actual length vector $x=(a,b,h,L)$ belongs to the affine space

$$
\mathcal H=\{y\in\mathbb R^4:ny=0\text{ for every difference row},\ \ell y=1\}.
$$

**Reading new lengths on the same graph.** Orient each seam segment. Assign signed lengths to its whole edges with equal totals on the two sides. Starting from a common origin on the line, give each subdivision point the partial sum from the side changing tile there. At internal subdivision points only one side changes, and at the ends the two sums agree. Differences of consecutive readings multiplied by the chosen unit direction now give vectors on the elementary segments. They telescope to the assigned whole-edge vectors. Use the same procedure on frame sides.

If every tile closes, [integration and signed area](odd-rigidity.md#two-integration-rules) apply. Collinear subdivision points may even be out of order without affecting a shoelace sum. In particular, for nearby lengths in $\mathcal H$ closing at the original angles all tiles, including reflected ones read counterclockwise, have the same positive area $F$. Thus

$$
NF=1.
$$

**Changing the angles.** Call a tiling balanced if the numbers of $A$ and $B$ are equal at every vertex. Otherwise some vertex has an excess of $j>0$ obtuse corners since the global numbers agree. At most three obtuse corners fit, and $j\alpha$ is a multiple of a right angle by the vertex sum. This gives $45^\circ$ or $60^\circ$, since three $150^\circ$ angles cannot fit.

In the balanced case assign weights $1,-1$ to $A,B$ and zero elsewhere. The second integration rule gives numbers on whole edges, zero on the frame, constant on each seam segment and integral by propagation. Rotate a direction with number $k$ by $k(\alpha'-\alpha)$. The change across each sector gives exactly the desired new corner angle. Therefore whenever nearby lengths in $\mathcal H$ close to a proper trapezoid with acute angle $\alpha'$, the same area identity holds. This argument uses signed areas and requires no assertion that the new drawing is embedded.

## The two-dimensional case

The closure and area constraints are

$$
Q=L^2-d^2-h^2=0,\qquad Wh=2/N.
$$

Their common positive solution set contains no nonconstant line segment. A nonzero constant product of two affine functions on an interval forces both to be constant. Apply this first to $Wh$ and then to $(L+d)(L-d)=h^2$.

For a fixed angle $\alpha$ closure gives the linear plane $E_\alpha$ defined by $d=L\cos\alpha$, $h=L\sin\alpha$. The intersection $\mathcal H\cap E_\alpha$ consists of one point. Otherwise nearby points on a line through $x$ satisfy both equations by the fixed-angle area identity. In particular $\dim\mathcal H\le2$.

Suppose the tiling is balanced and $\dim\mathcal H=2$. The four independent equations determining the intersection remain independent under a small change of $\alpha$. Hence we obtain infinitely many nearby intersections with different angles, still satisfying both equations.

If $W$ took infinitely many values, the corresponding points $(W,h)$ on a hyperbola would span a plane. Thus $W,h$ would be affine coordinates on $\mathcal H$. Substituting $h=2/(NW)$ would make $W(L+d)$ and $W(L-d)$ polynomials in $W$. Their product equals $4/N^2$ at infinitely many arguments. Both polynomials would be constant, fixing $d/h$ and contradicting the varying angle.

Consequently one pair $(W,h)$ occurs infinitely often. Its points on the hyperbola in coordinates $(L+d,L-d)$ span the entire plane $\mathcal H$. Thus $W,h$ are fixed there and $L,d$ are free.

## Why the sloping edges pair

Compare coefficients of $L$ on this plane. Each interior seam segment has the same number of sloping edges on both sides, and no frame side has one.

Call the bases and perpendicular leg ordinary. Their three edge numbers agree on each tile, while the number on the sloping side differs by one. Retain tiles with odd ordinary number and read all lengths of other tiles as zero. On even-numbered seam segments only sloping edges survive, with equal totals by the preceding paragraph. On odd-numbered ones only ordinary edges survive, again with equal totals by subtraction. All frame lengths become zero. Signed area forces the sum of retained areas to be zero. No such tile exists.

Thus all sloping edges have odd numbers, and only sloping edges meet them. Equal lengths align from the beginning of each seam segment. If the two obtuse ends of a pair coincided, balance would require precisely two acute corners there as well. Between the two ordinary edges the acute corners must share a sloping edge. Supplementarity extends it straight ahead by $L$ to another double obtuse end. Repetition contradicts boundedness.

Each pair therefore meets with opposite ends matched and forms a $W\times h$ rectangle. The [rectangle lemma](square-space.md#whole-edges-and-two-colors) gives integers $i=1/h$, $j=1/W$ and $N=2ij$.

## Counting and deciding the other candidates

Each entry of a difference row is in $[-N,N]$, since a convex tile can contribute at most one edge to a given line.

**Unbalanced case.** There are two possible angles. At least one difference row is nonzero on $E_\alpha$ by uniqueness of the fixed-angle intersection. This row determines a ray of length ratios over $\mathbb Q(\sqrt2)$ or $\mathbb Q(\sqrt3)$. There are $O(N^4)$ row choices.

**Balanced case of dimension at most one.** Choose two independent difference rows whose common kernel is a plane on which $Q$ is not identically zero. For dimension one the rows have rank two since $\ell x=1$. If $Q$ vanished throughout their kernel, all nearby points of the line $\mathcal H$ would satisfy closure and, by balance, area. This is impossible. For dimension zero take three independent difference rows. The three pairwise kernels all contain $x$ and together span $\mathbb R^4$, as one sees by taking the rows as the first three coordinates. If $Q$ vanished on all three planes its differential at $x$ would vanish, whereas $\partial_L Q=2L>0$. This proves the required choice exists.

A nonzero rational homogeneous quadratic on a rational plane gives at most two positive rays, each over a field of degree at most two. To count the row pairs, let $s$ also denote the length at edge position $s$, and let $\kappa_s$ be its number of acute ends minus its number of obtuse ends. Put $M_s=\max(1,|n_s|)$. Then

$$
M_s s\le\sqrt2,\qquad
\left|\sum_s\kappa_s n_s\right|\le4.
$$

The first bound uses the diameter of the square. For the second, the half turns inside a string contribute zero by balance, leaving only the two ends of each string.

Now use $s,t,w$ for the long base, height and sloping edge. We have $st\ge Wh/2=1/N$ and $w\ge t$. For $k=\max(M_t,M_w)$ there are $O(k)$ choices of $(n_t,n_w)$. Since $kM_s\le2N$, there are $O(N/k)$ choices of $n_s$. The short base has $\kappa=-1$, allowing at most nine choices for its coefficient. Summing for $1\le k\le N$ gives $O(N^2)$ rows, hence $O(N^4)$ pairs.

**Scale and test.** Choose a positive representative $z$ of each ray in its ratio field. Discard invalid geometries. Enumerate nonnegative integer rows $b_0$ with $1\le\sum_i(b_0)_i\le N$ and test

$$
(b_0z)^2=NF(z).
$$

An actual frame side provides such a row. The unique normalized length vector $z/(b_0z)$ remains in the same field. Since $\sin\alpha=h/L$ and $\cos\alpha=d/L$, every propagated unit direction also has components there. The [location lemma](square-space.md#whole-edges-and-two-colors) lists a finite superset of vertex positions over this field. Deduplicate up to congruence and remove the continuous families to get the exceptional candidates.

For each candidate enumerate the placements from these positions, keep congruent copies inside the frame and test sets of $N$ for disjoint interiors. Exact arithmetic suffices. A finite union of closed tiles of total area one cannot leave a gap in the square, since its relative complement would be open with positive area. This proves Theorem 3. $\square$

## Two tilings of one prototile

Take $h=2$, $W=L=3$, $d=\sqrt5$, so $a=(3-\sqrt5)/2$ and $b=3-a$. In a square of side six form three rows of two $3\times2$ cells. Cut each cell from local $(a,0)$ to $(b,2)$. Varying $d$ in $(0,3)$ while fixing $W,h$ deforms this tiling.

Use the lower left of the middle row as origin. The four endpoints in cyclic order are

$$
A=(a,0),\quad B=(3+a,0),\quad C=(3+b,2),\quad D=(b,2).
$$

The quadrilateral is a rhombus because $W=L$. Reflect the two tiles inside it across $AC$, leaving the other ten fixed. The inside sloping edges move to $AB,DC$ and the outside ones remain on $AD,BC$. All four lie in the interior of the frame, touching only ordinary edges across them. Directed from obtuse to acute they give

$$
A\to D\to C\to B\to A.
$$

This four-cycle disproves the pairing proposal in [Rao, Ren and Wang, Question 3](https://dmtcs.episciences.org/articles/6596/download#page=16).

To see that the new tiling is isolated, use the minimum over matchings of tiles of the maximum matched Hausdorff distance in the fixed square. An unpaired sloping side rules out the balanced two-dimensional case. The remaining cases gave a finite candidate list **before** removing the continuous families, hence only finitely many actual unpaired tilings by the location lemma. Near a proper trapezoid the other classified tile types are excluded, as their closed families do not contain it. Vertices and the unique sloping side vary continuously there. Complete pairing is closed, a finite union of closed matching conditions. Its complement is therefore a finite open set in a metric space, each point isolated. The prototile of this isolated tiling still lies in the interior of an arc.
