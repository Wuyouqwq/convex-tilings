# 3. Sharp examples with prescribed handedness

[Area polynomials](README.md) · [Previous. The degree bound](02-degrees.md) · [Nearly equal areas](03a-near-equality.md) · [Next. Contact geometry](04-contacts.md)

Write $d=2^{N-2}$. We realize both upper bounds of [Chapter 2](02-degrees.md) by actual completions. In each construction a *single* tiling works for every $k$. The normalization uses only the target areas.

## 3.1. Direct copies

Take $u_1=1$, $u_i=2\sqrt{\ell_i}$ for $2\le i<N$, with distinct odd primes $\ell_i$, and $u_N=\sum_{i<N}u_i$. Divide the hypotenuse of an isosceles right triangle of hypotenuse $u_N$ into these $N-1$ lengths. On the other side put an isosceles right triangle on each subsegment as hypotenuse. Their interiors are disjoint by projection onto the hypotenuse. The exposed sides lie in two perpendicular directions. A grid through all vertices in these directions completes the union to a square. By symmetry of the triangle all correspondences may be direct.

Put $C=\sum_{i<N}u_i^2$ and $\theta=(C+u_N^2)^{-1}$. The shares are $u_i^2\theta$ for $i<N$ and $1-C\theta$. The primitive minimal polynomial of $\theta$ is

$$
 H(T)=\prod_{\epsilon\bmod\pm1}\left[1-
 \left(C+\left(\sum_{i<N}\epsilon_i u_i\right)^2\right)T\right].
$$

Indeed, distinct prime square roots admit independent sign changes. Inductively, products of the old radicals with no repeated factor form a basis of distinct sign characters. A new prime square root already in the field would transform by a single character and be a rational multiple of one such product, contrary to its square class. Thus the displayed squares are distinct up to overall sign. They give all $d$ conjugates, and the product has integer coefficients by sign invariance and constant term one.

Treat the $u_i$ as formal variables first. Each factor is $1-2A_\epsilon$ with $A_\epsilon$ integral and linear in $T$, since the square and $C$ agree modulo two. Setting the square parameters to their parities leaves just $u_1=1$ and gives $1-2T$ for every factor. Chapter 2, §2.2 now gives

$$
 \delta_k=d+b(d,k).
$$

## 3.2. Two and three targets

For two targets the two terms in the direction equation have equal coefficient-vector norms, since monomial shifts and the involution preserve that norm. Hence the shares are $1/2,1/2$, giving degree $k$ by the denominator bound.

For three targets we show that one area or one linear scale is the sum of the other two. All fillers must be frame-parallel. Otherwise take a maximal group of nonaligned fillers connected by positive-length contacts. All have the same axes. From a generic interior point send rays in the four axis directions, avoiding vertices. On first leaving the group each ray hits a target. The wall cannot have a segment with this direction, and a rectangular neighbor would belong to the group. Each target lies beyond a supporting line perpendicular to the ray, and therefore cannot be hit by another ray. This requires at least four targets.

Call a side oblique if it is parallel to neither wall direction. Each target has at least one and at most two oblique sides. Indeed each must be covered by other targets and two convex pieces can meet on at most one line.

* A target with one oblique side is a right triangle, a right trapezoid or a rectangle with one corner cut off. In the last two cases moving its axes off the frame axes makes at least three sides oblique. Thus every target uses the same prototile side, and cancellation gives equality of one scale with the sum of the other two.
* For right triangles with only the hypotenuses oblique the same proof works. If just one triangle has both legs oblique, its legs meet the two other hypotenuses exactly, giving the area identity. If two have oblique legs, they share one leg each and their two remaining legs partition the third hypotenuse. The two right angles are at its dividing point. Their exposed hypotenuses lie on the frame axes and meet at the other end of the common leg. Their union is a right triangle with the third hypotenuse and the same acute angles as the third tile, hence congruent to it.
* If every tile has two oblique sides, each pair shares one whole side of each. For triangles the three contacts, unless concurrent, would give a triangle contained in each tile by convexity. In the concurrent case three rays meet at the common corner and the three outer sides would have to bound a triangle in two directions. For $n\ge4$, if each tile uses the same two prototile sides of lengths $r,s$, multiplication of the three contact equalities gives $(r/s)^j=1$ with $j$ a sum of three signs. Hence $r=s$, giving three equal shares. This contradicts the finite half-value bound in Chapter 2, since $\mathbb Z[1/3]$ omits $1/2$. If two choices of oblique sides occur, two disjoint pairs of axes on the prototile each contain at least $n-2$ sides. Hence $n=4$ and each pair of oblique sides is parallel or perpendicular. Parallel sides put the other two tiles in disjoint outer half-planes. Perpendicular sides would make the three contact lines pairwise perpendicular.

