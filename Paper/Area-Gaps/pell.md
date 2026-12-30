# The sharp area gap for isosceles right triangles in a rectangle

[Contents](README.md) · [Area ratios and half-area subsets](00-theorem.md)

Tile a rectangle by $N=2m+1\ge3$ isosceles right triangles. Their sizes are arbitrary. Reflections, partial edge contacts and T-junctions are allowed. There are no other pieces. Write $R$ for the largest tile area divided by the smallest.

**Theorem.** Every such tiling satisfies

$$
\boxed{\displaystyle R\ge\frac{m+1}{m}=\frac{N+1}{N-1}.}
$$

For a prescribed rectangle and a prescribed odd count, equality is possible exactly when the aspect ratio is $1$ or $2$ and there are positive integers $p,q$ with

$$
N=p^2+2q^2,\qquad |p^2-2q^2|=1.
\tag{1}
$$

Thus one of $m,m+1$ is a square and the other twice a square. The equality tilings have $m+1$ tiles of area fraction $1/(N+1)$ and $m$ of fraction $1/(N-1)$. Put

$$
K=\frac{p(p-1)}2+q(q-1).
$$

The following counts are for a **fixed frame and unlabeled triangles**. A symmetry of the frame counts separately if it changes the set of triangles.

| Frame | Boundary separating the two sizes | Number of equality tilings |
| --- | --- | ---: |
| Square | One diagonal | $4\cdot 2^K$ |
| Rectangle of ratio $2:1$ | Two segments from the midpoint of one long side to the opposite corners | $2\cdot 2^K$ |

The area comparison in [the opening chapter](00-theorem.md) would give the inequality immediately if some whole tiles covered half the area. That assumption can fail even in a square, as the last example below shows. We first prove the inequality by counting edges on straight seams. Only at equality do we recover two halves made of whole tiles.

## 1. Four directions and two readings of a seam

Write the frame as $[0,W]\times[0,H]$ with $W\ge H$. The graph joining tiles that share a segment of positive length is connected. Indeed, connect any two interior points by a polygonal path inside the frame avoiding the finitely many tile vertices and crossing edges transversally. Starting from any boundary edge and propagating across these contacts shows that every tile edge makes a multiple of $45^\circ$ with the horizontal.

There are two classes of triangles. A tile of class $A$ has horizontal and vertical legs and a diagonal hypotenuse. A tile of class $B$ has diagonal legs and an axial hypotenuse. We also use $A,B$ for their counts.

Scale the entire picture so the shortest leg has length one. If $s_i$ is the leg length of tile $i$, then $1\le s_i\le\sqrt R$. At least one $s_i$ is one. Thus

$$
S=\sum_i s_i^2=2WH\le 1+2mR.
\tag{2}
$$

**Actual chains.** Fix a direction. On each supporting line in this direction other than a frame wall, take the union of the full tile edges it contains. Use each connected component as a separate chain. It is a closed interval and every participating edge lies wholly in it. Indeed, an edge joining two components would connect them.

On either side of a chain the incident edges cover it without positive-length overlap. Overlap on the same side would give overlapping tile interiors. Away from the finite vertex set, coverage of the frame gives an edge on the other side as well. Thus both sides have the same total actual length $L$, at most the length of the frame chord. This is why we can count **whole original edges** even at T-junctions.

**Opposite walls.** For either axial direction also pair the two parallel frame walls. The two lists of tile edges covering them again have the same length $L$. This is a virtual pair used only in the count. Below, a *group* is either an actual chain with its two sides or a pair of opposite walls.

In each group read the lengths again, now counting a leg as $1$ and a hypotenuse as $\sqrt2$. Call the two formal lengths

$$
x=a_++\sqrt2\,b_+,\qquad y=a_-+\sqrt2\,b_-,
\qquad a_\pm,b_\pm\in\mathbb Z_{\ge0}.
$$

Here $a_\pm$ count legs and $b_\pm$ count hypotenuses. This reading makes no change to the actual tiling. We call a group balanced if $x=y$, and mismatched otherwise. Balance is equivalent to equality of the two leg counts and equality of the two hypotenuse counts. In a mismatch label the sides so that $x>y$. The scale bounds give

$$
x\le L\le\sqrt R\,y,\qquad R\ge x^2/y^2.
\tag{3}
$$

