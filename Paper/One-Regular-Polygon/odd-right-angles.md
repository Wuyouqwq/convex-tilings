# Appendix A. Two right angles without enumeration

[Odd orders](odd-orders.md) · [Signed lengths](odd-lengths.md) · [Next. Several pentagons](odd-several.md)

The two arguments below are independent of the angle search. The first uses the signed sums and area-addition principle of [§2](odd-lengths.md), whose proofs do not depend on the computed table. The second needs only angle counts.

## A.1. One regular polygon and quadrilaterals with two right angles

Suppose one regular odd $n$-gon with $n\ge5$ and similar convex quadrilaterals with two right angles fill a rectangle. Assume integer linear scales of odd sum. Rectangles alone cannot complete a polygon corner, so let the other angles of the prototile be $\alpha<\pi/2$ and $\beta=\pi-\alpha$.

At each vertex put $j=\#\alpha-\#\beta$. By taking the angle sum modulo a right angle,

$$
 \frac{2j\alpha}{\pi}\equiv
 \begin{cases}
  0&\text{without a polygon corner},\\
  4/n&\text{with a polygon corner}
 \end{cases}\pmod 1 .
$$

Thus the reduced denominator of $2\alpha/\pi$ is divisible by $n$ and $j$ is nonzero at the polygon corners. Since the sum of the $j$'s is zero, some $j$ is negative. Without a polygon corner this would give $1\le |j|\le3$, impossible. With a polygon corner, the remaining part of a half turn is too small for an obtuse angle. At a full turn the space left is $\pi+2\pi/n<3\pi/2$. One pair $\alpha,\beta$ and another $\beta$ already exceed this space. The only options are $2\beta$ and $\beta+\pi/2$, giving

$$
 \alpha=\pi/2-r\pi/n,\qquad r=1,2 .
$$

Let $u=e^{ir\pi/n}=c+is$ and $\epsilon=(-1)^r$. Then $u\in\epsilon\mu_n$. Set the polygon side to one. The directions propagate in $\mu_{4n}$, so choose positive representatives $\mu_n,-i\mu_n$ for the two axis classes. Write $p,q$ for the prototile signed sums. The two-class matrix in (2) is invertible modulo two, so $p,q$ are rational. On $\mathbb Q(i,\mu_n)$ let $\sigma$ fix $\mu_n$ and send $i$ to $-i$. This automorphism exists since $n$ is odd and it fixes $c$ and negates $s$.

**Adjacent right angles.** Choose the successive directions $1,iu,-u,-iu$. Closure gives $\ell_2=c\ell_0$, $\ell_1-\ell_3=s\ell_0$. In particular $p=(1-\epsilon c)\ell_0\ne0$ and

$$
 q/p=-\epsilon s/(1-\epsilon c).
$$

This is nonzero and changes sign under $\sigma$, contradicting rationality.

**Opposite right angles.** Choose the directions $1,iu,-u,-i$. Here $p=\ell_0-\epsilon\ell_2$, $q=\ell_3-\epsilon\ell_1$. Put $x=s/(2-2\epsilon c)$. Resolving closure into horizontal and vertical equations gives

$$
 (\ell_0,\ell_1,\ell_2,\ell_3)=
 (p/2-\epsilon xq,\ xp-\epsilon q/2,\ -\epsilon p/2-xq,\ q/2+\epsilon xp).
$$

The diagonal between the nonright angles cuts the quadrilateral into two right triangles, so its area is

$$
 (\ell_1\ell_2+\ell_3\ell_0)/2=pq(1/4-x^2)>0 .
$$

Write $z_\pm=(z\pm\sigma z)/2$. The polygon area $n\cot(\pi/n)/4$ changes sign under $\sigma$. Taking the fixed part of the true area equation gives

$$
 W_+H_++W_-H_-=\left(\sum_j\lambda_j^2\right)pq(1/4-x^2).
$$

The frame lengths are in $\mathbb Q+x\mathbb Q$ since they are sums of whole sides, and $\sigma x=-x$. The number

$$
 x^2=\frac{1+\epsilon c}{4-4\epsilon c}
$$

is irrational. Otherwise $c$ would be rational and $u$ would have degree at most two over $\mathbb Q$, whereas its order is $n$ or $2n$ and its degree at least four. Comparing the rational and $x^2$ coefficients shows that all four frame components are nonzero.

Exchange the frame axes if necessary so the polygon directions are in the second class. On every oriented edge take the fixed component of its complex vector, projecting subsegment lengths first as in §3.1 if necessary. The polygon disappears. The displayed length formula shows that a tile retains either just the terms in $p$ or just those in $q$, according to placement. Both give zero signed area by the same area identity. But the frame contributes $W_+H_-\ne0$, a contradiction.

## A.2. Several regular polygons, possibly of different orders

**Theorem.** Suppose at least one regular polygon is used and each such polygon has an odd number of sides at least nine. Fix $0<\alpha<\pi/2$ and put $\beta=\pi-\alpha$. If all other pieces have angles only in $\{\alpha,\pi/2,\beta\}$, with equal total numbers of $\alpha$ and $\beta$ across the tiling, the pieces cannot fill a rectangle. In particular the other pieces may be rectangles, quadrilaterals with two right angles or parallelograms sharing the same acute angle. No size or parity condition is needed.

At a point bearing $h$ regular polygon angles of orders $n_1,\ldots,n_h$ let $j$ again be the excess of acute over obtuse angles among the other pieces. Then

$$
 \frac{2j\alpha}{\pi}\equiv\sum_{i=1}^h\frac4{n_i}\pmod1 .
$$

A vertex of the convex hull of the regular polygons carries only one regular polygon angle. Two obtuse angles cannot both fit there. Thus $2\alpha/\pi$ has reduced denominator at least nine, and there is a nonzero $j$. Both signs occur by the equal total counts.

At a negative $j$ a polygon corner must be present by the denominator bound. Two regular angles leave at most $4\pi/9$, too little for $\beta$. Therefore exactly one regular angle occurs, of order $N$ say, and the negative-junction argument in A.1 gives $\alpha=\pi/2-r\pi/N$, $r=1,2$.

At a positive $j$ we have $\alpha\ge5\pi/18$ and every regular angle is at least $14\pi/18$. Hence $5j+14h\le36$, in particular $j+2h\le7$. The congruence implies

$$
 z=\frac{rj}{N}+\sum_{i=1}^h\frac2{n_i}\in\tfrac12\mathbb Z .
$$

All denominators are odd, so $z$ is integral. As $0<z\le2(j+h)/9<2$, it must be one. For $r=2$ its numerator over an odd common denominator is even. For $r=1$ it is at most $(j+2h)/9<1$. Both are impossible. Contact between polygons and contact with the frame were allowed throughout.

**Result entries.** [D250087](../../Results/Topics/G0095.md#d250087), [T250166](../../Results/Topics/G0095.md#t250166).
