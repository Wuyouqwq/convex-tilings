# 2. The two sharp orders

[Theorems and contents](README.md) · [Direction tables](01-directions.md) · [Two scales or two areas](03-two-scales.md)

We prove Theorem A. The only fillers in this section are rectangles. Let $s_1,\ldots,s_N$ be the linear scales of the targets. Thus $R=(\max s_i/\min s_i)^2$. Fix the similarity correspondences so that all are direct whenever that is possible.

## 2.1. An integer identity of controlled size

**Lemma 3.** Put $D=2$ for direct copies and $D=4$ in general. There is a homogeneous integer polynomial $E$ of degree $D$ depending on the tiling such that

$$
 E(s_1,\ldots,s_N)=0,\qquad
 E(X)\equiv\left(\sum_{i=1}^N X_i^2\right)^{D/2}\pmod2,\qquad
 \sum_\gamma\lvert [X^\gamma]E\rvert\le N^D . \tag{7}
$$

**Proof.** Use the phases and the sparse record of [Lemma 2](01-directions.md). At odd $k$ set

$$
 P_k=
 \begin{cases}
 L_{I,k}&\text{in the direct case},\\
 \lvert L_{I,k}\rvert^2-\lvert L_{J,k}\rvert^2&\text{in general}.
 \end{cases}
$$

In either case $F_k\ne0$ implies $P_k=0$ by (5).

**Finding a whole class of zeros.** If the sparse record has just one term, take $q=1$ and $d=M/2$. Otherwise let $q$ be the largest power of two dividing every $a_j-a_1$. Put $M=2qd$. Since the $a_j$ are distinct modulo $M/2$, $d$ is even and at least two. Divide out $\zeta^{a_1 k}$ from $F_k$. What remains is a Laurent polynomial in $Z=(\zeta^q)^k$ with real coefficients and exponents $(a_j-a_1)/q$ distinct modulo $d$. Its even and odd parts are both nonempty by the choice of $q$. At least one has at most two terms because there are at most five terms in all.

That part cannot vanish for odd $k$. With two terms, cancellation would force the quotient of the two powers of $Z$ to be real, so their exponents would coincide modulo $d$ since $Z$ is a primitive $2d$th root. It follows that the whole polynomial cannot vanish at both $Z$ and $-Z$. Consequently, for every odd $k$, at least one of the following lists consists entirely of zeros.

$$
 \bigl(P_{k+2dh}\bigr)_{0\le h<q},\qquad
 \bigl(P_{k+d+2dh}\bigr)_{0\le h<q}. \tag{8}
$$

This also holds in the one-term case.

**Averaging separately in each residue class.** Write

$$
 P_k=\sum_t\epsilon_t U_t(s)\zeta^{j_t k}.
$$

For direct copies there are $N$ terms $U_t=X_i$ with positive signs. In general use one $U_t=X_iX_j$ for each ordered pair of the same handedness, including the diagonal. The sign is positive for $I$ and negative for $J$, and the exponent is the difference of the phase exponents. Keep repetitions for now. Write $j_t=r+q\ell_t$, $0\le r<q$, put $\eta=\zeta^q$ and define

$$
 H_{r,k}(X)=\sum_{j_t\equiv r\pmod q}\epsilon_t U_t(X)\eta^{\ell_t k}.
$$

If the first list in (8) vanishes, multiply its $h$th equation by $\zeta^{-2drh}$ and average over $h$. Orthogonality of the $q$th roots gives $\zeta^{rk}H_{r,k}(s)=0$. If the second list vanishes the same argument gives $H_{r,k+d}(s)=0$. Thus the polynomial

$$
 E(X)=\sum_{r=0}^{q-1}\frac1d
      \sum_{\substack{0\le k<2d\\ k\text{ odd}}}
        H_{r,k}(X)\overline{H_{r,k+d}(X)} \tag{9}
$$

vanishes at $s$. Conjugation in (9) acts only on coefficients.

For two terms in the same residue class, their coefficient before the original signs is

$$
 \frac{(-1)^{\ell_u}}d\sum_{\substack{0\le k<2d\\ k\text{ odd}}}
 \eta^{(\ell_t-\ell_u)k}
 =
 \begin{cases}
 0&d\nmid\ell_t-\ell_u,\\
 (-1)^{\ell_u+(\ell_t-\ell_u)/d}&d\mid\ell_t-\ell_u .
 \end{cases}
$$

