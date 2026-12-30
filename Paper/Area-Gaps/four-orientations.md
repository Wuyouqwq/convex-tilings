[Contents](README.md) · [Boundary identities](01-boundary.md) · [Mirrored staircases](09-staircases.md)

# At most four orientations force an inverse-linear area gap

Consider an odd number $N=2m+1\ge3$ of similar nondegenerate triangles tiling a nondegenerate parallelogram, including a rectangle. Reflections, partial contacts and T-junctions are allowed. Write $R$ for the largest tile area divided by the smallest.

Two tiles have the same **orientation** if a translation and a positive homothety take one onto the other. Rotating through $\pi$ gives a different orientation. Any symmetry of the triangle itself has already been factored out. The number of unordered pairs of perpendicular leg axes of right triangles can be much smaller than the number of orientations.

**Theorem A.** With at most three orientations,

$$
R-1\ge\frac{1}{65536N}.
$$

**Theorem B.** For right triangles, if no two orientations differ by a half-turn, then $R-1\ge c_0/N$ with an absolute $c_0>0$. There is no bound on the number of orientations in this statement.

**Theorem C.** With at most four orientations, $R-1\ge c_1/N$ with an absolute $c_1>0$. For a nonright triangle there is a stronger statement. Pair opposite orientations and subtract the sums of linear scales within each pair. If at most four nonzero differences remain, the linear scales of all tiles can be partitioned into two equal sums.

