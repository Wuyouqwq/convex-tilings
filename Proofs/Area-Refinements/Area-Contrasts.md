# One Quadrilateral, Ten Tiles, and Two Exact Degree Laws

For a tiling with area fractions $\mathbf p=(p_1,\ldots,p_N)$, define

$$
 \delta_k(\mathbf p)=
 \min\{\deg H:H\in\mathbb Z[X_1,\ldots,X_N],\ H(\mathbf p)=2^{-k}\},
 \qquad k\ge1,
$$

where the degree is total degree and the minimum of the empty set is infinity. The polynomial may depend on the individual tiling. The [uniform degree theorem](../../Paper/Dyadic-Areas/06-degree.md) asks for a single polynomial valid for all admissible lists of a given length in nonrectangular parallelograms. Here we keep the prototile and the number of tiles fixed and compute the individual minimum for two different frames.

**Theorem.** There is a convex quadrilateral admitting the following two tilings by ten similar copies. Each tiling realizes its stated degree for every integer $k\ge1$ simultaneously.

| Frame | Number of tiles | $\delta_k(\mathbf p)$ | A subset of whole tiles of area fraction $1/2$ |
|---|---:|---|---|
| Nonrectangular parallelogram with acute angle $45^\circ$ | 10 | $k$ | Yes |
| Unit square | 10 | $\lceil 4k/3\rceil$ | No |

The tiles cover each frame and have pairwise disjoint interiors. Reflections, partial edge contacts and T-junctions are allowed. The two constructions use different scales and arrangements. No minimality of the tile count is asserted.

## 1. The common prototile

Let $r=\sqrt2$ and choose a root $d\in(2/5,1/2)$ of

$$
 F(t)=3t^6-17t^5+34t^4-22t^3-5t^2-5t+4.
$$

Such a root exists since $F(2/5)=7822/15625$ and $F(1/2)=-55/64$. Put

$$
 u=(1-d)/r,\qquad c=(1+d)/r,\qquad z=u^2.
$$

For $l>h>0$ let $P(l,h)$ be the convex quadrilateral with cyclic vertices

$$
 \left((0,0),(l,0),
 \left(\frac{l-h}{2},\frac{l+h}{2}\right),(0,h)\right).
$$

At the vertex opposite the origin the two incident sides are perpendicular and have lengths $(l+h)/r$ and $(l-h)/r$. Reading the quadrilateral from this right angle gives

$$
 P(l,h)\cong P\big((l+h)/r,(l-h)/r\big).
$$

Our prototile is $P(1,d)\cong P(c,u)$. Its area is $q=(1+2d-d^2)/4=(1-z)/2$.

**A trapezoid made of two tiles.** For $l>h>j>0$ place $P(l,h)$ and $P(h,j)$ at the following cyclic lists of vertices.

$$
\begin{aligned}
 &(0,0),\quad (-l,0),\quad ((h-l)/2,(l+h)/2),\quad (0,h),\\
 &(0,0),\quad (0,h),\quad ((h+j)/2,(h-j)/2),\quad (j,0).
\end{aligned}
$$

The two pieces lie on opposite sides of the vertical axis. At both endpoints of their common edge the boundary continues in a straight line. The resulting right trapezoid has bases $U=(l+h)/r$, $V=(h-j)/r$ and height $U-V$. We use the congruent placement

$$
 T(U,V)=\big((0,0),(U,0),(V,U-V),(0,U-V)\big).
$$

Two choices give pairs of copies of our prototile.

| $(l,h,j)$ | Trapezoid | Linear scales |
|---|---|---|
| $(1,d,d^2)$ | $T(c,du)$ | $1,d$ |
| $(c,u,ud)$ | $T(1,z)$ | $1,u$ |

## 2. The degree bound and the choice of valuation

Let $\nu$ be an additive valuation above $2$, normalized by $\nu(2)=1$, and put $\Delta=-\min_i\nu(p_i)$. For $\Delta>0$ every monomial of degree at most $s$ with an integer coefficient has valuation at least $-s\Delta$ at $\mathbf p$. The same lower bound holds for a sum of such monomials. Since $\nu(2^{-k})=-k$, we obtain

$$
 \delta_k(\mathbf p)\ge\left\lceil k/\Delta\right\rceil .
 \tag{1}
$$

We shall choose a different valuation for each tiling. For this purpose we first show that $F$ is irreducible over $\mathbb Q$. Modulo three it reduces to the quintic

$$
 f=t^5+t^4-t^3+t^2+t+1,\qquad t^9-t\equiv-t^2\pmod f.
$$

Since $f(0)=1$, we have $\gcd(f,t^9-t)=1$. Thus $f$ has no factor of degree one or two and is irreducible. If the primitive polynomial $F$ factored over the integers, neither factor could vanish identically modulo three. One factor would have degree at least five, leaving a linear factor. But modulo seven we have