It is integral, has absolute value at most one, and is unchanged on exchanging $t,u$ because $d$ is even. Modulo two only the diagonal terms survive. For direct copies these give $\sum_iX_i^2$. In general they give the sum of $X_i^2X_j^2$ over ordered pairs in the same class. The off-diagonal pairs cancel again modulo two, leaving $\sum_iX_i^4$. Finally the number of terms before forming (9) is at most $N^{D/2}$, so even before collecting like powers the absolute coefficient sum is at most $N^D$. This proves (7). $\square$

## 2.2. The lower bounds

Scale the list so that $\min s_i=1$. Since $N$ is odd, (7) implies that $E(1,\ldots,1)$ is an odd integer. Change the sign of $E$ if necessary to make it positive. Let $P$ be the sum of the positive coefficients and $Q$ the sum of the absolute values of the negative ones. Then $P-Q\ge1$ and $P+Q\le N^D$. Vanishing at a positive list requires $Q>0$. Every degree-$D$ monomial evaluated at the list lies between $1$ and $R^{D/2}$, so

$$
 R^{D/2}\ge\frac P Q=1+\frac{P-Q}{Q}
 \ge1+\frac2{N^D-1}.
$$

This gives the stated lower bounds for arbitrary rectangular frames. For $D=2$ the gap is at least $2/(N^2-1)$. For $D=4$ the lower bound on the gap is asymptotic to $N^{-4}$.

## 2.3. Direct copies of an isosceles right triangle

Take $p+q\sqrt2=(3+2\sqrt2)^k$ with the largest integer $k\ge1$ for which $p+2q\le N$. This is possible for every odd $N\ge7$. The recurrence

$$
 (p,q)\longmapsto(3p+4q,\,2p+3q)
$$

keeps $p$ odd, $q$ even and $p^2-2q^2=1$. The successive values of $p+2q$ have bounded ratios, and $p/q$ stays bounded above and below by positive constants. Thus $q\asymp N$.

Cut a square of side $q$ along a diagonal. In the first half divide the hypotenuse into $p$ equal segments. Place an isosceles right triangle inward on each segment as hypotenuse, with legs parallel to the legs of the parent triangle. The hypotenuses have length $q\sqrt2/p$.

In the other half drop the altitude from the right angle to the diagonal. This gives two isosceles right triangles of hypotenuse $q$. In each divide the hypotenuse into $q$ unit segments and place triangles in the same way. Their leg directions have turned through $45^\circ$.

Within each parent the little triangles have disjoint open projections on a leg axis and cover the entire hypotenuse. The complementary regions have sides only in the two leg directions. Grid lines through all their vertices in these directions divide them into rectangles. This grid argument also works for point contacts, since an open grid cell cannot meet a boundary edge and we take the closures of the unoccupied cells.

The remaining $N-p-2q$ triangles are even in number. Put them in pairs with unit hypotenuse to make small squares. Place these beside the first square, embed everything in a larger square and fill the rectilinear gaps. The prototile has a reflection symmetry, so all correspondences can be direct. We have exactly two sizes and

$$
 R=\frac{p^2}{2q^2}=1+\frac{1}{2q^2}.
$$

Rescaling the finished square gives the direct upper bound in Theorem A.

## 2.4. Turning a closed sequence of chords into a tiling

Let

$$
 \alpha=\pi/16,\qquad \tau=e^{\mathrm i\alpha},\qquad
 \xi=\tau^2,\qquad c=\cos\alpha,\qquad s=\sin\alpha .
$$

Build a quadrilateral on the segment $[0,\tau]$. On one side draw the right triangle with this hypotenuse and horizontal and vertical legs. On the other draw the right triangle with the same hypotenuse and legs of slopes $1,-1$. The two right angles lie on the same circle of diameter $[0,\tau]$. The angles at the chord endpoints are $45^\circ$ and $135^\circ$. Thus their union is a strictly convex cyclic quadrilateral.

**Lemma 4.** Let $z_j=x_j+\mathrm i y_j$ be nonzero vectors in directions $\tau\mu_{16}$, where $\mu_{16}$ denotes the sixteenth roots of unity. Suppose

$$
 \sum_j z_j=0,\qquad
 \sum_{y_j>0}x_j>0,\qquad
 \sum_{x_j>0}y_j<0 . \tag{10}
$$

Then the lengths $\lvert z_j\rvert$ are the linear scales of copies of this one quadrilateral in a square with rectangular fillers.

