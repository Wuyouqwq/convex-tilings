[Contents](README.md) · [Two-color lemma](seams.md) · [References](references.md)

# Quadrilaterals with opposite right angles

**Theorem 4.** Let a convex quadrilateral have exactly two right angles, opposite each other. Name its vertices $A,R,B,S$ in order, starting at the acute angle $\alpha$, and its sides $a,b,c,d$ in that order. The following are equivalent.

1. Congruent copies tile a rectangle.
2. Congruent copies tile a square.
3. Up to reversal of the boundary order and change of scale, it belongs to one of the following two classes.

| Class | Lengths | Rectangular frames |
| --- | --- | --- |
| Equal arms | $c=d$, $a>b>0$, $a^2+b^2=2c^2$ | Exactly $m(a+b)\times n(a+b)$ with $4mn$ tiles |
| Reid | $(3,1,\sqrt2,2\sqrt2)$ | Both dimensions integral, minimum six tiles, eight impossible |

Here $m,n$ are positive integers. The Reid tile admits a square tiling of order 126. [The seven-unit strip](reid.md) proves that this is the least possible order. The table gives necessary restrictions on Reid rectangles, without claiming they are sufficient.

Write $F$ for area and $J$ for a right angle. Splitting along $AB$ and projecting on the sides at $A$ gives

$$
a^2+b^2=c^2+d^2,\qquad 2F=ab+cd,
$$

$$
d=a\cos\alpha+b\sin\alpha,\qquad c=a\sin\alpha-b\cos\alpha.
$$

As in [Chapter 3](trapezoids.md), a tiling is balanced if each vertex has as many acute as obtuse corners. Otherwise some vertex has an excess of $j$ obtuse angles, $1\le j\le3$, and $j\alpha$ is a multiple of a right angle. The only possibilities are $45^\circ,60^\circ$.

## A smallest cycle in a balanced tiling

Draw the directed diagonal $A\to B$ of every tile. Open diagonals lie inside their tiles. The resulting plane graph has equal indegree and outdegree at every vertex. Choose a simple directed cycle of least enclosed area. No other open diagonal lies inside it. Indeed, deleting its edges leaves a balanced graph. A directed simple cycle through an interior edge lies inside, or supplies an interior directed arc between consecutive visits to the original cycle. Closing the arc along the original cycle gives a smaller directed cycle.

If the cycle has $n$ edges, its interior is tiled by the inward right half-tiles of these $n$ diagonals. A half-tile interior cannot cross the cycle, and any other half-tile inside would give an interior open diagonal. At a cycle vertex only right angles and straight passages can occur in the interior besides the two hypotenuse-end angles. Another acute or obtuse corner would emit an interior diagonal.

Count $K$ additional right angles and $p$ straight passages at the cycle vertices. The two hypotenuse-end angles of each half-tile sum to one right angle, so

$$
2n-4=n+K+2p.
$$

At least $n-K-p=4+p$ vertices therefore have the incoming and outgoing legs directly on the same ray. Inside the cycle there remain $n-K=4+2p$ right angles.

If the two legs of such a contact have unequal lengths, the right end of the shorter lies inside the longer. A straight angle and a right angle there leave no room for an obtuse angle, hence by balance none for an acute one. This point lies strictly inside the cycle, away from its vertices and open diagonals, and requires a second right angle. Different unequal contacts cannot share the point, since the through edge is unique and only its nonright end can initiate the contact. Thus at most $2+p$ contacts are unequal. At least two are equal.

The incoming leg is $b$ or $c$, the outgoing leg $a$ or $d$. Either $a=c$ or $b=d$ forces both opposite pairs equal by the diagonal identity, giving a parallelogram with a right angle. That is excluded. Therefore $a=b$ or $c=d$. Reverse the reading if needed to obtain $c=d$.

## The two special angles

For $45^\circ$ color $a,d$ black and $b,c$ white. For $60^\circ$ color $a,b$ black and $c,d$ white. Use [Lemma A.1](seams.md) with weight $1-X$ at angle $X$ measured in right angles. Its group sum is $r-m$. The only negative groups are three-angle full turns, $BBJ$ at $45^\circ$ and $BBB$ at $60^\circ$. Each has odd mixed count. The two-angle half turns $JJ,AB$ have even mixed count.

Consequently, in the absence of a pure contrast every frame side is monochromatic. Frame corners are single right angles and open side joints are $JJ$ or $AB$. Moreover a seam segment whose colors agree at one endpoint admits at most one change on its two strings combined. These conclusions use no equality between different frame dimensions.

