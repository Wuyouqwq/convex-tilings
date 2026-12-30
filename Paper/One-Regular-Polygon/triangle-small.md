# Eight individual quadrilateral orders

[The finite enumeration](triangle-angles.md) · [Cubic direction tests](triangle-moments.md) · [Wall pairing](triangle-pairing.md)

We continue with one equilateral triangle of side one, an odd number $N$ of congruent quadrilaterals and no other pieces. All angles in lists are in degrees. In the notation of the enumeration, angle $j$ lies **between** directed side $j$ and directed side $j+1$, with indices beginning at zero. Angles are listed up to cyclic shift and reversal.

## 1. The order with denominator 24

The only order is $(15,45,135,165)$, giving directions in units of $15^\circ$ equal to $0,11,20,23$. The two sides with indices $11,23$ are antiparallel and have rational length difference. The other two directions, at $0^\circ$ and $300^\circ$, differ by $60^\circ$. Take the positive representatives $0^\circ,120^\circ$ of their opposite labels, so the first of this pair enters with positive sign and the second with negative sign. Project on their mean direction $60^\circ$. The first pair of signed lengths projects to half its rational signed sum. The direction $165^\circ$ of the parallel pair makes angle $105^\circ$ with the projection direction. Its cosine $(\sqrt2-\sqrt6)/4$ is irrational. Hence both the signed sum and the parallel difference vanish, contradicting the [odd signed total](triangle-case.md#2-signed-lengths-on-direction-classes).

## 2. Four direct eliminations on the thirty-degree grid

Write $r=\sqrt3$. Directions $0,120,240$ have positive label in class $A$ and $90,210,330$ positive label in class $B$. Their opposites have negative label in the respective class. All signed sums below are rational. When each class occurs consecutively we have a [rational frame dimension](triangle-moments.md#2-a-rational-wall), independent of the rank of the lengths.

**$(30,60,120,150)$.** The directions are $0,150,270,330$. Writing the last two lengths as $t,s$ and imposing vector closure gives lengths $rt,2t+s,t,s$. The absolute signed sums are $rt,3t$. Both cannot be rational.

**$(60,60,90,150)$.** Frame corners can only be single right angles. Indeed the remaining option with a filler corner would require $30^\circ$ in tile angles. Following the wall from the right angle toward its $150^\circ$ neighbor leaves $30^\circ$ to fill, impossible.

**$(60,90,60,150)$.** Again $150^\circ$ cannot occur on the frame. For directions $0,120,210,330$ take $p,q$ to be the two positive length sums within the classes. Closure gives

$$
 p-q/r,\quad q/r,\quad p/r,\quad q-p/r .
$$

Only the two sides adjoining the right angle can occur on the frame. Each has length a rational multiple of $\sqrt3$. In each frame direction at least one wall contains no positive filler side, so both frame dimensions are irrational. The two classes occur in consecutive pairs, contradicting the rational wall lemma.

**$(30,60,150,120)$.** The directions are $0,150,270,300$. Let $p$ be the signed sum in $A$ and $-q$ the signed sum in $B$. Closure gives

$$
 q/r,\quad q-p/r,\quad p/r,\quad q/r-p,\qquad q>rp>0 .
$$

On a wall without a filler side let $k_i$ count the occurrences of the respective sides. The obtuse ends satisfy

$$
 k_0+k_2+2k_3\le\sum k_i-1 .
$$

Thus $k_1>k_3$ and the rational component of the length of that wall is $qk_1-pk_3>0$. This applies to both dimensions. But one dimension is rational by the lemma, and the tile area is $r(q^2-p^2)/12$ by the [area formula](triangle-case.md#3-subdivisions-in-area-arguments). Adding the triangle area $r/4$ forces the other dimension to have zero rational component, a contradiction.

## 3. Two cyclic quadrilaterals

We give the area calculation in detail since using arbitrary pairs of changed coordinates on a subdivided side can give an incorrect area. In the following two rows the positive lengths are determined by closure and the two signed equations. The parameters $p,q$ are rational, allowing a change of sign in the definition of $q$.

| Angles | Directions | Lengths in the same order as the directions |
| --- | --- | --- |
| $30,90,150,90$ | $0,150,240,270$ | $p/2+q/(2r),\ q/2+p/(2r),\ p/2-q/(2r),\ q/2-p/(2r)$ |
| $60,90,120,90$ | $0,120,210,270$ | $p/2-q/(2r),\ p/2+q/(2r),\ p/(2r)-q/2,\ p/(2r)+q/2$ |

Write $\ell=\ell^++\ell^-$ for the rational and pure $\sqrt3$ components on $\mathbb Q(\sqrt3)$. Extend the two projections rational-linearly to all subdivision lengths, preserving their sum. Each step of direction $u$ and length $\ell$ receives two complex vector increments $X,Y$ and two real increments $U,V$ according to its class and directed sign.

| Class | $X$ | $Y$ | $U$ | $V$ |
| --- | --- | --- | --- | --- |
| $A$ | $\ell^+u$ | $\ell^-u$ | $\pm\ell^-$ | $0$ |
| $B$ | $\ell^-u$ | $\ell^+u$ | $0$ | $\pm\ell^-$ |

On whole sides $X,Y$ are the half-sum and half-difference of the complex vector and its image under the field involution on $\mathbb Q(i,\mu_3)$ fixing $\mu_3$ and negating $i$. It sends $r$ to $-r$. Thus closure of the original side vectors implies closure for both $X,Y$. The increments $U,V$ close because the signed sums are rational. The same statements hold for the filler, and for the frame by opposite sides.

The individual planes $X$ and $Y$ admit merging of collinear subdivisions. So do the plane $(U,V)$ and either real coordinate of $X$ paired with $V$. Indeed on an $A$ side the latter coordinate $V$ vanishes, and on a $B$ side both entries are proportional to $\ell^-$. The same argument applies to $Y$ paired with $U$. We use only these combinations. Areas mixing arbitrary real coordinates of $X$ and $Y$ would need a separate justification.

Under a direct copy the two classes are kept or exchanged. Under reflection the order is reversed as well, canceling the orientation reversal in the signed area. Thus $X,Y$ areas of the two types are interchanged if the classes are exchanged. Signs of $U,V$ may change uniformly within their classes. On a frame of width $W$ and height $H$ the $X,Y$ areas are $W^+H^-$ and $W^-H^+$, and the $(U,V)$ area is $W^-H^-$. The unit triangle contributes $r/4$ to one of $X,Y$ and zero to the other, and has $U=V=0$ on whole sides.

### The first row

The true area is $pq/6$ and $p,q>0$. In the $X$ plane the increments are successive multiples of $p$, with lengths in the given directions $p/2,p/(2r),p/2,-p/(2r)$. Here signed lengths are allowed after the change. In the $Y$ plane they are $q/(2r),q/2,-q/(2r),q/2$. Substitution in $\tfrac12\sum_{j<k}\det(v_j,v_k)$ gives zero in each plane. In $(U,V)$ the increments alternate between opposite pairs of magnitudes $q/(2r),p/(2r)$, so the absolute area is $pq/12$.

Exactly one of $W^+H^-,W^-H^+$ equals $r/4$ and the other vanishes. Subtract their sum from the true area identity and take their product to obtain

$$
 W^+H^+ + W^-H^-=Npq/6,\qquad
 (W^+H^+)(W^-H^-)=0 .
$$

The $(U,V)$ frame area is therefore either zero or $Npq/6$. It cannot be the sum of an odd number of contributions $\pm pq/12$.

### The second row

Here $p>0,\ |q|<p/r$. The two classes are consecutive. By the rational wall lemma rotate the frame to put $W^-=0$. Put $\kappa=r/12$. For a tile preserving the classes the $X,Y$ signed lengths are

$$
 \begin{aligned}
 X&:\quad p/2,\ p/2,\ p/(2r),\ p/(2r),\\
 Y&:\quad -q/(2r),\ q/(2r),\ -q/2,\ q/2 .
 \end{aligned}
$$

The area formula gives $\kappa p^2,-\kappa q^2$, respectively. Let $M,D$ count copies preserving and exchanging the classes. The $Y$ frame area vanishes, so $Dp^2\le Mq^2$ by nonnegativity of the filler contribution.

Now pair the horizontal and vertical real coordinates of $X$ separately with $V$. Their two areas form a vector. On the unrotated model only the last two steps contribute changes in $V$, of values $p/(2r),-p/(2r)$. Formula (1) of [the area argument](triangle-case.md#3-subdivisions-in-area-arguments) gives the vector $(rp^2/48,p^2/16)$ of norm $\kappa p^2/2$. Equivalently the norm is half the size of one $V$ step times the length of the sum of the two adjacent $X$ steps carrying $V$, here $p/(2r)$ times $p/2$ divided by two. For an exchanged copy use the first two $Y$ steps and the opposite $U$ steps of size $|q|/(2r)$. Those $Y$ steps sum to a vector of length $|q|/2$, giving norm $\kappa q^2/2$. The norms are unaffected by the orthogonal part of the copy or a uniform sign change.

The filler contributes zero to these mixed areas. The horizontal coordinate paired with $V$ gives $W^+H^-$ on the frame. Comparison with the $X$ area identity yields

$$
 \kappa(Mp^2-Dq^2)\le W^+H^-
 \le \tfrac\kappa2(Mp^2+Dq^2) .
$$

This implies $Mp^2\le3Dq^2$, incompatible with $Dp^2\le Mq^2$, $q^2<p^2/3$ and $M+D>0$.

Only the cyclic order $(30,90,120,120)$ remains. The [wall pairing argument](triangle-pairing.md) will exclude it without the assumption of oddness.
