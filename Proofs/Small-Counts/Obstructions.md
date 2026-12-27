# Prime counts, nine copies and hidden corners

These results are independent of the strip classifications. The first two use different records of direction. In both arguments one must establish closure before interpreting an area or a projected boundary.

## At an odd prime, rotations within each orientation class have finite order

**Theorem.** Suppose $p$ congruent polygonal disks tile a square, with $p$ an odd prime. Fix a prototype and placements. Between any two placements of equal orientation sign, the relative rotation angle is a rational multiple of a full turn.

**Proof.** Normalize the square and use one of its tiles as prototype. Measure angles in quarter-turns. Modulo $\mathbb Q$, the finitely many edge directions and placement angles generate a finitely generated free abelian group $A$, since $\mathbb R/\mathbb Q$ has no torsion. Write $[\theta]$ for the class of an actual direction. A placement sends this class to $s_i+\epsilon_i[\theta]$, where $\epsilon_i=\pm1$. Let $U,V\in\mathbb Z[A]$ count the shifts $s_i$ of the positive and negative placements respectively. A star reverses exponents.

Take the cyclic first coordinate $j$ of the [formal direction record](Foundations.md) of order $4q$, and any rational solution of the formal length equations. Such a solution exists by rational linear elimination from the actual solution. Retain the actual direction class as an **additional** label. With a common length denominator $D$ cleared, use vectors $le_{\alpha,j}$ for integer steps of length $l$, with $\alpha=[\theta]$ and $e_{\alpha,j+2q}=-e_{\alpha,j}$. Each placement acts by a signed permutation on these vectors, moving the class by $s_i+\epsilon_i\alpha$ and the cyclic label by its formal direction action.

The prototype step sum vanishes. Indeed the oriented sums over copies cancel internally and the square closes in class zero. A nonzero prototype sum, divided by its common power of two and reduced modulo two, would contradict the parity lemma on coordinates of $A$ in an integral basis followed by $j\bmod 2q$. This uses that reversing an actual edge does not change its class.

Integrate the steps to vertex coordinates and project separately to each class $\alpha$. In each projection take the alternating area sum from [Foundations](Foundations.md), with $Je_{\alpha,j}=e_{\alpha,j+q}$, dividing by $D^2$. Let $F\in\mathbb Q[A]$ have these prototype sums as coefficients. Reflection reverses the alternating form and the boundary traversal together. Therefore the projected area equations are

$$
UF+VF^*=2,\qquad U^*F^*+V^*F=2,
$$

where the right side is supported at zero. At augmentation, $F(1)=2/p$. Multiplying the first identity by $U^*$ and subtracting $V$ times the second gives

$$
(UU^*-VV^*)F=2(U^*-V).
$$

Let $D'$ be the least common denominator of all coefficients of $F$. Then $p\mid D'$ and $D'F$ has a nonzero reduction modulo $p$. Since $\mathbb F_p[A]$ is a Laurent polynomial domain, every coefficient of $UU^*-VV^*$ is divisible by $p$.

Translate the two nonempty supports independently to include zero, leaving both autocorrelations unchanged. If their internal differences generate a nonzero subgroup $B$ of $A$, choose a nontrivial sign character of $B$ by taking parity on a basis coordinate. The translated supports generate $B$, so at least one sum suffers cancellation. Their evaluations $u,v$ satisfy $|u|+|v|\le p-2$. But $u+v$ and $u-v$ are odd, and $p\mid(u-v)(u+v)$, which is impossible. Thus each nonempty support has one element. This proves the assertion within each orientation class. $\square$

The proof permits one offset between the two classes. It does not require this offset itself to be rational.

## Four alternating blocks after tripling directions

**Theorem.** Let an odd number $N$ of congruent polygonal disks tile a square of side $S$. Suppose all edge directions are multiples of $30^\circ$ measured from the square axes. Send a directed edge of length $l$ and angle $\theta$ to a step of length $l$ and direction $3\theta$. Suppose the prototype boundary, traversed counterclockwise, now has exactly four maximal cyclic blocks of alternating horizontal and vertical steps, allowing reversals within each block.

If $h,v$ are the signed displacements along the first horizontal block and the following vertical block, put $X=|h|,Y=|v|$. Then

$$
S/X,\ S/Y\in\mathbb Z_{>0},\qquad (S/X)(S/Y)=N.
$$

For **nine copies** specifically, the only possibilities are

$$
h+v=0,\qquad h+9v=0,\qquad 9h+v=0.
$$

**Proof.** Tripling commutes with reversal. The placements induce signed permutation matrices $C_i$ on the new step vectors, since their rotations or reflection offsets are multiples of $30^\circ$. For the prototype step sum $w$, seam cancellation gives $\sum_i\epsilon_i C_i w=0$. The square maps to its reflection in a horizontal axis. Modulo two the integer matrix in this equation is a permutation matrix, since $N$ is odd. Hence it is nonsingular over the reals and $w=0$.

