# One irrational leg and an exact width threshold

Let $h<c$ be coprime positive integers and $a=\sqrt{c^2-h^2}$ irrational. The tile has legs $h,a$ and hypotenuse $c$. The argument allows $a<h$. The box and tiling have real coordinates, and edges may meet only partially.

**Theorem.** Up to exchanging axes the tileable rectangles are exactly $w\times ia$ for positive integers $w,i$ satisfying one of the following conditions.

1. $h\mid w$.
2. $h\nmid w$, $h\mid i$, and $w\ge h^2+jc$, where $1\le j<h$ is determined by $jc\equiv w\pmod h$.

The number of tiles is $2wi/h$. The minimum height at each admissible width is $a$ in the first case and $ha$ in the second.

For $h=1$ the first case covers every positive integer width by diagonal grids. After establishing the form of the dimensions we assume $h\ge2$.

## 1. Two families of directions

The walls have lengths $u+va,s+ta$ with $u,s\in\langle h,c\rangle$ and $v,t$ nonnegative integers. Here $\langle h,c\rangle$ denotes nonnegative integer combinations. Comparing rational parts of the area with $Nha/2$ gives $us+a^2vt=0$. Both terms are nonnegative. Thus the dimensions are $w\times ia$, with horizontal walls made of $h,c$ and vertical walls made of $a$ alone.

Write $D=a^2$, $R=\mathbb Z[1/c]$ and $A=R+aR$. Starting from the walls, the unit directions propagate through contacts of positive length by quarter turns and rotations using $h/c,a/c$. They belong to two disjoint families

$$
\mathcal U=\{(r,sa):r,s\in R\},\qquad
\mathcal V=\{(ra,s):r,s\in R\},
$$

where only unit vectors are considered. Each allowed rotation preserves or exchanges the families. The $h$-leg and hypotenuse of a tile are in the same family, and the $a$-leg is in the other. All vertex coordinates lie in $A$. Indeed along any maximal straight seam both lists of full edges start at a common endpoint, so the displacement between any two endpoints is a signed sum of full lengths times the unit direction. This propagates coordinates from a box corner even at partial contacts.

Define the rational-linear map

$$
\Phi(x_0+x_1a,y_0+y_1a)=(x_1,y_0).
$$

On a line of direction $(r,sa)$ a displacement $(u+va)(r,sa)$ maps to $v(r,sD)$. On a line of direction $(ra,s)$ it maps to $u(r,s)$. Thus images of subdivisions of one edge stay collinear. Orient tiles counterclockwise, subdivide at contacts, and sum signed areas after applying $\Phi$. Internal segments cancel, and collinear subdivisions telescope even if their order changes.

A tile with its $h$-leg in $\mathcal U$ collapses to a point. For an $h$-leg in $\mathcal V$, the displacements belong to $aR\times R$, so its signed area becomes the original area divided by $a$, namely $h/2>0$. All four box corners map to zero. The area sum therefore excludes the latter type completely.

Consequently all $h,c$ edges are in $\mathcal U$ and all $a$ edges in $\mathcal V$. On any interior seam of the latter family both lists advance by equal steps $a$ from a common endpoint. **Every internal $a$-leg has a full mate.** All tile vertices have the same image under $\Phi$ by propagation across seams, hence $(x,y/a)\in R^2$ when the origin is a box corner.

## 2. Whole-leg divisibility

Let $\alpha,\beta$ be opposite $h,a$ respectively, and write $\gamma=\pi/2$. If $\alpha/\pi$ were rational, $2\cos(2\alpha)=2-4h^2/c^2$ would be a rational algebraic integer, hence integral. This forces $c^2\mid4h^2$, impossible for $c>h\ge2$ coprime. Thus $\alpha/\pi$ is irrational.

At a point with available angle $Q\gamma$, write $A_0,B_0,C_0,f$ for the numbers of $\alpha,\beta,\gamma$ and straight angles. Since $\alpha+\beta=\gamma$, irrationality forces

$$
A_0=B_0,\qquad B_0+C_0+2f=Q.
$$

In the multigraph of whole $h$-legs the degree is $B_0+C_0$, odd exactly at box corners. There is a path between distinct box corners. Every step in coordinates $(x,y/a)$ belongs to $hR^2$. Since $R/hR$ is $\mathbb Z/h\mathbb Z$, this implies $h\mid w$ or $h\mid i$. This uses the full modulus even when $h$ is composite.

## 3. The wall bound

**Claim.** Any horizontal outer wall containing a hypotenuse contains at least $h$ edges of length $h$.

Call a horizontal hypotenuse right-pointing when its left and right angles are $\beta,\alpha$ respectively, and left-pointing in the reverse order. Work along the bottom wall, reflecting the box when needed. We first derive two local rules, then show that a right-pointing hypotenuse can neither approach a corner nor face a left-pointing one with too few $h$-edges in between.

### Local rectangles

