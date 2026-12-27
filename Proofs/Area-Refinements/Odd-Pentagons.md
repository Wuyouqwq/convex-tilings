# An inverse-linear area gap for odd tilings by a family of pentagons

**Theorem.** Let a nondegenerate parallelogram be tiled by an odd number $N\ge3$ of similar strictly convex pentagons with pairwise disjoint interiors. Reflections, partial edge contacts, T-junctions, and meetings of several tiles at a point are allowed. Suppose that the angles of the prototile, in units of $\pi$ and without prescribing a cyclic order, are

$$
 (a,b,c,d,e)=\left(t,\frac12,1-t,\frac{1+t}{2},1-\frac t2\right),
 \qquad 0<t<\frac12,\qquad t\notin\left\{\frac14,\frac13\right\}.
$$

If $R$ is the ratio of the largest tile area to the smallest, then

$$
 \boxed{R-1>\frac1{8N+160}.}                                      \tag{1}
$$

The estimate is uniform in the angle parameter, the side lengths, and the shape of the frame. It includes $t=2/5$, where an additional angle relation occurs.

Normalize the similarity scales so that $\min_i s_i=1$ and $\max_i s_i=K$. Then $R=K^2$. Write $\kappa=(K-1)/(K+1)$. We may assume $K\le21/20$, since otherwise $R-1>41/400$ already implies (1).

## 1. Angle groups and the frame

Pair the four frame corners into two pairs of adjacent corners. At every other junction remove any straight angle contributed by a side passing through it. Omit empty groups. The angle sum of each resulting group is $m=1$ or $2$ in units of $\pi$. Give the five positions the respective weights

$$
 (2,0,-2,1,-1).
$$

For a group with multiplicities $(A,B,C,D,E)$ put $J=B+2C+D+2E$ and $W=2A-2C+D-E$. Then

$$
 2m=J+tW .
$$

In particular $tW$ is integral, and the sum of $W$ over all groups is zero because each tile has total weight zero.

Only $c,e$ have negative weight. Both exceed $1/2$, so at most three such angles can occur in a group. With at most one, a negative $W$ would give $-1<tW<0$. With exactly two, $W\ge-4$, and negative integral $tW$ would require $t=1/4$ or $1/3$, both excluded. With three, $cee$ and $eee$ exceed two. The sums still needed for $ccc$ and $cce$ are $3t-1$ and $5t/2-1$, respectively. Whenever positive, each is smaller than the least angle $t$. Thus only equality to zero is possible, at $t=1/3$ or $2/5$, respectively.

For $t\ne2/5$ all groups therefore have weight zero. Solving $J=2m,\ W=0$ by the number $C+E=0,1,2$ gives the following lists, where juxtaposition denotes multiplicity without regard to order.

| Angle sum | Possible groups |
|---|---|
| $1$ | $ac,\ bb$ |
| $2$ | $aacc,\ acbb,\ bbbb,\ cdd,\ bde,\ aee$ |

At $t=2/5$ the angles are $(4,5,6,7,8)/10$. The only straight-angle groups are again $ac,bb$, and the only full group containing both $d,e$ is again $bde$, since their sum leaves $5/10$.

Each pair of adjacent frame corners thus contains just two angles, so each corner is occupied by one tile angle. Only $a,b,c$ occur on the frame. A position occupying a corner alone must have both its neighbors on the frame as well. Among three positions of a five-cycle at most one has both neighbors among the three. Hence all four corners have the same angle, necessarily $b$. The frame is a rectangle, and $b$ has neighbors $a,c$.

## 2. A pair of coincident sides

Write $\theta=\pi t$ and label the vertices in cyclic order $D,B,U,V,E$, with angles

$$
 D=\pi/2,\qquad B=\pi-\theta,\qquad E=\theta,\qquad
 \{U,V\}=\{\pi/2+\theta/2,\ \pi-\theta/2\}.
$$

Neither $U$ nor $V$ can lie on the frame or in the relative interior of another tile side. Every full vertex containing both has type $DUV$. Denote the prototile lengths by

$$
 w=DB,\qquad h=DE,\qquad p=BU,\qquad q=EV,\qquad l=UV .
$$

Set $D=(0,0),\ B=(w,0),\ E=(0,h)$ and write $s=\sin\theta,\ c_0=\cos\theta$. Then $U=(w+pc_0,ps)$ and $V=(qs,h-qc_0)$. The direction angle $\beta$ of $UV$ is $\pi/2+\theta/2$ or $3\theta/2$, according to the angle at $U$. Thus

$$
 w=qs-pc_0-l\cos\beta,\qquad h=ps+qc_0+l\sin\beta .                \tag{2}
$$

Follow the side $DB$ of a corner tile along the frame. Its endpoint $B$ lies strictly between frame corners and must meet an $E$ of another tile. Only $DB,DE$ can lie on the frame, so the two sides $BU,EV$ extend inward along the same ray. Neither far endpoint can lie inside the other side. The two sides therefore coincide, ending at a vertex $W$ of type $DUV$. For the respective tile scales $\sigma,\tau$ this gives

