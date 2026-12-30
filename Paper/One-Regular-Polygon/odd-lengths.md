# Signed lengths and four area products

[Odd orders](odd-orders.md) · [Next. Pentagonal tiles](odd-pentagon-tiles.md) · [Verification guide](../../Code/Regular-Polygon/README.md)

We prove the triangular and quadrilateral cases of Theorem 1. Give the regular polygon unit side, choose the prototile so that the scales $\lambda_j$ are positive integers, and suppose $\sum\lambda_j$ is odd. Angles in a cyclic list $t_0,\ldots,t_{k-1}$ are now measured in units of $2\pi/d$, with $d$ minimal. The angle $t_j$ is between sides $E_j$ and $E_{j+1}$ in counterclockwise traversal.

## 2. Odd sums and direction classes

A frame-corner row gives $4\mid d$. A row containing a polygon corner gives $n\mid d$ by (1) of [§1](odd-orders.md). Write $d=wm$ with $m$ odd. The [computed table](../../Code/Regular-Polygon/orders.tsv) has only $w=4,8$. Set $\zeta=\exp(2\pi i/d)$ and write $\mu_s$ for the group of $s$th roots of unity. Directions propagate from a horizontal frame edge across positive-length contacts, so every oriented edge direction belongs to $\mu_d$. Indeed a path between piece interiors may avoid the finitely many vertices and cross edges transversely.

Group the directions $\zeta^r$ by $r\bmod(w/2)$, and give them sign $+$ when $r\bmod w<w/2$ and sign $-$ otherwise, using nonnegative residues. Each axis class consists of two opposite cosets of $\mu_m$. Reversal changes the sign. The prototile, placed with $E_0$ pointing right, has indices

$$
 r_0=0,\qquad r_{j+1}=r_j+d/2-t_j.
$$

Write $f$ for the column of signed sums of the prototile side lengths in the classes. A placement acts by a signed permutation $g_j$, incorporating the reversal of the traversal for a reflection. The regular polygon sides all have the same class and sign. Internal segments cancel after subdivision and opposite frame sides cancel, giving

$$
 \left(\sum_j\lambda_jg_j\right)f=\pm n e_a, \tag{2}
$$

where $e_a$ is the coordinate vector of the polygon class.

**Every entry of $f$ is rational with odd denominator, and $f\ne0$.** With two classes the matrix modulo two is either the identity or the exchange, since the sum of the weights is odd. With four classes the permutations have the form $r\mapsto b\pm r\bmod4$. They preserve the opposite pairs. Both on $(x,y,x,y)$ and on the quotient with coordinates given by the two opposite-pair sums the matrix reduces to the two-class case. Thus the determinant is odd and the assertion follows from (2).

### 2.1. Area after changing edge vectors

In each use of this method assign vectors to the oriented segments of the common subdivision. The assignment is additive on each line, negates on reversal and keeps collinear segments collinear. Require the vector sum around each piece to vanish. Since each simple circuit is the sum of the boundaries it encloses, summing along paths gives consistent coordinates at the vertices. In any chosen two coordinates the shoelace terms on internal segments cancel. The signed frame area is therefore the sum of the signed piece areas. Collinear subsegments may be merged even when they backtrack. All rational-linear maps of lengths used below extend to the finite-dimensional rational span of all subsegment lengths.

For example, let $\chi$ be any rational-linear functional with $\chi(1)=0$. Give each segment of length $\ell$ the vector $\pm\chi(\ell)e_a$ in its class. Equation (2) and rationality of $f$ give closure for each tile, while each full polygon edge vanishes. If each class occurs in one consecutive cyclic block on the prototile, every such block sums to zero and all tile areas vanish. The same holds when all nonzero steps on each tile lie on one axis. The two frame axes are in different classes since $d/4$ is not divisible by $w/2$. In their coordinate plane the result is

$$
 \chi(W)\chi(H)=0, \tag{3}
$$

with $W,H$ the frame dimensions. If this holds for every $\chi$ killing 1, at least one frame dimension is rational. Otherwise in the quotient by the rational multiples of 1 there is a functional nonzero on both vectors.

