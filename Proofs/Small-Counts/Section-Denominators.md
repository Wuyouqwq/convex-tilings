# Section denominators and the sum of the placement matrices

**You Wu**

[Small counts](README.md) · [Real sections](Real-Sections.md) · [Orthogonal tiles](Orthogonal.md) · [Seven nonorthogonal copies](Seven-Frontier.md)

Fix a tile in a dissection of the unit square. On a horizontal or vertical line missing its vertices, add the lengths of **all** intervals cut out of the tile. Write $D$ for the least common denominator of these totals in both directions. We shall prove its existence using the coordinates of the given dissection. An individual component, edge or vertex coordinate can have quite different arithmetic.

**Theorem.** Suppose $n$ tiles in the unit square dissection are congruent finite orthogonal regions. Use one actual tile as prototype and write the placements as $x\mapsto B_i x+t_i$, with the identity among them. The matrices $B_i$ are signed permutations. Put

$$
V=\sum_{i=1}^n B_i .
$$

Call the placements **mixed** if some interchange the two coordinate axes and some preserve them as unoriented lines. Write $s$ for the smaller of the two counts.

* For odd $n$, $D$ is odd.
* For a mixed odd prime count $p$, we have $p\mid\det V$, $p^2\nmid\det V$ and $p^2\nmid D$. Every entry of $V$ is nonzero. Three mixed copies are impossible.
* For five or seven mixed copies the exact determinant magnitude and the following divisibilities hold.

| Copies | Minority count $s$ | $\lvert\det V\rvert$ | Bound on $D$ |
|---|---|---|---|
| $5$ | $1,2$ | $5$ | $D\mid5$ |
| $7$ | $1$ | $7$ | $D\mid35$ |
| $7$ | $2$ | $7$ | $D\mid21$ |
| $7$ | $3$ | $7$ | $D\mid7$ |

When $s=2$ in this table the two minority matrices coincide. At seven with $s=2$, the extra factor $3\mid D$ forces $\left|\sum_i\det B_i\right|=1$.

Here a finite orthogonal region is a finite union of nondegenerate closed axis-parallel rectangles. The interiors of the copies are disjoint. Even if arbitrary isometries are allowed initially, the directions align with the frame. A generic polygonal path between interior points avoids all vertices and crosses edges transversely. At each crossing the adjacent tiles share a segment of positive length and hence their two line directions agree. Starting at a wall propagates the frame axes to every tile. This argument allows disconnected tiles.