**Proof.** Arrange the vectors in increasing order of argument and join them head to tail, retaining subdivisions of parallel sides. The two strict inequalities exclude collinearity, since in the collinear case the two sums have the same sign. We obtain a convex polygon $P$. Indeed, starting at any vector, the cross products of that vector with the subsequent ones are first nonnegative and then nonpositive, with total zero. Thus the partial sums lie in its supporting half-plane. The directions make one turn, so this traces the boundary once.

Call each individual segment of this boundary a chord. Attach a right triangle inside on each chord with legs parallel to the coordinate axes, and one outside with legs along the diagonal axes. All the unions are similar to the fixed quadrilateral because

$$
 \tau\mu_{16}=\tau\mu_8\ \cup\ \bar\tau\mu_8 .
$$

Indeed a multiple of $45^\circ$ of rotation, possibly after reflection, gives the required chord direction and preserves or interchanges the two pairs of axes. A half-turn about the chord midpoint exchanges the sides of the chord when needed.

Every interior point of an outer triangle projects orthogonally to the relative interior of its hypotenuse. This foot is its unique nearest point in the convex polygon, by the supporting half-plane property. Thus outer triangles have disjoint interiors, even when several chords subdivide the same side.

For the inner triangles, let $w_i,h_i$ be the respective sums of absolute horizontal and vertical components in quadrant $i$, with quadrants numbered counterclockwise from the positive horizontal axis. The four monotone chains lie in the lower right, upper right, upper left and lower left corner boxes of the axis-parallel bounding rectangle of $P$. Their box dimensions are $w_i$ by $h_i$. By closure its width $W$ and height $H$ satisfy

$$
 w_1+w_4=w_2+w_3=W,\qquad h_1+h_2=h_3+h_4=H.
$$

Adjacent boxes have disjoint interiors. The sign conditions give $w_1>w_2$ and $h_1<h_4$, so $w_2+w_4<W$ and $h_1+h_3<H$. Opposite boxes also have disjoint interiors.

Each inner triangle is in its own box, and within a chain the open horizontal projections are disjoint. To see that they are contained in $P$, consider the first chain, from the bottommost point to the rightmost. For each of its chords, the part of the bounding rectangle below the supporting line lies in the lower right box. Indeed, the supporting line is no higher than the bottommost point at its abscissa and no higher than the rightmost point at the right boundary. Its slope is positive. The other three chains have the corresponding property by rotation. Within the projection of one chord the triangle is above that chord. All other lines of the same chain lie at or below the chord there since both endpoints belong to $P$. The other chains can cut away only the interiors of their own boxes. This proves containment.

Inside $P$ all unoccupied boundary segments now run along the coordinate axes, since all chords are covered. Fill these gaps by an axis-parallel grid. The outside of the resulting union has boundary only in the two diagonal directions. Turn these axes to horizontal and vertical, surround the union by a square and fill the outside by a second grid. $\square$

## 2.5. A small unit with odd constant coordinate

To apply Lemma 4 we need an odd number of unit chords whose sum is very small and points in a prescribed direction. The following degree-four field supplies both the size and the parity.

Put

$$
 t=2\cos(\pi/8)=\sqrt{2+\sqrt2},\qquad
 r=2\cos(3\pi/8)=\sqrt{2-\sqrt2}=t^3-3t .
$$

The polynomial $t^4-4t^2+2$ is Eisenstein at two. Its four roots lie in $\mathbb Q(t)$, and the map $t\mapsto r$ cycles $t,r,-t,-r$ since $r^3-3r=-t$. The four elements

$$
 a_0=1+t,\qquad a_1=1+r,\qquad a_2=1-t,\qquad a_3=1-r
$$

are units in $\mathbb Z[t]$ because their product is $(1-t^2)(1-r^2)=-1$.

Consider the four logarithms of the absolute values under the four embeddings in cyclic order. For the units $a_0a_2,a_0/a_2,a_1/a_3$ the three logarithm vectors are, respectively,

$$
 b(1,-1,1,-1),\qquad (u,v,-u,-v),\qquad (v,-u,-v,u),
$$

where

$$
 b=\log(1+\sqrt2),\qquad u=\log\frac{1+t}{t-1},\qquad
 v=\log\frac{1+r}{1-r}.
$$

The three vectors are nonzero and pairwise orthogonal, so they span the hyperplane of coordinate sum zero. For a real $Q\ge1$ express $(-3,1,1,1)\log Q$ in this basis and round each coordinate to a nearest integer. Use the three integers as exponents of the three units. Multiply by $-1$ if necessary to make the first image positive, and call the resulting unit $z$. The error in each logarithm is bounded by an absolute constant. Thus $0<z=O(Q^{-3})$ and each other image is $O(Q)$.

