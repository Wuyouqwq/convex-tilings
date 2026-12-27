# A common direction in box dissections

Let $B=\prod_{j=1}^d[0,L_j]$, $d\ge2$. A finite tiling consists of full-dimensional compact convex sets with disjoint interiors whose union is $B$. Take one actual tile as prototype $P$ and write the others as $b_i+r_iU_iP$, with $r_i>0$ and $U_i$ orthogonal. Suppose the $U_i$ fix a common **oriented** vector $v$ with no zero coordinate. Coordinate reflections let us assume $v_j>0$.

Let $\gamma$ count the tiles containing the corner minimizing $v\cdot x$, now the origin. Put $m_\lambda=\#\{j:v_j=\lambda\}$, $m=\max_\lambda m_\lambda$ and $D=\prod_\lambda m_\lambda!$.

**Theorem.** We have $\gamma\mid D$. Further, $\gamma=1$ exactly when all tiles are axis-parallel boxes. In the congruent case $\gamma$ also divides the number of tiles.

**Prime threshold.** For a cube tiled by a prime number $p$ of congruent pieces fixing this direction, all tilings consist of equal parallel slabs exactly when $p>m$. A rectangular box has the same threshold for the choice $v_j=1/L_j$. In particular, in dimension three any fixed direction with three nonzero components suffices for primes at least five. This leaves arbitrary relative rotations outside the theorem.

## The corner group

Every tile is a polytope. For each pair take a separating hyperplane. Intersect the frame with the closed half-spaces chosen on a given tile's side. The interior of this intersection misses every other tile, and taking the closure gives exactly the tile.

Order the $v_j$ increasingly, allowing ties. A single tile $P$ contains $(\epsilon,\epsilon^2,\ldots,\epsilon^d)$ along a sequence tending to zero. It contains zero. Changing the prototype to this tile preserves the common direction. The minimum of $v\cdot x$ on a copy $b+rUP$ occurs uniquely at $b$, so every other tile at zero has $b=0$.

For such a copy the images of the displayed sequence under $U$ are nonnegative. Divide by $\epsilon$ and pass to the limit. The first column $c$ is nonnegative and

$$
v_1=c\cdot v\ \ge v_1\sum_j c_j\ \ge v_1\|c\|=v_1.
$$

It is a coordinate vector in the same weight class. The corresponding row vanishes on all remaining columns. Remove that row and column, divide by $\epsilon^2$ and repeat. Thus these corner maps permute coordinates within equal-weight classes. The tangent cones of the corner tiles partition the positive orthant up to common boundaries. Count the images of a generic positive point under all $D$ such permutations, with multiplicity, avoiding all cone boundaries. Each cone receives the same number by group translation. This proves $\gamma\mid D$.

## Completing the coordinate sections

Assume now $\gamma=1$. Then $P$ contains a neighborhood of zero in the orthant. Put $a_j=\max_{x\in P}x_j$, $A=\prod[0,a_j]$, $E_I=\operatorname{span}\{e_j:j\in I\}$ and $s(I)=\sum_{j\in I}v_j^2$. We show

$$
P\cap E_I=A\cap E_I
$$

by induction in increasing **weight** $s(I)$, treating ties together. The empty case starts the induction.

Fix $I$ of size $k$. Consider any copy $Q=b+rUP$ meeting $E_I$ in dimension $k$. With $\Pi$ denoting orthogonal projection, set

$$
W=U^TE_I,\qquad w=-U^T\Pi_{E_{I^c}}v=-\Pi_{W^\perp}v.
$$

The preimage of the contact is the exposed face of $P$ maximizing $w\cdot x$, with direction space $W$. For $w=0$ this means all of $P$. Let $J_+,J_-$ index the positive and negative entries of $w$.

If $J_+$ is nonempty, $h=\|w\|^2=s(I^c)>0$ and

$$
h=-v\cdot w<\sum_{j\in J_-}v_j|w_j|\le\sqrt{s(J_-)h}.
$$

Hence $s(J_-)>h$ and $s(J_+)<s(I)$. By induction $P$ contains the vertex of $A$ with precisely the $J_+$ coordinates at their upper endpoints. Thus the maximum on $A$ is attained on $P$. Throughout the exposed face the $J_-$ coordinates vanish, so $E_{J_-}\subset W^\perp$. This implies $s(J_-)\le h$, a contradiction.

Consequently $w\le0$, the face contains zero and $b\in E_I$. Every row of $U$ indexed outside $I$ is nonnegative since $P$ contains an orthant neighborhood at zero. These orthogonal rows have disjoint nonempty supports. All coordinates in their supports vanish on the contact preimage, whose dimension is $k$. There are $d-k$ rows and at most $d-k$ available coordinates, so each row is a coordinate vector. The remaining coordinates constitute a set $J$ with $UE_J=E_I$ and $U\Pi_{E_J}v=\Pi_{E_I}v$. In particular $s(J)=s(I)$, and the contact is a similar image of $P\cap E_J$.