## The sixty-degree case

### Excluding a pure contrast

Put $r=\sqrt3$ and scale to $b=1,c=t$. Then

$$
a=(2t+1)/r,\qquad d=(t+2)/r,\qquad 2F=(t^2+4t+1)/r.
$$

A pure contrast would give $xa+y=zt+wd$ with nonnegative integer counts and both strings nonempty. Hence

$$
(2x-rz-w)t+x+ry-2w=0.
$$

Both coefficients cannot vanish, since that would give $y=z=0$, $2x=w$ and $x=2w$. It follows that $t$ and both frame dimensions $U,V$ are in $\mathbb Q(r)$. Write a prime for conjugation and let $u=t'$.

**Positive conjugate area.** If $F'>0$, then $u^2+4u+1<0$, giving $-4<u<-1/4$. For each edge put $\rho_e=e'/e$. We claim

$$
\min(\rho_a,\rho_b)>\max(\rho_c,\rho_d).
$$

Indeed $\rho_b=1$, $\rho_c=u/t$, $\rho_d=-(u+2)/(t+2)$. Clearing positive denominators in $\rho_a-\rho_c$ and $\rho_a-\rho_d$ gives respectively $-(1+4u)t-u$ and $3(t-u)$, both positive. The ratio for a string is a positive weighted average of its edge ratios, excluding equality of the two strings. This settles square frames immediately since $NF'=(U')^2>0$ there.

**Negative conjugate area.** It remains to exclude $F'<0$ for a general rectangle. Since $U'V'=NF'$, some wall has positive conjugate length. Reversing the reading and rescaling to $b=1$ replaces $t,u$ by their reciprocals and preserves the sign of $F'$. Assume $|u|\le1$. Now $u^2+4u+1>0$ gives $u>r-2$.

A wall starts at a right angle. Read its edges in pairs joined at nonright ends. The internal joint of a pair is $AB$ or $AAA$, the latter with a third tile touching the wall only at its acute vertex. Each pair contains $a$ or $d$. Since

$$
a'=-(2u+1)/r<0,\quad b'=1,\quad c'=u\le1,\quad
d'=-(u+2)/r<-1,\quad a'+c'<0,
$$

only a pair $ab$ can be positive. Its existence gives $a'>-1$ and $u<(r-1)/2$. We use

$$
d'<-1<a'<c'<1/2,\qquad
a'+2c'=-1+(1-r)a'>-1,\qquad
d'+2>(3-r)/2>c'.
$$

**Strings starting at a right angle.** If one side of a straight seam is filled and no edge of the other side passes its ends, the other side consists of whole edges. Starting at a right angle it decomposes into pairs as above, with at most one final edge. For total length $b,c$ or $d$, the only possibility besides the same single edge is $c=b+d$, in which case the far end is right too.

To verify this, a string of length $b$ omitting $b$ has negative conjugate pairs and a possible last edge of conjugate less than one. For length $c$, a multiple-edge string can have only one $d$ with all others $b$, since $c<\min(a,2d)$ and each pair needs a long arm at an acute end. For length $d$ only one $a$ with the others $c$ is possible since $d<\min(2a,a+b)$. Thus the proposed sums are $d+mb$ or $a+mc$ for $m=1,2$. The conjugate inequalities exclude $d+2b=c$ and $a+mc=d$. For $m=1$ in the latter comparison average $a'$ and $a'+2c'$.

**Reflection at a wall.** Label a wall tile $P,R,B,S$ with $P$ acute and $PR=a$ on the wall. If the arm starting opposite $PS$ at $P$ is not $d$, a second wall tile must share $RB$ by reflection. At $B$ a third obtuse corner has arm $c$ along the original $BS$ and arm $b$ along its reflected image.

Here are the local details. If an edge opposite $BS$ passes $S$, only a right angle remains at $S$. The string opposite $SP$ must then start at a right angle and end at the wall point $P$, forcing the single $d$, contrary to hypothesis. Consider a nonright arm starting opposite $BS$ from $B$. Unless it is $c$, it must be shorter than $c$, hence $b$, giving $c>b$ and $a>d$. Now the opposite side of $PS$ must pass $S$. Otherwise it can use only $b,c$ as whole edges, at most two since an obtuse end of either cannot join another short edge in a half turn. Their conjugate sum exceeds $-1$, unlike $d'$. So the string opposite $SB$ starts at a right angle and ends at a nonright angle at $B$, forcing the single $c$ after all.

