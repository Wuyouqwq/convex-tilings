# 3. Two scales or two areas

[Theorems and contents](README.md) · [The two sharp orders](02-orders.md) · [Exceptional right triangles](04-right-triangles.md)

Throughout this section both sizes occur. There are $N=2m+1$ similar nonrectangular convex targets, and the fillers are rectangles. The lower bounds hold for every prototile and rectangle satisfying the hypotheses. In the constructions we may choose the prototile and complete the frame to a square.

## 3.1. Two commensurable linear scales

Normalize the two scales to coprime positive integers $x,y$. Denote their multiplicities by $r,s$ with $r$ odd and $s$ even. The scale $x$ need not be the smaller one.

In the two handedness classes take the net numbers of copies on each phase axis, counting opposite phases with opposite signs. Use $U,U'$ for the $x$ copies and $V,V'$ for the $y$ copies. Thus $U,U'$ together are built from $r$ signed coordinate unit vectors and $V,V'$ from $s$ such vectors. The actual phase law [§1.4, equation (4)](01-directions.md) gives

$$
 \|xU+yV\|^2=\|xU'+yV'\|^2 .
$$

Put

$$
 A=\|U\|^2-\|U'\|^2,\quad B=U\cdot V-U'\cdot V',\quad
 C=\|V\|^2-\|V'\|^2.
$$

Then

$$
 Ax^2+2Bxy+Cy^2=0,\qquad y\mid A,\qquad x\mid C. \tag{12}
$$

Modulo two $A$ is odd and $C$ even. Thus $x$ is even and, by coprimality, $y$ odd. In particular $A\ne0$.

## 3.2. Sharp bound with reflections

Let $m\ge2$, $\epsilon=m\bmod2$ and $L=m^2-\epsilon$. We prove

$$
 \min(x,y)\le L,\qquad R\ge(1+1/L)^2. \tag{13}
$$

**Case 1.** Suppose $C\ne0$. Since $\lvert A\rvert\le r^2$ and $\lvert C\rvert\le s^2$, (12) gives $y\le r^2$ and $x\le s^2$. The first inequality is strict for $r>1$ and the second is strict for $s>1$.

For example $x=s^2$ forces $\lvert C\rvert=s^2$. All $s$ unit contributions then lie in one handedness class on one coordinate with a common sign. In particular $s\mid B$. Divide (12) by $s^2$ to obtain $As^2+2By\pm y^2=0$, whence $s\mid y^2$, impossible for $s>1$ and $\gcd(x,y)=1$. The other assertion follows by interchanging the two sizes.

Take $j=\min(r,s)\le m$. If $j=1$, then $y\le1$. For $1<j<m$ the smaller scale is less than $j^2$. When $j=m$ and $m$ is even the strict square bound suffices. When $j=m$ and $m$ is odd we have $r=m$, and the bounded scale is the odd integer $y<m^2$. Hence $y\le m^2-2$. In every case $\min(x,y)<L$.

**Case 2.** Suppose $C=0$. Then $\|V\|=\|V'\|$ and every coordinate in either vector has absolute value at most $s/2$. A coordinate of absolute value $a$ uses at least $a$ entries, and the opposite class needs at least $a$ entries to reach that norm. Coprimality and (12) give

$$
 x=\frac{2\lvert B\rvert}{\gcd(\lvert A\rvert,2\lvert B\rvert)},\qquad
 y=\frac{\lvert A\rvert}{\gcd(\lvert A\rvert,2\lvert B\rvert)}. \tag{14}
$$

If no coordinate reaches $s/2$, integrality gives $x\le r(s-2)\le m(m-1)<L$, using $r+s-2=2m-1$.

Otherwise the equality of norms forces each handedness class to use exactly $s/2$ unit vectors on a single coordinate with one sign. Write $2\lvert B\rvert=sK$, where $0<K\le r$ is integral. If $K=r$, all $x$ entries contribute maximally to the signed inner product, with no cancellation. If their two handedness counts are $a,b$, each class is concentrated on its corresponding coordinate and $\lvert A\rvert=\lvert a^2-b^2\rvert=r\lvert a-b\rvert$. At least $r$ cancels in (14), leaving $x\le s$ and $y\le r$. The smaller is at most $m<L$.

It remains that $K\le r-1$. Consequently

$$
 x\le s(r-1)=m^2-(s-m)^2\le m^2-\epsilon=L, \tag{15}
$$