A tile with an $h$-edge on a horizontal wall has bottom angles $(\beta,\gamma)$ or $(\gamma,\beta)$. At an internal join of two such edges, the pair $\gamma,\beta$ leaves just $\alpha$. The vertical $a$-leg at the join has a full mate, forcing the tile on the $\beta$ side to be completed to an $h\times a$ rectangle. The reverse pair works identically. At $\beta,\beta$ the remaining angles are two $\alpha$ angles. On the two bounding hypotenuse rays they must use $c$ rather than $a$ by direction family. Both rectangles are forced. Only $\gamma,\gamma$ does not immediately force one.

Thus every tile strictly inside a consecutive run of $h$-edges completes to a rectangle. The first may escape this rule only with $\beta$ on its left, and the last only with $\beta$ on its right. The same statement holds on a horizontal segment bounding an already filled region with a free half-plane at the internal joins.

At a genuine box corner, an $h$-edge tile presenting $\beta$ is completed by the unique $\alpha$ using the vertical wall edge $a$. If it presents $\gamma$, the endpoints of its hypotenuse are both on the box boundary. The opposite chain must cover exactly $c$ using $h,c$. As $h\nmid c$ it is a single $c$. A reflected mate would put two $\alpha$ angles at the vertical wall endpoint. They cannot fill a corner, and at a wall division the remaining two $\beta$ angles cannot continue the $a$ wall, since a $\beta$ vertex has no incident $a$-leg. The mate must therefore complete the rectangle.

### A diagonal chain and its endpoints

Let a right-pointing hypotenuse end at $F_0=(b,0)$. If an $h$-edge follows, it must present $\beta$ there. A right angle would leave only $\beta$, unable to mate the first tile's $a$-leg. Thus the next tile has vertices $F_0,(b+h,0),F_1$, where

$$
F_r=(b+rh,ra).
$$

We follow successive tiles of that form along the direction $(h,a)$. For $1\le r<h$, a chain of $r$ hypotenuses cannot align at $F_r$ with an opposite list containing an $h$-edge. Otherwise $rc=uh+vc$ with $u>0$, so $h\mid r-v$ while $1\le r-v<h$. Therefore at $F_r$ the opposite side either passes straight through the point or consists so far entirely of matching hypotenuses.

In the latter case the first mate must be reflected. A mate presenting $\alpha$ at $F_0$ would leave only $\beta$ after the two $\alpha$ angles and the first chain tile's $\beta$, again preventing the required $a$-leg mate. The reflected neighbor presents $\alpha$ at $F_1$. The next local argument also shows inductively why each subsequent full mate must be reflected.

Suppose the current chain ends at $F=F_r$ with a positive-width filled axis-parallel rectangle immediately below and to the right, whose top runs rightward from $F$. It contributes $\gamma$ and the last chain tile contributes $\alpha$.

- If an opposite edge passes through $F$, it contributes a straight angle, leaving exactly $\beta$. The leftward horizontal ray enters the passing tile's interior.
- If the opposite mate is reflected, it contributes another $\alpha$. Its $a$-leg at $F$ must be paired. The vector of this leg has horizontal component $-2ha^2/c^2$, so the mate is distinct from the filled rectangle and the chain tile. It contributes $\gamma$ or $\alpha$, leaving respectively two or three $\beta$ angles and no straight angle. Measuring from the positive horizontal direction, the backward chain ray has angle $\pi+\beta$, the reflected $a$-leg has angle $\pi/2+2\beta$, and the intervening rays are among $\beta,2\beta,3\beta$. None equals $\pi$ by irrationality. The leftward horizontal ray thus enters a tile interior here too.

In both cases the row above the filled rectangle must begin exactly at $F$ and present $\beta$. If its first edge is $h$, this forces the next chain tile. If an opposite full $c$ starts along this next chain segment, its angle there must also be $\beta$ by the remaining angle list, so it too is reflected. This proves the stated induction. Once the opposite list has used $h$, no alignment is possible before step $h$.

A chain with such a positive-width rectangle cannot stop on the top wall. A passing edge would cross the wall, and the reflected case already gives two $\alpha$ angles and a right angle, incompatible with the wall angle equations.

### A short run to the right corner is impossible

Suppose precisely $k<h$ edges of length $h$ follow a right-pointing hypotenuse to the right corner. For $k=0$, the remaining corner angle $\beta$ cannot use a vertical $a$-edge. For $k=1$ the corner rectangle leaves only $\beta$ beside the original $\alpha$ and its own right angle, preventing the original $a$-leg from being paired.

Let $2\le k<h$. After the first forced chain tile all remaining bottom tiles complete to rectangles by the local rules. Inductively, at step $r<k$ the filled rectangle is

$$
[b+rh,b+kh]\times[(r-1)a,ra].
$$