### 2.2. Cyclotomic facts

We use $[\mathbb Q(\zeta_d):\mathbb Q]=\varphi(d)$. To recall the proof, the identity $X^d-1=\prod_{a\mid d}\Phi_a(X)$ gives monic integer cyclotomic polynomials by induction. Let $z$ be a primitive root and $f$ its monic irreducible factor. If a prime $p\nmid d$ sends $z$ to $z^p$ on a different monic factor $g$, then $f(X)$ divides $g(X^p)$. Modulo $p$ the latter polynomial is $g(X)^p$, forcing a common factor of $f,g$ even though $X^d-1$ is squarefree modulo $p$. Products of such primes reach every primitive root. This also gives all automorphisms by raising the root to powers coprime to $d$.

In particular the extension of $\mathbb Q(\mu_m)$ by $\zeta$ has degree $\varphi(d)/\varphi(m)=w/2$. The consecutive powers $1,\zeta,\ldots,\zeta^{w/2-1}$ are independent over that field, and each class lies on its own one-dimensional subspace over it. Also $\mathbb Q(i)$ has only the roots of unity $\pm1,\pm i$. Twice the real and imaginary parts of any such root are rational algebraic integers whose squares sum to four.

### 2.3. Triangles and six quadrilateral orders

A class containing a single side has rational side length. If all classes used are singletons, independence over $\mathbb Q(\mu_m)$ forbids vector closure. A triangle cannot use just one class, because then all angle denominators would divide $2m$.

If two sides share a class, rotate that class to zero and rotate further by an element of $\mu_m$ so that their directions take the form $\pm\tau,\pm\bar\tau$, $\tau\in\mu_m$. This is possible since squaring permutes the odd-order group. Their real contribution to closure is their signed length sum times $\operatorname{Re}\tau\ne0$. The real part of any remaining singleton involves only its class and the inverse class, both distinct from zero. In the triangle case independence therefore forces the signed sum of the pair to vanish and the triangle to be isosceles. All 37 triangular orders in the table are scalene.

For quadrilaterals with $w=8$ there are six orders.

| $d$ | Cyclic indices |
|---:|---|
| 40 | $(1,10,18,11)$, $(2,10,9,19)$, $(3,10,14,13)$, $(6,10,7,17)$ |
| 56 | $(3,14,22,17)$, $(6,14,11,25)$ |

Using the recurrence for $r_j$, each has a repeated class and two singletons. When the repeated one is rotated to zero the singletons lie in class 2 and an odd class. Taking real parts, the latter singleton alone gives nonzero terms in classes 1 and 3. These cannot cancel. This completes the triangle case and leaves 25 quadrilateral orders.

## 3. The quadrilateral calculation

Here $d=4m$ with $m$ odd. For reference the remaining orders are listed below.

| $n$ | $d$ | Cyclic indices |
|---:|---:|---|
| 5 | 20 | $(1,4,7,8)$, $(1,4,8,7)$, $(1,5,5,9)$, $(1,5,8,6)$, $(1,5,9,5)$ |
| 5 | 20 | $(2,5,4,9)$, $(2,5,6,7)$, $(3,5,4,8)$, $(3,5,5,7)$, $(3,5,7,5)$ |
| 5 | 60 | $(2,15,14,29)$ |
| 7 | 28 | $(2,7,6,13)$, $(3,4,9,12)$, $(3,4,12,9)$, $(3,7,7,11)$, $(3,7,8,10)$, $(3,7,11,7)$, $(4,7,6,11)$ |
| 9 | 36 | $(2,5,12,17)$, $(2,5,17,12)$, $(2,7,12,15)$, $(2,7,15,12)$, $(4,5,11,16)$, $(4,5,16,11)$ |
| 13 | 52 | $(6,13,10,23)$ |

Put $u_j=\zeta^{r_j}$. The first two coordinates in the following system encode (2), since $u_j^m=i^{r_j}$. The other two encode closure. For the length column $\ell$,

