# Seven nonorthogonal copies beyond the angle table

**You Wu**

[Small counts](README.md) · [The four initial lists](Seven-Angles.md) · [Entire walls](Seven-Frontier-Walls.md) · [Axes and labels](Seven-Frontier-Labels.md)

Suppose seven congruent polygonal disks tile a unit square. Allow either handedness, arbitrary real coordinates, reflex angles and partial edge contacts. Fix the isometries taking one of the disks to the seven copies, including the identity. Assume the prototype is nonorthogonal. The [angle reduction](Seven-Angles.md) leaves four lists of uncancelled convex angles. We continue that reduction here.

**Common reduction.** The only remaining list is $60^\circ,90^\circ,90^\circ,120^\circ$. Every square corner is occupied by one tile. No wall is an entire edge. With $k$ the number of interior points of subdivision on the four walls, $t$ the number of interior T-junctions and $m$ the number of interior junctions with at least three sectors, all strictly convex, the alternatives are

| $m$ | $k+t$ | Excess of the length equations over two terms per row |
|---:|---:|---:|
| 1 | 10 | 6 |
| 2 | 8 | 4 |

In either case every compatible projection with nonzero directions interchanges axes in at least one placement. Its length equations carry a relation modulo seven with all row weights nonzero. The labels on edges at marked points admit at most two classes, in the precise sense proved in [Axes and labels](Seven-Frontier-Labels.md).

This is a necessary-condition theorem. It leaves a six-row problem and a four-row problem. In particular it does not establish the seven-strip assertion for general simple polygons.

## 1. Marked points and recorded directions

A **genuine edge** is a maximal side of a tile before subdivision. Call all vertices of the dissection **marked** except ordinary interior bends, where just two genuine complementary angles meet. A straight sector at a T-junction belongs to the tile whose edge passes through that point. The other sectors there form a **straight group**. Use the same term for the sectors along a wall away from its corners. All genuine angles at marked points in the four surviving lists are multiples of $30^\circ$. There is no such restriction at ordinary bends.

We use two kinds of directions. Actual directions will enter a moment calculation. Recorded directions will let us change lengths in a system of rational equations.

Measure angles in units of $30^\circ$. Give a grid angle of $j$ units the record $(j,0)$ in

$$
(\mathbb Z/12)\oplus\mathbb R .
$$

For a nongrid convex angle $\theta$ use $(0,\theta)$, and for its reflex complement use the negative. The sum of the two coordinates modulo twelve reads the actual angle. At a point the sector sum is zero in this group. Every nongrid angle occurs only at ordinary bends. Thus its convex and reflex multiplicities balance in the whole tiling and hence in the prototype. The sum of the prototype turns also vanishes.

The direction integration in [Foundations](Foundations.md) now labels the directed elementary segments by $(j,\lambda)$, starting at $(0,0)$ on the bottom wall directed right. Reversing a direction adds $(6,0)$. Each placement acts on corresponding directed edges by

$$
(j,\lambda)\longmapsto
(l_i+\epsilon_i j,\ b_i+\epsilon_i\lambda),
\qquad \epsilon_i=\det(\text{linear part of placement }i)\in\{1,-1\}.
$$

We take a tile with a bottom wall segment as prototype. Put $\xi=\exp(\mathrm i\pi/6)$. The actual angle of an edge with record $(j,\lambda)$ is $(j+\lambda)\pi/6$ modulo $2\pi$.

## 2. Parallelism within a handedness class up to multiples of thirty degrees

**Direction lemma.** The shifts $b_i$ are constant within each handedness class. Thus any two placements of the same handedness differ in direction by a multiple of $30^\circ$, even if an ordinary bend has an irrational angle in these units.

Use a rational solution of the length equations with each wall of length one. It exists by rational elimination from the actual solution. Positivity is unnecessary. Replace a step of formal length $a$ by $a\,\mathrm i^j$, keeping track of its layer $\lambda$. Write

$$
B_i z=\mathrm i^{l_i}z\quad(\epsilon_i=1),\qquad
B_i z=\mathrm i^{l_i}\overline z\quad(\epsilon_i=-1).
$$

In counterclockwise order on the actual prototype, let $v_\lambda$ sum the redrawn steps in layer $\lambda$. Interior segments on the two sides of a seam cancel. The boundary lies in layer zero and closes. Reversing the traversal of a reflected copy gives the relation

$$
\sum_i \epsilon_i B_i v_{\epsilon_i(\lambda-b_i)}=0
\quad\text{for every }\lambda .
$$