The integral basis change from $1,t,t^2,t^3$ to $1,t,t^2-2,t^3-3t$ is unimodular. The last three entries of the new list are $\xi^j+\xi^{-j}$ for $1\le j\le3$. We can therefore write

$$
 z=n_0+\sum_{j=1}^3 n_j(\xi^j+\xi^{-j}),\qquad n_j\in\mathbb Z . \tag{11}
$$

The matrix of the four embeddings on this fixed basis is invertible, so each $n_j=O(Q)$. Under the homomorphism $\mathbb Z[t]\to\mathbb F_2$ sending $t$ to zero, every nonconstant basis element vanishes. A unit maps to one, so $n_0$ is odd.

## 2.6. The fourth-order construction for every sufficiently large odd count

Choose $C$ so that $z\le C Q^{-3}$ and $m=\lvert n_0\rvert+2\sum_{j=1}^3\lvert n_j\rvert\le C Q$. Fix $c_0>0$ with $Cc_0\le1/20$ and take $Q=c_0N$. Expand (11) into $m$ unit vectors, representing negative signs by opposite vectors, and multiply them all by $\tau$. Their sum is $\tau z$ and $m\le N/20$ is odd.

Choose integers $A,B$ differing by at most one with $A+B=(N-m)/2$. Add $A$ pairs of vectors $\pm\tau$ and $B$ pairs $\pm(-\mathrm i\tau)$. Shorten only the $A$ new positive $\tau$ vectors to length

$$
 a=1-\frac z A .
$$

The sum of the $N$ vectors is now zero. The two signed sums in (10) are

$$
 (A-z)c-Bs+e_1,\qquad (A-z)s-Bc+e_2,\qquad
 \lvert e_1\rvert,\lvert e_2\rvert\le m .
$$

For sufficiently large $N$ we have $0.23N\le A,B\le0.26N$. With $c>0.9$, $0<s<0.2$, $z=O(N^{-3})$ and $m\le N/20$, the first sum is positive and the second negative. Also $0<a<1$. Lemma 4 realizes the desired list, and

$$
 R=a^{-2}=1+O(N^{-4}).
$$

The count is exact, the shape is fixed, and just two scales are used. Together with §§2.2–2.3 this proves Theorem A.

## 2.7. A numerical separation with twenty-five targets

For a small explicit example keep the same quadrilateral. Let

$$
 z=1+2\sqrt2-5r
   =\frac{1}{(29\sqrt2+41)(1+2\sqrt2+5r)},
 \qquad a=1-z/4 .
$$

Indeed multiplication by $1+2\sqrt2+5r$ gives $29\sqrt2-41$, whose product with $29\sqrt2+41$ is one. Since $29\sqrt2+41>82$, $\sqrt2>1.41$ and $r>0.76$, we have $0<z<1/620$. Take the following vectors, all to be multiplied by the common factor $\tau$.

| Vector before multiplication by $\tau$ | Multiplicity |
|---|---:|
| $a$ | 4 |
| $-1$ | 3 |
| $\xi^2,\xi^{-2}$ | 2 each |
| $-\xi^3,-\xi^{-3}$ | 5 each |
| $\mathrm i,-\mathrm i$ | 2 each |

Their sum before the common rotation is $4a-3+2\sqrt2-5r=0$. Sorting the rotated components by quadrant gives the two sums in (10),

$$
 (4-z)c-3\cos(5\pi/16)-2s>0,
$$

$$
 (4-z)s+2\bigl(\cos(3\pi/16)-\cos(5\pi/16)\bigr)-2c<0 .
$$

The half-angle bounds $c>0.9$, $s<0.2$, $1/2<\cos(5\pi/16)<0.6$ and $\cos(3\pi/16)<0.9$ suffice. The area ratio is less than $(2480/2479)^2<1.00081$. Direct similarities would require at least $626/624>1.0032$ for **any** nonrectangular convex prototile. This separates the two placement rules at count 25, without claiming minimality.

![A square containing four gold quadrilaterals and twenty-one blue quadrilaterals. Pale rectangles fill the remaining space.](twenty-five.svg)

*Figure 1.* The dashed segments trace the chord polygon. Each chord and its two right triangles make one target. Gold marks the four chords shortened to $a$ and blue the twenty-one unit chords. The change in length is less than $0.04\%$. The inside and outside grids differ by a rotation through $45^\circ$.

[Next section. Two scales or two areas](03-two-scales.md)
