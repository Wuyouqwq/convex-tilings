# A ring test for similar tiles

**You Wu**

Suppose a rectangle is tiled by similar copies $P_1,\ldots,P_N$ of a convex polygon, together with any finite number of additional rectangles. The copies may be reflected. Set

$$
a_i=\frac{|P_i|}{|P_1|+\cdots+|P_N|},\qquad A=\mathbb Z[a_1,\ldots,a_N].
$$

**Theorem.** If $1/2\notin A$, every tile is a rectangle parallel to the frame.

For rational $a_i$ the test just asks that their reduced denominators be odd. Indeed, if $a_i=p/q$ in lowest terms, Bézout's identity puts $1/q$ in $A$. The point of the formulation is that the areas need not even be algebraic.

We give a proof in which the labels on the edges describe all solutions of the angle equations at once. Compare the [triple-angle proof](triple-angle.md), which allows a wider choice of extra pieces.

## Cancellation with square roots

Write $s_i=\sqrt{a_i}$. Let $H$ be a finitely generated abelian group with no nonzero element of odd order. For permutations $g_i(t)=b_i\pm t$ of $H$, write $U_i f=f\circ g_i^{-1}$. We claim that, for a real function $f$ of finite support,

$$
\sum_i s_i U_i f=0\quad\Longrightarrow\quad f=0.
$$

The structure theorem gives $H$ as a direct sum of a free group and a finite abelian 2-group. Thus, for large $k$, the quotient by $2^kH$ separates the finitely many points of the support. Sum the equation on each coset. It suffices to prove the claim on a finite abelian 2-group of order $h$.

First, $B=A[s_1,\ldots,s_N]$ has $B/2B\ne0$. The square-free monomials in the $s_i$ generate $B$ as an $A$-module. If $B=2B$, their column $w$ would satisfy $w=2Mw$ for a matrix over $A$. Multiplication by the adjugate of $I-2M$ gives $\det(I-2M)=0$, since one entry of $w$ is 1. But this would put $1$ in $2A$.

In $B/2B$ we have

$$
\det\left(\sum_i s_i U_i\right)=\left(\sum_i s_i\right)^h .
$$

To see this, pick an element $b$ of order two when $h>1$. All the permutations preserve the pairs $\{t,t+b\}$. The functions constant on pairs form an invariant submodule. On it we have the permutations of the pairs themselves. On the quotient we have exactly the same permutations, as we see by taking the sum on each pair in characteristic two. The determinant is therefore the square of the determinant for the group of half the size. Induction proves the formula. Since $(\sum s_i)^2=\sum a_i=1$ in the quotient ring, the determinant is a unit there. In particular its real value is nonzero. This proves the claim.

## What an opposite label means

Use the right angle as unit. Give the interior angles of the prototile names $x_1,\ldots,x_n$ and use the corresponding names on its copies. Leave the angles of the extra rectangles fixed. At every junction require the genuine corners to have their original sum, omitting straight angles. These equations define a nonempty affine space $V$. Summing them shows that $\sum x_j=2n-4$ on $V$.

Use the additive group of integer combinations of the functions $1,x_1,\ldots,x_n$ on $V$, identifying functions whose difference is a **constant** of the form $4p/q$ with $p,q$ integers and $q$ odd. In this group 1 has order four. There is no nonzero element of odd order, since division of such a constant by an odd integer leaves it of the same form.

Label a horizontal ray of the frame 0. Around a vertex, add the angle of each sector as we pass counterclockwise from one outgoing ray to the next. Use the actual straight and exterior sectors. Passing along an edge from one outgoing end to the other adds 2. These rules are consistent. Cut off a small disk around each vertex and follow the labels on the resulting graph. The increment around a disk is four, and around each remaining tile face it vanishes modulo four by the polygon angle sum. These face circuits generate all cycles. The four directed sides of the frame have labels $0,1,2,3$ in order.

Read a tile counterclockwise. For each $t$, subtract the total length with label $t+2$ from that with label $t$. The extra rectangles have zero tables. The copies have tables $s_i U_i f$, where $f$ is the table for a prototile of area $\sum_i |P_i|$. Reflection reverses the order and adds a half-turn, which can be absorbed in the translation $b_i$. On summing, every internal segment cancels, and so do opposite sides of the frame. By the claim, $f=0$.

In particular, each side of a copy has a partner with opposite label. The sum $L$ of the exterior turns between them satisfies

$$
L=2+4p/q\quad\text{everywhere on }V,\qquad q\text{ odd}.
$$

To turn this into an ordinary half-turn it will suffice to find **one** point of $V$ with half-integral coordinates.

## A half-integral solution

Keep the lengths of edges with labels $0,1,2,3$, pointing them east, north, west and south respectively. Replace all other edges by zero. Each face closes by the table identity, so these steps integrate to coordinates on the vertices. The frame is unchanged. The signed areas of the walks add to the frame area by cancellation along seams. Each extra rectangle keeps its area or collapses to a point. Some designated copy therefore has positive signed area.

Compute this area by $\oint X\,dY$. Some northward step lies farther right than some southward step. Between the latter and the former, in boundary order, there must be an eastward step, and on the way back a westward step. Thus four sides alternate between the two frame axes.

Identify opposite labels and give the resulting axes distance zero if equal, one if perpendicular (their classes in $H/\langle 2\rangle$ differ by the class of 1), and $1/2$ otherwise. This is a metric. At corner $j$ put $h_j$ equal to the distance between the incident axes. The four alternating sides and the triangle inequality give $\sum h_j\ge4$ on that copy, hence on every copy. Each extra rectangle contributes four.

At a junction let $b$ genuine corners have total interior angle $k$. Their total exterior turn is $2b-k$. If $b\ge k$ then $\sum h_j\le b\le2b-k$. The only other case is $b=3,k=4$, since all genuine angles are less than two. Here the three axes form a triangle of perimeter at most two. Among three distinct axes at most one pair is perpendicular, and coincident axes cause no difficulty.

The lower bounds over pieces and upper bounds over junctions have the same sum, the total exterior turn. Thus all are equalities. Replacing the interior angles by $2-h_j$ gives the promised point of $V$.

At this point $4p/q=L-2$ is half-integral, so the odd denominator cancels and $L\equiv2\pmod4$. At the true angles $0<L<4$ by convexity. Hence $L=2$.

Every side now has an actual parallel opposite side. If any side were oblique, take a furthest one in a fixed normal direction among all sides parallel to it. It cannot lie on the frame. Across an open subsegment the next tile has another parallel side still farther out, a contradiction. $\square$

[Odd areas](README.md) · [Direction labels](triple-angle.md) · [Record G0001](../../Results/Topics/G0001.md)