where the last step uses the evenness of $s$. This proves the first inequality of (13). As the two integer scales differ by at least one, the second follows.

**Equality.** To attain the area bound the two scales must be $L,L+1$, and $x=L$ since $L$ is even. Equality in (15) gives $s=m$ for even $m$ and $s=m\pm1$ for odd $m$. The latter choice $s=m+1$ would give $r=m$ and $y=r^2$. Then $y\mid A$ forces all $x$ entries to lie in one class on one coordinate with a common sign. Their contribution would give either $K=0$ or $K=r$, both excluded. Thus the multiplicities are forced to be

$$
 (r,s)=(m+1+\epsilon,m-\epsilon). \tag{16}
$$

For $m=1$ we have $r=1,s=2$ and $y\mid A$ forces $y=1$. If $C\ne0$, strictness of $x\le s^2$ and evenness of $x$ give $x=2$. If $C=0$, the coordinate bound gives $x\le2$ by (14), hence again $x=2$. The list $1,1,2$ is realized by isosceles right triangles. Split a square along a diagonal, use one half intact and put two half-size triangles along the hypotenuse of the other half, filling its remaining square.

## 3.3. An equality construction for every $m\ge2$

Take $x=L,y=L+1,s=m-\epsilon$ and $t=sy/2$. The numerical identity underlying the construction is

$$
 (mx-t)^2+x^2=(t+\epsilon x)^2 . \tag{17}
$$

Indeed the difference of the two sides is $x[(m^2+1-\epsilon^2)x-2(m+\epsilon)t]$, which vanishes by $(m+\epsilon)(m-\epsilon)=x$ and $m^2+1-\epsilon^2=y$.

Use the right trapezoid with consecutive vertices

$$
 (0,x),\quad(mx,x),\quad(mx,0),\quad(mx-t,0).
$$

Here $0<t<mx$ and (17) says that the sloping side has length $t+\epsilon x$.

* Divide the sloping side into $s/2$ segments of length $y$ and $\epsilon$ segments of length $x$. On each segment as hypotenuse place a right triangle inside the trapezoid, with legs parallel to the coordinate axes. Their little bounding rectangles have disjoint open horizontal projections along the slope. The space left in the trapezoid is rectilinear and can be filled by rectangles.
* Divide the upper base into $m$ segments of length $x$, take the right side as one segment of length $x$, and divide the lower base into $s/2$ segments of length $y$. On each segment as hypotenuse place a right triangle **outside** the trapezoid, with legs parallel and perpendicular to the sloping side. Their acute angles agree with those of the triangles on the slope. Each interior point of an outside triangle has a unique nearest point on the trapezoid in the relative interior of its segment, so these triangles have disjoint interiors.

After the inner spaces are filled, all exposed sides are parallel or perpendicular to the slope. Enclose the figure in a square with those axes and fill the remaining grid cells by rectangles. Taking the unit of similarity to be hypotenuse length, the counts are precisely (16). At $m=2$ this gives a $3:4:5$ triangle with hypotenuses $4,4,4,5,5$. Their sum admits no equal partition, but $(4+4-5)^2+4^2=5^2$.

## 3.4. The exact multiplicity criterion for direct copies

**Proposition.** For two coprime positive integer scales $x$ even and $y$ odd, with positive multiplicities $r,s$ and odd total, a tiling by direct similarities exists for some nonrectangular convex prototile if and only if

$$
 r\text{ is odd},\qquad s\text{ is even},\qquad r\ge y,\qquad s\ge x .
$$

Scales both odd are impossible.

**Proof.** Parity was proved from (12). In a single handedness class the total linear scale balances on each pair of opposite phases by (4). First cancel opposite copies of the same size. Since the original total was odd, some axis still has entries. On that axis the remaining copies of each size have one direction, and the two sizes point in opposite directions. Thus $ax=by$ for positive integers $a\le r,b\le s$. Coprimality gives $a\ge y,b\ge x$.

Conversely choose any right triangle. Two copies related by a half-turn form a rectangle with common hypotenuse of length $xy$. Divide one side of that hypotenuse into $y$ segments of length $x$ and the other into $x$ segments of length $y$. Place smaller triangles along them, each a translated direct homothetic copy of the triangle on its side. Grid the remaining spaces in the leg directions. The unused counts $r-y,s-x$ are even, so pair their triangles by half-turns to form rectangles, place the rectangles side by side and complete a square. $\square$