$$
 F\equiv3(t^3-3t^2+2t-2)(t^3+2t^2-t-3).
$$

Neither cubic has a root in $\mathbb F_7$, and the leading coefficient of $F$ survives reduction. This excludes a linear factor and proves irreducibility. We may therefore embed $\mathbb Q(d)$ into an algebraic closure of $\mathbb Q_2$ by sending $d$ to any chosen root of $F$ there.

## 3. A parallelogram from two chains of trapezoids

For $n\ge1$ stack $n$ copies of $T(1,z)$, each with its short base coinciding with the long base of the next and with the perpendicular sides aligned. More precisely, use

$$
 z^i T(1,z)+(0,1-z^i),\qquad 0\le i<n.
$$

Their successive height intervals partition $[0,1-z^n]$, and their oblique sides lie on $x+y=1$. Thus they fill $T(1,z^n)$. Divide all lengths by $1-z^n$ to obtain a trapezoid $C_n$ of height one. Listing the larger tile first within each pair, the squared linear scales of its $2n$ tiles are

$$
 a_{n,j}=\frac{z^j}{(1-z^n)^2},\qquad 0\le j<2n.
$$

Take positive integers $m,n$. Keep $C_m$ on the right and rotate $C_n$ through a half-turn about $(0,1/2)$. They share their vertical side and together fill

$$
 0\le y\le1,\qquad
 1-\frac1{1-z^n}\le x+y\le\frac1{1-z^m}.
$$

This is a parallelogram with acute angle $45^\circ$. In each chain the difference in area between the first half of the list and the second half is independent of the length of the chain. Indeed, dividing by $q$ gives

$$
 \sum_{j=0}^{n-1}a_{n,j}-\sum_{j=n}^{2n-1}a_{n,j}
 =\frac{(1-z^n)^2}{(1-z)(1-z^n)^2}
 =\frac1{1-z}.
 \tag{2}
$$

The first half of the right chain together with the second half of the left chain therefore accounts for half the total area. Raising the corresponding sum of area fractions to the $k$th power gives $\delta_k\le k$.

For the reverse inequality, the six roots of $F$ have product $4/3$, of positive valuation. Choose a root of positive valuation as the image of $d$. Then $\nu(z)=-1$ and $\nu(1-z^j)=-j$ for $j\ge1$. Consequently $\nu(a_{n,j})=2n-j$, whose minimum in either chain is one. Summing the two geometric series gives the total squared scale

$$
 S=\frac{2(1-z^{m+n})}{(1-z)(1-z^m)(1-z^n)},\qquad \nu(S)=2.
$$

The area fractions are the squared scales divided by $S$, so $\Delta=2-1=1$. Inequality (1) proves $\delta_k=k$.

This construction works for every even tile count $2(m+n)\ge4$. For the promised ten tiles take $m=2$, $n=3$, numbering the right chain $1$ through $4$ and the left chain $5$ through $10$. Equation (2) reads

$$
 p_1+p_2+p_8+p_9+p_{10}=\frac12.
$$

## 4. The ten tiles of the square

Place $P(1,d)$ in the unit square in the coordinates of §1, together with its reflection across $x+y=1$. The two tiles meet along a side on this diagonal. Put $L=1-d$. The remaining triangle has local vertices

$$
 O=(0,0),\qquad A=(L,0),\qquad B=(0,L),
$$

where a local point $(x,y)$ corresponds to $(x,1-y)$ in the square. Set

$$
\begin{gathered}
 \lambda=\frac{2Lu}{1+d^2},\qquad \mu=\frac{cd}{u}\lambda,\qquad
 s=d\lambda,\qquad M=(\mu/r,\lambda/r),\\
 X=u\lambda,\qquad Y=d^2\lambda/u .
\end{gathered}
$$

Since $\lambda+\mu=rL$, the point $M$ lies on $AB$. Use the following cyclic vertex lists for tiles three and four.

$$
 \big(M,A,(Y,0),(Y,X)\big),\qquad
 \big(M,B,(0,X),(Y,X)\big).
$$

The identities $X=(\lambda-s)/r$ and $Y=(\mu-s)/r$ show that these tiles are congruent to $P(\lambda,s)$ and $P(\mu,s)$, respectively. Their scales are $\lambda$ and $\mu/c$, since $s=d\lambda=u\mu/c$. They meet along the segment from $M$ to $(Y,X)$, leaving the rectangle $[0,Y]\times[0,X]$.

Join $T(c,du)$ to $du\,T(1,z)$ along their equal bases to obtain a four-tile trapezoid $T(c,du^3)$. For the other two tiles take a separate $T(1,z)$. Scale the two trapezoids by

$$
 \alpha=\frac{X}{c-du^3},\qquad \beta=\frac{X}{1-z},