In the area case one share is $1/2$. In the scale case we can use the direct bound by taking $f=1$ and reading a negative sign as $X^m$ in the direction equation. Hence the maximum is $2+b(2,k)=2\lceil k/2\rceil$ even with reflections. Section 3.1 realizes both small-count bounds.

## 3.3. A quadrilateral with one reflected copy

Take $0<a<w<b<a+w$ and set

$$
 \ell=b-a,\quad h=\frac{\ell+\sqrt{2w^2-\ell^2}}2,\quad
 t=\frac{h-\ell}{w+h},\quad V=\sqrt2\,h.
$$

Then $\ell<h<w$, $0<t<1$, $wt<w-\ell<a$ and $(h-\ell)^2+h^2=w^2$. In particular

$$
 (a-b)^2+V^2+\sqrt2(a-b)V=w^2. \tag{1}
$$

In complex coordinates put $v=1+it$, $e=(1-t)(1-i)/2$ and $P=(0,e,v,it)$. This convex quadrilateral has angles $135^\circ,90^\circ,45^\circ,90^\circ$. Set

$$
 z_0=0,\quad z_1=av,\quad z_2=av-iw\bar v,\quad
 z_3=z_2-bv=-h(1+i)v,\quad z_4=0.
$$

Use $t(w+h)=h-\ell$ and $w-h=t(h-\ell)$ for the last identity. Place

$$
 aP,\qquad z_2+iw\bar P,\qquad z_2-bP,\qquad -h(1+i)P .
$$

To verify coverage read the tiles counterclockwise as $(z_j,e_j,z_{j+1},f_j)$. For $z_j=x_j+iy_j$ we have $f_j=x_j+iy_{j+1}$ and

$$
 e_0=ae,\quad e_1=z_1-w(1+t)(1+i)/2,\quad
 e_2=z_2-be,\quad e_3=ht(1-i).
$$

In coordinates $(x+y,x-y)$ these four points are $(0,L),(-H,L),(-H,l),(0,l)$, where

$$
 L=a(1-t),\qquad H=(w-a)(1+t),\qquad l=2ht,\qquad L-l=(b-w)(1-t)>0 .
$$

The two oblique sides through $z_j$ are collinear and add as oriented segments to $e_{j-1}e_j$. Together they describe the clockwise boundary of an oblique rectangle. The other sides trace

$$
 z_0,f_3,z_3,f_2,z_2,f_1,z_1,f_0,z_0.
$$

Since $x_3<0<x_2<a$ and $y_3<y_2<0<at$, this is the positive boundary of $[x_3,a]\times[y_3,at]$ with the upper left and lower right rectangles removed. Put in these two rectangles and the oblique one. Winding numbers now give multiplicity one inside the frame and zero outside away from the edges. Closedness gives coverage everywhere. At most one additional rectangle completes a square.

**Splitting a scale.** Cut $P$ along the diagonal between its nonright angles. Its two halves are right triangles with the same hypotenuse. Divide this diagonal into arbitrary positive sublengths. On each side place direct homothetic copies of its half on the subsegments. Successive triangles on that side leave a rectangle whose sides follow the legs. The two halves on each segment make a target of the same handedness as the parent. We may therefore split any scale into positive summands, using at most two new rectangular fillers per split.

## 3.4. A single reflection suffices for every $N\ge4$

For four targets take $a=1$, $b=2\sqrt2$, $w=2$. The area proportions in order $a,b,w,V$ are

$$
 1:8:4:\left(4+\sqrt{40\sqrt2-41}\right).
$$

Put $\theta=(17+\sqrt{40\sqrt2-41})^{-1}$. Its primitive minimal polynomial is $H=(1-34T+330T^2)^2-3200T^4$. Indeed $\theta$ recovers $\sqrt2$ and the conjugate radicand is negative. Then