Face closure allows a shared potential on all vertices, by the circuit argument in [Foundations](Foundations.md). Each transformed tile is a translate of its transformed prototype under $C_i$, with traversal reversed for a reflection. Backtracking on a line cancels as an oriented chain, so each of the four blocks reduces to its net segment. The resulting closed chain is a rectangle, possibly degenerate at this stage. All tiles have the same signed area, and their sum is $-S^2$. Thus none degenerates, all run clockwise, and $hv<0$.

The oriented boundary sum is the clockwise square. Taking winding numbers off all transformed segments shows that the net rectangles cover each interior point there once and every exterior point zero times. Closure then gives a rectangle tiling. Applying the rectangular weight argument of [Foundations](Foundations.md) at side $S$ gives the two integers, whose product follows by area. The factorizations of nine and $hv<0$ give the three equations. $\square$

At an odd prime all the net rectangles are parallel spanning strips. In particular the corner placements cannot include copies related by an actual quarter-turn, which would give perpendicular net rectangles. The original steps of a block may extend beyond its net segment. The rectangular conclusion concerns the reduced image.

## How many corner positions can fail to find an ordinary partner?

This counting bound works for **any** number $N$ of congruent polygonal tiles in a rectangle. Let $\nu$ be the number of convex prototype vertices minus the number of reflex ones. Count $B$ edge occurrences on the four outer walls, $t$ interior T-junctions, $m$ interior junctions of at least three convex sectors only, and $b$ interior junctions with a reflex sector and at least two others, excluding straight sectors.

Form a bipartite graph between reflex and convex prototype vertices. Join positions if some copies meet at an ordinary two-tile bend. Let $\delta$ be the maximum of $|I|-|\Gamma(I)|$ over subsets of the reflex positions, including the empty subset. Then

$$
3\le\nu\le5,\qquad
N\delta\le b\le\frac{N(6-\nu)}2+1-\frac{B+t}2.
$$

Indeed each reflex occurrence is either at an ordinary bend or at one of the $b$ junctions. At most $N|\Gamma(I)|$ ordinary partners serve $I$, giving the lower bound. To obtain the upper bound replace each reflex angle by the negative of its gap, in quarter-turn units. This subtracts four at each reflex occurrence. The prototype sum becomes $2(\nu-2)$ and the global sum gives

$$
N(\nu-2)=B+t-2+2m.
$$

Summing exterior turns separately gives $4N\ge4+2(B-4+t+m+b)$. Elimination gives the upper bound, and $B\ge4$ gives the stated range of $\nu$. For $\nu=4$ or $5$, $b<N$ and Hall's theorem supplies a matching of all reflex positions to distinct convex positions.

Require instead that both incident edge pairs agree all the way to their other endpoints. Then the modified deficiency satisfies $N\delta_{\rm full}\le b+2t$. A failed arm match at an ordinary bend ends first at a T point on the longer arm. Only the two directions along its straight sector can lead back to such bends. Charge each failure to one such point and direction.

For nine tiles the length obstruction also requires $3\mid D$ for every formal common denominator. In particular the excess budget of [Foundations](Foundations.md) cannot be zero, since binary equations alone require at most division by two. These restrictions do not classify all nine-copy tilings.

## Hidden components of ordinary bends

Use the same ordinary-contact graph. A connected component is **hidden** if every copy of every one of its vertices occurs at an ordinary bend. Let placements be $x\mapsto B_i x+t_i$ with $B_i$ orthogonal. Fix one copy as prototype.

**Theorem.** For odd $N$, no hidden component exists under either of the following hypotheses.

* The group generated by the relative linear parts is finite of order a power of two.
* One linear part occurs strictly more than $N/2$ times.

**Proof.** In a hidden component put mass $+1$ at each convex prototype position and $-1$ at each reflex one, giving a nonzero finite signed measure $\mu$. Every actual bend in that component has one of each sign. Hence the sum of all placement images of $\mu$ is zero. Taking total mass also shows that the two vertex counts agree.

Choose the least $k$ for which the moment tensor $M=\int x^{\otimes k}\,d\mu$ is nonzero. Such a degree exists by polynomial interpolation on a finite set of distinct points. All terms involving translations use lower moments, so

$$
\sum_i B_i^{\otimes k}M=0.
$$

Each operator is orthogonal. A strict majority of identical terms has norm larger than the combined upper bound for all other terms.

For the group hypothesis let $G$ be the finite group and $a=\sum_i B_i$ in its integral group ring, treating each $B_i$ as a group element. Modulo two its augmentation is one. Every such element of $\mathbb F_2[G]$ is invertible. To see this, induct on the group order, using a central involution $z$ in any nontrivial finite two-group. The quotient by $z$ has smaller order and the kernel of the group-ring map is the ideal generated by $1+z$, of square zero. A unit modulo this ideal lifts to a unit since $1+w$ is invertible when $w^2=0$.

Consequently left multiplication by $a$ in the regular representation has odd determinant. It is invertible over the reals, so $a$ is a unit in $\mathbb R[G]$. Applying the tensor representation shows the displayed sum cannot annihilate $M$. $\square$

In particular this excludes hidden components in an odd orthogonal tiling of a rectangle. A component with only some occurrences at ordinary bends is outside the theorem, as is a proposed replacement of a whole seam by a chord.