All $v_\lambda$ vanish. Otherwise clear denominators, divide out the largest common power of two and reduce modulo two. The real and imaginary coordinate indices are now simply permuted. On the pair consisting of a real layer and a two-element index we obtain a nonzero finite table contradicting the [parity lemma](Foundations.md).

In particular all face walks close. The redrawn steps therefore give consistent coordinates on the original graph. Let $J_\lambda$ be the negative sum of $\det(x,y)$ over the oriented steps $x\to y$ of the redrawn prototype in layer $\lambda$. Each layer closes as a vector sum, so its contribution is independent of translation. Reflection changes the sign of the determinant and also reverses the order of traversal. These sign changes cancel. We use the negative sum because the projected boundary of the square is clockwise.

To keep different layers separate, use finite formal sums in real exponents, with $X^aX^b=X^{a+b}$ and $(X^a)^*=X^{-a}$. Set

$$
U=\sum_{\epsilon_i=1} X^{b_i},\qquad
W=\sum_{\epsilon_i=-1} X^{b_i},\qquad
J=\sum_\lambda J_\lambda X^\lambda .
$$

Cancellation on the seams and then elimination of $J^*$ give

$$
UJ+WJ^*=2,\qquad
(UU^*-WW^*)J=2(U^*-W).
$$

Since $7J(1)=2$, the least common denominator $D$ of the coefficients of $J$ is divisible by seven. By minimality $DJ$ has some coefficient nonzero modulo seven. Multiply the second equation by $D$ and reduce. The algebra of finite real-exponent sums over $\mathbb F_7$ has no zero divisors, as is seen by taking least exponents. Hence

$$
UU^*=WW^*\pmod 7. \tag{1}
$$

### The two-valued character argument

The following argument will also be used for heights. Translate the exponents in each of the two sums independently to put zero into its support whenever the sum is nonempty. This preserves (1). If a nonzero exponent remains, choose a rational basis of the space spanned by the finitely many exponents. Take one nonzero coordinate function, clear its denominators on the list and divide by the largest common power of two. This gives an additive map $r$ from the subgroup generated by the exponents to $\mathbb Z$ taking some exponent to an odd number.

Now substitute $X^a=(-1)^{r(a)}$. If $u,w$ are the two resulting values, then $7$ divides $(u+w)(u-w)$. Both factors are odd, since the two sums together have seven terms counted with multiplicities. Both have absolute value at most seven. One therefore has absolute value seven. Equality in this bound forces every sign within each group to agree. Each nonempty group contains exponent zero, so every sign is positive, a contradiction. This proves the lemma.

The identity placement has $b_i=0$, so all direct placements have shift zero. Write $b_*$ for the common shift of the reflected placements, setting $b_*=0$ if there are none.

## 3. Projections, integer lengths and weights modulo seven

A **compatible projection** assigns a residue $j\bmod4$ to each directed elementary segment. Reversal adds two, the direction is constant along a genuine edge, and the bottom wall directed right has label zero. At marked points the counterclockwise differences across sectors are the angles in units of $30^\circ$ modulo four, including two for a straight angle and nine modulo four for the exterior sector of a square corner. On corresponding directed edges each placement acts by $j\mapsto l_i+\epsilon_i j$. No specific value is prescribed for an ordinary bend. The projected unit vector is $\mathrm i^j$. One may conjugate all vectors together if a positively oriented boundary is preferred.

The records of Section 1 give such a projection by ignoring the second coordinate. We call this the standard projection. There is a useful variant for which some directions may vanish. If $b_*\ne0$, choose any integer $\kappa$ and send

$$
(j,\lambda)\ \longmapsto\
\begin{cases}
\mathrm i^j & \lambda=0,\\
\mathrm i^{j+\kappa} & \lambda=b_*,\\
0 & \text{otherwise}.
\end{cases}
$$

The reflected placements interchange the two retained layers and act with exponent $l_i+\kappa$. Direct placements are unchanged. In particular one may arrange an axis interchange. When $b_*$ is integral, choosing $\kappa=b_*$ makes the placement exponents agree with the actual ones modulo four. For $b_*=0$ the standard projection already has this property.

### Integer redrawings

For any of these vector assignments multiply each projected vector by the formal length of the segment. Require corresponding genuine edges to have equal total lengths and each pair of opposite walls to have equal totals, say $W_0,H_0$. If $v$ is the vector sum around the prototype, cancellation gives

$$
\left(\sum_i \epsilon_i B_i\right)v=0.
$$