$$
 p\sigma=q\tau,\qquad K^{-1}\le p/q\le K .                       \tag{3}
$$

If $\beta=3\theta/2$ and $\theta\le\pi/6$, then $qs-pc_0\le p(K/2-\sqrt3/2)<0$, so (2) would give $w<0$. Consequently $\pi/4\le\beta\le3\pi/4$ in both orders. Since $s+c_0\ge1$, we obtain

$$
 h\ge\min(p,q)+l/\sqrt2,\qquad \max(p,q,l/2)\le Kh .             \tag{4}
$$

## 3. The exceptional parameter $t=2/5$

Here $\theta=72^\circ$ and $\beta=108^\circ$ or $126^\circ$. The identities $\sin^2 36^\circ=(5-\sqrt5)/8$ and $\sin^2 72^\circ=(5+\sqrt5)/8$ give

$$
 s+c_0>6/5,\quad 0<s-c_0<7/10,\quad
 \sin\beta+\cos\beta>1/5,\quad \sin\beta-\cos\beta>6/5 .
$$

Equations (2) and (3) imply

$$
 \frac hp\ge\frac{s+c_0}{K}>K,\qquad
 h-w=p(s+c_0)-q(s-c_0)+l(\sin\beta+\cos\beta)
 >\frac{q+l}5\ge\frac w5 .
$$

Also $w+h=p(s-c_0)+q(s+c_0)+l(\sin\beta-\cos\beta)>6l/5$. Hence

$$
 h>Kp,\qquad h>Kw,\qquad w+(p/q)h\ge(w+h)/K>Kl .                 \tag{5}
$$

Let $\lambda$ be the scale of the tile supplying $D$ at $W$. Its $DB,DE$ run along the two sides of type $UV$ issuing from $W$ on the preceding tiles. Neither can extend past the far endpoint of the side it follows, because that endpoint is a $U$ or $V$. If $DB$ had the same length as the side it follows, the other side of type $UV$ would have length at most $Kw\lambda$, too short for $h\lambda$. Thus the endpoint $B$ of $DB$ lies strictly inside the side it follows.

At this T-junction an $E$ completes the straight angle. The side of the new tile on the same transverse ray as $BU$ cannot be $DE$, since $h>Kp$ would put $U$ inside it. It must be $EV$. Again the two sides coincide, so the new tile has scale $(p/q)\lambda$. Its $DE$ continues along the original side of type $UV$ and cannot pass the far endpoint. Thus

$$
 [w+(p/q)h]\lambda\le Kl ,
$$

contradicting (5) since $\lambda\ge1$. This excludes $K\le21/20$ at $t=2/5$ for either parity of $N$.

## 4. Five independent comparisons

Assume henceforth $t\ne2/5$. On each interior supporting line take the maximal connected segments formed by the union of whole tile sides. Split a segment wherever whole sides end on both sides of the line. Do not split where a side continues through the point on either bank. Each resulting segment carries two chains of whole sides. Compare these chains, and also compare the chains along each pair of opposite frame sides. Every whole tile side belongs to exactly one comparison group, and the two actual lengths in each group agree. The coincident $BU,EV$ in Section 2 form a group by themselves, since both sides end at both endpoints.

Choose an order of subtraction for each group. Its comparison row records the differences in the numbers of sides of each type,

$$
 v=(\Delta p,\Delta q,\Delta l,\Delta w,\Delta h).
$$

We show that these rows have rank five modulo two.

Label unoriented sides by $\mathbb Z\times\mathbb F_2$, recording the coefficients of $\theta/2$ and $\pi/2$ as a monomial $X^uZ^j$, with $Z^2=1$. Sweeping counterclockwise across each angle adds its two coefficients from Section 1, namely the entries of $(2,0,-2,1,-1)$ and $(0,1,2,1,2)$ in the original order. A straight angle contributes zero. For the exterior sector at the frame use the negative of the interior increment. Each circuit about a junction has zero increment by $W=0$ and $J=2m$ for the angle groups. The interior increment at a frame corner is $(0,1)$.

For global consistency subdivide at all junctions and expand each junction to a small circle. Use zero increments along segments and the prescribed increments along circular arcs. Each small circle has total zero, as does every tile boundary, since the coefficient sums for a tile are $0,6$. These bounded face boundaries generate the cycles of the plane graph. Thus labels propagate consistently. They are constant along whole sides and frame walls, and opposite walls have equal labels. At a joint within either chain the angles on that side form a straight angle. Hence all sides in a comparison group share a label.

Starting with label one on $DB$, the prototile labels are

| Side | $DB$ | $BU$ | $UV$ | $VE$ | $ED$ |
|---|---|---|---|---|---|
| Label | $1$ | $X^2$ | $XZ$ or $X^3$ | $X^2Z$ | $Z$ |