It follows that $x+y\le 2m+1$, hence $\min(x,y)\le m$ and $R\ge(1+1/m)^2$. The consecutive scales $m,m+1$ with each multiplicity equal to the other scale give equality. This completes Theorem B. For example $100:101$ needs at least 201 direct copies but just 21 copies with reflections.

Commensurability is essential. An isosceles right triangle and two copies obtained by splitting its half-turn partner along the altitude give a square with direct scales $\sqrt2:1:1$.

## 3.5. Two rational areas

We now change the arithmetic hypothesis. Multiply all target areas by a common factor so the two values are coprime positive integers $B,A$, with multiplicities $r,s$, respectively, where $r$ is odd and $s$ even. These letters are local to the area argument. The corresponding linear scales are proportional to

$$
 t=\sqrt{B/A},\qquad 1 .
$$

By [Lemma 2, equation (6)](01-directions.md) there are sums of roots of unity of order a power of two satisfying

$$
 \lvert tU+V\rvert=\lvert tU'+V'\rvert . \tag{18}
$$

Here $U,U'$ contain $r$ summands in all and $V,V'$ contain $s$. They are formed from the two handedness classes. Enlarge the common order if necessary and write it as $2h\ge8$ with primitive root $\zeta$.

Use the power basis $1,\zeta,\ldots,\zeta^{h-1}$. This is a basis over $\mathbb Q$ since $X^h+1$ is irreducible by Eisenstein at two after translation by one. In $\mathbb Z[\zeta]$ the coordinates are integral. Writing $U=\sum_{j<h}u_j\zeta^j$ after combining antipodes, the constant coordinate of $U\bar U$ is $\sum_j u_j^2$. In fact all nonconstant differences of the indices have absolute value below $h$. Therefore the constant coordinate $a$ of $\lvert U\rvert^2-\lvert U'\rvert^2$ satisfies

$$
 a\equiv r\pmod2,\qquad \lvert a\rvert\le r^2. \tag{19}
$$

The analogous statement holds for $V,V'$ with $s$.

### Outside the field $\mathbb Q(\sqrt2)$

The only real quadratic subfield of $\mathbb Q(\zeta)$ is $\mathbb Q(\sqrt2)$. Indeed the units modulo $2^j$ modulo signs form a cyclic group generated by five for $j\ge3$. The formula $v_2(5^{2^k}-1)=k+2$ follows by successive squaring, and the powers of five are $1\bmod4$, so they exhaust the classes up to sign. The maximal real subfield consequently has a cyclic Galois group of power-of-two order and a unique quadratic subfield, which contains $\zeta_8+\zeta_8^{-1}=\sqrt2$.

If $t\notin\mathbb Q(\sqrt2)$, it lies outside $\mathbb Q(\zeta)$ since its square is rational. Square (18). The term linear in $t$ must vanish separately, leaving