If $R$ were a frame corner, or the edge opposite $RB$ passed $B$, only an acute angle would remain there, requiring $a$ or $d$ along $BS$, already excluded. Thus $R$ is on the open wall and its remaining right angle belongs to one tile. The string opposite $RB$ starts at a right angle, forcing $b$. The two reflected tiles leave $120^\circ$ at $B$. Two acute angles there have just been excluded, so the third obtuse corner and its arms are forced.

**Grouping the positive pairs.** Read from $b$ to $a$ in a positive pair. The starting arm opposite $PS$ is $c$, forcing a reflected $a$ next on the wall. For this reflected tile the starting arm at its acute end must be $d$, since otherwise the same third obtuse corner would have to interchange its two arms. This wall joint must be $AAA$, the middle tile using $d$ then $a$. The next wall edge is either $d$, ending the string, or $a$ with starting arm $a\ne d$, forcing another reflection. A frame corner cannot contain an acute angle here, and the wall is finite. We obtain

$$
b(aa)^k d,\qquad k\ge1.
$$

The middle is a maximal run of $a$ edges. Different runs cannot share their terminal partners since $b,d$ each have only one nonright endpoint. Each complete string has conjugate sum $1+2ka'+d'<0$. Every remaining pair is negative as well. This contradicts a wall of positive conjugate length and finishes the exclusion of pure contrasts.

### Comparing the arms at a frame corner

Right angles preserve color, hence all four walls have the same color. Reverse the reading and exchange colors if necessary to make the walls white, with edges $c,d$. Temporarily allow arbitrary scale. Their nonright ends pair at $AB$ joints, giving wall lengths $m(c+d),n(c+d)$.

A corner tile occupies the corner at $S$ and its two black arms $a,b$ meet at the interior right angle $R$. Opposite either black arm, the first edge from the wall is the other black arm because the wall joint is $AB$. Assume these arms unequal. The longer opposite edge passes $R$ along the shorter arm. Only a right angle remains there, so the opposite side of the longer arm cannot also pass $R$. It is a string ending at $R$ and starting with the shorter arm.

Delete that first edge. The remaining length is $\Delta=|a-b|$. Its string starts and ends at right angles, so it has at least two edges. The first two meet at nonright ends, allowing $AB$ or $AAA$ and requiring $a$ or $d$. Since $b<\sqrt3 a<2a$ we have $\Delta<a$, so $d$ occurs. Further,

$$
c+d>\sqrt{a^2+b^2},\qquad 2d=a+\sqrt3 b,\qquad
\Delta<d+\min(c,d).
$$

Thus $d$ is the only white edge left. All these joints are inside a single seam segment starting black against black. With at most one change, $d$ must be last. It is among the first two remaining edges, so the remainder is exactly $b,d$ and $a=2b+d$.

With $b=1$ this gives $(a,c,d)=(4+r,1+2r,2+r)$. Return to the seam along the short arm, starting $b$ against $a$ on the wall. The final $d$ from the other seam gives a right angle at $R$ and its other arm $c$ continues the line of $b$. The opposite $a$ passes through $R$, so this change from $b$ to $c$ uses up the only possible change. One side is $b$ followed by a nonempty white string, the other all black. The additive functional $x+yr\mapsto x-3y$ takes $a,b,c,d$ to $1,1,-5,-1$. The first side has value at most zero, the other at least one, a contradiction.

Hence $a=b$ in this reading. Reversing gives $c=d$ and wall lengths $m(a+b),n(a+b)$. Area gives $N=4mn$.

## The forty-five-degree case

Reverse the reading to make $b\le c$. The projection identities give $a=b+\sqrt2c$, $d=c+\sqrt2b$, so $a\ge d>b+c$. Call $a,d$ long and $b,c$ short.

Without a pure contrast each wall is monochromatic. A wall of short edges is impossible, since each edge needs an obtuse end while neither frame corner admits one and each intermediate joint admits at most one. Thus all walls would be black, impossible at a single right corner with one arm of each color. There is a pure contrast. A string of short edges has at most two edges since the obtuse end of a middle one could meet neither neighbor. Comparison of lengths forces a single long edge against $c+c$. Thus $d=2c$ or $a=2c$.

The first solution gives Reid's tile. The second, after scaling, gives

$$
a=2,\quad b=2-\sqrt2,\quad c=1,\quad d=2\sqrt2-1,
\qquad 2b<b+c<d<a=2c<b+d.
$$

Both candidates satisfy $b+d>a$ and $2b<b+c<d$.

### Two local rules for both candidates