$$
 P_4(T)=(1-H(T))/4=17T-454T^2+5610T^3-26425T^4.
$$

Thus $P_4(\theta)=1/4$. For $m=\lceil k/2\rceil$, the certificate $2^{2m-k}P_4(\theta)^m$ has degree $4m$. Conversely the inverse of $H$ modulo $2^k$ is $\sum_{j=0}^{m-1}4^jP_4^j$. Its last leading coefficient has valuation $2m-2<k$. Section 2.2 proves optimality. At $1/8$ the required degree is eight, twice the direct maximum.

For general $N\ge4$ choose $N-4$ distinct odd primes $\ell_j$ and set

$$
 a=1+2\sum_j\sqrt{\ell_j},\qquad w=2\lfloor a\rfloor,\qquad b=w\sqrt2 .
$$

Here $a<w\le2a$ and $b-w<a$. Split $a$ into its displayed summands in §3.3. Denote those summands and $b$ by $u_1=1,\ldots,u_{N-2}$, and put

$$
 C=\sum_i u_i^2,\quad x=(a-b)^2,\quad y=x(2w^2-x),\qquad
 \theta=\frac1{C+2w^2+\sqrt y}.
$$

Equation (1) gives $V^2=w^2+\sqrt y$. The shares are $u_i^2\theta,w^2\theta,1-(C+w^2)\theta$. In particular the first share is $\theta$. Define

$$
 x_\sigma=\left(\sum_i\sigma_i u_i\right)^2,\qquad
 y_\sigma=x_\sigma(2w^2-x_\sigma)
$$

with signs modulo overall reversal. There are $D=d/2$ distinct squares by independent sign changes. Equality of two different $y$ expressions would require $x_\sigma+x_\tau=2w^2$. Averaging over all sign changes gives $C=w^2$, impossible since $C$ is odd and $w$ even. The choice with all signs equal gives $(a+b)^2>2w^2$. Thus $y$ has a negative conjugate and cannot be a square in the totally real multiquadratic field. The primitive minimal polynomial has degree $2D=d$ and is

$$
 H(T)=\prod_\sigma\left[(1-(C+2w^2)T)^2-y_\sigma T^2\right].
$$

With formal $u_i,w$, $x_\sigma\equiv C\bmod2$. Each factor is $1-2A_\sigma(T)$ with integral quadratic $A_\sigma$. Specializing the squares to their parities leaves just $u_1=1$, giving $1-2T+2T^2$. Thus §2.2 and the mixed upper bound give

$$
 \delta_k=d+2b(d/2,k).
$$

The inverse construction uses just the first share. The other unnormalized areas besides $V^2$ are pairwise distinct integers, while $V^2$ is irrational. Thus no two shares coincide and no subset of whole targets has half the area.

The share ring is $\mathbb Z[\theta]$ and its rational part is exactly $\mathbb Z[1/2]$. To see this, suppose it contains $1/l$ for an odd prime $l$. Then $H$ divides a polynomial $1-lF$ over the integers, so $H$ becomes constant modulo $l$. In an algebraic closure of the residue field take square roots $r_i$ of the $u_i^2$, with $r_1=1$. Each displayed quadratic must be constant. Hence $C=-2w^2$ and every signed sum of the $r_i$ lies in $\{0,\pm\lambda\}$ with $\lambda^2=2w^2$. Changing the first sign gives $\lambda\ne0$. If $l=3$, a difference of two forces $\lambda\in\mathbb F_3^\times$, contradicting the nonsquare $2w^2$. For $l\ge5$ adding each nonzero term increases the sumset size by at least one, since otherwise it is invariant under translation by twice that term and has at least $l$ elements. There are at most two nonzero terms. One gives $C=2w^2$. Two must coincide up to sign since their four sums repeat, giving $C=w^2$. Neither is possible. Bézout's identity now excludes every rational denominator with an odd prime divisor.

## 3.5. Prescribing both multiplicities

Let $I+J=N$, $I\ge J\ge1$, exchanging the reference shape with its reflection if needed. For $I\ge3$ take disjoint sets of distinct odd primes $p_i,q_j$ with $I-3,J-1$ members. Put

$$
 a=1+2\sum_i\sqrt{p_i},\qquad u=2\sum_j\sqrt{q_j}.
$$

