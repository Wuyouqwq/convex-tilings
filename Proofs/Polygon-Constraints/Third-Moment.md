# What the third edge moment detects

**You Wu**

Walk counterclockwise around a convex polygon $P$. Write each directed side as $\ell e^{i\theta}$ and put

$$
M_j(P)=\sum_{\partial P}\ell e^{ij\theta}.
$$

Closure gives $M_1=0$. For odd $j$, subdividing an edge does not change its contribution, and reversing it changes the sign. Thus moments add under dissection. In a rectangle the sum of the moments of the tiles vanishes automatically. What can we say about the individual terms?

## 1. A sharp inequality for one side

Let a rectangle parallel to the axes be tiled by finitely many convex polygons. For any whole tile side of length $L$ and direction $\theta$,

$$
\sum_T |M_3(T)|\ \ge\ 4L|\sin(2\theta)|.
$$

In fact, if just the imaginary part of every $M_3(T)$ vanishes, all sides are horizontal or vertical.

**Proof.** On a directed segment $(x,y)$ of direction $\phi$ the imaginary part of the third moment plus the first is

$$
\ell(\sin 3\phi+\sin\phi)=4y\cos^2\phi.
$$

This quantity vanishes on the walls. Suppose the specified side slopes upward in its chosen orientation. Extend it along edges in either direction until reaching the frame, so that along the resulting path the height never decreases. In the forward direction take a rising segment if possible and otherwise go east. At an interior vertex one of the two choices is available, since the incident rays leave no gap greater than a straight angle. In the backward direction go down or west. Lexicographic monotonicity prevents repetition. Subdivision points on the chosen side cause no problem.

Sum around the tiles on either side of this path. Interior segments cancel and the walls contribute nothing. The two signed sums are opposite. Each has absolute value at least the contribution from the specified side, since all path contributions have the same sign. Thus

$$
\sum_T |\operatorname{Im} M_3(T)|\ge8L|\sin\theta|\cos^2\theta.
$$

This proves the assertion using only the imaginary parts. Interchanging the coordinates, or using $\ell(\cos3\phi-\cos\phi)=-4x\sin^2\phi$, gives the lower bound $8L|\cos\theta|\sin^2\theta$ for the sum of absolute real parts. Apply the triangle inequality to the two-component vectors of absolute parts to obtain the displayed estimate. An axis-parallel side requires no estimate. A single diagonal cut gives equality.

## 2. A pentagon on the boundary

**Theorem.** Tile a convex triangle or quadrilateral by finitely many convex polygons. Suppose every tile sharing a positive-length interval with the boundary is a genuine pentagon, with five maximal sides. Then one of those pentagons has nonzero third moment. To find one, choose a boundary tile side minimizing the sum of the two interior angles at its ends.

The inner tiles can have any shapes. In particular, similar copies of a convex pentagon with zero third moment cannot tile a triangle or quadrilateral, at any scales. Rotation, reflection and rescaling all preserve the condition of vanishing.

**Five directions.** Write the unit side directions of a pentagon as $u_j=e^{i\theta_j}$ in counterclockwise order. Suppose $M_3=0$. Together with closure and the conjugate equations this gives

$$
\sum_j\ell_j u_j^r=0\qquad (r=-3,-1,1,3).
$$

If there are at most four unoriented axes, combine opposite directions by subtracting their lengths. Multiplying each remaining coefficient by $u_j^{-3}$ gives a Vandermonde system with distinct nodes $u_j^2$. It has zero kernel. Hence every side would be paired with an equal opposite side, impossible with five sides.

With five distinct axes the same matrix has a one-dimensional kernel. For $z_j=u_j^2$, Lagrange interpolation gives

$$
\ell_j u_j^{-3}=\frac{C}{\prod_{k\ne j}(z_j-z_k)}.
$$

Since $u_j^2-u_k^2=2iu_ju_k\sin(\theta_j-\theta_k)$, the lengths must be proportional to the real numbers

$$
\frac{1}{\prod_{k\ne j}\sin(\theta_j-\theta_k)}.
$$

In particular all five denominators have the same sign. Let $f_j$ count the other directions in the open half-circle immediately counterclockwise from $u_j$. The sign is $(-1)^{f_j}$. Positive closure precludes a closed semicircle containing all the directions, so $1\le f_j\le3$. Each pair contributes exactly once to $\sum_j f_j=10$. Five odd integers cannot have even sum. Thus **all five counts equal two**.

Conversely this condition makes the five displayed reciprocals positive and gives both vanishing moments, with the lengths unique up to scale. The directions in cyclic order give a convex pentagon. In particular, two consecutive exterior turns have sum less than $\pi$. Equivalently, the interior angles at the ends of each side have sum greater than $\pi$.

**Count from the frame.** A tile side overlapping a frame side in positive length lies wholly on that side by convexity. Suppose there are $M$ such sides in a convex $m$-gon. Count the two endpoint angles of each of the $M$ sides, with incidences. At each of the $M-m$ noncorner junctions their sum is at most $\pi$. A frame corner of angle $\alpha$ contributes at most $2\alpha$, even if both sides belong to the same tile. Thus the grand total is at most

$$
(M-m)\pi+2(m-2)\pi=(M+m-4)\pi.
$$

When $m\le4$, the side of least endpoint sum has sum at most $\pi$. Its pentagon cannot have zero third moment by the preceding argument. More generally, if every boundary side has endpoint sum at least $\pi+\epsilon$, the count gives $M\epsilon\le(m-4)\pi$.

The arguments use actual Euclidean directions. They do not require the tiles to be congruent or the number of tiles to be odd. For the corresponding question about changing directions by other odd multipliers see [Why three is special](Odd-Multipliers.md).
