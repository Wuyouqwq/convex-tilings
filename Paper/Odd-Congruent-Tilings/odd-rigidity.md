[Contents](README.md) · [Square prototiles](square-space.md) · [References](references.md)

# Odd rigidity of rectangles

**Theorem 1.** If a rectangle is tiled by an odd number of congruent compact convex sets, every tile is a rectangle with its sides parallel to the sides of the frame.

The tiles have pairwise disjoint interiors and cover the frame. Reflections and partial side contacts are allowed. If each tile includes only part of its boundary, the assertion applies to its closure. Taking closures preserves congruence and the interiors of full-dimensional convex sets.

We give two proofs. The first uses only finite cyclic groups. The second gives a length identity for more general labels and dispenses with the bound on the number of sides.

## Preliminaries

Every tile has interior by congruence and positive total area. Two tiles have a common separating line, which contains their intersection. Every tile boundary point in the interior of the frame belongs to another tile, as is seen by approaching it from outside the first tile and using finiteness and closedness. Thus each tile boundary lies on finitely many supporting lines, including any frame lines it meets. The intersections with those lines are points or segments. Their endpoints have the tile as their convex hull.

Merge consecutive collinear sides. Call the resulting sides **whole edges** and their endpoints **corners** of the tile. Subdivision at all corners of all tiles gives the **segments** of the tiling graph. Each internal segment has two incident tiles. The graph of adjacency by positive-length contact is connected, since two interior points can be joined within the frame by a polygonal path crossing edges transversely and avoiding vertices.

Measure angles in right angles. At a vertex, ignore straight angles contributed by edges passing through it. The remaining $b$ angles have sum $m=1,2,4$ at a frame corner, a half turn, or a full turn, respectively. A T-junction counts as a half turn. The sum of the exterior turns there is

$$
R=2b-m.
$$

We have $b\ge m$ except at a full turn made of three corners, where $R=2$. Thus $R\ge 2b/3$, strictly at frame corners. For $N$ congruent $n$-gons, summing gives $4N>2nN/3$. Hence **$n\le 5$**, for either parity of $N$.

### Two integration rules

1. Assign vectors to directed segments, reversing sign on reversal. If they sum to zero around every tile, they are differences of new vertex coordinates. Indeed, a simple cycle is the oriented sum of the tile boundaries inside it, and any closed walk decomposes into cycles and backtracking. Integrate along a path from a base point. The shoelace formula in the new coordinates gives the signed area of the frame as the sum of the signed tile areas, since contributions from internal segments cancel. The new drawing can have crossings and collapsed edges.
2. Give the tile corners real weights, zero on straight sectors and on the exterior sector of the frame. Assume zero sum around each tile and at each vertex. Then there are real numbers on whole edges, equal on positive overlaps and zero on the frame, whose increment on sweeping counterclockwise across a sector is its weight.

For the second rule choose local numbers $b_v(e)$ on the rays at $v$ by adding the successive weights. They close up by the vertex hypothesis. On an oriented segment $e=vw$ take the difference $b_v(e)-b_w(e)$, using the ray of $e$ at each end. Around a counterclockwise tile these differences sum to the negative of its weight sum. The first rule gives numbers $c_v$ with $b_v(e)-b_w(e)=c_w-c_v$. Thus $b_v(e)+c_v$ agrees at both ends. Straight and exterior sectors make the values constant along whole edges and along the frame. Subtract the common frame value.

## First proof by a single coordinate

Fix an isometry of a chosen prototile onto each tile, so that even equal angles have specified positions. Introduce one variable $x_j$ for the exterior turn at each position $j$. Impose only the vertex equations

$$
\sum_{\text{corners at }v} x_j=R_v.
$$

The actual turns $r_j$ solve these equations. Each position occurs $N$ times, so every solution satisfies $\sum_j x_j=4$. Rational elimination gives a rational solution $x_j=a_j/d$ with least common positive denominator $d$. **If a free variable exists, choose one free variable equal to $1/2$** and the others rational. We will rule this out.

### A circular array of lengths