In either order the five monomials are distinct. On tile $i$ the labels are obtained by substituting $X\mapsto X^{\epsilon_i}$ according to orientation, $\epsilon_i=\pm1$, and multiplying by the label $X^{u_i}Z^{j_i}$ of its $DB$.

In $\mathcal A=\mathbb F_2[X^{\pm1},Z]/(Z^2-1)$ multiply each comparison row by its label and sum. Signs disappear and each side occurs once. The resulting five entries are the images of the five monomials, in column order, under

$$
 T(P)=\sum_{i=1}^N X^{u_i}Z^{j_i} P(X^{\epsilon_i},Z).
$$

Substitution of $X=1+Y,\ Z=1+L$ embeds $\mathcal A$ into $\mathbb F_2[[Y]][L]/(L^2)$, as is seen by clearing negative powers of $X$ and translating the polynomial variables. Since $(1+Y)^{-1}=1+Y+Y^2+\cdots$, every summand preserves the lowest nonzero homogeneous part of $P$ in total degree. Oddness of $N$ therefore makes $T$ injective. The five images are linearly independent over $\mathbb F_2$, proving the rank assertion.

Start with the nonzero row $(1,-1,0,0,0)$ from the coincident sides and extend it by four actual rows to a matrix invertible modulo two.

## 5. Bounding the cofactors by counting endpoints

Make a unimodular column change, writing

$$
 r=\Delta w-\Delta h+\Delta p-\Delta q,\qquad
 M_{\rm row}=(\Delta p,\Delta q,\Delta l,r,\Delta h),\qquad
 \ell=(p-w,q+w,l,w,w+h)^{\mathsf T}.
$$

The product $M_{\rm row}\ell$ is the signed sum of prototile lengths in that comparison. The five transformed rows form a matrix $M$ with $|\det M|\ge1$.

Let $f_1,\ldots,f_4$ be the coordinate vectors. Assign contributions to the endpoints of each side of a chain as follows, with zero for unlisted endpoints.

| Endpoint | Side | Contribution |
|---|---|---|
| $U$ | $BU$ | $f_1$ |
| $V$ | $EV$ | $f_2$ |
| $U$ | $UV$ | $f_3$ |
| $B$ | $DB$ or $BU$ | $f_4$ |
| $E$ | $DE$ or $EV$ | $-f_4$ |

The first three coordinates count each corresponding side once. The fourth counts $B$-endpoints minus $E$-endpoints. At an internal joint of the chain only $BE$ or $DD$ can occur, so the contributions cancel or vanish. Only the two ends of the chain contribute, even for a single side. Subtracting the two chains gives exactly the first four entries of the row. For opposite frame sides all four endpoints are $D$.

Each truncated row is therefore the sum of two differences $a-b$ with

$$
 a,b\in\{0,f_1,f_2,f_3,f_4,-f_4\}.
$$

For example, the coincident sides give $(f_1-f_2)+(f_4-(-f_4))$. Expand any cofactor of the last column by multilinearity in its four rows, obtaining $2^4$ terms. In each term temporarily replace $-f_4$ by a fifth basis vector $f_5$, giving a four-by-five matrix $H$. Every square minor has absolute value at most one. A zero row gives zero, a row with one nonzero entry allows induction by expansion, and otherwise every row contains one positive and one negative entry, so the columns sum to zero.

Writing $H_j$ for the columns, restoring $f_5=-f_4$ gives

$$
 \det(H_1,H_2,H_3,H_4-H_5)
 =\det(H_1,H_2,H_3,H_4)-\det(H_1,H_2,H_3,H_5).
$$

Each term thus has absolute value at most two, and every last-column cofactor has absolute value at most $32$.

## 6. The total error

Replace the last column of $M$ by $M\ell$. The new determinant is $(w+h)\det M$. If $L_j$ is the sum of the prototile lengths of all sides in group $j$, then

$$
 |(M\ell)_j|\le\kappa L_j .
$$

Indeed, equality of the actual chain lengths allows us to replace each unit coefficient in the signed sum by $1-2s_i/(1+K)$, of absolute value at most $\kappa$.

Each whole side occurs at most once in the five groups. The sides $DB,DE$ therefore contribute at most $N(w+h)$. The ten chains have twenty endpoint positions. Each $BU,EV$ occupies one of these at $U,V$, respectively, and each $UV$ occupies two, since neither endpoint can lie inside a chain. By (4) these three types contribute at most $Kh$ per occupied position. Hence

$$
 \sum_{j=1}^5 L_j\le N(w+h)+20Kh .
$$

Expanding down the replaced column yields

$$
 w+h\le(w+h)|\det M|
 \le32\kappa\sum_{j=1}^5L_j
 \le32\kappa(N+20K)(w+h).
$$

This excludes $K=1$. Since $(K+1)^2\ge4K$ and $K>1$, we conclude that

$$
 R-1=(K+1)^2\kappa
 \ge\frac{K}{8N+160K}>\frac1{8N+160}.
$$

This proves (1). $\square$
