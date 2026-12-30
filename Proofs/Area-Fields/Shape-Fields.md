# The shape field is a linear span

**You Wu**

Let a convex polygon $Q$ be tiled by $N$ similar copies of a convex polygon $P$. Reflections and partial edge contacts are allowed. Let $K\subset\mathbb R$ be a field containing the sines and cosines of the angles of both polygons. Write $K(B)$ for the field obtained by adjoining all ratios of side lengths of $B$, and set

$$
E=K(Q),\qquad F=K(P).
$$

If the copies have linear scales $s_i$, then

$$
\boxed{\quad E\subseteq F,\qquad F=\sum_{i=1}^N E\,\frac{s_i}{s_1}.\quad}
$$

In particular $[F:E]$ is the rank over $E$ of the list of scales. It is bounded by the number of distinct sizes. Equality with $N$ is possible for every $N\ge3$ in one fixed $2:1$ rectangle.

The argument uses formal signed area, as in Richard Kenyon's *Tilings of convex polygons* (1997). Its two applications here go in opposite directions. First we suppress the positive square of the frame, then those of the tiles.

## One positive square

Let $v_1,\ldots,v_n$ be the consecutive unit directions of a convex polygon, with straight corners suppressed. For real signed lengths satisfying $\sum a_jv_j=0$ put

$$
A(a)=\frac12\sum_{j<k}a_ja_k\det(v_j,v_k).
$$

There is a linear form $u$ over the angle field, positive on positive lengths, such that $A$ is negative definite on $u=0$.

In fact, suppose the exterior turns $\alpha,\beta$ at the ends of side $j$ have sum less than $\pi$. Extend its neighbors to meet. Add to their lengths, respectively,

$$
a_j\frac{\sin\beta}{\sin(\alpha+\beta)},\qquad
a_j\frac{\sin\alpha}{\sin(\alpha+\beta)} .
$$

The signed area increases by $a_j^2\sin\alpha\sin\beta/(2\sin(\alpha+\beta))$. The triangle determinant proves this even for signed lengths. Keep $a_j$ as an extra coordinate so the operation is reversible.

The mean sum of two consecutive turns is $4\pi/n$. Thus we can continue while $n\ge5$. If we stop at four, all consecutive sums are $\pi$, giving a parallelogram. For its sides $x,y$ and angle $\gamma$ the area is

$$
\frac{\sin\gamma}4\big((x+y)^2-(x-y)^2\big).
$$

Take $u=x+y$. If we stop at a triangle, one side $u$ determines all the others and the area is a positive multiple of $u^2$. Subtract the squares added along the way. The retained coordinates determine the original lengths, proving strict negativity on the kernel. The extensions preserve positivity, so $u>0$ on actual polygons.

## Two uses of additivity

Place one frame vertex at the origin and one edge horizontally. All unit edge directions belong to $K^2$. Indeed we can turn around any face using matrices over $K$, then cross a common segment to the next face. Paths avoiding the finitely many vertices connect all faces this way.

Apply a linear functional $f$ over a field containing $K$ to each coordinate. Its domain need only be the span of the coordinates and lengths used. Each directed step $av$ becomes $f(a)v$. Though the order of points on a side may change, subdivision along a line leaves the shoelace sum unchanged. Internal segments cancel, giving

$$
A_Q(f)=\sum_i A_i(f). \tag{1}
$$

For a reflected copy, reversal of the boundary order cancels the sign of the reflection. Thus the same area form works for all tiles in prototile indexing. The identity also holds for any assignment of vertices respecting the edge directions as unoriented lines.

Normalize $P$ by $u_P=1$, writing $a_j$ for its side lengths. Then $F=K(a_1,\ldots,a_n)$ since the normalizing factor was a $K$-linear form. The corresponding value of $u_P$ on copy $i$ is $s_i$.

**Kill the frame form.** Take $f$ linear over $F$ with $f(u_Q)=0$. By (1),

$$
0\ge A_Q(f)=A_P\sum_i f(s_i)^2\ge0.
$$

Every $f(s_i)$ vanishes, as does the image of each frame length by strict negativity. Hence every scale and frame length belongs to $F u_Q$. Otherwise a basis extension would give a functional separating it from $u_Q$. This proves $E\subseteq F$ and $s_i/s_1\in F$.

**Kill all tile forms.** Now take $f$ linear over $E$ and zero on $S=\sum_i E s_i$. All frame sides change by a common real factor, so the frame area is nonnegative. Each tile has transformed $u_P$ equal to zero, so every tile area is nonpositive. Again equality forces every transformed tile length to vanish. Separation gives $s_i a_j\in S$ for all $i,j$.

The real numbers $c$ with $cS\subseteq S$ form a field. They form a ring, and multiplication by any nonzero such $c$ is an injection of a finite-dimensional $E$-space into itself, hence a surjection. This field contains $E$ and every $a_j$. Thus $F s_1\subseteq S$. The reverse inclusion was proved in the first step. This proves the formula.

For a parallelogram frame there is a useful version of the first step even for a **nonconvex simple** prototile. Suppose its vertex coordinates and all placement matrices, apart from translation and scale, are over a real field $F_0$. Write adjacent frame vectors as $ud,ve$ with $d,e\in F_0^2$ and $\det(d,e)>0$, using tile directions along the frame. For every $F_0$-linear $f$ the same identity gives