Say that a mismatch is *pure* if one side consists entirely of legs and the other entirely of hypotenuses.

**Parity.** There is an axial mismatch. Otherwise the horizontal groups count each $A$ tile once by its horizontal leg, in balanced pairs. This makes $A$ even. Both axial directions together count each $B$ tile once by its hypotenuse, making $B$ even as well. This contradicts odd $N$.

There is also a diagonal mismatch. Balance on both diagonals makes $A$ even by counting hypotenuses, and balance on just one diagonal makes $B$ even by counting legs. In particular, if $A$ is odd each axial direction has a mismatch, and if $B$ is odd each diagonal direction has one.

## 2. The short-chain bound

**Lemma.** If a mismatched group has $L^2\le WH=S/2$, then $R\ge1+1/m$. At equality the group is pure and

$$
x^2=m+1,\qquad y^2=m,\qquad L=\sqrt{m+1}.
\tag{4}
$$

In particular (1) holds.

**Proof.** Write $\delta=x-y=a+\sqrt2\,b>0$ and let $\delta'=a-\sqrt2\,b$. The absolute norm

$$
n=|\delta\delta'|=|a^2-2b^2|
$$

is a positive integer. With $\Delta=x^2-y^2$, the triangle inequality gives

$$
\Delta=n\frac{x+y}{|\delta'|}\ge n\ge1.
\tag{5}
$$

Two elementary facts will also be used for longer groups. First,

$$
x+y-|\delta'|
=2\min\{a_++\sqrt2\,b_-,\ a_-+\sqrt2\,b_+\}.
\tag{6}
$$

In a pure group this vanishes, so $\Delta=n$. Otherwise both entries of the minimum are at least one, whence

$$
\Delta-n\ge\frac{2n}{|\delta'|}\ge\frac{2n}{x+y}.
\tag{7}
$$

Second, if $x=\sqrt R\,y$, both inequalities for $L$ in (3) are equalities. On the $x$ side every triangle then has the shortest leg, and on the $y$ side every triangle has the longest leg. Positivity of all the edge weights gives these statements term by term.

It suffices to consider

$$
R\le R_0=1+\frac1m.
$$

By (2) and the shortness hypothesis,

$$
x^2\le L^2\le mR+\tfrac12\le m+\tfrac32.
$$

Using (3) once more,

$$
\Delta\le x^2(1-1/R)
\le m(R-1)+\tfrac12(1-1/R)
\le1+\frac1{2(m+1)}.
\tag{8}
$$

In an impure group (7) would give

$$
\Delta-n\ge\frac2{x+y}\ge\frac1{\sqrt{m+3/2}}
>\frac1{2(m+1)},
$$

contradicting (8). Thus the group is pure and $n=\Delta=1$. The squares $x^2,y^2$ are integers, one a square and the other twice a square. Now $x^2\le m+1$ and $y^2\le m$, so

$$
R\ge\frac{x^2}{y^2}=1+\frac1{y^2}\ge1+\frac1m.
$$

Equality gives (4) and the two extreme scales along the group. This proves the lemma.

**The square case of the inequality is complete.** For a square of side $F$ the axial mismatch supplied by parity has $L\le F=\sqrt{S/2}$. Thus the lemma already gives the bound and the necessary Pell equation, with no restriction on the number of scales.

For a general rectangle, a vertical mismatch is short since $H^2\le WH$. If $W\ge2H$, a diagonal mismatch is short since $L^2\le2H^2\le WH$. It remains to handle precisely the rectangles with $H<W<2H$ and every vertical group balanced.

## 3. The remaining rectangles with $H<W<2H$

Suppose every vertical group is balanced and $R\le R_0$. Vertical leg counts give even $A$, and vertical hypotenuse counts give an even number of $B$ tiles whose hypotenuses are vertical. Thus $B$ is odd and an odd number of horizontal hypotenuses occur.

A horizontal mismatch exists. In particular $R>1$ by (3). For every such mismatch, $L\le W$ and $W^2<2WH=S$, so

$$
\begin{aligned}
x^2&<2m+3,\\
\Delta&\le W^2(1-1/R)<S(1-1/R)\\
&\le 2m(R-1)+(1-1/R)\le 2+\frac1{m+1}<3.
\end{aligned}
\tag{9}
$$

Its absolute norm $n$ is therefore either one or two. We show first that all positive differences of norm one are equal. Their contributions will then cancel modulo two in the hypotenuse count.

### 3.1. Spacing of the positive units

For $n=1$ the difference $\delta$ is a unit in $\mathbb Z[\sqrt2]$. The bound $|\delta'|\le x+y<2W$ and (3) give

$$
\frac1{2W}<\delta\le (1-1/\sqrt{R_0})W.
\tag{10}
$$

Two distinct positive units have larger-to-smaller ratio at least $1+\sqrt2$. Indeed their ratio $u=c+d\sqrt2>1$ is a unit, so $|u'|=1/u<1$. Both $c=(u+u')/2$ and $d=(u-u')/(2\sqrt2)$ are positive integers.

For $m\ge3$ the ratio of the upper and lower endpoints of (10) is strictly less than

$$
f(m)=2\left(1-\sqrt{\frac m{m+1}}\right)(2m+3)
=\frac{2(2+1/(m+1))}{1+\sqrt{m/(m+1)}}.
$$

This decreases with $m$. At $m=3$ it is $18-9\sqrt3<1+\sqrt2$. For the last inequality, squaring $17<9\sqrt3+\sqrt2$ reduces it to $22<9\sqrt6$, or $484<486$.

For $m=1,2$ the interval (10) lies strictly between $(\sqrt2-1)^2$ and $1$. Indeed

$$
(\sqrt2-1)^2<\frac1{2\sqrt7}<\delta,
\qquad
(1-1/\sqrt2)\sqrt5<1,\qquad
(1-\sqrt{2/3})\sqrt7<1.
$$

The only possible unit there is $\sqrt2-1$ by the same spacing argument. Thus in all cases the norm-one differences, oriented positively, have a common pair of integer coefficients $a,b$.

### 3.2. Parity forces a norm-two group

For a horizontal group, $a$ is the difference in the numbers of $A$ legs, and $b$ the difference in the numbers of $B$ hypotenuses. Each difference has the parity of the corresponding sum. Reversing the order of the sides has no effect on these parities.

When $n=1$, reduction modulo two makes $a$ odd. When $n=2$, reduction modulo two makes $a$ even and reduction modulo four then makes $b$ odd. Balanced groups have both differences zero.

The sum of the leg counts over all horizontal groups is $A$, which is even. Consequently there are an even number of norm-one groups. By Section 3.1 their $b$ coefficients all have the same parity. Together they contribute an even number of hypotenuses. But the total horizontal hypotenuse count is odd. There must therefore be an odd number of norm-two groups.

### 3.3. The norm-two group is pure

Choose one. If both sides were not separated by edge type, (7) would give

$$
\Delta-2\ge\frac4{x+y}>\frac2W>
\frac2{\sqrt{2m+3}}>\frac1{m+1}.
$$

The last inequality follows from $4(m+1)^2>2m+3$, and the result contradicts (9). Hence $\Delta=2$ and the two squared formal lengths are integers. From $x^2<2m+3$ we obtain

$$
y^2=x^2-2\le2m,\qquad
R\ge1+\frac2{y^2}\ge1+\frac1m.
$$

At equality,

$$
x^2=2m+2,\qquad y^2=2m,\qquad L=\sqrt{2m+2}.
\tag{11}
$$

One formal length is an integer and the other is an integer times $\sqrt2$. The former must be even, say $2q$, since both squares are even. Writing the latter as $p\sqrt2$ and dividing the squares by two yields $\{m,m+1\}=\{p^2,2q^2\}$ once again.

This completes the inequality and the necessity of (1) for **every** rectangle. We may now apply the inequality to any smaller rectangle tiled by an odd number of the original triangles.

## 4. Three tools for the equality case

Assume from now on that $R=R_0$. Equation (1) implies that $p$ is odd and $\gcd(p,q)=1$. We need to turn the numerical lengths into actual tile boundaries.

### 4.1. Distance from a wall

**Lemma.** Every original tile vertex off a given wall has distance at least $1/\sqrt2$ from that wall.

A vertex of one triangle lying in the interior of another triangle's edge still counts as an original vertex. A subdivision point on an edge need not be an original vertex of that particular triangle.

**Proof.** Place the chosen wall on $y=0$ with the rectangle above it, and let $v$ be an original vertex of least positive height $h$. The vertical projection of every nonhorizontal original edge has length at least $1/\sqrt2$. Indeed axial legs have length at least one, diagonal legs project to at least $1/\sqrt2$, and nonhorizontal hypotenuses project to at least one. If an edge goes down from $v$, its other endpoint has height zero by minimality and the claim follows.

If $v$ is on a vertical wall it is a division point of its complete boundary edges. Otherwise one triangle with $v$ inside a wall edge would occupy the entire inward half-disk, leaving no room for the triangle having $v$ as a vertex. The wall edge immediately below $v$ therefore gives the preceding case.

Now suppose no original edge goes down from $v$. Triangles having a vertex there contribute only to the closed upper half-plane. The open lower semicircle about $v$ must be covered by triangles having $v$ in the relative interior of an edge. There can be at most one such triangle. Two disjoint open semicircles of angle $\pi$ would already exhaust a full turn, leaving no sector for the original vertex. This also holds on the opposite horizontal wall, where only the inward half-disk is available.

The one triangle covering the lower semicircle has horizontal edge through $v$ and lies below it. Its altitude from that edge is at least one for a leg and at least $1/\sqrt2$ for a hypotenuse. Its third vertex lies in the frame, giving $h\ge1/\sqrt2$. Rotation gives the assertion at every wall.

### 4.2. An interior axial chain cannot span the frame

A connected union of whole edges running horizontally or vertically from wall to opposite wall separates the tiling into two tiled rectangles if it lies on an interior line. It misses every tile interior, since an interior point on any contributing edge would cause overlap near that point. Connectivity matters here. A collection of disjoint collinear segments need not separate the frame.

The counts of the two subrectangles add to $N$, so one has odd count $n<N$. A single triangle cannot be a rectangle, and for $n\ge3$ the bound just proved gives an area ratio in that subrectangle at least

$$
1+\frac2{n-1}>1+\frac2{N-1}=R.
$$

This is impossible since its triangles belong to the original tiling.

### 4.3. A slightly longer mismatch

Define

$$
U=m+2+\frac1{4(m+1)},\qquad
u=\frac1{m+1}+\frac1{4(m+1)^2}.
$$

We claim that **any mismatch with $x^2\le U$ satisfies (4)** and is pure with extreme scales on the two sides. Indeed (3) gives

$$
\Delta\le\frac{x^2}{m+1}\le 1+u<2.
$$

Thus $n=1$. Impurity would give $\Delta-1\ge1/\sqrt U$ by (7). But writing $v=m+1\ge2$, we have

$$
u\sqrt U
=v^{-1/2}+\tfrac34v^{-3/2}+\tfrac18v^{-5/2}
\le\frac{45}{32\sqrt2}<1.
$$

Hence $\Delta=1$ and $x^2,y^2$ are integers. Now $R\ge1+1/y^2$ gives $y^2\ge m$, and $x^2\le U<m+3$ gives $y^2\le m+1$.

If $y^2=m+1$, both consecutive pairs $\{m,m+1\}$ and $\{m+1,m+2\}$ would consist of a square and twice a square. A positive integer cannot have both forms. Thus $m,m+2$ would be two squares differing by two, impossible modulo four, or twice two positive squares differing by one, also impossible. This proves the claim, including the scales by (3).

## 5. Which rectangles can attain equality?

### 5.1. A vertical mismatch forces a square

A vertical mismatch is short. By (4) it has length $L=\sqrt{m+1}$ and opposite sides of different edge types. Since $H^2\le WH\le m+3/2$,

$$
0\le H-L\le\sqrt{m+3/2}-\sqrt{m+1}<1/\sqrt2.
$$

For an actual vertical chain the two end gaps to the horizontal walls sum to $H-L$. Each chain endpoint is an original tile vertex, so Section 4.1 would force both end gaps to vanish. Section 4.2 prohibits the resulting spanning chain. The mismatch must therefore be the pair of vertical walls, and $H=L$.

All actual vertical chains are balanced. In the virtual pair the leg side contains exactly $p$ legs, since its integral formal length squares to $p^2$. Thus $A$ is odd and a horizontal mismatch also exists. Using $H^2=m+1$ gives

$$
W^2\le\frac{(2m+3)^2}{4(m+1)}=U.
$$

Every horizontal mismatch now has $L=\sqrt{m+1}=H$ by Section 4.3. Since $W-H\le1/(2H)<1/\sqrt2$, an actual chain would again span the frame. The pair of horizontal walls therefore gives $W=L=H$.

In particular, in a square equality tiling **both pairs of opposite walls are mismatched and every actual axial chain is balanced**. Indeed all axial groups there are short and the preceding end-gap argument applies to either direction. There is at least one mismatched wall pair by parity, and its odd number of legs forces a mismatch in the other direction. We have

$$
W=H=F=\sqrt{m+1},\qquad A\ \text{odd},\qquad B\ \text{even}.
\tag{12}
$$

### 5.2. Vertical balance excludes $H<W<2H$ at equality

Assume all vertical groups are balanced. As in Section 3, $A$ is even and $B$ is odd. If $H<W<2H$, (11) gives a pure horizontal mismatch of length $L=\sqrt{2m+2}$. Since $W^2<2m+3$, the difference $W-L$ is less than $1/\sqrt2$. Again an actual chain would have to span the frame. The virtual pair gives

$$
W=\sqrt{2m+2}.
$$

The odd count $B$ supplies a mismatch in each diagonal direction. These are actual chains, as no frame wall is diagonal. For either one,

$$
x^2\le L^2\le2H^2\le\frac{(2m+3)^2}{4(m+1)}=U.
$$

Section 4.3 gives length $\sqrt{m+1}$, hence vertical span $\sqrt{(m+1)/2}=W/2$. But

$$
0\le H-W/2\le\frac1{2W}<\frac1{\sqrt2}.
$$

Its two endpoints must therefore touch the bottom and top walls by Section 4.1. This gives $H=W/2$, contrary to $W<2H$.

### 5.3. Vertical balance and $W\ge2H$ force a pair of diagonal chains

Again each diagonal direction has a mismatch. Each is short since $2H^2\le WH$. Both chains are pure, with length $\sqrt{m+1}$ and vertical span $\sqrt{(m+1)/2}$. Since $H^2\le(2m+3)/4$, the difference between $H$ and this span is less than $1/\sqrt2$. Both chains therefore run from bottom to top. We obtain

$$
H^2=\frac{m+1}2,\qquad
0\le W-2H\le\frac1{2H}<1.
\tag{13}
$$

On each chain the two sides divide the same interval into $p$ and $q$ equal parts respectively. Purity gives the counts and equality in (3) makes the scale constant on each side. Since $\gcd(p,q)=1$, the two subdivisions have no common interior endpoint.

The two chains cannot cross inside the frame. At a transverse crossing of complete edge chains, no neighboring triangle could contain the crossing point inside one of its edges. Its straight angle there would contain a ray of the other chain in its interior. Thus a crossing would give an original vertex on both sides of each chain, which coprimality forbids.

Write the positive-slope chain from $(a,0)$ to $(a+H,H)$ and the negative-slope chain from $(b+H,0)$ to $(b,H)$. Noncrossing gives disjoint interiors of their horizontal projections, since otherwise their horizontal order would reverse between the two walls. Reflect vertically if needed so $b\ge a+H$. The three nonnegative lengths

$$
a,\qquad b-a-H,\qquad W-b-H
$$

sum to $W-2H<1$. The first and last are gaps on the bottom wall and the middle one is on the top wall. Every endpoint is a corner or an endpoint of a chain entering the frame. Such an endpoint divides the wall into complete tile edges. An edge containing it in its relative interior would already occupy the entire inward half-disk and block the chain. Thus every positive gap contains a full original edge of length at least one.

All three lengths vanish. Consequently $W=2H$, and the two chains join the midpoint of one long wall to the two opposite corners. This completes the classification of frame shapes.

## 6. A square must have a diagonal separating the two scales

The square still requires an interior separation argument. Opposite wall counts alone say nothing about the sizes of tiles away from the walls. We use (12) to count hypotenuses on actual diagonal chains.

Each diagonal group has length at most $\sqrt2F$. For a mismatch we get

$$
\Delta\le 2F^2(1-1/R)=2,
$$

so again $n=1$ or $2$. For $n=1$ the residual unit satisfies

$$
\frac1{2\sqrt2F}<\delta\le(1-1/\sqrt R)\sqrt2F.
\tag{14}
$$

The endpoint ratio is

$$
\frac4{1+\sqrt{m/(m+1)}}\le8-4\sqrt2<1+\sqrt2.
$$

The last comparison is $49<50$ after squaring. The positive unit $\delta_0=\sqrt{m+1}-\sqrt m$ from the mismatched wall pair lies in (14). Indeed its reciprocal is $\sqrt{m+1}+\sqrt m<2\sqrt2 F$, and the upper endpoint is $\sqrt2\,\delta_0$. By the spacing argument this is the only possible positive norm-one residual. Its integer and $\sqrt2$ coefficients are $\pm p,\mp q$.

On a diagonal, the integer coefficient is the difference of $B$ leg counts and the $\sqrt2$ coefficient is the difference of $A$ hypotenuse counts. In either fixed diagonal direction each $B$ tile supplies one leg. As $B$ is even, the number of norm-one groups in that direction is even. Their integer coefficients are odd, whereas norm-two groups have even integer coefficients. The norm-one groups therefore contribute an even total number of $A$ hypotenuses, because their $\sqrt2$ coefficients all have the parity of $q$.

Over the two diagonal directions there are $A$ hypotenuses, an odd number. A norm-two group must occur. Since $\Delta\le2$, (5) and (6) force $\Delta=2$ and purity. Moreover

$$
2=\Delta\le\frac{x^2}{m+1}\le\frac{L^2}{m+1}\le2.
$$

This gives $x^2=2m+2$, $y^2=2m$ and $L=\sqrt2F$. A connected diagonal chain of this length is a full corner-to-corner diagonal. Its sides consist respectively of $A$ hypotenuses and $B$ legs, at opposite extreme scales.

## 7. From the seams to the full area list

The square's diagonal partitions it into two triangular regions of equal area. In the $2:1$ frame the two chains form a V. The central triangle and the union of the two corner triangles have the same area. In either case the separating segments are unions of whole tile edges and meet no tile interior. The two regions are therefore unions of whole tiles.

The frame has area $m+1$ by (12) or (13). The smaller group by count contains $k\le m$ tiles and covers area $(m+1)/2$. No tile has area greater than $(m+1)/(2m)$, so

$$
\frac{m+1}2\le k\,\frac{m+1}{2m}.
$$

It follows that $k=m$ and every tile in that group has the maximum area. The other group has $m+1$ tiles of area at least $1/2$ and the same total, so each has the minimum area. We have now determined every tile, including those far from the separating seams. Dividing by the frame area gives the fractions claimed in the theorem.

It remains to show that the triangular regions admit only the grid layouts used in the count.

## 8. Forcing the lattice in a single-size triangular region

### 8.1. An additive group propagates to all endpoints

**Lemma.** Let a bounded polygonal region be tiled by finitely many convex polygons of positive area. If an additive subgroup $G\subseteq\mathbb R^2$ contains the frame vertices and all full tile edge vectors, then it contains all tile vertices.

**Proof.** Every tile has all its vertices in one coset of $G$. Suppose some coset $C\ne G$ occurs. Form the union of all tiles in that coset and take a genuine corner $v$ of its convex hull. This is a tile vertex in $C$ and cannot be a frame vertex. All the tiles in $C$ incident at $v$ lie in a sector of angle strictly less than $\pi$.

At an interior point of the frame the other cosets must therefore cover more than $\pi$. At most one tile can contribute a straight angle with $v$ inside an edge, since two such angles would leave no room for the tiles in $C$. So some tile from another coset has a genuine vertex at $v$. But its coset then contains $v$ and equals $C$.

If $v$ lies inside a boundary edge of the frame, the other cosets must cover a positive angle strictly smaller than $\pi$. Again some other tile must have a genuine vertex at $v$, giving the same contradiction. This proves the lemma, including at T-junctions.

### 8.2. The leg directions are forced

Consider an isosceles right triangle tiled by $n$ congruent isosceles right triangles of leg one. Align the region's legs with coordinate axes and put its right angle at the origin. Its leg length is $\sqrt n$. Here $n$ is either $k^2$ or $2k^2$ for a positive integer $k$.

As before, the tile legs are either axial or diagonal. With axial legs, every edge vector has integer coordinates. With diagonal legs, both coordinates of each edge vector are integral multiples of $1/\sqrt2$. The three outer vertices lie in $\mathbb Q(\sqrt2)^2$, so the lemma puts all tile vertices in that group.

Apply the rational linear projection

$$
\pi_0(a+b\sqrt2)=a,\qquad a,b\in\mathbb Q
$$

to both coordinates of every vertex. Every edge has slope $0,\infty,1$ or $-1$. Thus a subdivision of a straight edge still gives collinear points after projection, even if their order changes. For collinear projected points $P,Q,T$,

$$
\det(P,Q)+\det(Q,T)=\det(P,T).
$$

We may therefore subdivide edges at all contacts, cancel each interior segment against its reverse and apply the signed shoelace formula. The projected signed areas of the tiles sum to the projected signed area of the region. This identity requires no geometric tiling after projection.

Orient every triangle counterclockwise. An axial-leg tile retains all its edge vectors and contributes $1/2$. A diagonal-leg tile loses all its edge vectors and contributes zero.

- If $n=k^2$, the region is unchanged and has area $k^2/2$. Exactly $k^2$ tiles have axial legs, so all of them do.
- If $n=2k^2$, both legs have length $k\sqrt2$ and the region collapses to a point. There are no axial-leg tiles.

### 8.3. The free choices are exactly the diagonals of full cells

Rotate the coordinates so that the now common tile legs are axial. Up to a rigid motion the two possible regions have vertices

$$
\begin{array}{ll}
(0,0),(k,0),(0,k) & \text{for }n=k^2,\\
(0,0),(k,-k),(k,k) & \text{for }n=2k^2.
\end{array}
$$

All outer vertices and all full tile edge vectors are integral. Applying the lemma again, this time with $G=\mathbb Z^2$, puts every tile vertex on the integer grid. Each triangle is precisely half of a single unit cell. Each cell cut in half by a sloping boundary has its diagonal forced. Every full cell is covered by two triangles and either diagonal can be used independently.

In the first region there are $k$ boundary half-cells, one on each interval of the sloping side, and $(k^2-k)/2$ full cells. In the second region the two sloping sides contribute $2k$ boundary half-cells. The number of full cells is $(2k^2-2k)/2=k(k-1)$. The independent choices produce actual tilings, so they also prove existence in both cases.

## 9. Counting all equality layouts

### 9.1. The square

Choose one of the two diagonals and choose which half will contain $p^2$ triangles. The other half contains $2q^2$. Section 8 forces legs parallel to the square in the first half and diagonal in the second. The number of full cells whose diagonals are free is

$$
\frac{p(p-1)}2+q(q-1)=K.
$$

Along the separating diagonal the first half has $p$ equal hypotenuses, the second $2q$ equal legs. The subdivisions have no common interior endpoint because $\gcd(p,2q)=1$. Thus a second separating diagonal cannot cross the first, by the same crossing argument as in Section 5.3. The separating diagonal is unique, and different assignments of its two sides and different full-cell choices give different geometric tilings. The count is exactly

$$
\boxed{4\cdot2^K}.
$$

### 9.2. The rectangle of ratio two

The apex of the V lies at the midpoint of one long side. The central triangle must have $p^2$ tiles. Otherwise the two corner regions together would have $p^2$ tiles at a common scale. Their equal areas would require $p^2/2$ tiles in each, impossible for odd $p$.

The central triangle therefore has $p^2$ tiles and each corner triangle has $q^2$. Their common-scale grids are forced separately by Section 8, leaving

$$
\frac{p(p-1)}2+2\frac{q(q-1)}2=K
$$

free cells. The V can point to either long side. Two such separating pairs cannot occur in one tiling, since they would cross inside the frame while each arm is subdivided into coprime counts $p,q$ on its two sides. The count is exactly

$$
\boxed{2\cdot2^K}.
$$

### 9.3. Direct constructions and the first counts

For any solution of (1), divide a square along one diagonal. Grid the first half to order $p$ by dividing its sides into $p$ equal segments and drawing the parallels. Grid the second half to order $q$, then bisect every small triangle from the right angle to the midpoint of its hypotenuse. This gives $p^2$ equal tiles on one side and $2q^2$ equal tiles on the other. Since the two halves have equal area, the ratio is $(m+1)/m$.

For $[0,2]\times[0,1]$ take the central triangle with vertices $(0,0),(2,0),(1,1)$ and grid it to order $p$. Grid the two corner triangles to order $q$. The areas are $1/p^2$ and $1/(2q^2)$, again attaining the bound. The full-cell choices in both constructions realize every layout counted above.

The positive pairs in (1) come from $p+q\sqrt2=(1+\sqrt2)^j$ for $j\ge1$. To see completeness, divide a positive unit greater than one repeatedly by $1+\sqrt2$ until the result belongs to $[1,1+\sqrt2)$. The unit spacing proved in Section 3.1 forces that result to be one. Conversely each positive power has positive integral coefficients and norm $\pm1$.

| $p$ | $q$ | $N$ | $R$ | $K$ | Square layouts | $2:1$ layouts |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 1 | 3 | $2$ | 0 | 4 | 2 |
| 3 | 2 | 17 | $9/8$ | 5 | 128 | 64 |
| 7 | 5 | 99 | $50/49$ | 41 | $2^{43}$ | $2^{42}$ |
| 17 | 12 | 577 | $289/288$ | 268 | $2^{270}$ | $2^{269}$ |

![The seventeen-tile equality case in a square and a rectangle. The two sizes meet on a diagonal or on the arms of a V.](../../Figures/pell-seventeen.svg)

*Figure 1.* For $(p,q)=(3,2)$ the nine blue triangles have area fraction $1/18$ each and the eight amber triangles have area fraction $1/16$ each. The red segments separate the two sizes.

This proves the theorem. Counting up to frame symmetry would require the fixed layouts of individual symmetries, since orbit sizes can differ.

## 10. Why the half-area partition had to be proved

The following eleven triangles fill $[0,14]^2$. Each row gives the three vertices of one closed triangle. The two shorter sides in each row have equal lengths and perpendicular directions.

| Tile | Vertices | Area |
| ---: | --- | ---: |
| 1 | $(0,0),(8,0),(0,8)$ | 32 |
| 2 | $(8,0),(14,6),(2,6)$ | 36 |
| 3 | $(14,0),(14,6),(8,0)$ | 18 |
| 4 | $(14,6),(14,14),(6,6)$ | 32 |
| 5 | $(7,7),(14,14),(0,14)$ | 49 |
| 6 | $(0,8),(6,8),(0,14)$ | 18 |
| 7 | $(7,7),(6,8),(6,6)$ | 1 |
| 8 | $(6,6),(6,8),(4,6)$ | 2 |
| 9 | $(4,6),(6,8),(2,8)$ | 4 |
| 10 | $(2,6),(4,6),(2,8)$ | 2 |
| 11 | $(2,6),(2,8),(0,8)$ | 2 |

![Eleven labelled isosceles right triangles filling the square. The five smallest occupy a pentagon near the middle of the left side.](../../Figures/pell-eleven.svg)

*Figure 2.* The five amber triangles together have area 11. Their positions inside the small pentagon are given by the last five rows of the table.

For $0<y<6$, tiles 1, 2 and 3 divide the horizontal section at $8-y$ and $8+y$. For $8<y<14$, tiles 6, 5 and 4 divide it at $14-y$ and $y$. Between these strips the gap left by the first six triangles runs from $8-y$ to $y$ for $6<y<7$ and from $8-y$ to $14-y$ for $7<y<8$. Its closure is the pentagon with successive vertices

$$
(2,6),\ (6,6),\ (7,7),\ (6,8),\ (0,8).
$$

Removing triangles 7, 8 and 9 leaves the parallelogram $(2,6),(4,6),(2,8),(0,8)$. Tiles 10 and 11 divide it along the segment from $(2,6)$ to $(2,8)$. This verifies coverage and disjoint interiors.

Half the area is 98. The last five tiles together have area 11, so any subset of area 98 would have to take between 87 and 98 from the first six. Their subset sums have the form

$$
32a+18b+49c,\qquad
0\le a\le2,\quad 0\le b\le4,\quad 0\le c\le1
$$

with integer coefficients. For $c=0$, subtracting $32a$ leaves the candidate intervals $[87,98]$, $[55,66]$ and $[23,34]$ for $18b$. For $c=1$ the intervals are $[38,49]$, $[6,17]$ and a wholly negative interval. None contains a nonnegative multiple of 18. No selection of whole tiles gives half the square.

The [integer-coordinate checks](../../Code/Constructive-Tilings/README.md) verify all 2,048 subset sums in Figure 2. They also generate every three- and seventeen-tile drawing counted in Section 9 and check the free-cell counts and sample tilings at 99 and 577 tiles.

[Contents](README.md) · [Area ratios and half-area subsets](00-theorem.md)