$$

respectively. Both now have height $X$. Place the first with its long base below and its perpendicular side on the left of the rectangle. Turn the second through a half-turn and place its perpendicular side on the right. At height $y$ their horizontal widths are $\alpha c-y$ and $\beta-X+y$. Their sum equals $Y$ because $Y/X=d^2/z$ and

$$
\begin{aligned}
 \frac{c}{c-du^3}+\frac1{1-z}-1-\frac{d^2}{z}
 &=\frac{-(1+d^2)F(d)}
 {(d-1)^2(d^2-2d-1)(d^4-3d^3+3d^2+d+2)}\\
 &=0 .
\end{aligned}
$$

Thus their oblique sides coincide, and these six tiles exactly fill the rectangle. The square has area one, so the ten area fractions in construction order are

$$
 \mathbf p=q\left(
 1,1,\lambda^2,\frac{d^2\lambda^2}{z},
 \alpha^2,d^2\alpha^2,d^2z\alpha^2,d^2z^2\alpha^2,
 \beta^2,z\beta^2\right).
 \tag{3}
$$

## 5. Exact degree for the square

**Lower bound.** Put

$$
 G(x)=18x^6+71x^5+123x^4+108x^3+58x^2+20x+2.
$$

Direct expansion gives

$$
 32G((1-t)^2/2-1)=F(t)F(2-t).
$$

The roots of $G$ have sum $-71/18$ and product $1/9$. The negative valuation of the sum forces at least one root of negative valuation. Since the product has valuation zero, some root has positive valuation as well. For a root of valuation $v>0$, only the constant and quartic terms can attain the minimum valuation in $G$. Their valuations must coincide, giving $1=4v$. By the identity above, such a root is $(1-t)^2/2-1$ for a root $t$ of $F$, replacing $t$ by $2-t$ if necessary. Irreducibility now permits a choice of $\nu$ with $\nu(z-1)=1/4$. Extend it to the field containing $r$.

Then $u$ is a unit, $\nu(L)=\nu(ru)=1/2$, and both $d=1-L$ and $c=r-u$ are units. We have

$$
 1+d^2=2\big((z-1)+2-ru\big),\qquad
 c-du^3=(1+d^2)/r+du(1-z).
$$

In the first identity the term $z-1$ has strictly smallest valuation inside the parentheses. Thus $\nu(1+d^2)=5/4$, and $\nu(\lambda)=\nu(X)=1/4$. The two terms in the second identity have valuations $3/4$ and $1/4$, giving $\nu(\alpha)=\nu(\beta)=0$. Since $\nu(q)=-3/4$, entries three and four of (3) have valuation $-1/4$ and the other eight have valuation $-3/4$. By (1),

$$
 \delta_k(\mathbf p)\ge\lceil4k/3\rceil .
$$

In particular $\delta_1\ge2$, ruling out any subset of whole tiles of half the area.

**Matching polynomials.** Omit the repeated second entry and put $\mathbf v=(p_1,p_3,p_4,p_5,p_6,p_7,p_8,p_9,p_{10})$. Use the following integer vectors.

| $j$ | $A_j$ | $B_j$ |
|---|---|---|
| $1$ | $(1,-2,-1,1,0,-1,0,2,-1)$ | $(2,-5,0,-1,-1,0,-1,2,-1)$ |
| $2$ | $(1,1,-3,1,0,2,1,0,1)$ | $(0,-1,-2,2,0,-1,-4,2,3)$ |
| $3$ | $(0,5,2,-1,0,-2,1,-1,1)$ | $(-8,-3,-6,4,-2,1,6,1,1)$ |

For $j=1,2,3$ the identities are

$$
 (A_j+p_1^j B_j)\cdot\mathbf v=2^{-j}.
 \tag{4}
$$

For an exact verification in $\mathbb Q[t]/(F(t))$, take $d$ to be the class of $t$ and $z=(1-d)^2/2$. Substitute into (3) using

$$
\begin{gathered}
 q=(1-z)/2,\qquad \lambda^2=\frac{8z^2}{(1+d^2)^2},\\
 \alpha^2=\frac{2z\lambda^2}{(1+d-d(1-d)z)^2},\qquad
 \beta^2=\frac{z\lambda^2}{(1-z)^2}.
\end{gathered}
$$

Subtracting the right-hand side of (4) from the left and reducing modulo $F$ gives zero in each of the three rows. The displayed expressions on the left are integer polynomials of degrees at most $2,3,4$, respectively.

Write $k=3s+j$ with $0\le j\le2$. Raise the third polynomial to the power $s$ and, if $j>0$, multiply by the $j$th polynomial. Its value is $2^{-k}$ and its degree is at most $4s+\lceil4j/3\rceil=\lceil4k/3\rceil$. Together with the lower bound this proves the theorem. $\square$