Use the second integration rule with weights $r_j-x_j$ and call the resulting edge numbers $t$. Traversing a tile counterclockwise sweeps its interior angle clockwise from the reverse incoming ray to the outgoing ray. Consequently

$$
t_{\rm out}-t_{\rm in}=x_j-r_j.
$$

Add $t$ to the actual directed angle of each segment, measured from the positive horizontal axis modulo $4$. The corrected direction now turns by $x_j$ around every tile and changes by $2$ on reversal. Starting from the frame, connectivity shows that all corrected directions are multiples of $1/d$ modulo $4$.

Multiply by $d$ and reduce modulo $M$, the largest power of two dividing $4d$. A counterclockwise circuit of the frame gives the four labels $0,d,2d,3d$ on its successive sides, starting on the bottom. Reversal adds $2d$, the unique element of order two modulo $M$.

For each counterclockwise tile, put in position $k$ of a circular array the total length at label $k$ minus the total length at the antipode $k+2d$. The arrays are rotations or reflections of one array. Indeed the prescribed turns are the same in corresponding positions, and a reflected copy reads the positions in reverse cyclic order. All arrays sum to zero, by cancellation across internal segments and opposite frame sides.

An odd number of such arrays of length a power of two can sum to zero only if the original array vanishes. Otherwise the homogeneous integer system given by these fixed permutations has a nonzero real solution, hence a rational one and then a primitive integral one. Reduce modulo two. To halve the array, sum each antipodal pair. If all these sums vanish, take the common entry in each pair instead. In either case the shorter array is nonzero and the induced permutations still sum its copies to zero, since they preserve antipodal pairs. Repetition leaves one nonzero entry repeated an odd number of times, a contradiction.

### The line at zero

Integrate the signed lengths of segments labeled $0,2d$ with signs $+,-$, giving other segments weight zero. The array identity and the first integration rule give a single-valued function $X$ equal to the horizontal coordinate on the frame when based at the lower left corner.

On the segments labeled $d,3d$ the function $X$ is constant. Sum their signed lengths, with signs $+,-$, **only where $X=0$**, over all counterclockwise tiles. Internal segments cancel. The left side of the frame remains. Some tile therefore has nonzero vertical sum at zero, while its total vertical sum vanishes. It has vertical whole edges at two different values of $X$. Each of the two boundary paths between these edges contains a horizontal edge.

This gives four alternating edges. Any label outside the four frame labels would require its antipode as well, giving at least six edges. Thus this tile uses only frame labels. Its axis changes exactly four times since the number is even and at most five.

If $d$ were even, every label of this tile would be even and so would every turn numerator $a_j$, contrary to the choice of $d$. Therefore $d$ is odd, the free-variable choice was impossible, and the solution is unique.

Now $M=4$. Exactly four positions have odd $a_j$, namely the changes of axis. At each vertex at most $R_v$ summands are odd. The only case needing attention is a full turn of three angles, where the numerators sum to $2d$ and at most two are odd. Globally both counts are $4N$, so equality holds at every vertex. The indicators of odd numerators themselves solve the vertex equations. Uniqueness identifies them with the actual exterior turns. All are positive and hence all equal one. The tile is a rectangle. Positive contacts propagate the frame axes to every tile. $\square$

## Second proof by two length identities

This proof uses the integration rules but never the estimate $n\le5$. Its purpose is to turn equality of lengths in coarse direction classes into actual parallelism.

### Opposite labels

Let $G$ be an abelian group whose torsion elements have orders that are powers of two, and let $\tau$ have order two. Label directed segments in $G$, using a constant label along a whole edge in a fixed direction and adding $\tau$ on reversal. Suppose the isometry to tile $j$ carries directed labels by

$$
g_j(x)=a_j+\epsilon_j x,
$$

where $\epsilon_j$ is $1$ for a direct isometry and $-1$ for a reflection followed by a direct isometry. If the counterclockwise frame has equal total lengths at $x$ and $x+\tau$ for every $x$, the same is true on each tile when $N$ is odd.

**Proof.** Write $f(x)$ for the prototile's length at $x$ minus its length at $x+\tau$ and $U_g f=f\circ g^{-1}$. Reversing the traversal after a reflection contributes a minus sign. Internal cancellation gives