The left end of its top edge is blocked by the chain argument, the right by the box wall. Above it the length $(k-r)h$ is therefore covered by full $h,c$ edges. The number of $c$ edges must be divisible by $h$, and the total length is less than $hc$, so there are none. The first tile advances the chain. If more than one edge remains, all subsequent tiles complete to rectangles. In particular the last either is forced by its left neighbor or presents $\beta$ at the right wall, where the remaining right-angle sector is completed by an $\alpha$ using the vertical $a$-edge. This establishes the next rectangle.

The chain cannot cross the top wall or stop there early. At $F_k$ on the right wall a passing edge would cross the wall, and a reflected mate gives two $\alpha$ angles incompatible with the vertical wall, as above. This rules out the short run.

### A short run between facing hypotenuses is impossible

Now suppose a right-pointing and a left-pointing hypotenuse enclose only $k<h$ consecutive $h$-edges. For $k=0$ the two $\alpha$ angles leave two $\beta$ angles that cannot mate the $a$-legs. For $k=1$ the sole intervening tile would need $\beta$ at both ends.

For $k\ge2$ start the two reflected versions of the chain argument at opposite ends. The interior bottom tiles complete to a central rectangle. While this rectangle has positive width, its top edge is blocked at both ends, and its length $(k-2r)h<hc$ forces all the new edges to be $h$ by the same congruence. The chains move inward one step each. If just one $h$-edge remains, its two ends would again both require $\beta$.

If the chains meet at a point, including the initial case $k=2$, their two tiles give two $\alpha$ angles. On the other sides are either straight angles or reflected mates presenting $\alpha$. Two straight angles exceed the available angle. One straight angle with three $\alpha$ angles violates the angle equations. Two reflected mates give four $\alpha$ angles, permitting only four more $\beta$ angles. Yet a reflected $a$-leg needs a mate presenting $\alpha$ or $\gamma$. It cannot already be paired with another known tile. The chain tiles have vertical $a$-legs, whereas the reflected legs point along

$$
(-s,t),(s,t),\qquad
s=\frac{2ha^2}{c^2}>0,\qquad t=\frac{a(2h^2-c^2)}{c^2}\ne0.
$$

These vectors are nonvertical and nonparallel. This is the final contradiction.

### From the wall to the width

If the entire wall had fewer than $h$ edges of length $h$, its first hypotenuse would have to point right by the corner argument reflected, and the last would have to point left. Somewhere two consecutive hypotenuses would then face each other with fewer than $h$ intervening $h$-edges. This proves the claim.

For $h\nmid w$, the wall has a positive number $s$ of hypotenuses satisfying $sc\equiv w\pmod h$. Thus $s\ge j$ and $w\ge h^2+jc$.

## 4. Attaining every threshold

For any $s\ge1$ construct a box of width $W=h^2+sc$ and height $ha$. Take the triangle with vertices $(0,0),(h^2,0),(0,ha)$ and its half-turn about the box center. Each splits into $h^2$ tiles by the usual subdivision into parallels at integer scale $h$.

The middle is tiled by a parallelogram array with vectors

$$
u=(c,0),\qquad v=(-h^2/c,ha/c).
$$

For $0\le r<s$ and $0\le t<c$ use the cell based at $(h^2,0)+ru+tv$ spanned by $u,v$. Its diagonal $u+v$ divides it into two tiles, since $|u|=c$, $|v|=h$, $|u+v|=a$ and $v\cdot(u+v)=0$. The total displacement $cv=(-h^2,ha)$ matches the two corner triangles exactly. Each horizontal wall has $h$ integer legs and $s$ hypotenuses.

Taking $s=j$, append strips of width $h$ to reach $w$ and stack $i/h$ times. For $h\mid w$ ordinary diagonal grids work for every $i$. This proves the theorem. $\square$

## 5. An exact family of deleted counts

Take $h=2$ and any odd integer $c\ge3$. Then $a=\sqrt{c^2-4}$ is irrational. Even widths work at every height $ia$. Odd widths work exactly when $w\ge c+4$ and $i$ is even.

At aspect ratio $2a$, the two orientations force $i=2w$ or $w=2(c^2-4)i$. Thus the count spectrum is

$$
\{2w^2:w\ge1,\ 2\mid w\ \text{or}\ w\ge c+4\}
\ \cup\
\{2(c^2-4)i^2:i\ge1\}.
$$

The two square classes differ. In the first class every sufficiently large index occurs. A finite representation by complete square-multiple sequences followed by finitely many deletions must include the sequence $2w^2$ itself, by testing arbitrarily large prime indices as in the [sequence bound](Triangles.md). The missing odd indices $1,3,\ldots,c+2$ force exactly $(c+3)/2$ deletions.

The proof of the wall bound uses the complete pairing of internal $a$-legs. For an integer Pythagorean triangle the third length can appear on the same seam as the other two. The argument therefore gives no corresponding necessity statement for the [Pythagorean width conjecture](Pythagorean.md).