$$
 M_{\cdot j}=(\operatorname{Re}u_j^m,\operatorname{Im}u_j^m,
               \operatorname{Re}u_j,\operatorname{Im}u_j)^{\mathsf T},
 \qquad M\ell=(p,q,0,0)^{\mathsf T}.
$$

Here $p,q$ are rationals with odd denominators, not both zero. The only singular orders are $(1,5,5,9),(3,5,5,7),(3,7,7,11)$. In each, $E_1,E_3$ are antiparallel and perpendicular to $E_2$. Subtracting $\ell_3$ from the lengths of both antiparallel edges preserves all four equations. Dividing by $\ell_0$ and resolving closure on the two perpendicular axes gives $(1,-\operatorname{Re}u_1,-\operatorname{Re}u_2,0)$. Its image under $M$ has first two entries linearly independent over $\mathbb Q$, contradicting their being $p/\ell_0,q/\ell_0$. The check of these three ranks and the finite tests below is specified in §3.4.

For the 22 nonsingular orders write $P,Q$ for the first two columns of $M^{-1}$. Thus $\ell=pP+qQ$.

### 3.1. Four products of frame dimensions

Let $\sigma$ denote the automorphism $\zeta\mapsto-\zeta$, and put $z_\pm=(z\pm\sigma z)/2$. All whole side lengths are in the real subfield of $\mathbb Q(\zeta)$, including the frame lengths since they are sums of whole sides. If a subsegment length is outside this field, first project the rational span of lengths to the real subfield, fixing elements already there. On a segment in direction $u$ with projected length $s$ take the three vector assignments

$$
 X=(us)_+,\qquad Y=(us)_-,\qquad Z=u^m s_- .
$$

The first two close by the actual closure equations. The third closes because each signed length sum is rational. The regular polygon has unit side and vanishes in $Z$. All three preserve collinearity along each straight line.

Transforming closure by $\sigma$ and changing the length sign on the odd $r_j$ yields signed sums $p,-q$. By uniqueness,

$$
 \sigma(P_j)=(-1)^{r_j}P_j,\qquad
 \sigma(Q_j)=(-1)^{1+r_j}Q_j .
$$

Hence the prototile in $X,Y$ has respective length columns $pP,qQ$ along the original directions. A placement may exchange these two assignments. A reflection is accompanied by reversal of traversal, so the area signs are preserved. In $Z$ a rotation by $\rho$ becomes a rotation by $\rho^m$. The same two reversals compensate for reflections, so its signed area is multiplied by just the squared scale for every placement.

Define

$$
 \mathcal A(L)=\tfrac12\sum_{j<k}L_jL_k
          \sin\frac{2\pi(r_k-r_j)}d,\qquad
 C=\mathcal A(P),\quad D=\mathcal A(Q),\quad
 E=\mathcal A(P+Q)-C-D .
$$

This is the shoelace formula for the closed sequence of edge vectors. Write $a,b$ for the sums of squared scales of placements preserving and exchanging $X,Y$, and $S=a+b$. The polygon area $F=n\cot(\pi/n)/4$ appears in just one of $X,Y$, since all its direction indices have the same parity. Let $\delta=1$ if it appears in $X$ and zero otherwise.

If the two classes do not alternate in cyclic order, their steps in $Z$ cancel in consecutive blocks. Put $J=0$. If they alternate, the first two steps are $qQ_0,i^{r_1}pP_1$ and the other two are their negatives. Including the sign from the frame vertical $i^m$ gives $J=(-1)^{(r_1-m)/2}Q_0P_1$.

Area addition for the three assignments, followed by subtraction from the true area equation, gives

$$
 \begin{aligned}
 W_+H_- &= a p^2 C+b q^2 D+\delta F,
 &W_-H_+ &= b p^2 C+a q^2 D+(1-\delta)F,\\
 W_-H_- &= SJpq,
 &W_+H_+ &= S(E-J)pq .
 \end{aligned} \tag{4}
$$

For example $X$ gives width $W_+$ and height $H_-$ because $\sigma(i)=-i$. The product of the top two expressions must equal the product of the bottom two.

