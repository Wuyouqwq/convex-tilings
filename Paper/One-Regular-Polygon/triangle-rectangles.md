# One equilateral triangle, quadrilaterals and additional rectangles

**You Wu**

[The case without extra rectangles](triangle-pairing.md) · [One equilateral triangle](triangle-case.md)

The [wall pairing theorem](triangle-pairing.md) excludes a rectangle tiled by one equilateral triangle and any positive number of congruent quadrilaterals of cyclic angles $90^\circ,120^\circ,120^\circ,30^\circ$. Allowing extra rectangles can remove the long chains of quadrilateral sides on which that proof depends. Here we obtain a necessary lower bound by counting three kinds of vertices, even when no target side reaches the frame.

**Theorem.** Tile a rectangular frame by one equilateral triangle of side $h$, an odd number $N$ of congruent convex quadrilaterals with the specified angle order and any finite number of extra rectangles. The rectangles may have arbitrary orientations and dimensions. All pieces are compact, have positive area and have disjoint interiors. Reflections, partial side contacts and T-junctions are allowed. For the successive vertices $R,A,B,C$ of the quadrilateral, in the angle order above, write

$$
 RA=s,\qquad AB=t-s,\qquad BC=t+s,\qquad CR=q=\sqrt3\,t,
 \qquad 0<s<t .
$$