The arithmetic proof also works for [signed projections](#modular-normal-weights) of nonorthogonal dissections. The later [strip results](#equal-end-sections) require actual tiles. For a short proof of oddness alone and its application to five polygonal disks see [Real sections](Real-Sections.md).

Further consequences include [the product theorem with one interval projection](#equal-end-sections), [strip criteria from spanning or symmetry](#spanning-tiles-and-symmetric-tiles), [the rectangle and centroid tests](#integer-rectangles-and-first-moments), and [area bounds](#what-a-small-denominator-forces) sharpened by [sampling](#sampling-ordinary-sections).

## The direction matrix at one

We use a finite, compactly supported, integer-valued orthogonal step function $f$. It is constant on the open cells cut out by finitely many horizontal and vertical lines. Values on the lines themselves are immaterial. Assume

$$
\sum_{i=1}^n f\bigl(B_i^{-1}(x-t_i)\bigr)
=\mathbf1_{[0,1]^2}(x)
\quad\text{almost everywhere}. \tag{1}
$$

Total sections now mean integrals of $f$ along ordinary lines. Negative coefficients are allowed. Until the section on [real weights](#real-weights-and-four-oriented-normals), $n$ is odd.

Replacing the prototype by the $j$th image right-multiplies all matrices by $B_j^{-1}$ and adjusts the translations. This preserves $D$ and $|\det V|$. Choose a majority image, so the identity occurs and the number of axis interchanges is $s$. For a signed permutation $B$ let $\chi(B)$ be $+1$ on diagonal matrices and $-1$ on interchanges. Write $\sigma(B)$ for the product of its two nonzero entries. Thus $\det B=\chi(B)\sigma(B)$. Set

$$
q=n-2s,\qquad
T=\sum_{\chi(B_i)=1}\sigma(B_i),\qquad
U=\sum_{\chi(B_i)=-1}\sigma(B_i).
$$

On the actual group $H=\langle B_1,\ldots,B_n\rangle\le D_4$ define the integer matrix $M_0$ by

$$
(M_0 u)(g)=\sum_i u(gB_i),\qquad \Delta_0=\det M_0.
$$

**Lemma.** The integer $\Delta_0$ is odd. For mixed placements,

$$
\Delta_0=
\begin{cases}
nq & |H|=2,\\
nq\det V & |H|=4,\\
nq(T^2-U^2)(\det V)^2 & |H|=8 .
\end{cases} \tag{2}
$$

On the full group, the functions $1,\chi,\sigma,\det$ and the four entry functions $g_{ij}$ are mutually orthogonal for the counting inner product. The first four give eigenvalues $n,q,T+U,T-U$. Each row of $g$ is multiplied on the right by $V$ when we sum the rows of $gB_i$, so the two pairs of entry functions contribute two determinants $\det V$. Modulo two the diagonal terms of $V$ come from copies of the identity and the other terms from copies of the unsigned interchange. Exactly one count is odd, so $\det V$ is odd. The four character sums are odd too. On the full group the operator splits over the left cosets of $H$ into copies of $M_0$. This proves oddness even without mixing.

In a mixed group of order two, $1,\chi$ already form a basis. In order four the kernel of $\chi$ is $\{I,-I\}$. Indeed it has order two, and conjugation by an interchange swaps the two diagonal signs. Thus $H=\{I,-I,J,-J\}$ for an interchange $J$. The functions $1,\chi,g_{11},g_{12}$ form a basis, giving the middle line of (2). $\square$

## Keeping the real coordinates

Let $\Gamma\subset\mathbb R$ be generated additively by $1$, all the coordinate levels of $f$ and all coordinates of the translations. This is a finitely generated free abelian group. In any integral basis the coordinates of $1$ have some positive greatest common divisor $N$. Dividing the coordinate vector by $N$ gives a primitive vector, which extends to a basis. We may therefore write

$$
\Gamma=\mathbb Z\gamma_0\oplus\cdots\oplus\mathbb Z\gamma_r,
\qquad \gamma_0=1/N.
$$

For $a=\sum a_j\gamma_j$ and $b=\sum b_j\gamma_j$ put

$$
Z^{(a,b)}=\prod_{j=0}^r X_j^{a_j}Y_j^{b_j},\qquad X=X_0,\quad Y=Y_0.
$$

Work in the integral Laurent polynomial ring in **all** these variables. A matrix acts by $gZ^v=Z^{gv}$. Evaluation at $\mathbf1$ sends every variable to one. In contrast, setting $X=1$ alone preserves all variables other than $X_0$.

At each corner $(a,b)$ form the four-quadrant difference $c_{a,b}=f_{\rm NE}-f_{\rm NW}-f_{\rm SE}+f_{\rm SW}$ and put $J_f=\sum c_{a,b}Z^{(a,b)}$. At an ordinary point the sum of the differences strictly to its southwest recovers $f$. A sign reversal on either axis negates the difference, and exchanging the axes leaves it unchanged. Consequently (1) gives

$$
\sum_i \sigma(B_i)Z^{t_i} B_i J_f
=(1-X^N)(1-Y^N). \tag{3}
$$

Apply every $g\in H$ to (3), with unknowns $(hJ_f)_{h\in H}$. The matrix entry in row $g$ and column $h$ is

$$
\sum_{i:\,gB_i=h}\sigma(B_i)Z^{gt_i}.
$$

At $\mathbf1$ this matrix is conjugate to $M_0$ by the diagonal matrix with entries $\sigma(g)$, since $\sigma(g)\sigma(h)=\sigma(B_i)$ in each summand.

Set $X=1$ alone. Every right side vanishes, including the rows in which the two axes were exchanged. The specialized determinant is still nonzero, since its value with all remaining variables set to one is $\Delta_0\ne0$. Multiplication by the adjugate in the remaining Laurent polynomial domain forces every specialized unknown to vanish. In particular $(1-X)\mid J_f$. Setting $Y=1$ gives the other factor. They are relatively prime, so

$$
J_f=CP,\qquad C=(1-X)(1-Y)
$$

with $P$ an integral Laurent polynomial. A term $c Z^v$ in $P$ contributes $c$ times the indicator of the square of side $1/N$ with lower left corner $v$, because its corner difference is $c Z^v C$. Recovery by southwest sums proves this signed representation of $f$. The square positions can be irrational and the squares can overlap. Integration gives

$$
P(\mathbf1)=N^2/n. \tag{4}
$$

For a signed permutation $B$ we have $BC=\sigma(B)Z^{r_B}C$, where each output coordinate of $r_B$ is $-1/N$ if its sign is negative and zero otherwise. Substituting in (3) and cancelling $C$ gives

$$
\sum_i Z^{u_i} B_i P=F,\qquad
u_i=t_i+r_{B_i},\qquad F=S_N(X)S_N(Y),\qquad
S_N(z)=1+z+\cdots+z^{N-1}. \tag{5}
$$

The two signs have cancelled. The new exponents still encode the original placements.

## Pairing the two axis factors

Apply $H$ to (5). For the column $(hP)_{h\in H}$ the matrix and determinant are

$$
M_{g,h}=\sum_{i:\,gB_i=h} Z^{gu_i},\qquad
\Delta=\det M,\qquad \Delta(\mathbf1)=\Delta_0.
$$

Every right side is a monomial times $F$, since $S_N(z^{-1})=z^{1-N}S_N(z)$. The adjugate gives $F\mid\Delta P$. For any $k\in H$ we have $kM_{g,h}=M_{kg,kh}$, so $k\Delta=\Delta$ by the simultaneous row and column permutation.

Take the monic greatest common divisors

$$
G_X=\gcd(S_N(X),\Delta),\qquad
G_Y=\gcd(S_N(Y),\Delta).
$$

They can be chosen in $\mathbb Z[X]$ and $\mathbb Z[Y]$ respectively. Indeed the monic irreducible factors of either geometric sum remain prime upon adjoining independent variables and their inverses, and neither sum has a monomial factor. Unique factorization gives

$$
G_XG_Y\mid\Delta,\qquad
\frac{S_N(X)}{G_X}\,\frac{S_N(Y)}{G_Y}\mid P . \tag{6}
$$

Put $\delta_X=|G_X(1)|$, $\delta_Y=|G_Y(1)|$. Both divide $N$. Evaluating (6) at $\mathbf1$ and using (4) yields

$$
n\mid \delta_X\delta_Y\mid |\Delta_0|. \tag{7}
$$

For the first divisibility, $(N/\delta_X)(N/\delta_Y)$ divides $N^2/n$. In particular both $\delta_X,\delta_Y$ are odd.

To get **actual horizontal lengths**, set every $X_j=1$ in the second divisibility of (6). Each coefficient left in $P$ is the sum of the weights of squares starting at a particular real height $b$. It is divisible by $N/\delta_X$. On a generic line at height $y$ sum these coefficients over $y-1/N<b<y$ and divide by $N$. The result is precisely the integral of $f$ along that line, hence belongs to $\delta_X^{-1}\mathbb Z$. If an ordinary line for $f$ happens to be exceptional for the signed squares, move it slightly within the same interval of constancy. Similarly every vertical integral belongs to $\delta_Y^{-1}\mathbb Z$. This proves oddness of the least common denominator $D$.

If an element of $H$ interchanges axes, invariance of $\Delta$ takes $G_X$ to $G_Y$ up to a Laurent unit, since inversion changes a geometric sum by a unit. Thus $\delta_X=\delta_Y=\delta$ and

$$
\boxed{D\mid\delta,\qquad n\mid\delta^2\mid |\Delta_0|.} \tag{8}
$$

The factor $\delta$ is auxiliary. In particular (8) does not by itself give $n\mid D^2$.

## Prime counts and nonzero entries

Assume mixing and $n=p$ an odd prime. Every nontrivial sign character of the actual group $H$ takes both signs on the list of placements. The identity gives a positive term and the matrices generate $H$. Each such sum is therefore a nonzero integer of absolute value less than $p$.

Equation (8) forces $p\mid\delta$ and $p^2\mid\Delta_0$. By (2), the two-element group consisting of the identity and a diagonal reflection is impossible. The other two lines force $p\mid\det V$. Write

$$
V=\begin{pmatrix}x&z\\ w&y\end{pmatrix},\qquad l=p-s.
$$

We have $|x|,|y|\le l$ and $|z|,|w|\le s$, so

$$
0<|\det V|\le l^2+s^2<p^2 .
$$

Hence the exponent of $p$ in $\det V$ is one. Its exponent in $\Delta_0$ is two or three. It follows from (8) that $p$ occurs exactly once in $\delta$ and at most once in $D$.

The entries $x,y$ have the parity of $l$, and $z,w$ have the parity of $s$. One pair is odd, with both entries strictly smaller in magnitude than $p$. Since $xy\equiv zw\pmod p$, the other pair also has both entries nonzero modulo $p$. This excludes any multiset of matrices that sums to zero with all the remaining matrices belonging to just one axis class. For instance, the four rotations by successive quarter-turns already sum to zero.

The same divisibility argument works at a prime $r\mid n$ for mixed odd composite counts when all factors in (2) other than $n$ are prime to $r$. In that case

$$
v_r(n)\le 2v_r(\delta)\le v_r(n)
$$

forces $v_r(n)$ even. This explains the difference between a prime count and a count such as nine.

## Five and seven copies

The following calculation uses only sums of signs. Among the $l=n-s$ diagonal matrices the multiplicity of $\operatorname{diag}(\epsilon,\eta)$ is

$$
\frac{l+\epsilon x+\eta y+\epsilon\eta T}{4},\qquad
\epsilon,\eta\in\{1,-1\}. \tag{9}
$$

This follows by summing the four indicators for the sign pairs, or expanding $(1+\epsilon B_{11})(1+\eta B_{22})/4$ on that class. Thus $T$ runs from $-l+|x+y|$ to $l-|x-y|$ in steps of four. The same formula with $(s,z,w,U)$ treats the interchanges.

For a group of $j$ matrices each of the two nonzero entry sums has magnitude in $\{j,j-2,\ldots\}$ down to zero or one. Omitting zeros, the possible absolute products are

| $j$ | Absolute products |
|---|---|
| $1$ | $1$ |
| $2$ | $4$ |
| $3$ | $1,3,9$ |
| $4$ | $4,8,16$ |
| $5$ | $1,3,5,9,15,25$ |
| $6$ | $4,8,12,16,24,36$ |

Choose a product from the $l$ row and one from the $s$ row. Keep equal signs if the difference is divisible by $n$ and opposite signs if the sum is divisible by $n$. If both products have maximum magnitude and equal signs, each class is constant. The diagonal class is the identity and the interchange is a reflection, an excluded two-element group. Applying (9) leaves exactly these arithmetic possibilities.

| $n$ | $s$ | $(\lvert xy\rvert,\lvert zw\rvert)$ | Product signs | $(\lvert T\rvert,\lvert U\rvert)$ |
|---|---|---|---|---|
| $5$ | $1$ | $(4,1)$ | opposite | $(0,1),(4,1)$ |
| $5$ | $2$ | $(1,4)$ | opposite | $(1,2),(3,2)$ |
| $7$ | $1$ | $(8,1)$ | equal | $(0,1),(4,1)$ |
| $7$ | $2$ | $(3,4)$ | opposite | $(1,2),(3,2)$ |
| $7$ | $3$ | $(4,3)$ | opposite | $(0,1),(4,1)$ |
| $7$ | $3$ | $(8,1)$ | equal | $(2,1),(2,3)$ |

For example, at $(n,s)=(7,2)$ the interchange product has magnitude four. The diagonal product can be $25$ with equal signs, already excluded, or $3$ with opposite signs. In the latter case the two diagonal entry sums have magnitudes one and three. If their product is positive then $T=-1,3$, and negating one coordinate negates $T$. Both interchange matrices are identical.

Every line gives $|\det V|=n$. In a mixed group of order four the diagonal elements can only be $\pm I$, and the interchanges are an opposite pair. Equivalently, with the identity present and order two excluded, this case requires and follows from $|T|=l$, $|U|=s$. It occurs only at five, in the last choice of each of its two lines. For these two choices $|\Delta_0|=n^2q$ with $q=3$ or $1$. For the remaining cases $|\Delta_0|=n^3|q(T^2-U^2)|$ and the extra factors are as follows.

| $n$ | $s$ | $q(T^2-U^2)$ | Possible $\delta$ by (8) |
|---|---|---|---|
| $5$ | $1,2$ | $-3$ | $5$ |
| $7$ | $1$ | $-5,75$ | $7,35$ |
| $7$ | $2$ | $-9,15$ | $7,21$ |
| $7$ | $3$ | $-1,15,3,-5$ | $7$ |

An extra prime must occur at least twice in the third column to occur once in $\delta$. This proves all the stated denominator bounds, including both five-copy counts. The table gives necessary conditions only.

For either prime at $s=2$ we have $|zw|=4$, so both minority matrices agree in both signs. If $n=7$, $s=2$ and $3\mid D$, only the choice $q(T^2-U^2)=-9$ remains. Formula (9) then gives

$$
T=-\operatorname{sgn}(xy),\qquad U=2\operatorname{sgn}(zw)=-2\operatorname{sgn}(xy).
$$

Consequently $\left|\sum_i\det B_i\right|=|T-U|=1$. Both the absolute determinant sum and equality of two minority matrices are unchanged when the prototype is reselected.

## Modular normal weights

For mixed prime counts the reduction of $V$ modulo $p$ has rank one and no zero entries. Neither the left nor the right null line can be a coordinate axis. Neither can be a diagonal. For example, if $\ell=(1,\pm1)$ lies in the left kernel, each coordinate of each $\ell B_i$ is a sign. A sum of $p$ signs divisible by $p$ has all signs alike. The identity placement then forces every $\ell B_i=\ell$. The stabilizer of this row consists of just the identity and one diagonal reflection, which we have excluded. Apply the same argument to the transposes for the right kernel.

This already excludes $p=3$, since the only nonzero ratios are $1,-1$. At five and seven one may normalize a nonzero row of the left kernel to

$$
\ell=(1,2)
$$

by an overall nonzero scalar and a signed permutation of the axes. Indeed the possible slopes are $\pm2$ at five and $\pm2,\pm3$ at seven, with $3^{-1}=-2$ modulo seven. The four oriented axial normals receive the distinct weights $\pm1,\pm2$ in the relevant field.

Here is why the calculation applies to projected drawings as well. Take a planar subdivision of a square into polygonal disks and choose projected directions for the elementary segments. Assume reversal negates the assigned vector, all segments of a genuine edge agree when read in one direction, and corresponding oriented edges are carried by signed permutations $B_i$ of the same determinant $\epsilon_i$ as the actual placements. The projected directions may be axial units or zero. On the four walls the directions must be nonzero and turn consistently by a quarter-turn, either way. Use any real lengths satisfying the subdivision equations, equality of corresponding genuine lengths and unit wall totals. The lengths may have either sign.

For a prototype traversed counterclockwise in the physical drawing let $v$ be the sum of its projected steps. The other counterclockwise walks have sums $\epsilon_i B_i v$ because a reflection reverses the order. Internal steps cancel and the projected boundary closes. Consequently

$$
\left(\sum_i\epsilon_i B_i\right)v=0 .
$$

For odd $n$ the coefficient matrix modulo two is an axis permutation, hence $v=0$. All faces close. Every circuit in the subdivision is a sum of oriented face boundaries, so integrating steps from a fixed vertex gives consistent projected coordinates. The resulting tile walks agree up to their matrices and translations, allowing reversal and subdivision of a straight segment.

Take the winding number of the projected prototype walk off its edges, multiplied by the orientation sign of the projected square. This is a compactly supported integer orthogonal step function. Under a reflection the two signs from the isometry and reversed traversal cancel. Winding numbers add on chains, so summing the resulting images cancels the interior seams and leaves the indicator of the square. This proves (1) after translating the square. The argument allows self-intersection, backtracking and zero steps, and even irrational lengths. Thus $D$ measures **signed integrals of the projected winding function** in this application. No assertion about denominators of the original oblique edges follows.

Turn each projected tangent of a counterclockwise tile boundary clockwise by $90^\circ$ to form a normal $z$. For the corresponding edges the normals are $B_i z$, since a reflection reverses the reading order as well. Give the edge weight $\ell B_i z$. These weights sum to $\ell Vz=0$ across a prototype edge type. Along an internal seam they are opposite. Use a variable for each elementary segment and one common variable for each genuine prototype edge. Include a subdivision equation even for an uncut edge, in which case this equates its segment variable with its parent length. For a wall equation written as the sum of the segments minus one, use the wall weight. For a subdivision equation written as parent length minus the sum of the segments, use the parent weight. In the weighted sum, internal segment coefficients cancel between the two incident sides and boundary ones cancel against the wall. The remaining coefficients of the genuine lengths vanish by the sum over each type. Opposite walls cancel the constants. One can introduce partial sums to split a long equation into shorter ones by using the same weight throughout, negating the weight whenever an equation is reversed.

Every row corresponding to a nonzero direction has nonzero weight. If the projection has collapsed some directions, the resulting relation can have zero coefficients there. In particular, equality of weights up to sign detects the projected axis only among the nonzero directions. For example, sum over all prototype edges of physical length one in a unit square tiled by polygonal disks. Each such edge lying on the boundary fills a wall. If all the interior ones are matched whole, their contributions cancel in pairs, so the entire-wall weights must sum to zero. Three walls or two adjacent walls cannot do this. See [the seven-copy projection](Seven-Frontier.md#3-projections-integer-lengths-and-weights-modulo-seven) for the construction of compatible directions and the hypotheses on the marked angles.

### The handedness table

Axis interchange and reversal of handedness give two ways of grouping the same matrices. To translate between the calculations, identify the plane with $\mathbb C$ and write

$$
B_i z=u_i z\quad(\det B_i=1),\qquad
B_i z=v_i\bar z\quad(\det B_i=-1).
$$

Here $u_i,v_i$ are Gaussian units. The determinant of $z\mapsto az+b\bar z$ is $|a|^2-|b|^2$, as follows by taking the images of $1,\mathrm i$. Hence

$$
\det V=\left|\sum_{+}u_i\right|^2-\left|\sum_{-}v_i\right|^2.
$$

For $j$ summands the squared norm has the form $a^2+b^2$ with $|a|+|b|\le j$ and $|a|+|b|\equiv j\pmod2$. At seven, all seven in one class would require a sum of squared norm seven, impossible since a sum of two squares cannot be $3$ modulo four. For two nonempty classes, list the squared norms in order of decreasing class size, keeping absolute difference seven.

| Class sizes | Squared norms |
|---|---|
| $6,1$ | $(8,1)$ |
| $5,2$ | $(9,2)$ |
| $4,3$ | $(8,1),(2,9)$ |

For the last row the smaller class has squared norm $1,5$ or $9$, and four units can give $0,2,4,8,10,16$. The pair $(16,9)$ would require both classes constant. The identity then fixes the direct unit as $1$, so mixing leaves just a diagonal reflection for the reflected class, impossible. In the first two rows the smaller norms are $1$ and $0,2,4$ respectively, giving the displayed choices directly. The table is invariant under a common unit rotation within either class.

## Real weights and four oriented normals

There is a separate bound valid for **real** coefficients of $f$, even at an even count when the determinant below is nonzero. Let $s$ count the interchanges and $q=n-2s$. Then

$$
nq\det V\ne0\quad\Longrightarrow\quad D\mid |nq\det V|. \tag{10}
$$

We first record a fact about finite Laurent systems. If $A$ is a square integral Laurent matrix, $\det A(\mathbf1)\ne0$, and $AJ=R$ with $J$ a real Laurent column and $R$ integral, then all coefficients of $J$ are rational and their least common denominator divides $|\det A(\mathbf1)|$. In fact with $d=\det A$, the adjugate gives $dJ$ integral. Expand the finitely many coefficients of $J$ in a rational basis of their span together with $1$, taking $1$ as first basis element. In every other component multiplication by the nonzero $d$ gives zero, so these components vanish. For the denominator let $c>0$ be the gcd of the coefficients of $d$. If $m>1$ is the least common denominator of $cJ$, take a prime $r\mid m$. Then

$$
(d/c)(mcJ)=m(dJ)
$$

vanishes modulo $r$ while the first factor and some component of the second are nonzero modulo $r$. This contradicts the domain property. Thus the common denominator divides $c$, which divides $|d(\mathbf1)|$. This retains all prime powers.

For each $e\in\{\pm e_1,\pm e_2\}$ let $L_e(a)$ be the section integral on $e\cdot x=a$. Encode its jumps as

$$
J_e=\sum_a \bigl(L_e(a+)-L_e(a-)\bigr)X^a ,
$$

using one set of Laurent variables for an integral basis of the group of levels and shifts. On taking sections and then jumps in (1) we obtain

$$
\sum_i X^{e\cdot t_i}J_{B_i^{\mathsf T}e}=R_e .
$$

The two jumps of the square have coefficients $1,-1$. Both normal signs are included, so no additional sign enters when a level is reversed. At $\mathbf1$ the four-row matrix acts on functions of $e$ by summing over $B_i^{\mathsf T}e$. The constant function and the function distinguishing the two unoriented axes give eigenvalues $n,q$. Linear functions $e\mapsto e^{\mathsf T}v$ contribute the block $V$. The determinant is $nq\det V$. Jumps are differences of adjacent ordinary lengths, and ordinary lengths are sums of jumps starting outside the support. Their least common denominators coincide, proving (10).

For mixed odd counts with integer weights, both (8) and (10) apply. In particular

$$
D\mid\gcd\left(|nq\det V|,\ \prod_{r\ \mathrm{prime}}r^{\lfloor v_r(\Delta_0)/2\rfloor}\right). \tag{11}
$$

The argument with four normals alone supplies no factor $p\mid\det V$ at a prime count. That step used the two-dimensional area in (4).

## Equal end sections

We turn to genuine tilings. A **regular closed** set is the closure of its interior. In this section the frame may be any rectangle, the number of copies is odd and every placement preserves each coordinate axis as a line direction. Normalize the frame to $[0,1]^2$ by scaling the axes separately. This preserves congruence because diagonal sign matrices commute with the scaling.

We may assume the nonempty bounded regular closed prototile $P$ is a finite union of closed rectangles. In fact this follows from [shape recovery by translations](../Extensions/Fixed-Axes.md#1-recovering-the-shape-from-the-placements). Its matrix at one is $M_0$ above, invertible for every odd list of signed permutations. The same reduction therefore applies to mixed placements in a square. Shape recovery first works off a finite union of closed sets of empty interior and then uses regular closedness. It needs no boundary measure assumption on the initial tile.

**One-band lemma.** Suppose every tile in a rectangular frame has the same horizontal bounding interval. Then after translation the prototype is $[0,w]\times E$, where $w$ is the width of the frame and $E$ is a finite union of nondegenerate closed intervals.

Scale the frame height to one and put the prototype box at $[0,w]\times[0,h]$. For an ordinary $x$ for both readings define the actual section indicators

$$
F_x(y)=\mathbf1_P(x,y),\qquad G_x(y)=\mathbf1_P(w-x,y),\qquad
(RF)(y)=F(h-y).
$$

Ignore the finitely many interval endpoints in these one-dimensional equalities. Group the copies according to the signs $(+,+),(-,+),(+,-),(-,-)$, in that order. Use $A,B,C,L$ for the sums in each group of the translation operators $T_v F(y)=F(y-v)$, with $v$ the lower endpoint of the tile box. Write $a,b,c,l$ for the four counts. Coverage at $x$ and $w-x$ gives

$$
\begin{aligned}
AF_x+BG_x+CRF_x+LRG_x&=\mathbf1_{(0,1)},\\
BF_x+AG_x+LRF_x+CRG_x&=\mathbf1_{(0,1)} .
\end{aligned}
$$

For any two finite translation sums $S,T$, if $SU+TRU=0$, reading this equation at $1-y$ gives $T^*U+S^*RU=0$, where star replaces every shift $v$ by $1-h-v$. Elimination gives

$$
(SS^*-TT^*)U=0 .
$$

A nonzero finite sum of translations is injective on compactly supported step functions up to equality almost everywhere. The least surviving shift acting on the first nonzero interval gives a nonzero contribution on a short initial interval before any other shift contributes.

Subtract the two coverage equations and apply this observation with $U=F_x-G_x$, $S=A-B$ and $T=C-L$. The coefficient sum of the eliminating operator is

$$
(a-b)^2-(c-l)^2=(a-b-c+l)(a-b+c-l)\ne0 ,
$$

since both factors are odd. Thus $F_x=G_x$. Now subtract the simplified first equations at any two ordinary levels $x,x'$. Use $U=F_x-F_{x'}$, $S=A+B$, $T=C+L$. The coefficient sum is $(a+b)^2-(c+l)^2\ne0$ by the same parity argument. This proves that every ordinary vertical section agrees almost everywhere with one fixed section $E$.

Each section in question is a finite union of nondegenerate closed intervals, so these equalities hold as sets. Closedness gives $[0,w]\times E\subset P$ by density of ordinary levels. An interior point of $P$ outside this product would give such a point at an ordinary level too. Taking the closure of the interior proves the reverse inclusion. $\square$

**Product theorem.** Suppose just the horizontal projection of $P$ is an interval. If the ordinary vertical totals immediately inside the two ends of this interval are equal, there are positive integers $k,m$ with

$$
\boxed{n=km,\qquad P=[0,1/k]\times E,\qquad |E|=1/m} \tag{12}
$$

after translation. If the vertical projection is also an interval the tiling is the standard $k\times m$ grid.

Indeed let the common end total be $f_0>0$ and the horizontal span $w$. Every ordinary level strictly inside the projection has a positive section, by the finite rectangle description. Say $m$ tiles start at the left wall. Then $mf_0=1$, and the same group again contributes one just before $w$. No other tile can start strictly between zero and $w$, since it would contribute a positive amount there. Thus these tiles fill the first band. If material remains the next group starts at $w$ and has the same size. Repeating gives $w=1/k$, $n=km$. Each band contains an odd number $m$ of tiles with the same horizontal bounding interval. The one-band lemma gives the product, and area gives $|E|=1/m$. If $E$ is an interval, the $m$ equal intervals in each band have forced endpoints $j/m$. $\square$

**Small counts with one interval projection.** Conclusion (12) holds without assuming equal end totals whenever $n$ is an odd prime or $n=9$. In particular it holds for every odd $n\le13$, including the trivial $n=1$.

* For an odd prime the [fixed-axis prime theorem](../Extensions/Fixed-Axes.md#3-the-prime-case-removing-all-transverse-translations) gives an interval of length one in one coordinate times a finite union of intervals in the other. If that other coordinate is horizontal, the assumed interval projection makes the union a single interval of length $1/n$. Both cases have the form (12).
* At nine the [end-section calculation](../Extensions/Fixed-Axes.md#4-nine-tiles-opposite-end-sections-have-equal-volume) proves equality of the end totals before assuming any interval projections. Apply the product theorem on the one axis given here.

The uniform odd bound thirteen is sharp. The [fifteen-tile rectangle](../Extensions/Fixed-Axes.md#6-counterexamples-for-every-other-count) has a $5\times9$ array tiled by copies of an L of three unit squares, using only coordinate reflections and translations. Both projections are intervals yet the tile is not a product. Scaling the two axes separately also yields a square example.

## Spanning tiles and symmetric tiles

Assume the frame is a square. The following two conclusions allow arbitrary isometries of finite orthogonal regions, since alignment was proved at the start.

**Spanning tiles.** For odd $n$, if the interior of the prototype is connected and one tile touches opposite walls, the tiling consists of $n$ equal parallel strips.

Take the spanning tile as prototype, spanning left to right. Each contact contains a positive length segment, by the rectangle description. Choose a point inside each segment away from vertices and square corners. Enter the tile interior normally at both points and join the two small inward steps by a polygonal path in the interior. Removing loops gives a simple left-to-right arc with its open part in the tile interior. An axis-interchanging copy would similarly contain a bottom-to-top arc. Their endpoints alternate on the square boundary, forcing an interior crossing by separation of the square by the first arc. Hence every placement preserves the axes. All horizontal bounding intervals are $[0,1]$, so the one-band lemma gives $P=[0,1]\times E$. Connected interior makes $E$ an interval. Area gives length $1/n$, proving the claim.

Connected interior matters. The three translates by $(0,j/6)$ for $j=0,1,2$ of

$$
[0,1]\times\bigl([0,1/6]\cup[1/2,2/3]\bigr)
$$

span the square and tile it. Oddness matters too. The union of $[0,1]\times[0,1/4]$ and $[1/2,1]\times[1/4,3/4]$, together with its half-turn about the square center, gives a two-tile example with connected interiors.

**Symmetric tiles.** For an odd prime count $p$, suppose both coordinate projections of the prototype are intervals. If the prototype has any nonidentity Euclidean symmetry, the tiling consists of $p$ equal parallel strips.

Place the prototype centroid at the origin. Every symmetry fixes the centroid and permutes the two boundary directions, so its matrix lies in $D_4$. For any symmetry $S$ we may replace any chosen $B_i$ independently by $B_i S$ without changing the physical tiles. If the new list is mixed, it still satisfies $p\mid\det V$. One can reselect a prototype to restore the identity, which changes $\det V$ only by a possible sign.

* **Reflection in a coordinate axis.** For $S=\operatorname{diag}(-1,1)$ we may reverse the first column of each matrix independently. In a mixed list balance its signs separately among the diagonal and the interchanging matrices. The even class now contributes zero to that column, contradicting the nonzero-entry conclusion. The other reflection works on the second column. In the remaining unmixed case symmetry gives equal end totals along the reflected coordinate. Apply (12).
* **Half-turn.** The symmetry $-I$ permits independent negations. Balance signs separately in the four pairs of matrices represented by $I$, $F=\operatorname{diag}(1,-1)$, the unsigned interchange $J$, and the counterclockwise quarter-turn $R$. The resulting sum is $aI+bF+cJ+dR$, where each coefficient is zero or $\pm1$ and exactly one or three are nonzero. Its determinant $a^2-b^2-c^2+d^2$ is $\pm1$. Mixing is impossible, and the half-turn gives equal end totals. A quarter-turn symmetry implies half-turn symmetry.
* **Reflection in a diagonal.** Write the symmetry as $\pm J$. Relabel every tile to make all matrices $D_i=\operatorname{diag}(a_i,b_i)$. Put $A=\sum a_i$, $B=\sum b_i$. For each $i$ in turn switch just that matrix to $D_i(\pm J)$. The resulting mixed list forces

$$
0\equiv (A-a_i)(B-b_i)-a_ib_i=AB-Ab_i-Ba_i\pmod p .
$$

Summing gives $p\mid(p-2)AB$, so $p\mid AB$. Substitution then forces both $A,B$ divisible by $p$. Their odd absolute values are at most $p$, hence both attain $p$. All the $D_i$ coincide. Switching just one now gives, after reselection, exactly the excluded two-element group. A diagonal symmetry is thus impossible even without the projection assumptions.

In each unmixed case we may use an actual tile as prototype so the matrices are diagonal. The interval projections and equal end totals give the grid, and primality leaves only parallel strips. $\square$

## Integer rectangles and first moments

There is a useful extension of (8) for an integer rectangle. Take an integer-weighted finite union of unit grid squares, allowing negative multiplicities, and suppose $n$ signed-permutation images sum to the indicator of $[0,W]\times[0,L]$ for positive integers $W,L$. Use one image as prototype, assume mixing and let $n$ be odd. For each prime $r$ put $a=v_r(W)$, $b=v_r(L)$ and $m=\min(a,b)$. There is an integer $0\le k\le m$ such that

$$
\boxed{\max(0,v_r(n)-|a-b|)\le 2k\le v_r(\Delta_0).} \tag{13}
$$

Every row and column weight sum of the prototype is divisible by $r^{m-k}$.

First, all translations of the given grid prototype must be integral. Take corner differences in the additive group including any real shifts, then cancel the common unit-cell factor $(1-X)(1-Y)$, with $X,Y$ now denoting steps of one physical unit. This gives a cell identity as in (5) with right side $S_W(X)S_L(Y)$. The correction to a cell origin under a signed permutation is integral. Group the left side by exponent vectors modulo $\mathbb Z^2$. In any nonintegral class the right side is zero while the coefficient sum on the left equals the number of placements in the class times $WL/n>0$ if the class is occupied. Hence no such class occurs.

In the orbit system every right side is divisible by

$$
S_{r^m}(X)S_{r^m}(Y),
$$

since $r^m$ divides both side lengths. Apply the adjugate and repeat (6) with these two geometric sums. Invariance of the determinant still holds, so the two monic gcds evaluated at one have equal absolute value dividing $r^m$, say $r^k$. Their product divides $\Delta_0$, and the complementary factors in $P$ give row and column divisibility by $r^{m-k}$. Evaluating their full product gives $r^{2(m-k)}\mid WL/n$. This proves (13), since $a+b-2m=|a-b|$.

In particular, for $n=p$ an odd prime and $v_p(W)=v_p(L)$, equation (13) forces $p^2\mid\Delta_0$, hence $p\mid\det V$ by (2). The equality of exponents matters. In a $2\times3$ frame put a horizontal $2\times1$ rectangle at the bottom and two upright ones side by side above it. The matrices can be taken to be $I,J,-J$ for the unsigned interchange $J$, giving $V=I$.

### A test from the cell centers

For an actual grid prototype with $A$ cells, let $m=(m_x,m_y)^{\mathsf T}$ be the sum of the doubled cell centers $(2x+1,2y+1)^{\mathsf T}$ and set $g=\gcd(A,m_x,m_y)$. For any count in an integer rectangle,

$$
\boxed{A/g\mid\det V.} \tag{14}
$$

Indeed, using the geometric translations $t_i$ before correcting cell origins, the sum of the doubled centers is

$$
Vm+2A\sum_i t_i=(W^2L,WL^2)^{\mathsf T}=nA(W,L)^{\mathsf T}.
$$

Thus $Vm\equiv0\pmod A$. Multiplication by the adjugate of $V$ shows that both $(\det V)m_x$ and $(\det V)m_y$ vanish modulo $A$. Bézout's identity gives (14). Translating the prototype by an integer vector adds a multiple of $2A$ to each coordinate, and changing orientation permutes coordinates and signs. Thus $g$ is independent of those choices.

For a square of side $N$ let $c$ be the gcd of all nonzero row and column counts of the tile. An ordinary section of the whole square is a sum of such counts, so $c\mid N$. After normalization the exact denominator is $D=N/c$. If $g\mid c^2$ then (14) and $N^2=nA$ yield

$$
D^2\mid n\det V.
$$

The same implication holds at any one prime $r$ satisfying $v_r(g)\le 2v_r(c)$. This test has an extra hypothesis on the given tile.

## What a small denominator forces

For a genuine orthogonal tile $P$ of area $1/n$ in the unit square, let $E,F$ be its coordinate projections and $u=|E|$, $v=|F|$ their lengths, adding only the component intervals. Every positive ordinary section has length at least $1/D$. Integration gives $u,v\le D/n$. Since $P\subset E\times F$,

$$
1/n\le uv\le D^2/n^2,\qquad D^2\ge n. \tag{15}
$$

At equality, $P=E\times F$ with $u=v=1/D$. Indeed any omitted point of the regular closed product would give a positive-area omission by closedness of $P$. If $D^2<2n$, each positive section lies between $1/D$ and $D/n<2/D$ and therefore equals $1/D$, giving $u=v=D/n$.

Now assume both projections are intervals and $D^2<2n$. Every tile has equal horizontal and vertical spans $\lambda=D/n$. The horizontal projections cover $[0,1]$ with multiplicity $D$ off the finitely many endpoints. Exactly $D$ intervals start at zero. None may start until they end at $\lambda$, when another $D$ must start if the wall continues. Repetition gives $\lambda=1/j$ for an integer $j$ and starts on the $1/j$ grid. The same argument on the other axis puts each tile box in one grid cell. Each cell contains $n\lambda^2=D^2/n$ tiles by area. This is a positive integer less than two, hence one. Every tile is a square and $n=D^2$.

For example take $I$ three times, $-I$ twice and all four interchange matrices once each. Then $n=9$, $s=4$, $q=1$, $V=I$, $T=5$, $U=0$ and $\Delta_0=225$. The paired bound gives $D\mid15$, and (10) gives $D\mid9$. Together they imply $D\mid3$, so interval projections force the $3\times3$ square grid. This reasoning alone would fail for disconnected projections.

### A mixed example with two components

In units of $1/6$ let the prototype be the two rectangles $[0,1]\times[0,2]$ and $[3,4]\times[0,2]$ taken together. The following array gives nine congruent copies in a square. Equal letters form a tile.

```text
EFFEGG
EHIEHI
DHIDHI
DFFDGG
ABCABC
ABCABC
```

Only F and G interchange axes, and their boxes have dimensions $2\times4$ instead of $4\times2$. Every nonempty ordinary section of the normalized prototype has length $1/3$. Thus $D^2=n=9$ and the horizontal projection has total length $1/3$ but span $2/3$. The equality case of (15) is a product with a gap.

Even the preceding example of matrices with $V=I$ admits a nonsquare tile if projection gaps are allowed. Take

$$
E_0=[-1/3,-1/6]\cup[1/6,1/3],\qquad P=E_0\times E_0 .
$$

The translations $((i+2)/6,(j+2)/6)$ for $0\le i,j\le2$ tile the square by the one-dimensional partition in each coordinate. As all of $D_4$ fixes $P$, we may use the nine specified matrices. Here the mixed description comes entirely from the symmetries of $P$.

## Sampling ordinary sections

There are two ways to obtain an area divisibility when the hypotheses allow it. The first uses only the tile, the second uses all the placements.

**Endpoint residues.** For an ordinary vertical section write its component intervals, ignoring endpoints, as $(\alpha_j,\beta_j)$. Suppose for some $a>0$ the lower and upper endpoints have identical multisets of residues modulo $a$ for each such section. If every horizontal total lies in $b\mathbb Z$ for some $b>0$, then

$$
\operatorname{area}(P)\in ab\mathbb Z .
$$

Indeed the count of points of $\theta+a\mathbb Z$ in the section is constant as $\theta$ varies away from endpoint residues. Its jump at any residue is the difference of the two multiplicities there. The count averaged over a period equals the total vertical length divided by $a$. Choose a common $\theta$ avoiding all vertex heights modulo $a$. Integration in the horizontal variable now gives

$$
\operatorname{area}(P)=a\sum_{j\in\mathbb Z} L_h(\theta+ja),
$$

where $L_h$ is the total horizontal length. Only finitely many terms contribute. In fact it would suffice for one common ordinary phase to give the exact count on every ordinary vertical section. Matching permits an endpoint of one interval to pair with an endpoint of a different interval.

**Invariant families of lines.** Suppose $n$ is odd. Scale the whole tiling by $D$, so every ordinary total is integral and the maps are $x\mapsto B_i x+Dt_i$. For $j=1,2$ and $\theta\in\mathbb R/\mathbb Z$ take a family of lines $x_j\in\theta+\mathbb Z$. If a nonempty finite set of $h$ such families is permuted by every placement then

$$
\boxed{n\mid hD^2.} \tag{16}
$$

Replace each phase by the two phases $\theta\pm\varepsilon$. A common sufficiently small generic $\varepsilon$ makes the $2h$ families distinct and avoids all tile vertices and frame walls. The new families are still permuted, since the action on each phase is a translation with a possible sign reversal. Sum the lengths sampled on all these lines over one tile. The sum is integral and is the same for every tile. Each family cuts the enlarged square in $D$ intervals of length $D$, so $n$ times this integer equals $2hD^2$. Oddness proves (16).

For instance, if $B_i c+Dt_i-c\in m^{-1}\mathbb Z^2$ for one common $c\in\mathbb R^2$ and a positive integer $m$, use the phases $c_j+k/m$ on the two axes for $0\le k<m$. There are $2m$ families and (16) gives $n\mid mD^2$. Without axis interchange one may impose this condition on a single coordinate.

In particular $n\mid D^2$ under endpoint matching with $a=b=1/D$ or under (16) with $\gcd(h,n)=1$. For odd $n$ this raises the square criterion with interval projections to $D^2<3n$. Indeed $D^2/n$ is then one or two and $2n$ is never a square modulo four.

**Limits of the sampling argument.** Put

$$
E=\tfrac19\bigl([0,1]\cup[3,4]\cup[6,7]\bigr),\qquad P=E\times E.
$$

The translates by $(i/9,j/9)$ for $0\le i,j\le2$ tile the unit square and $D=3$. In the enlarged picture a nonempty ordinary section is

$$
[0,1/3]\cup[1,4/3]\cup[2,7/3].
$$

Its total is one but a generic unit-spaced sample gives either three points or none. The scaled placements include shifts of $1/3$ in each coordinate, so any finite invariant collection of line families has size divisible by three. Thus both sampling hypotheses can fail even when $n\mid D^2$ holds.

More generally take $E_m=(3m)^{-1}\bigcup_{k=0}^{m-1}[3k,3k+1]$ and translate $E_m\times E_m$ by $(i/(3m),j/(3m))$ for $0\le i,j\le2$. These nine tiles still have $D=3$. Their vertex coordinates have least common denominator $3m$, showing exactly why total-section bounds need separate geometric input before they can control individual lengths.