The signed permutation matrices reduce modulo two to either the identity or the interchange matrix. Seven such terms sum to one of the two, so $v=0$. Each face closes and the walks integrate to common vertex coordinates. The seven walks on corresponding genuine vertices differ by their projected linear maps and translations.

With integer lengths the sum of determinants of consecutive vertices is an integer, the same for every tile. Subdivision does not affect it, and the two signs for a reflected placement cancel. Summing over the graph leaves $\pm2W_0H_0$ on the boundary. Consequently

$$
7\mid W_0H_0. \tag{2}
$$

This test allows zero or negative lengths, collapsed directions and self-intersections.

### The determinant in a projection with axis interchange

Return to a square with rational formal lengths and clear denominators to give side $L$. Use the integer winding number at each cell center as the coefficient of its monomial in a Laurent polynomial $P$ for the prototype. Choose the overall sign to make the boundary winding positive. The seven translated images sum to the ordinary cell polynomial of the square, up to a common monomial. In the notation $Z^a=X^{a_1}Y^{a_2}$ this is

$$
\sum_i Z^{t_i}B_iP=Z^u S_L(X)S_L(Y),\qquad
S_L(X)=1+X+\cdots+X^{L-1}.
$$

The signed permutation acts on exponents. The translation of cell indices includes $B_i(1/2,1/2)-(1/2,1/2)$ and is integral. This identity follows from addition of oriented chains, without any requirement that the redrawn walks be simple. In particular $P(1,1)=L^2/7$.

Suppose at least one $B_i$ interchanges axes. The [determinant calculation for orthogonal copies](Orthogonal.md) applies directly to this identity. For clarity, its inputs are the integral coefficients, the square on the right, seven signed permutation matrices including the identity and an axis interchange. It gives

$$
V=\sum_i B_i,\qquad 7\mid\det V,
$$

and excludes the group generated just by a diagonal reflection. Indeed in that group the determinant of the two-row translation matrix evaluated at one is $7(7-2s)$ for $s$ reflected copies, whereas the common divisor argument requires a multiple of $49$.

In complex notation write $B_i z=u_i z$ for direct and $B_i z=v_i\bar z$ for reflected placements. Here $u_i,v_i$ are Gaussian units. Then

$$
\det V=\left|\sum_+u_i\right|^2-\left|\sum_-v_i\right|^2 .
$$

The squared norm of a sum of $j$ Gaussian units is $a^2+b^2$ with $|a|+|b|\le j$ and $|a|+|b|\equiv j\bmod2$. For a single group of seven, divisibility by seven forces both coordinates to be multiples of seven, since $-1$ is a nonsquare modulo seven. All seven would then have the same direction, inconsistent with the identity and an interchange. If both groups are nonempty, they cannot both consist of a single repeated unit, since that gives either no interchange or the excluded reflection group. Listing the possible squared norms with difference divisible by seven now gives the entire table. The larger group is listed first.

| Group sizes | Possible pairs of squared norms |
|---|---|
| $6,1$ | $(8,1)$ |
| $5,2$ | $(9,2)$ |
| $4,3$ | $(8,1),(2,9)$ |

In particular $|\det V|=7$. Both norms are nonzero. Multiplying all units in the reflected group by a common phase does not affect either norm.

### The relation on physical lengths

Here use a compatible projection with **no collapsed directions**. Choose a nonzero row $\ell$ with $\ell V=0$ over $\mathbb F_7$. Neither coordinate can vanish. Otherwise a whole row of $V$ vanishes modulo seven, and hence over the integers since every entry has absolute value at most six. This contradicts $\det V\ne0$. Nor can the two coordinates be equal up to sign. After scaling to $(1,\pm1)$, each component of each $\ell B_i$ would be a sign. A sum of seven signs divisible by seven has all signs alike. The identity term then forces every $B_i$ to fix $\ell$, giving the excluded reflection group. After sign changes, exchange of axes and an overall scalar we may therefore take $\ell=(1,2)$.

For a genuine edge traversed counterclockwise on the actual tile let $z$ be the projected tangent turned clockwise through a right angle. Give the edge weight $\ell z$. The seven corresponding normals are $B_i z$ since a reflection also reverses the direction of traversal. Their weights sum to zero. Two tiles on opposite sides of a seam give opposite weights.

Write a wall row as the sum of its segments minus one, and a subdivision row as the genuine parent length minus the sum of its segments. Multiply each by the weight of the wall or parent. The coefficients of pure subdivision variables cancel across the seams. For a segment that is a whole genuine edge on one side, the remaining coefficient records that edge's own weight. Each genuine edge type thus has total coefficient zero modulo seven, and the four constant terms cancel as well. This gives the required row relation. Splitting a long sum into successive additions preserves it by giving each new row the old weight. Reversing a row reverses its weight.