The constants are uniform over frames, angles and numbers of sizes. We give existence proofs for $c_0,c_1$. Thus any sequence with $N(R-1)\to0$, such as the [staircase constructions](09-staircases.md#103-refinement-rectangular-caps-and-the-limit) with the [parameters of Part 11](10-parameters.md#115-the-exponent-and-the-prescribed-limit), must eventually use at least five orientations. In the right-triangle case it must also contain a half-turn pair. Sufficiency of five orientations does not follow.

## 1. Two ways to count directions

Choose a unit prototile and normalize the scales $s_i$ so that

$$
1\le s_i\le t=\sqrt R,\qquad \delta=t-1,\qquad u=N(R-1).
$$

An *axis* is an unoriented direction. Choose one positive direction on each axis. For each orientation record the three counterclockwise edge lengths at unit scale, with signs according to these choices and zero entries elsewhere. Opposite orientations have opposite records. Internal edges and opposite frame walls cancel, so the sum of the records multiplied by the respective sums of scales vanishes.

For each opposite pair keep the orientation with the larger sum, weighted by the positive difference, deleting the pair if the sums agree. Call these the *net orientations*. If the positive weights split into equal sums, reverse the subtractions to partition all the original scales into equal sums. This includes the case of no net orientations. For odd $N$ a partition gives

$$
t\ge\frac{m+1}{m}, \tag{1}
$$

by comparing the two group sizes. It is a statement about linear scales. An area partition is a different condition.

For local comparisons, use the two whole-edge chains on each straight internal segment, splitting at a common division point on both sides and keeping a passing edge intact at a T-junction. Each pair of opposite walls is one further group. Write $\ell_g$ for the common length of either side of group $g$. Reading its edges at unit scale gives two sums in $[\ell_g/t,\ell_g]$, with discrepancy at most $\delta\ell_g$.

By [Part 2, §2.5](01-boundary.md#25-two-facts-about-actual-seams), if $F$ is the frame area and $\psi$ the angle between the groups,

$$
\ell_g\ell_f|\sin\psi|\le F. \tag{2}
$$

Two such segments on distinct axes cannot cross in both relative interiors. Of the two groups carrying the sides at a tile vertex, at least one has a physical endpoint at that vertex. A wall group has at most four physical endpoints and an interior group two. For a fixed orientation a specified corner cannot occur twice at the same point, since the sectors would overlap. Thus if a given orientation uses axes $U,V$ and there are $g_U,g_V$ groups on them, that orientation occurs at most $4(g_U+g_V)$ times. The count works just as well using only the groups that meet the specified tiles on the named sides.

## 2. Nonright triangles and the circle of axes

Keep the net orientations of §1, with positive weights $x_i$. The three axes of an orientation are its support. Two orientations with the same support have proportional records, since the vector closure condition on three fixed axes has a one-dimensional kernel. Their perimeters agree, so the records agree up to sign. The three directed edges determine the oriented triangle up to translation by their counterclockwise order. Thus distinct net orientations have distinct supports.

Every active axis occurs in at least two supports. With at most four supports this leaves at most six axes. One or two supports are impossible. Three supports allow at most four axes. The case of four axes will also describe right triangles with three net orientations.

### Four or six axes

On the circle of axes, of circumference $\pi$, the three gaps between the axes of a triangle are its three interior angles in some order. This follows by taking the exterior turns modulo $\pi$. With four axes write the successive gaps as $g_1,\dots,g_4$. Each support omits one axis, merging two adjacent gaps. The sum of the squares of the resulting gaps is fixed, so at least three of the products $g_{j-1}g_j$ agree. Positivity forces opposite gaps to agree. Every merged gap is then $\pi/2$, giving a right triangle.

With six axes every axis occurs twice. If the maximum $x_i$ were unique, the longest side of this orientation could not be balanced by the other occurrence on its axis. Likewise a unique minimum is impossible by taking its shortest side. Thus the four weights can be paired equally.

### Five axes for a scalene triangle

For a fixed pair of axes the smaller circular distance determines which angle of the triangle they represent, since the three angles are distinct and no two are supplementary. Thus two axes $U,V$ allow at most two choices for the third. If both $W,W'$ occur, reflecting to exchange the given axes shows

$$
W+W'=U+V\pmod\pi.
$$

Draw a graph on the five axes whose four edges are the pairs omitted by the four supports. It is simple of maximum degree two. It is a triangle plus an edge, a four-cycle plus an isolated vertex, or a path on five vertices. The triangle would allow three completions of the last pair of axes. For a cycle $ABCD$ and isolated $E$, comparing $CDE,ADE$ and then $ABE,BCE$ gives $A+C=D+E=B+E$, impossible.

For a path $ABCDE$ the supports are, in order,

$$
CDE,\quad ADE,\quad ABE,\quad ABC.
$$

Comparing consecutive supports gives $A+C=D+E$, $B+D=A+E$, $C+E=A+B$ modulo $\pi$. Thus $2C=B+D$. The reflection $x\mapsto A+E-x$ fixes $C$, exchanges $A,E$ and exchanges $B,D$. It takes the first support to the last and the second to the third. Corresponding side lengths agree by similarity and the common normalization. Balance on $C$ gives $x_1=x_4$, and comparing the balances on $D$ and $B$ gives $x_2=x_3$.

### Isosceles triangles

Let the equal base angles be $\alpha$. Relative to the base axis the other axes are at $\pm\alpha$. All axes lie in one orbit of this step by connectivity across positive-length contacts. Such connectivity follows by joining tile interior points with a path avoiding vertices. The base determines the support and at most one net orientation survives per base axis.

If the step has infinite order, an extreme active base index gives an axis used just once. Otherwise write $\alpha/\pi=A/M$ in lowest terms. If $M$ is odd, rotate the drawing once so all directed edges have directions $e^{ij\pi/M}$ and give each the sign $(-1)^j$. Reversal changes sign. All tiles can be represented by direct similarities by the reflection symmetry of the prototile. Thus the signed sum of the three lengths at unit scale is the same up to sign on every tile. It is nonzero by the strict triangle inequalities. Cancellation gives the desired partition of scales.

If $M$ is even and the triangle is nonright, $M\ge6$ and $A$ is odd. Use directed representatives $e^{ij\alpha}$. With the equal sides of unit length the three coefficients centered at the base are proportional to $(1,-2\cos\alpha,1)$, with a choice of overall sign. The signed net weights $x_j$ therefore satisfy

$$
x_{j+M}=-x_j,\qquad x_{j-1}-2\cos\alpha\,x_j+x_{j+1}=0.
$$

A nonzero solution has the form $U\cos(j\alpha)+V\sin(j\alpha)$ and vanishes at most once in $M$ consecutive indices. This needs at least five active bases. This proves the nonright assertion of Theorem C.

## 3. Three orientations

We first record a bound for two special right triangles, without any orientation restriction. For angles $\pi/4$ or $\pi/6$ opposite the short leg, use side lengths $1,1,\sqrt2$ or $1,\sqrt3,2$, respectively. Along every axis take the total signed discrepancy when all scales are replaced by one. These totals cannot all vanish, since the unique irrational side would then occur an even number of times by cancellation of its coefficient. The discrepancy vectors still close by summing the three edges of each triangle. Thus at least three distinct axes have nonzero totals.

Choose one mismatched group on each of two such axes. All directions differ by multiples of $\pi/4$ or $\pi/6$, so $|\sin\psi|\ge1/2$. For a nonzero difference of formal lengths $x-y$ write a prime for the quadratic conjugation. We have

$$
1\le |x-y|\,|x'-y'|\le|x^2-y^2|\le (1-1/R)\ell_g^2 .
$$

Taking the geometric mean for two groups and applying (2) gives $1\le2(1-1/R)F\le\sqrt3 N(R-1)$. This treats both special shapes.

### Three net orientations of a scalene right triangle

Normalize the long leg to one, write $r$ for the short leg and $c=\sqrt{1+r^2}$ for the hypotenuse. The four-axis argument of §2 applies. The axes form two perpendicular pairs. Two supports, say $P,Q$, use the same leg pair with different hypotenuse axes. The third, $T$, uses the other leg pair. Write $A,B,C$ for their net scale sums with $A\ge B$.

The hypotenuses of $P,Q$ are perpendicular. The two records thus differ by a quarter-turn up to overall sign, with long and short legs interchanged on the common axes. One of those axes is absent from $T$ and cancels between $P,Q$. Since $A\ge B$ and $r<1$, it carries the short leg of $P$ and long leg of $Q$, giving $B=rA$. On the other axis their contributions have the same sign by perpendicularity of the hypotenuses. Choosing positive directions gives

$$
\begin{array}{c|rrrr}
 &U&V&W&Z\\ \hline
P&r&1&c&0\\
Q&-1&r&0&c\\
T&0&-c&-1&-r
\end{array}
\qquad B=rA,\qquad C=cA . \tag{3}
$$

Indeed balance on $V$ gives $cC=A+rB$, and the other two columns determine the last two entries. In particular $A^2+B^2=C^2$. Axes $U,V$ are perpendicular, as are $W,Z$.

### Proof of Theorem A

Assume $u<1/65536$. Then $t<1.01$. Section 2, (1) and the special shapes above reduce the problem to (3), with each orientation occurring in just one sense. Let $p,q,d$ be their respective counts. Then

$$
p\le4(g_U+g_W),\qquad q\le4(g_U+g_Z),\qquad
d\le4(g_W+g_Z). \tag{4}
$$

Since the three scale sums differ from the counts by at most $N\delta<1$, $C\ge A\ge B$ gives $d\ge p\ge q$. Also $d\le C\le\sqrt2\,tp$, so $p>N/4$.

Suppose first $q\ge N/32$. By (4) at least two of $U,W,Z$ each have at least $N/256$ groups. Each axis carries at most $N$ edges, so on each selected axis take a group of at most $256$ edges. Each compares two orientations of fixed opposite signs. If their global counts are $n_i,n_j$ and local counts $a,b$, comparing the local and global length equalities gives

$$
R^{-1}\le\frac{n_i b}{n_j a}\le R,\qquad
|n_i b-n_j a|\le256N(R-1)<1 .
$$

Thus each local ratio equals the corresponding global ratio. The two pairs are different. Reordering the counts so the pairs have ratios $a:b$ and $e:f$ in succession gives proportions $ae:be:bf$. With $g=\gcd(p,q,d)$,

$$
N/g\le ae+be+bf\le(a+b)(e+f)\le256^2 .
$$

From $A^2+B^2=C^2$ and the individual scale bounds,

$$
\left|(p/g)^2+(q/g)^2-(d/g)^2\right|
\le(R-1)(N/g)^2\le65536N(R-1)<1 .
$$

The integer on the left vanishes, which makes $N/g$ even by reduction modulo two. This is impossible.

Now suppose $q<N/32$. Each $U$ group contains a $Q$, so $g_U\le q$ and $g_W>N/32$ by (4). Choose a $W$ group with at most $32$ edges. Let $a,b$ count its $P,T$ edges and $X$ be its length. We have $r\le tq/p<t/8$ and $c-1\le r^2/2<0.008$. Hence

$$
|a-b|\le a(c-1)+\delta X\le32(c-1)+32tc\delta<1 .
$$

Thus $a=b$ and actual length balance gives $c\le t$, so $r^2\le R-1$. Choose any $V$ group containing a $Q$, of length $Y$ and counts $p_0,q_0,d_0$. From (3),

$$
|p_0-d_0+rq_0|\le\delta Y+(c-1)d_0\le2\delta Y .
$$

Since $Y\le tcN$ and $rq_0\le rB=r^2A\le tN(R-1)$, we get $|p_0-d_0|<1$, hence $p_0=d_0$. It follows that $0<r\le2\delta Y$. Each $U$ group has a long $Q$ leg of length at least one, so perpendicularity gives $Y\le F$. But $F\le RNr/2$, giving $r\le\delta RNr$, a contradiction. This proves Theorem A.

## 4. Integer layers for right triangles

For the two existence claims we argue by contradiction along a sequence for which

$$
u=N(R-1)\longrightarrow0,\qquad N\delta\le u/2\longrightarrow0.
$$

Then $N\to\infty$ by [the general bound in Part 1](00-theorem.md#1-the-problem-and-the-results). We may pass to subsequences throughout. Write $O$ and $o$ relative to this sequence, with uniform estimates over groups unless otherwise indicated.

Use a scalene right triangle with counterclockwise edges $1,ir,-(1+ir)$ in the complex plane. Put

$$
0<r<1,\qquad c=\sqrt{1+r^2},\qquad
\theta=\arctan r,\qquad \eta=e^{i\theta}=(1+ir)/c,\qquad
F=\frac r2\sum_i s_i^2\le\frac{RNr}{2}.
$$

For group $g$ write $v_g=(L_g,S_g,H_g)$ for the signed counts of long legs, short legs and hypotenuses, reading each tile counterclockwise. On reversing the positive direction of an axis, reverse all three signs. Section 1 gives

$$
|L_g+rS_g+cH_g|\le\delta\ell_g . \tag{5}
$$

### Lifting the directions

A layer $j$ represents the two axes $\eta^j,i\eta^j$ after a common rotation. We seek integer labels on the groups so the legs of a direct tile are at the same layer $j$ and its hypotenuse is at $j+1$. For a reflected tile with legs at $j$ the hypotenuse must be at $j-1$. Different layer labels may represent the same physical pair of axes.

Let $d$ be the order of $\theta$ modulo $\pi/2$. We first show that the labels exist for $d\ge8$ or $d=\infty$. At each vertex other than a corner of the frame omit straight angles. Pair adjacent frame corners, using each once. This gives rows of tile angles summing to $s\pi$ with $s=1$ or $2$. If the counts of $\theta,\pi/2-\theta,\pi/2$ in a row are $n_1,n_2,n_3$, then

$$
(n_1-n_2)\theta=(2s-n_2-n_3)\pi/2,\qquad n_2\le7.
$$

Thus $n_1-n_2$ cannot be negative. Its sum over all rows is zero, since every triangle supplies one of each acute angle. There is equality in every row, for either pairing of adjacent corners.

Subdivide the edges at all vertices. From one incident segment to the next in counterclockwise order at a vertex, record $+1$ across $\theta$, $-1$ across $\pi/2-\theta$, and zero across a right or straight angle. At a frame corner give the exterior sector the negative of the sum on the inside. These increments record direction changes modulo $\pi/2$ in units of $\theta$. They sum to zero around every vertex, around every tile and around the exterior. For the last assertion use the adjacent-corner equalities.

To see path independence, place a node at the midpoint of each subdivided segment and join consecutive nodes around a vertex by arcs through the corresponding sectors. The face walks of this connected plane graph, one for each vertex, tile and the exterior, generate its closed walks as integer cycles. Integrating the increments therefore gives integer labels. A straight sector keeps the same label along a passing edge, including at a T-junction. Opposite walls have the same label since adjacent corner increments cancel. Thus each comparison group has one label. Reading the angles of the prototile gives exactly the rule for direct and reflected tiles above.

### The integer counts and their weighted versions

Whenever a lift exists, shift the smallest occupied label to zero. Call the sets of direct and reflected tiles with legs at $j$ respectively $\mathcal A_j,\mathcal B_j$. At unit scale their similarities have the form $z\mapsto p\eta^j z$ and $z\mapsto p\eta^j\bar z$ up to translation, with phase $p\in\{1,i,-1,-i\}$. Let $A_j,B_j$ be the sums of these phases in the two sets. A hat means weighting each summand by its actual scale.

Add the integer rows in layer $j$, putting the counts on the first axis in the real part and those on the second axis in the imaginary part. Remembering to reverse the boundary reading on reflection gives

$$
(L_j,S_j,H_j)=(A_j-B_j,\ i(A_j+B_j),\ -A_{j-1}+B_{j+1}).
$$

Define

$$
M_g=L_g+H_g,\qquad X_j=A_j+B_{j+1},\qquad
Y_j=A_j+B_j,\qquad E_j=\eta A_j+B_{j+1}.
$$

The layer totals satisfy

$$
M_j=X_j-X_{j-1},\qquad S_j=iY_j,\qquad
Y_j=A_j-A_{j-1}+X_{j-1}. \tag{6}
$$

Actual length balance says $0=\widehat L_j+r\widehat S_j+c\widehat H_j=c(\widehat E_j-\eta^{-1}\widehat E_{j-1})$. All sequences have finite support. Hence

$$
\widehat E_j=0,\qquad
\sum_j|E_j|\le N\delta,\qquad
\sum_j|X_j|\le rN+N\delta . \tag{7}
$$

The last estimate uses $X_j=(1-\eta)A_j+E_j$ and $|1-\eta|\le r$. Also $\sum_j X_j$ is a sum of $N$ Gaussian units. Its real and imaginary parts have odd sum.

**Rank lemma.** In an odd tiling with an integer lift the rows $v_g$ span $\mathbb R^3$.

Indeed, otherwise there is a nonzero integral kernel vector $(x,y,z)$. Put $q=x+iy$ and form Laurent polynomials $A(T)=\sum_j A_jT^j$ and $B(T)=\sum_j B_jT^j$. The layer totals give

$$
(q-zT)A(T)=(\bar q-zT^{-1})B(T).
$$

In the Gaussian integers divide $q,\bar q,z$ by their largest common power of $1+i$, then reduce modulo $1+i$. Conjugation preserves divisibility by this prime, so the first two quotients have the same residue $\epsilon$ in $\mathbb F_2$. The third has residue $\xi$, and $\epsilon,\xi$ are not both zero. If they differ, put $T=1$. If both are one, first cancel $1+T$ in the Laurent polynomial ring, using $1+T^{-1}=T^{-1}(1+T)$, then put $T=1$. Either way $A(1)=B(1)$ modulo $1+i$. Every unit reduces to one, so the two sets of tiles have the same parity, a contradiction.

### The thin limit

We need the following exclusion without any restriction on orientations.

**Lemma.** It is impossible to have both $u\to0$ and $Nr^2\to0$.

In such a sequence $r\to0$, so integer lifts exist eventually. Since $|M_g|\le2\ell_g$ and $|H_g|\le\ell_g$, eliminating the $M$ terms between two instances of (5) gives

$$
r|M_gS_f-M_fS_g|\le O(\delta+c-1)\ell_g\ell_f.
$$

Whenever $|\sin\psi|$ is bounded below, (2) bounds the integer determinant in absolute value by $O(N(\delta+r^2))=o(1)$. Thus those two rows $(M,S)$ are dependent.

Set $D=\lfloor 1/(4r)\rfloor$ and partition the integer line into consecutive blocks of $D$ indices. By (7), $\sum|X_j|=o(D)$ and $\sum|E_j|=o(1)$. There are only $o(D)$ indices in the entire line at which $X_j\ne0$ or $|E_j|\ge r/4$, since $X_j$ is a Gaussian integer. Choose one index $k$ outside this set in each block. At every chosen index $X_k=0$ and also $A_k=0$, by $|1-\eta|\ge r/c$ and integrality.

For consecutive choices $k,l$ consider the layers $k<j\le l$. The sine between any first axis and any second axis there is at least $\cos(2D\theta)\ge\cos(1/2)$. If both kinds of axis carry nonzero rows $(M,S)$, all rows are collinear by the determinant bound. If $M$ vanishes throughout, $X_j=0$ throughout by (6). Otherwise $S=\kappa M$ throughout, giving

$$
i\sum_{k<j\le l}Y_j=\kappa(X_l-X_k)=0,\qquad
\sum_{k\le j<l}X_j=0
$$

by (6) and $A_k=A_l=0$. If only first axes carry nonzero rows, $\Im M_j=0$ gives $\Im X_j=0$ throughout, and $\Im S_j=0$ gives $\Re Y_j=0$. The same telescoping proves the sum of $X_j$ vanishes. Interchanging real and imaginary parts treats the other case.

Summing over the intervals gives $\sum_jX_j=0$, contradicting odd parity. This proves the lemma.

## 5. A condition on just the first layer

Here is a stronger version of Theorem B when integer layers exist. For any fixed $K>0$ suppose

$$
n=|\mathcal A_0|>0,\qquad
\mathcal A_0\text{ contains no half-turn pair},\qquad
|\mathcal B_1|\le Kn. \tag{8}
$$

Then $N(R-1)$ has a positive lower bound depending only on $K$. All other sets may contain half-turn pairs. Reflecting the drawing allows the same test at the opposite end.

Indeed, suppose $u\to0$ under (8). Only the legs of $\mathcal A_0$ and the hypotenuses of $\mathcal B_1$ contribute to layer zero. Write $A_0=a+ib$. Absence of half-turn pairs gives $|a|+|b|=n$, with at most two phases present. The two axes have total leg counts

$$
(L,S)=(a,-b),\qquad (L,S)=(b,a). \tag{9}
$$

Within each component there is no cancellation. The right angle of every tile in $\mathcal A_0$ is an endpoint of at least one leg group. By §1 the two phases thus require at least $n/8$ groups containing legs. There are at most $(2+K)n$ edges in the layer. Some group of at most $8(2+K)$ edges therefore has a nonzero row. Take a subsequence on which this row $v$ is fixed and $\theta\to\theta_*$.

If $\theta_*=0$, then $v_L+r v_S+c v_H=O_K(\delta)$ gives $v_L=-v_H$. For $v_S\ne0$ this forces $r=O_K(\delta)$ since $c-1=O(r^2)$. Otherwise $v_H\ne0$ and $c-1=O_K(\delta)$. Both give $Nr^2\to0$, excluded by §4.

### How a short group constrains a whole axis

We may now assume $r$ bounded below. For any groups $g,f$ replace the first column of the three-row determinant by the linear combination of its columns with coefficients $1,r,c$. By (5) the new entries are $O(\delta)$ times the corresponding group lengths. All other entries are bounded by constant multiples of those lengths. The first row comes from a bounded number of edges, so

$$
|\det(v,v_g,v_f)|\le O(\delta\ell_g\ell_f). \tag{10}
$$

By (2) this integer is zero whenever the two axes have sine bounded below. Also, for any fixed bound on the number of edges, eventually every group within the bound has row parallel to $v$, allowing the zero row. Indeed, for a second bounded row (10) vanishes against every third row, as all lengths are $O(N)$ and $N\delta\to0$. Independence of the two bounded rows would violate the rank lemma.

On at least one axis of layer zero every row is parallel to $v$. Otherwise take a row on each axis whose image in $\mathbb R^3/\mathbb Rv$ is nonzero. By (10) these two images are collinear. Every other group makes an angle of sine at least $1/\sqrt2$ with one of those axes. Its image must lie on the same line, again contradicting rank three.

Call the axis with all rows parallel to $v$ vertical, rotating coordinates by a quarter-turn if necessary. By (9) the leg components of $v$ are parallel to $(b,a)\ne0$. Every horizontal group containing legs has leg components with strictly positive dot product with $(a,-b)$, by the sign information in (9). None is parallel to $v$. The minimum edge count of these horizontal groups must therefore tend to infinity. As their total number of edges is $O_K(n)$, there are only $o(n)$ such groups. All but $o(n)$ right angles of $\mathcal A_0$ must occur at endpoints of vertical groups.

Reduce $v$ to a primitive integer vector. Every vertical group containing legs has $k|v_L|$ long and $k|v_S|$ short legs for a positive integer $k$. For either kind, all these legs come from the same orientation, have the same sign and have the right angle at the same end in their direction of travel. At most one of them can put its right angle at a physical endpoint of the group. This is true for a wall pair too, since equally directed edges lie on the same wall. If either $|v_L|$ or $|v_S|$ were at least two, that kind would form a fixed positive fraction of the $n$ vertical legs and at least half of them would fail the endpoint condition. Hence

$$
|v_L|,|v_S|\le1,\qquad
v_L\cos\theta_*+v_S\sin\theta_*+v_H=0 .
$$

For $0<\theta_*<\pi/4$ the nonzero leg combination cannot be an integer. A single term or the absolute difference lies strictly between zero and one, and the sum lies strictly between one and two. At $\theta_*=\pi/4$ the only possibility is $v_H=0$ and $v_L=-v_S=\pm1$. The original short group now gives $1-r=O_K(\delta)$.

### Returning to the isosceles case

Recompute all directions using the same layer labels with $\theta=\pi/4$, and the unit lengths $1,1,\sqrt2$. This is just a new set of directed edge vectors. Each triangle still closes. The layer span is at most $N$, since tiles use adjacent layers and a path of positive-length contacts joins any two tiles. Thus all directions change by $O_K(N\delta)=o(1)$ and each recomputed group discrepancy is $O_K(\delta\ell_g)$ by (5).

On the four recomputed axes, after signs are aligned, the total discrepancies cannot all vanish. Otherwise the coefficients of $\sqrt2$ would vanish separately on each axis and the number of hypotenuses would be even. Closure forces nonzero totals on at least three axes. Choose a group with nonzero discrepancy on each of two such axes. Their original directions have sine bounded away from zero. For each discrepancy $w\in\mathbb Z+\sqrt2\mathbb Z$ its conjugate is $O(\ell_g)$, so

$$
1\le |ww'|\le O_K(\delta\ell_g^2).
$$

Taking the geometric mean and applying (2) gives $1\le O_K(N\delta)$, the final contradiction under (8).

When no half-turn pair occurs anywhere, (7) gives $\widehat B_1=-\eta\widehat A_0$. Each set has at most two perpendicular phases, so its weighted phase sum has magnitude at least its cardinality divided by $\sqrt2$. Hence $\mathcal A_0$ is nonempty and $|\mathcal B_1|\le\sqrt2\,t|\mathcal A_0|$. Along any sequence with $u\to0$ this gives (8) with $K=2$ eventually. This proves Theorem B whenever there is an integer lift.

## 6. The remaining finite orders

It remains to prove Theorem B without assuming a lift. By §4 we need only the finitely many angles of order $d\le7$ modulo $\pi/2$. The cases $d=2,3$ are $\theta=\pi/4,\pi/6$ of §3. On a subsequence take the angle fixed with $d=4,5,6$ or $7$.

The numbers $1,r,c$ are linearly independent over $\mathbb Q$. Otherwise dividing a rational relation by $c$ gives a relation among $\cos\theta,\sin\theta,1$, so $\eta$ satisfies a nonzero polynomial of degree at most two over $\mathbb Q(i)$. The roots of unity generated by $i$ and $\eta$ form a group of order $4d$, by the definition of $d$. The cyclotomic degree formula gives $[\mathbb Q(i,\eta):\mathbb Q]=\varphi(4d)$, respectively $8,8,8,12$, exceeding four.

Use the actual axes in this finite orbit. Connectivity across contacts places every tile in the orbit, and there are only finitely many orientations. For every fixed integer $J$, groups of at most $J$ edges eventually have zero count row by (5), since only finitely many count triples are possible and $\delta\to0$. There are at most $3N/J$ larger groups. Letting $J$ increase shows that only $o(N)$ groups have nonzero rows.

### A leg without an opposite partner

Every orientation present has a leg for which no edge of the same kind in the opposite direction occurs. Indeed, for a direct tile of phase $p$ on a leg pair, the opposite direct phase is forbidden. An opposite long leg requires reflected phase $p$, while an opposite short leg requires reflected phase $-p$. Those phases would themselves make a half-turn pair. The same argument applies to a reflected tile.

Choose such a leg for each orientation. Its group has nonzero row. Since there are only finitely many orientations and each group has at most four physical endpoints, all but $o(N)$ chosen legs have both ends in the relative interior of their groups. For these tiles the other two edges each have an endpoint of their own group at the corresponding vertex. Applying the endpoint count again, all but $o(N)$ tiles have both other edges in groups with zero row. In particular this holds for almost all hypotenuses.

### Frequencies on the finite orbit

Take a subsequence with limiting frequencies for all orientations. For $0\le j<d$ let $A_j^*,B_j^*$ be the limits of the two phase sums divided by $N$. If $\eta^d=i^h$, extend the indices to all integers by multiplying both sums by $i^{-h}$ when $j$ increases by $d$. This keeps the physical phase unchanged. The hypotenuse counts cancel in zero rows, so

$$
A_{j-1}^*=B_{j+1}^* . \tag{11}
$$

An orientation of positive frequency must have an opposite partner on its other leg. Indeed all but $o(N)$ copies of that leg are in zero rows. For a given directed leg and kind, the opposite partner is unique by the exclusion of half-turn pairs, and it must occur with positive frequency. That partner has to choose its *other* leg as the one without a partner. Thus all but $o(N)$ of its matching legs are also in zero rows. The two frequencies are equal by counting those matched legs.

For a phase $p$ the partner has the other handedness and phase $p$ or $-p$. At most one phase of each opposite pair occurs in either handedness. Consequently we have the two separate equalities

$$
|\Re A_j^*|=|\Re B_j^*|,\qquad |\Im A_j^*|=|\Im B_j^*|.
$$

Restoring actual scales leaves the normalized limits unchanged. By (11) the hypotenuse terms vanish in the limiting length balance. Thus

$$
(1+ir)A_j^*=(1-ir)B_j^*,\qquad B_j^*=\eta^2 A_j^* .
$$

Some $A_j^*$ is nonzero since positive frequencies occur, there is no half-turn pair, and the matched orientations come in both handednesses. As $0<2\theta<\pi/2$, equality of the two coordinate magnitudes forces $B_j^*=\pm\overline{A_j^*}$, hence $\arg A_j^*\equiv-\theta\pmod{\pi/2}$. But (11) also gives $A_{j+2}^*=\eta^{-2}A_j^*\ne0$. Applying the same argument at $j+2$ would give $2\theta\equiv0\pmod{\pi/2}$, impossible. This completes Theorem B.

## 7. Four actual orientations with one half-turn pair

We finish Theorem C. Section 2 disposes of nonright triangles, §3 of isosceles right triangles, and Theorem B of right triangles without a half-turn pair. With at most four orientations and a half-turn pair there are at most three net orientations. Zero net orientations give (1), and one or two are impossible by the support argument in §2. Thus we have exactly the three classes in (3). One class contains two opposite orientations. Each of the other two contains just the indicated orientation. Call them the doubled class and the two single classes.

As before suppose $u\to0$. Fix which class is doubled on a subsequence. Let $a,b,d$ be the signed counts for $P,Q,T$, subtracting the opposite orientation in the doubled class. Here $d$ denotes a tile count. Write $H=A$. Then

$$
a=H+o(1),\qquad b=rH+o(1),\qquad d=cH+o(1),\qquad
a+b+d\equiv N\pmod2 . \tag{12}
$$

The errors are at most $N\delta$, even for the doubled class. A bounded subsequence of $H$ would give $a^2+b^2-d^2=o(1)$, impossible since this is an odd integer. Thus $H\to\infty$.

### The leg ratio stays bounded below

In this case all three net counts are comparable to $H$. The two single classes have this order of magnitude in actual tiles too. We first show that no nonzero group row can have a bounded number of edges along a subsequence.

To prove it, order the columns by long leg, short leg and hypotenuse. The four total count rows obtained from (3) on $U,V,W,Z$ are

$$
(-b,a,0),\quad (a,b,-d),\quad (-d,0,a),\quad (0,-d,b).
$$

The determinant of the first three is $-a(a^2+b^2-d^2)\ne0$ by (12). If $v$ is a nonzero row of a group with a bounded number of edges, two of the total rows must have independent images modulo $\mathbb Rv$. But any two distinct axes here make an angle with sine bounded below, since the two perpendicular pairs differ by $\theta$ up to sign and a quarter-turn. The estimate (10), which uses only (2) and (5), gives zero determinant with $v$ for every pair of group rows on these two axes. Summing over both axes contradicts independence.

The axes $U,W,Z$ compare the three different pairs of classes. On the one shared by the two single classes every group has nonzero row, since the two kinds of edges are different and neither class has opposite copies. The total number of edges there is $O(H)$, so the number of groups is $o(H)$. For each single class use the corner between this side and its other side among $U,W,Z$. The endpoint count of §1 forces at least a fixed positive multiple of $H$ groups containing that class on the latter axis, where it faces the doubled class.

On each of these latter axes choose a group with bounded single-class count $x>0$ and length $O(N/H)$. Both bounds hold simultaneously by minimizing $x+(H/N)\ell_g$, whose average over the indicated groups is bounded. Write $y$ for the signed count from the doubled class and $X,Y$ for the two global signed counts. If the respective unit edge lengths are $l_1,l_2$, then

$$
|l_1x-l_2y|=O(\delta N/H),\qquad
|l_1X-l_2Y|=O(\delta N).
$$

Both lengths are bounded below, so $y$ is bounded and positive. Eliminating $l_1$ gives $|xY-yX|=O(\delta N)=o(1)$, hence exact equality of the two ratios. The two comparisons restrict $a:b:d$ to a finite set of rational ratios. Fix one on a subsequence. By (12) and $A^2+B^2=C^2$ this ratio must be Pythagorean, contrary to odd parity.

### The leg ratio tends to zero

At least one of $P,T$ is a single class. Choose one and call it $D_0$. Its count is $(1+o(1))H$. Consider its short leg, on $U$ or $Z$. Each group containing such a leg has length at most $F$ by (2), using a perpendicular long leg of the same tile. Only $Q$ can face $D_0$ on this axis. The error in unit lengths is at most $\delta F=o(r)$. Thus the signed $Q$ count there cannot vanish, since even one short leg contributes $r$. As the $Q$ edge has unit length one or $c$, each such group contains at least $(1-o(1))/r$ copies of $D_0$.

There are therefore only $O(rH)$ of these groups. Count the endpoints at the intersection of this leg and the $W$ side. At least a fixed positive multiple of $H$ groups on $W$ contain $D_0$. As above take one with bounded $D_0$ count and length $O(N/H)$. Its signed counts $a_g,d_g$ satisfy

$$
|ca_g-d_g|\le O(\delta N/H).
$$

One count is positive and bounded, so the other is bounded too. Since $c\to1$ they are equal and positive eventually. In particular

$$
(c-1)H=o(1). \tag{13}
$$

If $Q$ is doubled, both $P,T$ are single. The selected group compares equal counts of edges of lengths $c$ and one at unit scale. Actual equality therefore requires $c\le t$, giving $Nr^2\le u\to0$, excluded by the thin-limit lemma.

Otherwise $Q$ is single. From $b\ge1$, (12) and (13) we have $b\sim rH$ and $rb=o(1)$. For each $V$ group containing a $Q$, the perpendicular long leg of this tile again gives $\ell_g\le F$. Thus

$$
|a_g+r b_g-cd_g|\le\delta F=o(r).
$$

Here $rb_g\le rb=o(1)$, and whichever of $a_g,d_g$ comes from a single class is $O(H)$. Hence both are $O(H)$. By (13) we obtain $a_g-d_g=o(1)$, so they are exactly equal. Their common value comes from the single class among $P,T$ and has sum over these groups at most $(1+o(1))H$. There are at most $b$ groups in the sum, and all $Q$ tiles contribute. Consequently

$$
rb\le(c-1)(1+o(1))H+b\delta F.
$$

But $b\delta F=o(rb)$, $rb\sim r^2H$ and $c-1=r^2/(c+1)\sim r^2/2$. This is impossible. Both subsequence alternatives are excluded, proving Theorem C.
