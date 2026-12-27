# 9. A long seam and a sharp diameter bound

[Contents](README.md) · [Previous — Equality](07-equality.md) · [Next — Mirrored staircases](09-staircases.md)

Let $a>b>0$ be coprime integers and $D=a^2+b^2$. Suppose an odd tiling by right triangles with these legs uses, after a common rescaling, exactly the two factors

$$
\frac1p,\qquad\frac1{q\sqrt D},\qquad
p,q\in\mathbb Z_{>0},\qquad |p^2-Dq^2|=1.
$$

There is no restriction on the number of leg directions. Write $L,F$ for frame diameter and area, and $d_*$ for the largest tile diameter.

**Theorem 4.** In this class

$$
\boxed{(R-1)L^2/d_*^2\ge1,\qquad
(L^2/F)N(R-1)>\frac{2D}{ab}\ge4.}
$$

The first inequality can be an equality. Both constants can be approached simultaneously while $N(R-1)\to0$.

## A rational coordinate lemma

Rotate so that a leg of a tile of scale $1/(q\sqrt D)$ is horizontal. All edge slopes are rational or infinite. This propagates across contacts of positive length since every turn in a tile has rational or infinite tangent. The contact graph is connected by joining interior points with a polygonal path that avoids the finitely many vertices.

In fact the nonzero coordinates of all edge vectors span a single rational line. To see this take an arbitrary rational-linear map $\phi$ from the rational span of all vertex coordinates to $\mathbb R$, and apply it to both coordinates. Every subdivided edge stays parallel to its original line, possibly collapsing or changing sign. In a triangle the three vector multipliers must agree by closure. Denote this multiplier by $\lambda_i$, and the two frame multipliers by $\mu,\rho$. Signed areas add by cancellation of the internal shoelace terms, even if the resulting drawing overlaps. Collinear subdivisions do not affect this identity. Thus

$$
\sum_i |T_i|\lambda_i^2=F\mu\rho.
$$

The multipliers are real-linear functionals on the space of maps. When $\mu=0$ all $\lambda_i$ vanish. Hence each $\lambda_i$ is proportional to $\mu$, with factor one by evaluation at the inclusion map. For any two nonzero tile edge coordinates $v,w$, this gives $\phi(v)/v=\phi(w)/w$ for every map. They must be rationally dependent, as claimed.

## Parity forces a seam

Write H for the scale $1/(q\sqrt D)$ and U for $1/p$. The Pell equation implies that $D$ is nonsquare and $\gcd(p,Dq)=1$. By the lemma all edge coordinates are in $\sqrt D\,\mathbb Q$. Dividing by the actual lengths, the unit vectors of H legs and U hypotenuses have rational coordinates. U legs and H hypotenuses have coordinates in $\sqrt D\,\mathbb Q$. The two direction classes are disjoint.

Compare full edges on both sides of each internal seam, splitting where neither side has an edge passing straight through. Also compare opposite frame sides. Orient each tile counterclockwise so the signed length sum in every comparison is zero.

Some comparison in the first class has nonzero signed count $h$ of U hypotenuses. Otherwise U has even cardinality and the H legs balance on each axis. Group the H tiles by their unordered pairs of perpendicular leg directions. In complex coordinates along a given pair, multiply by $q\sqrt D$. The sum of the two directed legs of each tile is a Gaussian unit times $a+ib$ or $a-ib$. Their total is zero. When $a,b$ are both odd divide all terms by $1+i$. In either case each term now has odd norm, since odd squares are $1$ modulo $4$. Its real and imaginary parts sum to an odd integer. Each group therefore has even cardinality, contradicting odd $N$.

In the indicated comparison, let $l_1,l_2$ be the signed counts of H legs of the two lengths. Multiplication by $pq\sqrt D$ gives

$$
p(al_1+bl_2)=-Dqh,\qquad p\mid h.
$$

One side contains at least $p$ hypotenuses of length $\sqrt D/p$. The comparison segment has length at least $\sqrt D$, whence $L\ge\sqrt D$.

## Conversion to area

Put $\ell=\min(p^2,Dq^2)$. Then $R-1=1/\ell$, $d_*^2=D/\ell$, and $F<Nab/(2\ell)$ because both scales occur. This proves both assertions of Theorem 4. For a rectangle of aspect ratio $\tau$, $L^2/F=\tau+\tau^{-1}$. In particular a square in this class has $N(R-1)>2$, so the integral $\ell<N/2$ yields $R-1\ge2/(N-1)$.

If $L=\sqrt D$, the comparison segment has to be a full diameter diagonal. No tile interior crosses it. The diagonal therefore separates two half-area collections. The $a$ by $b$ rectangle construction in [Part 1](00-theorem.md) realizes equality. The next two parts show sharpness even in the limit where half-area collections are impossible.