$$
\sum_j\epsilon_j U_{g_j} f=0.
$$

If $f$ is nonzero, restrict the unknowns to its finite support. There are only finitely many nontrivial equations. Rational elimination, primitive integral scaling and reduction modulo two give a nonzero finitely supported $u$ satisfying $\sum_j U_{g_j}u=0$ over $\mathbb F_2$.

Apply $\sum_j U_{g_j^{-1}}$. Terms $g_j^{-1}g_k$ with opposite signs have the form $x\mapsto a-x$ and equal their own inverses. They cancel in pairs on interchanging $j,k$. The remaining terms are an odd number of translations $T_{b_\nu}$, counted with multiplicity. They commute, so repeated squaring gives

$$
0=\left(\sum_\nu T_{b_\nu}\right)^{2^k}u
 =\sum_\nu T_{2^k b_\nu}u.
$$

For large $k$ each pair of translated copies is identical or has disjoint supports. A torsion difference is killed by $2^k$, while the successive doubles of an infinite-order difference eventually avoid the finite difference set of the support. An odd number of copies cannot cancel. $\square$

### From direction classes to metric equality

Take

$$
\Lambda=\{4a/b:a,b\in\mathbb Z,\ b>0\text{ odd}\},\qquad H=\mathbb R/\Lambda.
$$

Every torsion class in $H$ has a rational representative and order a power of two. First label each segment by its directed angle $\bar\theta$ in $H$, with $\tau=2$. Opposite lengths balance on the frame and hence on each tile.

Keep only classes $0,1,2,3$, redrawing their segments with their original lengths directed right, up, left, down, respectively. Give all other segments zero vectors. Every tile closes and the frame retains its area. By the first integration rule some tile has nonzero signed area. It must contain four cyclically alternating horizontal and vertical edges. Otherwise the nonzero vectors form at most one horizontal and one vertical run, each of net displacement zero.

Forget reversal and use the following distance on $H/\langle 2\rangle$.

$$
\delta(x,y)=
\begin{cases}
0 & x=y,\\
1 & x-y=1,\\
1/2 & \text{otherwise}.
\end{cases}
$$

Positive distances lie between $1/2$ and $1$, so the triangle inequality holds. Every point has only one partner at distance one. Every triangle therefore has perimeter at most two, including triangles with repeated vertices.

At a corner let $\delta$ denote the distance between adjacent edge classes and $r$ the actual exterior turn. Both are zero at straight angles. Apply the triangle inequality on each of the four paths between the alternating edges. Translation and negation preserve the distance, so congruence gives on **every tile**

$$
\sum\delta\ge4=\sum r.
$$

At a vertex $\sum r=2b-m$. If $b\ge m$ then $\sum\delta\le b\le\sum r$. At a full turn of three corners the perimeter bound gives $\sum\delta\le2=\sum r$. Summing the same corners in the two ways forces equality on every tile and at every vertex.

### Recovering actual directions

Apply the second integration rule with weights $r-\delta$. The resulting edge numbers satisfy $t_{\rm out}-t_{\rm in}=\delta-r$ on counterclockwise traversal. Thus corresponding edge numbers on a direct copy differ by a constant. On a reflected copy they are negated and then shifted by a constant.

Use the opposite-label identity again, this time in $H\times\mathbb R$ with labels $(\bar\theta,t)$ and reversal $(2,0)$. On the frame $t=0$. Each edge therefore has a partner labeled $(\bar\theta+2,t)$. Along the tile boundary between these edges the total actual turn $R$ satisfies

$$
R=\sum r=\sum\delta\in\tfrac12\mathbb Z,\qquad
R-2\in\Lambda,\qquad 0<R<4.
$$

As $\tfrac12\mathbb Z\cap\Lambda=4\mathbb Z$, we get $R=2$. The partners are parallel.

If a nonaxial edge existed, choose a highest one among parallel edges for a fixed normal. Its relative interior lies inside the rectangle. A tile on its upper side has an edge on this line and a parallel partner strictly higher, a contradiction. All edges are axial and each convex tile is a rectangle. $\square$