Up to choice of initial wall and direction of reading, the four wall weights are $1,2,-1,-2$. Two rows have the same axis precisely when their weights agree up to sign. In particular, if all interior unit edges are matched whole, the weights of the entire walls must sum to zero. This last argument also applies to a projection with collapsed layers when all the edges being counted have nonzero directions.


## 4. A test in the actual directions

The following equations use the physical prototype, so they see edges at ordinary bends as well. By the direction lemma the linear parts of the actual isometries have the form

$$
z\mapsto \xi^{r_i}z,\qquad
z\mapsto e^{\mathrm i\beta}\xi^{s_i}\bar z,
\qquad \xi=e^{\mathrm i\pi/6}.
$$

Here $r_i,s_i$ are integers. Absorb an integral multiple of $30^\circ$ in $\beta$ into the $s_i$ whenever convenient. Write

$$
U_j=\sum_+\xi^{jr_i},\qquad
V_j=\sum_-\xi^{js_i},\qquad
W_j=e^{\mathrm ij\beta}V_j,\qquad
\Delta_j=|U_j|^2-|V_j|^2 .
$$

The phase shift of an entire group is immaterial to the squared norms. For the standard or the two-layer projection with an axis interchange the table in Section 3 therefore gives $|\Delta_3|=7$.

**Moment test.** We have $\Delta_1\Delta_2\Delta_4=0$. Moreover

$$
\Delta_1\Delta_2\ne0
\quad\Longrightarrow\quad
U_4=\overline{W_4},\quad
\beta\in(\pi/6)\mathbb Z,\quad
\{\# +,\# -\}=\{2,5\}.
\tag{3}
$$

For a directed prototype edge $x\to y$ in counterclockwise order let $d$ be its unit tangent, regarded as a complex number. Define

$$
M(f)=\sum d^4\big(f(y)-f(x)\big).
$$

Subdivision is additive. The seven copies sum to zero since internal contributions cancel and $d^4=1$ around the outside. At a nonorthogonal vertex the two incident fourth powers differ. Interpolate a polynomial equal to one there and zero at every other vertex. This proves that some $M(z^a)$ is nonzero.

Take the least such $a$. In translating and expanding the power all lower moments vanish. A reflected tile is read in reverse. Thus

$$
U_{4+a}M(z^a)=W_{4+a}\overline{M(z^a)} ,
$$

and $\Delta_{4+a}=0$. At multiples of three the squared norms are those of Gaussian unit sums. Their difference is odd. Negation of the index and addition of twelve preserve the norms. Expanding the squared norms as sums of cosines shows that $\Delta_5$ is the conjugate of $\Delta_1$ under $\sqrt3\mapsto-\sqrt3$. Only indices $1,2,4$ need be tested.

If $\Delta_1\Delta_2\ne0$, we have $\Delta_4=0$. Apply the first-degree calculation separately to $z$ and $\bar z$. Their indices are five and three, so both moments vanish. It follows that

$$
A_0=\sum d^4\det(x,y)
$$

is translation invariant, since the change is a weighted linear combination of coordinate differences. Now the reflected traversal and determinant contribute two minus signs. Cancellation leaves twice the positive area of the unit square. Therefore

$$
2=U_4 A_0+W_4\overline{A_0},\qquad
2(\overline{U_4}-W_4)=\Delta_4 A_0=0 .
$$

Finally, the identity $2\cos(3x)=(2\cos x)^3-3(2\cos x)$ and the cosine expansion give, in $\mathbb Z[\sqrt3]$,

$$
\Delta_{3j}\equiv\Delta_j^3\pmod3. \tag{4}
$$

In particular $\Delta_4=0$ forces the squared group sizes to agree modulo three. Since the two sizes add to seven, they must be two and five. Put $\omega=\xi^4$. A sum of two cube roots of unity is either $2\omega^a$ or $-\omega^a$. For five roots the multiplicities in decreasing order are $(5,0,0),(4,1,0),(3,2,0),(3,1,1),(2,2,1)$, with squared norms $25,13,7,4,1$ respectively. Equal norms thus force both groups into the same one of the two forms. Since $U_4=\overline{W_4}$, the phase $e^{4\mathrm i\beta}$ is a cube root of unity. This proves (3).

The [entire-wall argument](Seven-Frontier-Walls.md) next uses the three tests separately. The layer identity restricts relative angles, the projected determinant controls the third harmonic, and the moment test constrains the actual tiling.