$$
 B(\lvert U\rvert^2-\lvert U'\rvert^2)
 =A(\lvert V'\rvert^2-\lvert V\rvert^2).
$$

Taking constant coordinates shows that the two differences have constant coordinates $\lambda A,\lambda B$ for some integer $\lambda$. Since $a$ is odd, $\lambda$ and $A$ are odd, and $B$ is even. In particular $A\le r^2$ and $B\le s^2$. We obtain

$$
 R-1=\frac{\lvert A-B\rvert}{\min(A,B)}\ge\frac1A\ge r^{-2}. \tag{20}
$$

### Inside the field $\mathbb Q(\sqrt2)$

Writing $t$ in the basis $1,\sqrt2$ and squaring shows that either $t=p/q$ or $t=\sqrt2\,p/q$, with $p,q$ coprime positive integers. We claim that $q$ is odd.

There is a ring homomorphism $\mathbb Z[\zeta]\to\mathbb F_2$ sending $\zeta$ to one, since $1^h+1=0$ in characteristic two. Under this map $\sqrt2=\zeta_8+\zeta_8^{-1}$ vanishes. If $q$ were even, $p$ would be odd. In the rational case multiply (18) by $q$ before squaring and reducing. In the other case multiply it by $q/\sqrt2$, so the coefficients become $p$ and $(q/2)\sqrt2$. Either reduction forces the two summand counts in $U,U'$ to have the same parity, contradicting their odd total.

Now multiply (18) by $q$, square and reduce the identity modulo $q$ in $\mathbb Z[\zeta]$. All terms involving $V,V'$ vanish. The remaining coefficient is $p^2$ or $2p^2$, coprime to $q$. Thus $q$ divides $\lvert U\rvert^2-\lvert U'\rvert^2$ in this ring, and divides its constant coordinate $a$. By (19) that coordinate is odd and has absolute value at most $r^2$. Hence $q\le r^2$. Because $q$ is odd, in both descriptions of $t$ the fraction $t^2=B/A$ has reduced denominator $A=q^2$. It follows that

$$
 R-1\ge\frac1A\ge r^{-4}\ge (N-2)^{-4}. \tag{21}
$$

Here $s$ is positive and even. Equations (20)–(21) prove the lower bounds in Theorem C.

## 3.6. Consecutive integer areas from the negative Pell equation

Take a positive integer solution of

$$
 a^2-2b^2=-1,\qquad Q=a^2+2b^2 .
$$

There are infinitely many, beginning with $(1,1)$ and iterating $(a,b)\mapsto(3a+4b,2a+3b)$. Put

$$
 \alpha=\frac{\sqrt2\,b}{\sqrt Q},\qquad
 \beta=\frac a{\sqrt Q},\qquad
 t=2\alpha\beta,\qquad
 d=\frac{\alpha-\beta}{\sqrt2},\qquad e=\frac{\alpha+\beta}{\sqrt2}.
$$

Then $\alpha^2+\beta^2=1$, $0<\beta<\alpha$, and

$$
 t^2=1-(\alpha^2-\beta^2)^2=\frac{Q^2-1}{Q^2}.
$$

The linear scale ratio is $\sqrt2\,(2ab/Q)$. It belongs to the quadratic field and is irrational.

Beginning at the origin, join the following vectors in clockwise order.

$$
 a(\beta,-\alpha),\quad
 a(-\beta,-\alpha),\quad
 bt(-e,d),\quad
 bt(d,e),\quad
 at(\alpha,\beta). \tag{22}
$$

Closure follows from $b(e-d)=a\alpha$ and $t[b(e+d)+a\beta]=2a\alpha$. For $\theta=\arctan(\beta/\alpha)$ in $(0,45^\circ)$ the successive exterior turns are

$$
 2\theta,\quad135^\circ-2\theta,\quad90^\circ,\quad45^\circ,\quad90^\circ .
$$

They are positive, less than $180^\circ$ and sum to a full turn. Thus (22) bounds a convex pentagon.

Divide its sides into $a,a,b,b,a$ equal segments respectively. As in [§2.4](02-orders.md), on each segment as hypotenuse construct an inner right triangle with coordinate-axis legs and an outer right triangle with diagonal legs. All the chord directions differ from one fixed direction by reflections and multiples of $45^\circ$. The two triangles on each chord therefore form a copy of the same convex cyclic quadrilateral for this choice of $a,b$.

For this pentagon the inner triangles are particularly easy to place. The first two sides descend from the origin to $(0,-2a\alpha)$ in the right half-plane. The remaining three ascend back to the origin in the left half-plane. The vertical segment between those two points lies in the polygon by convexity. On each half, the inner triangles lie between this vertical segment and the corresponding side, with disjoint open vertical projections along that chain. The outer triangles are disjoint by the nearest-point argument of Lemma 4. Grid the interior gaps in the coordinate directions and the exterior gaps in the diagonal directions to complete a square.

The pentagon is an auxiliary boundary. The targets are the $2a$ quadrilaterals of scale one and the $2b+a$ of scale $t$. Rescale the whole drawing to give areas $Q^2$ and $Q^2-1$. Since $a$ is odd, the count $N=3a+2b$ is odd. Since $Q\asymp N^2$,

$$
 R-1=\frac1{Q^2-1}=\Theta(N^{-4}).
$$

This proves the asserted sharp order along an infinite sequence with two rational areas. The construction varies the two-scale list and the shape, and uses no commensurability of linear scales.

![Two squares, one with three short and two long right triangles and the other with three small and two large cyclic quadrilaterals.](two-arithmetic-conditions.svg)

*Figure 2.* On the left, §3.3 with $m=2$ gives three triangles of hypotenuse $4$ and two of hypotenuse $5$. On the right, §3.6 with $a=b=1$ gives three quadrilaterals of area $8$ and two of area $9$. The dashed segments trace the pentagon of (22). The smaller targets are gold in each square. The linear ratios are $4/5$ and $\sqrt8/3$, respectively.

[Next section. Exceptional right triangles](04-right-triangles.md)
