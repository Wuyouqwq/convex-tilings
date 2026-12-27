# How many congruent triangles can tile a rectangle?

Fix a triangle shape $T$ and a positive aspect ratio $r$. Write $\Sigma_r(T)$ for the positive integers $N$ such that some rectangle of ratio $r$ is tiled by $N$ congruent copies of $T$. Equivalently, fix the rectangle and allow a common scale for the tiles at each count. Flips, arbitrary rotations and partial contacts are allowed.

A **sequence** below means the full set $\{Ck^2:k=1,2,\ldots\}$ for a positive integer $C$. Two numbers are in the same square class when their ratio is a rational square.

**Theorem.** The spectrum $\Sigma_r(T)$ is a union of at most eight sequences with finitely many terms deleted. For irrational $r$ at most four suffice. Both bounds are sharp. The minimum number of deletions can be arbitrarily large even among examples requiring all eight sequences.

The shape input is [Laczkovich, *Tilings of convex polygons with congruent triangles*, Theorem 3.6](https://doi.org/10.1007/s00454-012-9404-x). The tile must be right-angled, and the aspect ratio must be a rational multiple of the ratio of its legs in some order. If either condition fails the spectrum is empty. We derive the integer scales below. A second note gives an [exact criterion when the hypotenuse and one leg are commensurable](Irrational-Leg.md), and another gives [all heights for each Pythagorean triangle](Pythagorean.md).

## 1. Divisibility by each whole leg

Suppose first that the legs are commensurable. Normalize them to coprime integers $p\le q$ and put $D=p^2+q^2,\ L=\sqrt D$. Every wall is a sum of full edges, hence of the form $x+yL$ with $x,y$ nonnegative integers. Because the area is rational, if $L$ is irrational the two nonnegative cross terms of the product must vanish. Thus the box sides are $m\lambda,n\lambda$ with $m,n$ positive integers and

$$
\lambda=1\quad\text{or, when }L\notin\mathbb Q,\quad\lambda=L.
$$

**Leg lemma.** Each of $p,q$ divides at least one of $m,n$. They may divide the same coefficient.

**Proof.** Suppose $p>1$. Reduce $G=\mathbb Z[L,1/D]$ modulo $p$ by sending irrational $L$ to $q$, compatible with $L^2=D\equiv q^2\pmod p$. For integral $L$ use its ordinary residue. Both $L$ and $q$ map to units. Unit vectors of all tile sides belong to $G^2$, since rotations within a tile use only right angles and sines and cosines of absolute values $p/L,q/L$. Directions propagate from the box through interval contacts. Connectivity follows by taking a generic path between interiors avoiding all vertices.

After reduction, any unit direction has one zero coordinate and one unit coordinate. Color the line by the position of that unit. Reversal preserves the color and a right angle changes it. In the vector sum around a triangle the $p$-leg vanishes, so the other two sides have the same color. Precisely the two angles at the ends of the $p$-leg change color.

Make a multigraph from all whole $p$-legs, keeping coincident copies and joining only their actual endpoints. Around an interior vertex the number of color changes is even, and likewise along a straight wall. A side crossing a T-junction contributes a straight angle and no color change. At each box corner the two wall colors differ, so the degree is odd. Some graph path joins two different box corners. Every step reduces to zero and $\lambda$ is a unit, so $p\mid m$ or $p\mid n$. Exchange the legs for the other assertion. Divisibility by one is automatic. $\square$

Put $\mathcal S=\langle p,q\rangle$, the additive semigroup of nonnegative integer combinations. If $m,n\in\mathcal S$, the leg lemma suffices. At scale one, assign the legs to separate axes if possible and cut a grid of $p\times q$ rectangles diagonally. If the legs are assigned to the same axis, that dimension is a multiple of $pq$ and the other can be split into strips of widths $p$ and $q$.

For scale $L$, enlarge this construction by $L$ and drop the altitude to the hypotenuse in each enlarged triangle. The resulting two triangles have similarity factors $p$ and $q$ relative to the tile, since their hypotenuses are $pL,qL$. A triangle enlarged by any integer $j$ splits into $j^2$ original copies by equal subdivision and parallels to its sides. Thus each enlarged triangle gives $D$ tiles.

Every integer $m\ge(p-1)(q-1)$ belongs to $\mathcal S$. Choose $0\le j<p$ with $m\equiv jq\pmod p$. Then $m-jq>-p$ is a multiple of $p$, hence nonnegative. The semigroup test need not be necessary at smaller sizes, as the [$38\times60$ example](Pythagorean.md) shows.

**Square corollary.** The complete list of side and count pairs is

$$
(S,N)=(pqk,2pqk^2)\quad\text{or}\quad(pqLk,2pqDk^2),\qquad k\ge1.
$$

Indeed both legs must divide the same coefficient and both constructions apply. The second family is contained in the first for integer $L$, and the two are disjoint otherwise.

## 2. Irrational leg ratio and the walls

If the hypotenuse is commensurable with one leg, scale those two lengths to coprime integers $h,c$ with $h<c$. The remaining leg is $a=\sqrt{c^2-h^2}$ irrational. The [irrational-leg theorem](Irrational-Leg.md) proves that, up to swapping axes, the dimensions are $w,ia$ with $w,i$ positive integers. Necessarily $h\mid w$ or $h\mid i$. A grid suffices if $h\mid w$, and otherwise $h\mid i$ suffices as soon as $w\ge h^2+(h-1)c$.

It remains to show that if the hypotenuse is incommensurable with **both** legs, some diagonal grid always works at the same dimensions. We give the details since rational proportionality alone would not imply integer multiples. The following argument follows the angle and boundary methods of Laczkovich, Lemmas 3.8 and 9.1 in the paper above.

### An imbalance of acute angles

Let $\alpha>\beta$ be the acute angles. If their multiplicities ever differ, some point has more $\alpha$ angles, by equality of the total counts. Cancel complementary pairs, right angles and straight angles in its angle sum. What remains is $m\alpha=s\pi/2$ for $1\le s\le4$. Since $\pi/4<\alpha<\pi/2$, the possibilities for $s/m$ are

$$
2/3,\quad3/4,\quad3/5,\quad4/5,\quad4/7.
$$

The first makes one leg half the hypotenuse, already excluded. Normalize the hypotenuse to one and denote the legs by $u,v$. Each wall has length $xu+yv+z$ with nonnegative integer coefficients. Use primed letters for the adjacent wall. Their product equals $Nuv/2$.

For $\alpha=3\pi/8$ take $u=\cos\alpha,\ v=u(1+\sqrt2)$. Here $u^2=(2-\sqrt2)/4$ has norm $1/8$ in $K=\mathbb Q(\sqrt2)$, which is not a rational square, so $u\notin K$. The area is in $K$. The $uK$ component forces all cross terms between a leg and a hypotenuse to vanish by nonnegativity. Two all-hypotenuse walls are impossible since $uv$ is irrational. Thus $z=z'=0$. Divide the area identity by $u^2$ and use $(v/u)^2=1+2v/u$. The constant part gives $xx'+yy'=0$, forcing different pure legs on the two walls.

For the last three angles choose $u$ to be the leg of smaller algebraic degree. Then $u$ is irrational, $v^2=1-u^2\in\mathbb Q(u)$ and $v\notin\mathbb Q(u)$. Indeed the orders of the primitive roots of unity whose real parts give $(u,v)$ are respectively $(10,20),(5,20),(7,28)$, and their real parts have degrees $\varphi(n)/2$. In particular for $3\pi/10$ the smaller degree belongs to the sine. Comparing constant parts over $\mathbb Q(u)$ gives

$$
(xu+z)(x'u+z')+yy'v^2=0.
$$

One wall consists of $v$ alone and the other has length $xu+z$. Substitution and irrationality of $u$ force $z=0$. Again the box dimensions are separate integer multiples of the two legs.

### Balanced acute angles everywhere

Call the legs $a,b$ and the hypotenuse $c$. Choose a leg, say $a$, outside the nonnegative rational span of $b,c$. Such a leg exists. Otherwise substitute $b=sa+tc$ in $a=ub+vc$ with nonnegative rational coefficients. Either $(1-us)a=(ut+v)c$ gives commensurability, or $us=1$ and $t=v=0$ give rational leg ratio.

Color each tile edge according to whether it has length $a$. The two sides of a shared ray may initially disagree. Inside each tile the angle changes color at the right angle and at exactly one of its acute angles. Balance implies two such changes in a straight sector and one in a box corner.

At an endpoint of a maximal internal straight seam, suppose the first edges on its two sides disagree. Follow the initial run of $a$-edges on its marked side. The run must switch color before the end and the first switch cannot be a simultaneous division on both sides. Otherwise $ka=ja+ub+vc$ with nonnegative integers and $u+v>0$, contrary to the choice of $a$. Draw a directed edge from the seam endpoint to the first switch.

Each target is a T-junction and has indegree at most one. The passing tile fixes the line and the change from marked to unmarked fixes the direction of arrival. On the free half-turn at the target, the two outer colors differ while two changes occur within tile angles. Some intervening contact ray therefore has disagreeing colors. Its reverse enters the passing tile, so it starts another maximal seam and supplies an outgoing edge. In a finite directed graph with indegree at most one, if every target has an outgoing edge, no other vertex can have one. In particular there are no outgoing edges on the box boundary.

Along an open wall the two changes within the half-turn now imply matching wall colors. At corners the single change forces adjacent walls to differ. Thus one dimension is $ia$ for a positive integer $i$, and the other uses only $b,c$. Area makes it $Nb/(2i)$. Since $c/b$ is irrational, it must consist exclusively of $b$-edges. This proves the grid assertion about existence, without requiring the given tiling itself to be a grid.

## 3. Counting sequences

### Rational aspect ratio

Write $r=u/v$ in lowest terms. The legs must be commensurable. In each allowed scale $\lambda$, write $m=ut,\ n=vt$. For independent choices $x,y\in\{u,v\}$ set

$$
d=\operatorname{lcm}\left(\frac p{\gcd(p,x)},\frac q{\gcd(q,y)}\right).
$$

The leg lemma is equivalent to requiring that at least one such $d$ divide $t$. Substitution of $t=dk$ in the area gives

$$
N=\frac{2uv\lambda^2d^2}{pq}\,k^2.
$$

The coefficient is integral because $p,q$ are coprime and each divides $uvd$. At most four assignments at each of two scales give at most eight sequences. Only terms with $t\min(u,v)<(p-1)(q-1)$ need further testing.

### Irrational aspect ratio

If the hypotenuse is incommensurable with both legs $a,b$, reduce each rational member of $rb/a,ra/b$ to $u/v$. Its grid gives the entire sequence $2uvk^2$, with no deletions.

For legs $h,a$ and hypotenuse $c$ as in Section 2, the two orders of the dimensions give $w/i=ra$ or $a/r$. Reduce each rational value to $u/v$, and put $(w,i)=(u,v)t$. Take

$$
d\in\left\{\frac h{\gcd(h,u)},\frac h{\gcd(h,v)}\right\},\qquad
t=dk,\qquad N=\frac{2uvd^2}{h}k^2.
$$

There are at most four sequences. Only $ut<h^2+(h-1)c$ with $h\nmid ut$ can require deletion, and the [sharp width criterion](Irrational-Leg.md) decides these terms directly.

For either type of ratio the finitely many remaining algebraic boxes can also be decided by a terminating geometric search. In the closure of the remaining positive-area region, choose a vertex maximizing a generic linear functional separating its vertices. An unfilled sector there has angle strictly less than a half-turn. A tile bordering one chosen outgoing ray in the sector must have a genuine corner there. Try all vertex choices and both incident sides along that ray, rejecting overlaps and excursions from the box. Recursion stops at the area count. Each step has finitely many candidates and uses exact algebraic comparisons. The argument assumes the exact shape and rationality data are given.

## 4. Why the bounds cannot be reduced

Suppose one square class eventually consists of $Ct^2$ for integers $t$ divisible by at least one of pairwise incomparable steps $d_1,\ldots,d_j$ under divisibility. Any sequence in that class used in a finite representation must have coefficient $Cs^2$ with rational $s>0$. Since $sk$ must be integral for every sufficiently large $k$, $s$ is an integer. Testing large prime indices $k$ coprime to all $d_i$ forces some $d_i\mid s$. Conversely the infinitely many terms with $t=d_i\ell$ for large primes $\ell$ must be covered infinitely often by one sequence, forcing $s\mid d_i$. Incomparability gives $s=d_i$. Thus every step is indispensable.

**Eight sequences.** Take primes $3<P<Q$, legs $2P,3Q$, and $r=6/(PQ)$. Then $D=4P^2+9Q^2\equiv5\pmod8$, so the two scales give distinct classes $2t^2$ and $2Dt^2$. Each eventually requires

$$
(2\mid t\ \text{or}\ P\mid t)
\quad\text{and}\quad
(3\mid t\ \text{or}\ Q\mid t).
$$

The four incomparable steps are $6,2Q,3P,PQ$. At scale one the forced step $6$ includes $t=6j$ with $36j<2P$. That wall is shorter than every tile side. As $P$ increases these unavoidable deletions are unbounded.

**Four sequences.** Take $h=6,\ c=7,\ a=\sqrt{13}$ and $r=3\sqrt{13}/2$. The two orders give $(w,i)=(2,3)t$ and $(39,2)t$, hence $2t^2$ and $26t^2$. Each eventually requires $2\mid t$ or $3\mid t$. These steps are incomparable, and the classes differ. Thus all four sequences are needed. $\square$