Let $m$ be the smallest even integer strictly greater than $a+u$. Set $w=m+u$ and let $B$ be the smallest integer strictly greater than $w^2$ congruent to two modulo four. Put $b=\sqrt B$. Then $0<b-w\le4/(b+w)<1\le a<w$. Split $a,w$ into their displayed summands. Since $\nu_2(B)=1$, the sign of $b$ changes independently of all other radicals.

Write $U_i$ for the summands of $a$ and the additional term $b$, and $W_j$ for the summands of $w$. Put

$$
 C_U=\sum U_i^2,\quad C=C_U+\sum W_j^2,\qquad
 x_\sigma=(\sum\sigma_i U_i)^2,\quad z_\tau=(\sum\tau_j W_j)^2.
$$

Each group contains one rational term. Modulo a common sign in each group there are $D=2^{N-3}$ pairs. With $x=(a-b)^2,z=w^2$ the inverse total area in scale units is $\theta=(C+z+\sqrt{x(2z-x)})^{-1}$. Choose conjugates $x_\sigma=(a+b)^2,z_\tau=(m-u)^2$. Then $2z_\tau<x_\sigma$. Indeed for $u=0$ we have $m\le2a$ and $a+b>a+m>\sqrt2m$. For $u>0$ we have $u\ge2\sqrt3$, $m-u\le a+2$ and $a+b>2a+2u>\sqrt2(a+2)$.

All conjugate factors

$$
 (1-(C+z_\tau)T)^2-x_\sigma(2z_\tau-x_\sigma)T^2
$$

are therefore irreducible over the multiquadratic field. The linear coefficient distinguishes the $z_\tau$. For fixed $z_\tau$ a repeated quadratic would imply $C_U=z_\tau$ by averaging over the first group alone. This fails by parity for $J=1$ and by irrationality of $z_\tau$ for $J>1$. Thus the product is the primitive minimal polynomial of degree $2D$. Formally $C+z_\tau\equiv x_\sigma\bmod2$. Parity specialization again gives $1-2T+2T^2$. All shares are integral affine expressions in $\theta$, giving the required lower bound.

**Two of each hand.** Here use $a=3,w=4,s=\sqrt2,L=w-s$, so $a/\sqrt2<L<a$. Set

$$
 h=(a+\sqrt{2L^2-a^2})/2,\qquad t=(a-h)/(L+h).
$$

We have $(a-h)^2+h^2=L^2$, $0<t<1$. Use $v,P,z_0,z_1,z_2$ from §3.3 and $z_3=-is\bar v$, so $z_3-z_2=h(-1+i)v$. Place

$$
 aP,\qquad z_2+iw\bar P,\qquad z_3+h(1-i)P,\qquad -is\bar P.
$$

In the notation of §3.3 the first two tiles are unchanged and the last two have

$$
 e_2=z_2-h(1-i),\quad e_3=s(1-t)(1-i)/2,\quad
 f_2=(-st,at-w),\quad f_3=(-st,0).
$$

The oblique rectangle has intervals $[-(w-a)(1+t),0]$ and $[s(1-t),a(1-t)]$ in $(x+y,x-y)$. The axial sides surround $[-st,a]\times[at-w,at]$ with the upper left corner $[-st,0]\times[0,at]$ removed. The winding-number argument proves coverage.

Put $z=(w-s)^2$, $C=a^2+w^2+s^2=27$. The shares are $9\theta,16\theta,1-27\theta,2\theta$ with $\theta^{-1}=C+z+a\sqrt{2z-a^2}$. Since the norm of $27-16\sqrt2$ is $217$, a nonsquare, the two conjugate quadratics in

$$
 \prod_{z=(w\pm s)^2}\left[(1-(C+z)T)^2-a^2(2z-a^2)T^2\right]
$$

are irreducible and distinct. This product is the primitive minimal polynomial. In formal variables $C+z\equiv a^2\bmod2$. Keeping just $a=1$ makes both factors $1-2T+2T^2$, as required.

None of these mixed examples can have a reflection symmetry of the prototile. Such symmetry would allow a direct correspondence on every copy, contradicting the strict degree separation at $k=N-1$.

**Result references.** [T410034](../../Results/Topics/G0265.md#t410034), [T410038–T410040](../../Results/Topics/G0265.md#t410038), [D410042–D410045](../../Results/Topics/G0265.md#d410042).