These full-dimensional contacts tile $B\cap E_I$. Lower-dimensional contacts cannot cover an open set. For disjointness, each relative interior point $x$ of $P\cap E_J$ has a small neighborhood in the section extending into a small positive orthant in the remaining coordinates. This follows by convexly combining the orthant neighborhood of zero with a section neighborhood of $(1+\eta)x$ for small $\eta>0$. The coordinate rows just proved send this extension into the frame. Overlapping relative interiors would therefore give overlapping tile interiors.

For $k=1$ write the section of $P$ as $[0,ce_j]$. If $c<L_j$, the next interval begins there. Its map has all but one row coordinate vectors, and fixing positive $v$ makes the last row a positive coordinate vector too. This next tile contains an orthant neighborhood at $ce_j$. If $P$ extended to any point with coordinate $j$ greater than $c$, it would extend to such an interior point. The segment to that point from $ce_j$ would enter the next tile's interior. Hence $c=a_j$.

For $k\ge2$, all proper coordinate sections of each $P\cap E_J$ at this weight are already full. A noncoordinate facet normal $n$ must therefore have every coordinate in $J$ strictly positive. Otherwise its positive support is a proper subset, the bounding-box maximum is attained there, and the exposed face of the box has dimension at most $k-2$.

On a section define the signed sum over its facets, with intrinsic unit normals,

$$
H=\sum_F |F|\operatorname{sgn}(v\cdot n_F).
$$

The balance $\sum_F|F|n_F=0$ on a prototype section gives

$$
H=\sum_{F\ \mathrm{noncoordinate}}|F|\left(1-\sum_{j\in J}n_{F,j}\right)\le0,
$$

strictly if any such facet exists. On the actual contact the sum is multiplied by $r^{k-1}$ since $U$ fixes $v$. Interior facets cancel after subdivision and opposite frame faces balance. Thus every sum is zero. In particular $P\cap E_I$ is a coordinate box, with the required extents by the axis sections. This completes the induction.

We have $P=A$. Every other tile is consequently an orthogonal box. Follow any facet normal across a positive-area contact to the neighbor's opposite facet. Height strictly increases and finitely many tiles are available, so the chain reaches a frame face. All normals are coordinate directions. Conversely only one axis-parallel box can contain the origin.

## Divisibility in the congruent case

Push volume on $P$ forward by $t(x)=v\cdot x$ to a measure $f$. Use $T_c$ for translation on the line and $\partial$ for distributional differentiation. With $\tau_i=v\cdot b_i$ the projected tiling identity becomes

$$
\left(\sum_i T_{\tau_i}\right)F=H,\qquad
F=\left(\prod_jv_j\right)\partial^df,\qquad
H=\prod_j(1-T_{v_jL_j})\delta_0.
$$

Indeed the frame projection is the convolution of the interval densities $1/v_j$ on $[0,v_jL_j]$.

The distribution $F$ is a finite sum of point masses and their derivatives. On any face where $t$ is nonconstant take a tangent vector $u$ with $v\cdot u=1$. Integration by parts expresses one derivative of its projected volume as a linear combination of projected facet volumes. A face where $t$ is constant already contributes a point mass. Iteration proves the assertion. A positive-order derivative could not survive since its leftmost occurrence would persist on the left of the identity, multiplied by $\gamma$, whereas $H$ has none. Reading mass coefficients from left to right now shows they are rational, starting with $1/\gamma$ at zero.

The finite set of exponents generates a finitely generated torsion-free additive subgroup of $\mathbb R$, so the identity is a Laurent polynomial product over $\mathbb Q$. Separate the rational contents from the primitive integer parts. Gauss's lemma and the lowest coefficient one of $H$ show that the primitive parts multiply to $\pm H$. Their lowest coefficients under the real ordering must each have absolute value one. The content of $\sum_i T_{\tau_i}$ is therefore its lowest coefficient $\gamma$. It divides the sum of its coefficients, the number of tiles.

## Sharpness and slabs

For prime $p>m$ the two divisibilities imply $\gamma=1$. Each axis-parallel box map fixing $v$ only permutes equal weights. In the rectangular case $v_j=1/L_j$ this permits normalization to a cube while preserving congruence. For any tile side $s$ in the unit cube the integral of $\exp(2\pi\mathrm i\sum_j x_j/s)$ is zero on each tile, hence on the cube. Separation of variables gives $1/s\in\mathbb Z$. The reciprocal side lengths multiply to $p$, so precisely one is $p$ and the rest are one. Slabs normal to distinct axes would overlap.

Conversely choose $p\le m$ coordinates of the same weight in the cube. Partition by which of these coordinates attains the maximum, including ties on common boundaries. The $p$ full-dimensional convex pieces are cyclically congruent, have oblique facets and preserve $v$. For the prescribed rectangular direction those coordinates also have equal frame lengths, giving the same construction.