### 3.2. Both signed sums nonzero

The three alternating orders are exactly those with $t_1=t_3=m$. They give $C=D=0$ and $J(E-J)\ne0$. If $pq=0$ their true tile area is zero. Otherwise (4) has zero top product and nonzero bottom product.

For the other nineteen orders suppose first $pq\ne0$. Both $a$ and $b$ are positive. Otherwise the signed sum in the class not containing the polygon is $p$ or $q$ times a signed sum of all the scales. This last sum is odd, contradicting (2). Since $J=0$, the top product in (4) vanishes. One would therefore have

$$
 xC+yD+zF=0
$$

for positive rationals $x,y$ of odd denominator and $z=0$ or $1$. In each of the nineteen cases $C,D$ are rationally independent. When $z=1$ the only solutions are the following six, all at $n=5,d=20$.

| Cyclic indices | $(x,y)$ |
|---|---|
| $(2,5,4,9)$ | $(-5/2,35/2)$ |
| $(2,5,6,7)$ | $(5,0)$ |
| $(3,5,4,8)$ | $(0,-5)$ |
| $(1,5,8,6)$ | $(25/2,5/2)$ |
| $(1,4,7,8)$ | $(5,-20)$ |
| $(1,4,8,7)$ | $(-10,25)$ |

Each violates positivity or the denominator condition.

### 3.3. One signed sum zero

For a nonalternating order with $pq=0$, each tile's positive true area appears entirely in one of $X,Y$. The top two entries of (4) are nonnegative and their product vanishes. All the tiles and the regular polygon must therefore contribute in the same assignment. In particular the correspondence between prototile classes and frame classes is fixed across all placements. Since every side of the frame uses some tile edge with both ends nonobtuse, each prototile class must contain such an edge. This leaves

$$
 (2,5,4,9),\quad (3,5,4,8),\quad (2,15,14,29),\quad
 (2,7,6,13),\quad (4,7,6,11),\quad (6,13,10,23).
$$

Write the entries as $(r,m,s,u)$. Each satisfies

$$
 r=\min t,\quad 0<2m-u<r,\quad 0<m-s<r,\quad
 2(m-s)<\min(2r,s,2m-d/n).
$$

The $u$ angle cannot occur on the frame, since even the remaining part of a half turn is smaller than any tile angle or polygon angle. Of the two frame sides in the class of $E_2$, choose one without a whole polygon edge. Such a side exists because the polygon has no parallel edges. Only $E_1,E_2$ can be on the frame and they have different classes. This entire side therefore consists of copies of $E_2$.

Its $s$ ends cannot be at a frame corner or meet an $m$ end on a straight side, since $0<m-s<r$. Two $s$ ends must meet. The remaining $2(m-s)$ can fit only a single $r$, by the displayed inequalities. In the cases of equality $2(m-s)=r$, both $r,s$ are even. The two arms of $r$ are $E_0,E_1$ in the same class. The inward arm of $s$ is $E_3$ in the class of $E_2$. These classes differ, so the arms cannot share the required ray. This completes the quadrilateral exclusion.

### 3.4. Checking the finite algebra

[quad.py](../../Code/Regular-Polygon/quad.py) first checks that its 25 inputs are exactly the $w=4$ quadrilateral rows of §1. It works in the power basis modulo $\Phi_d$, using $(X^r+X^{-r})/2$ for cosines and complementary angles for sines. It checks the singular ranks above, or inverts $M$ and verifies both inverse columns and their $\sigma$ parities. It evaluates $F$ by the same area formula with unit lengths and direction indices $0,d/n,\ldots,(n-1)d/n$. In the three alternating cases it checks the stated zero and nonzero conditions. Otherwise it tests rank two for $C,D$ and rank three after adjoining $F$, except for the six explicit identities verified directly in the field. It also tests the endpoint inequalities in §3.3. No numerical approximation to an angle is used.

**Result entries.** [T250164](../../Results/Topics/G0095.md#t250164), [D250083–D250084](../../Results/Topics/G0095.md#d250083).