**Short seam.** Suppose a straight interval of length at most $a$ is filled on one side and no opposite edge passes its endpoints. A filling by multiple whole edges must use only short ones since $b+d>a$. Consecutive short edges can meet only at their right ends, so there are exactly two and both outer ends are obtuse. If at most a right angle is available at one endpoint only a single edge of the same length can fill the interval. If both endpoints have at most a right angle available it must be a single long edge.

**Wall.** Suppose a long edge $x$ lies on a wall and the other long edge is $y$. Denote its acute end by $P$, the right corner on the wall by $W$, the obtuse corner by $Q$ and the interior right corner by $V$. Put $s(a)=b$, $s(d)=c$. Then

$$
PW=x,\quad WQ=s(x),\quad QV=s(y),\quad VP=y.
$$

If $W$ is a frame corner or the edge opposite $WQ$ passes $Q$, only $45^\circ$ remains at $Q$ after accounting for the straight sector or frame. Otherwise the short-seam rule forces a single copy of $s(x)$ opposite $WQ$, right at $W$ and obtuse at $Q$. This reflects the tile across $WQ$ and leaves $90^\circ$ at $Q$. In particular no edge can pass $Q$ along $VQ$.

If an opposite edge along $PV$ passed $V$, the short seam $VQ$ would have at most a right angle free at both ends, impossible. Thus $PV$ is matched in full or by two short edges. The latter must be $y=c+c$ since $b+c<d$. If a short edge lies on the wall its obtuse end must meet an acute end of a long wall edge. Applying the rule to the latter, its inner arm starts against a short edge, necessarily $c$ with obtuse endpoint. Therefore the short wall edge is $b$.

### Elimination of the second candidate

Now $y=2c$ means $y=a$, so $AB$ on the wall can only join $d$ to $b$.

If $PV$ is matched in full the two ends at $P$ are both acute. Indeed, an acute and a right angle there would leave a wall acute angle whose inner long arm starts against the right corner's short arm. The only two-short-edge exception needs an obtuse end at $P$, a contradiction. When two acute corners share $y$, their short edges at $V$ are collinear. Write $Q_1=Q,Q_2$ for their obtuse ends.

**A four-tile step.** Assume $s(x)$ cannot be on a wall and a filling from $Q_1$ along $Q_1Q_2$ passes $Q_2$. This leaves only $45^\circ$ at $Q_2$. Thus $P$ cannot be a frame corner, since the second tile would also be on a wall and the wall rule forbids passing $Q_2$. Write $U$ for its other right angle. Then $PU=x$ is perpendicular to the wall, and a right angle remains at $P$. If the opposite edge passed $U$, the short seam $UQ_2$ would have at most a right angle free at both ends. Hence $PU$ is matched by one $x$. The new tile must give an acute angle at $P$ since a right angle would put $s(x)$ on the wall.

The final acute angle at $P$ is on the wall. Its inner long arm meets the third tile's $y$, so the wall rule forces a full match and the fourth tile has $x$ on the wall. The four obtuse ends $Q_1,Q_2,Q_3,Q_4$ now have consecutive seam lengths

$$
2s(y),\qquad 2s(x),\qquad 2s(y).
$$

**No wall edge $d$.** If $x=d$ and two acute corners share $a$, then $Q_1Q_2=2b<d$ and $2b$ is neither short length. A filling from $Q_1$ must pass $Q_2$. Since $s(d)=c$ cannot be on a wall, the four-tile step applies. Reading backward from the fourth tile leaves only $45^\circ$ at $Q_3$ too. The middle seam $Q_2Q_3$ has length $c+c$ and must be filled by a single $a$, which cannot be acute at both ends.

A wall edge $d$ would therefore meet an obtuse corner at its acute end, with inner $a$ against $c+c$. At $V$ a right and an obtuse angle leave $135^\circ$, while at $Q$ at most $90^\circ$ remains. The seam $VQ$ of length $b$ can only be filled by a single $b$, right at $Q$. Hence the wall rule forces a reflected tile also with $d$ on the wall. Repeating the argument for that tile would give both arms of the remaining right angle at $Q$ length $b$, impossible. This excludes $d$ on the wall, and $b$ loses its only partner. All walls now consist of $a$.

**An endless progression.** A frame corner is therefore two acute corners sharing $d$. Between the two obtuse ends the length $c+c$ has at most a right angle available at either end and is filled by a single $a$. Start along the wall at the end where it gives a right angle. This forces the next reflected tile by the wall rule, with the other arm $b$ of the right angle starting along the new tile's $c$.