These side relations follow by [orthogonal projection](triangle-pairing.md#1-geometry-and-notation). There is a common unit in which $s,q,h$ are positive integers with greatest common divisor one. In this unit

$$
 s\equiv0\pmod2,\qquad q\equiv h\equiv1\pmod2,\qquad
 N\equiv1\pmod4,\qquad N\ge41 .
$$

In particular $q=2s$ is impossible. The theorem gives necessary conditions. Existence at the lower bound remains undecided by the argument.

## 1. Counting the directed sides

Choose coordinates with the three directed unit vectors of the counterclockwise triangle equal to

$$
 a_j=e^{2\pi i j/3},\qquad j\in\mathbb Z/3\mathbb Z .
$$

Put $b_j=i a_j$. The two unoriented axes of $a_j,b_j$ constitute pair $j$. All directions lie in the lists $\pm a_j,\pm b_j$, since the angles are multiples of $30^\circ$ and positive-length contacts propagate the direction grid. For this propagation one may cross from any piece to the triangle along a path avoiding all vertices.

Traverse each piece counterclockwise. Call a quadrilateral of type $m$ if its $s$ side lies on an $a$ axis and of type $n$ otherwise. Use $m,n$ also for their respective counts. A representative of type $m$ has the following four side vectors, starting with $RA$.

$$
 -s a_0,\qquad (t-s)a_2,\qquad -(t+s)a_1,\qquad q b_0 .
 \tag{1}
$$

The other placements are obtained by rotations and reflections, reversing the order of traversal after reflection. On any tile let $\epsilon,\eta$ be the directed signs of the $s,q$ sides with respect to the displayed positive axes. Let $E_m,E_n$ be the sums of $\epsilon$ and $F_m,F_n$ the sums of $\eta$ in the two types.

Sum signed lengths first over all $a$ axes and then over all $b$ axes. On a tile of type $m$, each of its three $a$ directions contributes a term $\epsilon s$ and the remaining two terms in $t$ cancel. Its $b$ contribution is $\eta q$. The roles are exchanged for type $n$. Opposite rectangular sides cancel, as do the two banks of each inner seam after subdivision. The triangle contributes $3h$ in the first sum. Hence

$$
 3s E_m+qF_n=-3h,\qquad 3s E_n+qF_m=0 .
$$

The determinant $3(E_mF_m-E_nF_n)$ is congruent to $m^2-n^2\equiv1\pmod2$. Solving for $s/h,q/h$ gives rationals with odd denominators. Clearing these denominators and removing the common divisor gives the units in the theorem, with $h$ odd. Now $t=q/\sqrt3$ is irrational.

Next compare the rational and irrational parts of the signed sums **on each individual axis**. For a tile of type $m$ whose $q$ vector is $\eta q b_j$, the two terms in $t$ have directions and signs given by

$$
 \eta t(a_{j-1}-a_{j+1}).
$$

This follows from (1) by rotation through multiples of $60^\circ$. Reflection in the real axis interchanges indices $j$ and $-j$ and negates the $b$ vectors. Reversing the traversal restores the same rule. For type $n$ a quarter-turn gives the rule with $a$ replaced by $b$ and the overall sign reversed.

Let $M_j$ be the sum of $\eta$ over type $m$ tiles whose $q$ side is on $b_j$. The coefficient of $t$ on $a_k$ is $M_{k+1}-M_{k-1}$, so all three $M_j$ are one integer $M$. The rational part on each $b_j$ consequently gives

$$
 sE_n=-qM,\qquad m\ge3|M|,\qquad m\equiv M\pmod2.
 \tag{2}
$$

The parity follows because the counts in the three groups of type $m$ are each congruent to $M$. The rational part on any $a_j$ gives $\gcd(s,q)\mid h$, so $\gcd(s,q)=1$. Also $M\ne0$, for otherwise $E_n=0$ and both $m,n$ would be even.

## 2. Three colors at a junction

Keep only the corners $A,B,C$ of each quadrilateral and the three corners of the equilateral triangle. At each retained corner two different axis pairs meet. Give the corner the color $j$ of the missing pair. Each of the pieces considered has one retained corner of each color. Give the quadrilateral corners weight $+1$ and the triangle corners weight $-1$.

**At every junction the three colors have equal weighted counts.** To see this, record the change of axis pair along the counterclockwise boundary of each incident face. At $A,B,C$ the exterior turns are $60^\circ,60^\circ,150^\circ$, all $-30^\circ$ modulo $90^\circ$. Thus they send $r$ to $r-1$, with missing color $r+1$. A triangle corner of the same color makes the reverse transition. Straight sectors and right angles preserve the pair. The number entering each pair equals the number leaving it, since inner segments are oppositely traversed and the frame also preserves its pair. In the cycle of three pairs these equalities mean that the net count along each of the three transitions is the same. Those net counts are precisely the three weighted color counts.

## 3. Coordinates recording the three colors

On the rational span of $1,t$ put

$$
 r(x+yt)=x,\qquad u(x+yt)=y,\qquad x,y\in\mathbb Q .
$$

Extend both functions rational-linearly to the span of all subdivision lengths. For each $j$ we introduce a coordinate $c_j$ taking values in a plane. Along either axis of pair $j$ the increment is zero. For $k\ne j$ set $\lambda_{kj}=\operatorname{sgn}\sin(2\pi(k-j)/3)$ and use the following increments, negating them for the opposite directions.

| Directed step | Increment of $c_j$ |
| --- | --- |
| $\ell a_k$ | $(\lambda_{kj}r(\ell),-q u(\ell))$ |
| $\ell b_k$ | $(-q u(\ell),-\lambda_{kj} r(\ell))$ |

Rectangular sides cancel in opposite pairs. On the triangle only the two $a$ axes other than $a_j$ contribute and the increments are opposite. For the representative (1), the increments are

| $j$ | $RA$ | $AB$ | $BC$ | $CR$ |
| --- | --- | --- | --- | --- |
| 0 | $(0,0)$ | $(s,-q)$ | $(-s,q)$ | $(0,0)$ |
| 1 | $(s,0)$ | $(-s,-q)$ | $(0,0)$ | $(0,q)$ |
| 2 | $(-s,0)$ | $(0,0)$ | $(s,q)$ | $(0,-q)$ |

The rows sum to zero. Rotation by $120^\circ$ permutes the indices. Rotation by $90^\circ$ sends each increment $(X,Y)$ to $(Y,-X)$, and reflection in the real axis sends $j$ to $-j$ and $(X,Y)$ to $(-X,Y)$. These operations generate the grid symmetries, proving closure on every quadrilateral. Additivity on subdivided lengths allows us to integrate along the graph, as every closed walk is generated by face circuits.

On any one piece with retained corners, the two corners of colors different from $j$ have the same $c_j$ coordinate. They are joined by one side of pair $j$, or by two such sides through $R$. Write their common coordinate as $z_j$ and the coordinate of the corner of color $j$ as $z_j+w_j$. Each of these quantities is local to the piece.

For (1) the colors of $A,B,C$ are $1,0,2$ respectively. Reading the table gives

$$
 w_0=(s,-q),\qquad w_1=w_2=(s,q).
$$

The rotation and reflection rules now give the following component bounds, where the entry containing $\epsilon$ is constant over the three values of $j$ on a given tile.

| Piece | Horizontal component of $w_j$ | Vertical component of $w_j$ |
| --- | --- | --- |
| Type $m$ | $-\epsilon s$ | $\pm q$ |
| Type $n$ | $\pm q$ | $\epsilon s$ |
| Triangle | Same signed value $\pm h$ for all $j$ | $0$ |

In particular

$$
 w_j-w_k\in(2q\mathbb Z)^2 .
 \tag{3}
$$

For integrality, form a graph on the actual points carrying retained corners, connecting the three points of each piece. Along each connection the changes of all three coordinates are integral. In each connected component subtract the coordinates of one fixed vertex from those of every vertex. This makes all $z_j$ integral. The color equality at each point is unaffected.

## 4. Products of coordinates

Write $\sum^*$ for the sum over the quadrilaterals minus the contribution of the triangle. By the pointwise color equality, the three weighted distributions of the complete tuple $(c_0,c_1,c_2)$ agree. We may therefore sum any fixed function of the tuple at the corner of color $j$ and equate the result to the corresponding sum at any other color.

For $j\ne k$ write $l$ for the third index, and take components $X,Y$ independently from the two coordinate components. Compare the colors $j,l$ using the function $c_j^X c_j^Y$. This gives

$$
 \sum{}^* (z_j^Xw_j^Y+z_j^Yw_j^X+w_j^Xw_j^Y)=0 .
$$

Next compare colors $k,l$ using $c_j^X c_k^Y$ and $c_j^Y c_k^X$. The identities are

$$
 \sum{}^* z_j^Xw_k^Y=\sum{}^* z_j^Yw_k^X=0 .
$$

Subtract them from the first identity and use (3). It follows that

$$
 2q\mid \sum{}^* w_j^X w_j^Y .
$$

For two distinct components the triangle contributes zero and each quadrilateral contributes $\pm sq$. Their number is odd, so $s$ is even. Thus $q$ is odd by coprimality.

For $X=Y$ the first two terms of the subtraction are equal. This gives an extra factor two in the divisibility, hence

$$
 4q\mid ms^2+nq^2-h^2,\qquad
 4q\mid ns^2+mq^2 .
 \tag{4}
$$

Reducing modulo four gives $4\mid m$ and $n\equiv1\pmod4$. Reducing the second relation modulo $q$ gives $q\mid n$.

## 5. A quadratic lower bound

Set $D=|M|/s$. Equation (2) and $\gcd(s,q)=1$ show that $D$ is a positive integer and $|E_n|=qD$. Since $n$ is odd, $D$ is odd. We prove

$$
 n\ge q\bigl(q+D-\gcd(q,D)\bigr)\ge q^2 .
 \tag{5}
$$

Keep just the vertical components of $c_0,c_1$ modulo $q$ and multiply both by the inverse of $s$ modulo $q$. Every type $m$ tile and the triangle have coincident projections for the three colors. They drop out of the comparison. For each type $n$ tile, the projections of colors $0,1,2$ in that order are

$$
 (x+\epsilon,y),\qquad (x,y+\epsilon),\qquad (x,y)
$$

in $(\mathbb Z/q\mathbb Z)^2$. Negate both coordinates throughout if needed, so that the positive shifts outnumber the negative ones by $qD$. Write $P(x,y),B(x,y)$ for the numbers of positive and negative tiles based at $(x,y)$.

Equality of the counts of colors 0 and 2 at $(x,y)$ gives

$$
 P(x-1,y)+B(x+1,y)=P(x,y)+B(x,y).
$$

Thus $P(x,y)-B(x+1,y)$ depends only on $y$. The other comparison is identical with the roles of the coordinates exchanged. Write

$$
 P(x,y)-B(x+1,y)=C_y,\qquad
 P(x,y)-B(x,y+1)=L_x .
$$

Summing over the whole array gives $q\sum_y C_y=qD$. Set $b_x=\sum_y B(x,y)$. Summing each identity over $y$ and subtracting gives

$$
 b_{x+1}-b_x=qL_x-D\equiv-D\pmod q .
$$

Let $g=\gcd(q,D)$. The $q$ nonnegative integers $b_x$ visit the residues in one congruence class modulo $g$, each $g$ times modulo $q$. Their sum is at least

$$
 g\left(0+g+2g+\cdots+(q/g-1)g\right)=q(q-g)/2 .
$$

Since $n=qD+2\sum_x b_x$, this proves (5).

## 6. Counting the tiles

We have $s\ge2$ and $q>\sqrt3\,s$ with $q$ odd. Hence $q\ge5$. If $q\ge7$, then $n\ge49$. If $q=5$, we must have $s=2$ and $m\ge3sD\ge6$. By (4), $m$ is divisible by four and is a square modulo five since $ms^2\equiv h^2\pmod5$. The numbers eight and twelve have residues three and two, both nonsquares. Thus $m\ge16$, and $n\ge25$ by (5). This gives $N=m+n\ge41$ and $N\equiv1\pmod4$, as claimed. $\square$

[Wall pairing without additional rectangles](triangle-pairing.md) · [One equilateral triangle](triangle-case.md)