$$
\det(d,e)f(u)f(v)=|P|\sum_i f(s_i)^2.
$$

Set $f(u)=0$. Each $s_i$ belongs to $F_0 u$ by separation, so all scale ratios belong to $F_0$. Here the edge vectors and placement matrices must be defined over $F_0$. Their Euclidean lengths need not belong to $F_0$.

## How many shapes fit one drawing?

Fix the frame up to scale, the cyclic angles of the prototile, and the complete combinatorial drawing. This records incidence, order of subdivision, gluing, correspondence of corners and reflection choices. Do not insert extraneous subdivision vertices. A normalized shape is the ordered tuple of side lengths in the specified corner indexing with $u_P=1$. We do not identify cyclic permutations. There are at most $N$ normalized shapes and at most one realization up to scale per shape for these data.

Fix the frame origin and direction. Allow any real dilation of the frame and any vertex assignments satisfying the parallelism conditions on the segments. Drop positivity and similarity. On this vector space $V$ read the $N$ tile forms

$$
U(p)=(u_1(p),\ldots,u_N(p)).
$$

The map is injective. If $U(p)=0$, (1) has a nonnegative left side and nonpositive summands, so every whole tile edge has zero length. On a maximal straight seam each side is a chain of whole edges with common endpoints. Both chains collapse, and every subdivision vertex is an endpoint on at least one chain. On the frame use the inner chain. Connectedness now puts every vertex at the origin.

Recover a configuration from its image under $U$ and read the $j$th signed lengths of all tiles. Extend this linear map to a matrix $M_j$ on $\mathbb R^N$. Each actual solution gives

$$
M_j s=a_j s,\qquad s=(s_1,\ldots,s_N)^{\mathsf T}.
$$

If there were $N+1$ distinct tuples $a$, a linear combination of the $M_j$ separating the tuples would have $N+1$ eigenvalues. No commutativity assumption is needed. For two realizations of the same tuple, superpose the frames and subtract the vertex assignments. Then (1) gives $0=A_P\sum_i(s_i-s_i')^2$. Injectivity finishes the proof. Since the total number of genuine vertices is bounded, only finitely many drawings occur for fixed $N$, frame and angles.

Two refinements are worth recording.

* Normalize $u_Q=1$. The equations defining $V$ and the extensions $M_j$ can be taken over $E$. The first area argument gives $s_i\in F$, and injectivity gives all coordinates in $F$. Every $E$-embedding of $F$ into $\mathbb C$ gives a common eigenvector with tuple $\sigma a$. Thus the **sum of the degrees** of pairwise nonconjugate shapes for this drawing is at most $N$, by the same separating linear combination. Even conjugates with no positive realization count.
* Apply (1) to the real and imaginary parts of the embedded coordinates and add. Since $A$ is a real quadratic form, the sum for a complex multiple $zb$ is $|z|^2$ times that for $b$. Consequently

$$
A_Q=\big(A(\operatorname{Re}\sigma a)+A(\operatorname{Im}\sigma a)\big)
           \sum_i|\sigma s_i|^2 .
$$

The factor in parentheses is strictly positive. For example, using as prototile the pentagon left after cutting a corner triangle of horizontal leg $p$ and vertical leg $tp$ from a rectangle of width 1 and height $h$, with $t>0$ in $K$, requires $2\operatorname{Re}\sigma(h)>t|\sigma(p)|^2$. Renormalizing the prototile only changes the test by a positive factor.

## Reaching the degree bound

Start with a rectangle of aspect ratio $x$. Turn the entire drawing through a right angle and append on the right a rectangle of the same height and aspect ratio $x$. Repeat. The ratio after $n$ tiles satisfies

$$
r_1=x,\quad r_{n+1}=x+1/r_n,\qquad r_n=P_n(x)/P_{n-1}(x),
$$

where $P_0=1$, $P_1=X$, $P_{n+1}=XP_n+P_{n-1}$. For $N\ge3$, $r_N(1)<2<r_N(2)$, so $r_N(x)=2$ for some $1<x<2$.

For a positive integer $b$ all roots of $P_N-bP_{N-1}$ lie in the open right half-plane. Consecutive polynomials have no common root by the recurrence. For a number with negative real part, successive values of $r_n$ keep negative real part. On the imaginary axis the alternating parity of the polynomials makes the ratio purely imaginary whenever defined.

This monic integral polynomial has root sum $b$. Each monic irreducible factor over $\mathbb Q$ therefore has positive integral root sum. For $b=2$ the factor containing $x>1$ already accounts for at least two. This proves irreducibility and degree $N$ over $E=\mathbb Q$. All $N$ scales must be linearly independent.

For $b=1$ the same argument gives irreducibility immediately. If $N\ge3$ is odd, $r_N(0^+)=0$ and $r_N(1)>1$, so there is a positive solution for a square as well. At $N=3$ its equation is $x^3-x^2+2x-1=0$.

[Area fields](README.md) · [Dimension of area lists](Dimension.md) · [Record G0228](../../Results/Topics/G0228.md)