Call the new tile the first and the starting point $Q_1$. At its acute point $P$ two acute corners again share $d$. The seam $Q_1Q_2$ has length $2c=a$ but its filling starts with $b$, hence passes $Q_2$. The four-tile step applies since $s(a)=b$ can no longer lie on the wall. Only $45^\circ$ remains at $Q_2$, so a long edge along $Q_2Q_3$ passes the length $2b$ and leaves only $45^\circ$ at $Q_3$. The last seam $Q_3Q_4$ of length $2c$ is filled by a single $a$, acute at $Q_3$ and right at $Q_4$.

The initial condition has recurred, advancing $2a$ along the same wall. The intermediate $P$ cannot be a frame corner. Neither can the far wall endpoint be one, as that would leave only $45^\circ$ at $Q_4$. A finite wall rules out this progression. Only the Reid candidate survives.

## Dimensions and constructions

**Equal arms.** If $c=d$, then $\alpha=45^\circ+\arctan(b/a)$, so $a>b$. Put $s=a+b$. With

$$
R=(0,0),\quad A=(a,0),\quad B=(0,b),\quad S=(s/2,s/2),
$$

the four quarter-turn copies about $S$ form a square of side $s$. An $m$ by $n$ array realizes the claimed orders.

Necessity at $60^\circ$ was proved above. At all other angles use [Laczkovich, Theorem 1.4](https://doi.org/10.1007/s13366-022-00663-x) for family $\mathcal F_3$. Translate the tiled rectangle repeatedly to tile the first quadrant. Every square of the $s$-grid based at the origin consists of four tiles. A frame edge cutting through a grid square would divide it into two rectangles, the smaller by tile count having at most two tiles. A single tile cannot form a rectangle. A separating line dividing a rectangle into two quadrilaterals meets the interiors of opposite sides and produces adjacent right angles, also impossible. Thus the dimensions are multiples of $s$.

**Reid's rectangle.** Take $A=(0,0), R=(3,0), B=(3,1), S=(2,2)$. The following coordinates specify the six-tile construction in [Barequet, Golomb and Klarner, Figure 14.7.6, right](https://www.csun.edu/~ctoth/Handbook/chap14.pdf#page=18). Read each row in order $A,R,B,S$.

| Tile | $A$ | $R$ | $B$ | $S$ |
| ---: | --- | --- | --- | --- |
| 1 | $(0,3)$ | $(0,0)$ | $(1,0)$ | $(2,1)$ |
| 2 | $(1,0)$ | $(4,0)$ | $(4,1)$ | $(3,2)$ |
| 3 | $(0,3)$ | $(3,3)$ | $(3,2)$ | $(2,1)$ |
| 4 | $(6,3)$ | $(3,3)$ | $(3,2)$ | $(4,1)$ |
| 5 | $(7,0)$ | $(4,0)$ | $(4,1)$ | $(5,2)$ |
| 6 | $(7,0)$ | $(7,3)$ | $(6,3)$ | $(5,2)$ |

The last three are half turns of the first three about $(7/2,3/2)$. The unit is $7\times3$. Three columns and seven rows give a square of side 21.

**Integral walls.** Each wall length is $x+y\sqrt2$ with nonnegative integral coefficients. The product of the two dimensions is $7N/2$, so both are integers or both are integer multiples of $\sqrt2$. In the latter case wall edges can only be $d,c$. The wall rule excludes $c$, forcing two acute corners sharing $a$ at a frame corner. Between the two obtuse ends the seam has length $2b=2$ with at most a right angle free at each end. It would require a long edge, yet both long lengths exceed two.

Thus wall edges have lengths $3,1$. A short wall edge must meet a long one at its obtuse end, so each dimension is at least three. Area makes $N$ even and forces a dimension divisible by seven. Hence $N\ge6$.

**Excluding eight.** The only size for eight tiles is $4\times7$. Up to reflection the bottom wall is $1+3$, with the short edge obtuse at $(1,0)$ and the long edge right at $(4,0)$. The other right corners of the two bottom tiles are $P=(2,1)$ and $Q=(3,2)$. The right wall starts with length one, then three. The third tile's long diagonal side runs from $(4,1)$ to $(2,3)$ through $Q$, and the second tile's runs from $(1,0)$ to $Q$ through $P$.

Each of $P,Q$ has a right and a straight angle already, leaving a right angle. The opposite edge along $PQ$ cannot pass either end. Since $|PQ|=\sqrt2<2$ and every edge has length at least one, a single edge of length $\sqrt2$ must fill it, yet that edge has an obtuse end. This contradiction completes Theorem 4. $\square$
