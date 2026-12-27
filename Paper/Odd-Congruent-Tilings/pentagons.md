[Contents](README.md) · [Two-color lemma](seams.md) · [Quadrilaterals](quadrilaterals.md)

# Appendix C. Exclusion of convex pentagons

**Theorem C.** A convex tile admitting a finite congruent tiling of a rectangle has at most four whole edges.

[Rao, Ren and Wang, Theorem 1.1 and the following paragraph](https://dmtcs.episciences.org/articles/6596/download#page=2) excluded six or more sides and announced a computer-assisted exclusion of pentagons. We give a proof by angle counts, local contacts and length projections. All arguments permit reflections and partial edge contacts.

## Counting small angles

Measure angles in right angles. A tile with $n$ whole edges has at least two small angles, meaning angles at most right, by the [wall observation](seams.md). Let their number be $r$. If a group contains $\ell$ small and $k$ obtuse corners, its sum $S\in\{1,2,4\}$ satisfies

$$
S\le\ell+\tfrac32 k.
$$

For $k=1,2$ use integrality and $S<\ell+2k$. For $k\ge3$ use $S\le4$. Equality is possible only with right angles alone or with $k=2$ and $S=\ell+3=4$. Summing and dividing by the tile count gives

$$
2n-4\le r+\tfrac32(n-r),\qquad n+r\le8.
$$

In equality all frame angles are right. The tile occupying a frame corner has its two neighboring corners on the frame too, giving three consecutive right angles. This excludes $n=6,r=2$.

For pentagons only $r=3,2$ remain. For $r=3$ equality holds. The three consecutive right angles account for all small corners, and every obtuse corner meets another obtuse corner and one right angle at a full turn. No obtuse corner occurs on the frame or inside any whole edge.

## A pentagon cut from a rectangle

The lower left tile is a rectangle $[0,A]\times[0,B]$ with its upper right corner cut off. Its cut edge joins $v=(A,q)$ to $w=(p,B)$. Exchange axes to make $p\ge q$. Write

$$
A=p+c,\qquad B=q+d,\qquad L=|vw|=\sqrt{c^2+d^2},\qquad p,q,c,d>0.
$$

Call $A,B$ full sides, $p,q$ short sides and the four together straight sides. Each wall consists of full sides.

**Lowest obtuse vertices.** The minimum height of an obtuse corner is $q$. At each such vertex two obtuse angles send short sides of length $q$ down the same vertical ray to the bottom wall. The third tile has a right angle between their cut edges.

Indeed let the minimum height be $h$. The strip $0<y<h$ meets no cut edge. A transverse path in the strip from the lower left tile to any tile meeting the strip crosses only straight sides. Thus straight sides of all these tiles are axial. At a lowest obtuse vertex the three sectors are all smaller than a half turn, so a dividing ray goes strictly downward and must be vertical. If a right corner bordered it, its other arm would be horizontal and that tile would lie below this supporting line. Its slanted cut edge would have at least one lower endpoint. Thus both sectors along the ray are obtuse and both short sides descend at least $q$. Since $v$ has height $q$, equality follows.

Let $T$ be the tile with a right angle at $v$ between the cut edges. Opposite either cut edge from $v$ is a string of whole straight sides. Neither obtuse end can be passed and two overlapping cut edges would have to coincide entirely, impossible at $v$. Interior joints are pairs of right angles. A short side in such a string must have its obtuse end at the far endpoint.

**If both arms of $T$ at $v$ are full**, let their lengths along $vw$ and the other cut edge be $s,t$. Then $A,B\le L<c+d$, so $p=A-c<d<B$ and $q=B-d<c<A$. Thus each short side is shorter than either full side.

If $s=L$, tile $T$ gives a right angle at $w$ with a short side as its other arm. The remaining obtuse corner there has a cut edge. Along the corner tile's short side toward the left it would cross the frame since $L>p$. Along the short side of $T$ it would contain that side's obtuse end in its interior. Thus $s<L$.

At the first joint on $vw$ the other side of $T$ is short and perpendicular. The next tile must send a short side along the same ray, since a full one would contain the first obtuse end in its interior. Its side along $vw$ is therefore full. As $L<c+d<A+B=s+t$, the remainder is less than $t$. This next side must also have length $s$, with $s<t$. The perpendicular short sides are consequently copies of the same position, ending in equal obtuse angles at the same point. Each is $135^\circ$, so $c=d$. But $L=\sqrt2c<2s$ cannot contain both full sides.

**The remaining lengths.** One arm of $T$ must therefore be short, occupying a whole cut edge. The other is its adjacent full side. Since $q<\min(A,B)\le L$, necessarily $p=L>q$. Both descending short sides at $v$ now have type $q$, making the obtuse angles $135^\circ$. Scale to $c=d=1$. Then $L=\sqrt2$, $A=1+\sqrt2$. The full side $B=1+q$ adjacent to $p$ either fills the other cut edge or leaves less than one. The only possible completion is a single $q$. Thus $B+q=L$ or $B=L$.

Let $u=B/A$ and let the frame dimensions be $W,H$. Each is a nonnegative integral combination of $A,B$, and the lower left tile uses $B$ on a wall. A nonconstant polynomial $P$ with nonnegative integer coefficients therefore satisfies

$$
P(u)=\frac{WH}{A^2}=\frac{N(AB-1/2)}{A^2}
=N\left(u+\sqrt2-\tfrac32\right).
$$

For $B+q=L$ we get $u=1/2$, making only the left side rational. For $B=L$ we get $u=2-\sqrt2$, giving $N/2$ on the right. Conjugating $\sqrt2$ strictly increases the left side while fixing the right. Both are impossible.

## Two small angles

The two small angles must be adjacent. They cannot both be right, since then no acute angle could complete a wall obtuse angle and a frame corner tile would need three right angles. Denote them by $x\le y$ with $0<x<1$, $y\le1$.

**Angle reduction.** In right-angle units the multiset is either

$$
\{x,1,2-x,1+x/2,2-x/2\},\qquad 0<x<1,
$$

or

$$
\{1/3,1,4/3,3/2,11/6\}.
$$

### Two forced full turns

Temporarily measure in units of the smallest angle. Put $h=1/x>1$, $\eta=y/x$. List the three obtuse angles by decreasing supplements as

$$
X=1,\quad Y=\eta,\quad P=2h-p,\quad Q=2h-q,\quad R=2h-r,
$$

$$
1\le\eta\le h,\qquad h>p\ge q\ge r>0,\qquad p+q+r=1+\eta.
$$

Equal positions remain separately labeled. Use $[X]$ for a group's count of $X$, and similarly elsewhere. Each position occurs $N$ times globally, so a strict excess of one count over another somewhere requires the reverse inequality elsewhere. A group of angle sum $mh$ has $m=1,2,4$ and $\sum m=6N$. A group with two or three obtuse corners is a full turn. Its small-angle sum is respectively the sum of their supplements or that sum minus $2h$.

Assign zero to small angles and two to obtuse ones. The total per tile is six. Frame corners have deficit relative to $m$, so some group has excess. It must be a full turn with three obtuse corners. In particular $p\ge2h/3$.

Next give $X$ weight one and every other position two. Each angle is strictly less than its weight times $h$. Each group's integral weight exceeds $m$. Frame corners have weight at least two and half turns at least three. Total weight $9N$ equals $\tfrac32\sum m$, forcing a full turn of weight less than six, hence five. Its possibilities are

$$
X^5,\qquad X^3G,\qquad XGH,\qquad G,H\ne X.
$$

In the last case $G,H$ must be obtuse because $1+h+2h<4h$. Their supplements sum to one.

### When $1<h<2$

Only $Y$ can occupy a frame corner, so $\eta=h$. Its two neighbors on a corner tile lie on the frame and at least one is obtuse. This must combine with a single $X$ in a half turn. Call it $A$, the other obtuse angles $B,C$, and their supplements $1,\beta,\gamma$ with $\beta\ge\gamma>0$ and $\beta+\gamma=h$.

Suppose $\gamma\ne1/2$. No two supplements, allowing repetition, then sum to one. Put $s=h-1$. The weight-five full turn is $X^5$ or $X^3G$ with $G$ obtuse, giving $s=1/4$ or a supplement $3-2h=1-2s$. Hence $0<s<1/2$. This group has $[X]>[A]$, so another has $[X]<[A]$.

With only one obtuse angle $A$, the small sum would be one or $2h+1$, neither a multiple of $h$, requiring $X$. Two copies $AA$ need two $X$. If $A$ and a different obtuse angle occur without $X$, their supplement sum must be $h$, giving supplements $1,1,s$. No triple of obtuse angles is possible then, since $2+s<2h$ and $0<3-2h<1$.

Thus the group has three obtuse corners. Since one is $A$, the supplement sum minus $2h$ is less than one, hence zero. The case $AAA$ is already excluded. With one $A$, the inequality $1+\beta+\gamma<2h$ leaves only $ABB$, yielding $\gamma=1/2$. With two $A$ we get $\{\beta,\gamma\}=\{2s,1-s\}$. The weight-five condition still forces $s=1/4$, again $\gamma=1/2$. This proves the stated family in this range.

### When $h\ge2$

Now $p\ge2h/3>1$, so $q+r<\eta$. The weight-five group can only be $XGH$. Thus $q+r=1$ or $2q=1$ or $2r=1$. Put $u=h-\eta$, $v=h-p$. Then $0<v\le h/3$ and $q+r=1+v-u$.

Two observations will be used repeatedly.

1. If $0<u<1/2$, then $p=\eta$. Indeed $1+\eta>h$ forces frame corners to use only $X$, making $h$ integral. Every wall contains $XY$, so $Y$ occurs in a half turn. With small angles alone, one $Y$ leaves the noninteger $h+u$, two leave $2u<1$, and three are too many. Thus an obtuse angle has supplement $\eta$, necessarily $P$ since $q+r<\eta$.
2. Every group of three obtuse corners contains at least two $P$. It suffices to show $p+2q<2h$. For $q\le1$ use $p<h$. Otherwise $r=1/2$ and $p+2q=h+1+v-2u<2h$.

**Two positions supply the supplements.** Suppose $q+r=1$. Then $p=\eta\ge2h/3$ and $\eta<h$, so all frame corners contain $X$. For $e=q$ or $r$ write $E$ for its position. Some group contains $E$ without $X$. Otherwise if $q\ne r$ a group cannot have two $E$, since $2e<2$, $2e\ne1$ and a triple of obtuse angles requires two $P$. We would have $[X]\ge[E]$ everywhere. For $q=r$ the analogous inequality is $2[X]\ge[Q]+[R]$. Both would be strict at frame corners, contradicting global totals.

The group with $E$ but no $X$ has just three possibilities.

| Group | $PPE$ | $Y^3E$ | $YE^2$ |
| --- | --- | --- | --- |
| $e$ | $2u$ | $\eta-2u$ | $\eta/2$ |

Indeed $e<1$ excludes half turns. With three obtuse angles the remainder $e-2u<1$ must vanish. With one use $2\eta<2h+e<4\eta$. With two, the supplement sums other than $2e$ are $1$ and $\eta+e$, neither fillable with $Y$ alone.

If all triples of obtuse angles are $PPP$, their remainder $\eta-2u<\eta$ is made only of $X$ and is integral. The table leaves only $q=r=\eta/2$, contradicting $q+r=1$. Otherwise one supplement is $2u$. Since $2u+(\eta-2u)=\eta>1$ and $2u+\eta/2=(h+3u)/2>1$, the other must also be $2u$. Thus $q=r=1/2$ and $\eta=h-1/4$.

Assign weights $0,1,1,2,2$ in order $X,Y,P,Q,R$. Each angle is at least its weight times $\eta$ and $(m+1)\eta>mh$. Every integral group weight is at most $m$. Frame corners use only $X$, giving strict deficit, contrary to weight six per tile.

**One position supplies both supplements.** Now $q+r\ne1$. Rename $Q,R$ as $D,E$ with supplements $1/2,e\ne1/2$. The weight-five group is $XDD$. By observation 1, $u=0$ or $u\ge1/2$. We have

$$
e=1/2+v-u,\qquad 2e-\eta=1+2v-h-u\le1-h/3-u<1.
$$

If $2e\ge\eta$, then $u\le1/3$, hence $u=0$ and $e\ge h/2\ge1$.

If a triple of obtuse angles contains $E$, it is $PPE$ plus small angles by observation 2. The remainder $e-2v=1/2-u-v<1$ vanishes. Thus $u=0,v=1/2,e=1$, giving the family. Assume henceforth no such triple contains $E$.

If $e<1$, no half turn contains $E$. Since $2e<\min(2,\eta)$ and $2e\ne1$, two $E$ cannot meet. The supplement sums for $DE,PE$ are $e+1/2<\eta$ and $\eta+1/2$, neither fillable by one small angle. Thus $[X]+[Y]\ge2[E]$ in every group, strictly at frame corners, impossible.

So $e\ge1$. A half turn with $E$ needs $X$ because $e<\eta$. So does a full turn with just this obtuse angle, since

$$
2\eta<2h+e<3\eta,\qquad
3\eta-2h-e=h-3v+2e-3/2>0.
$$

Both $DE,PE$ require $X$ as well. Since $2\le2e<1+\eta$, the pair $EE$ requires at least two $X$ unless $2e=\eta$. Otherwise $[X]\ge[E]$ everywhere and strictly at $XDD$. Thus $2e=\eta$, so $u=0$ and $v=(h-1)/2\ge1/2$. The supplement sum for $PPD$ is below $2h$. Only $PPP$ remains, with remainder $(3-h)/2<1$, necessarily zero. Hence $h=3$.

In summary $\eta=h$ and the supplements are $\{1,h-1/2,1/2\}$ or, at $h=3$, $\{2,3/2,1/2\}$. Dividing by $h$ proves the angle reduction.

## Excluding the family except at two parameters

Return to right-angle units and write

$$
X=x,\quad Y=1,\quad U=2-x,\quad V=1+x/2,\quad W=2-x/2.
$$

Suppose $x\notin\{1/2,2/3\}$. Only $Y$ is possible at a frame corner, the only half turns are $YY,XU$, and a full turn with $V,W$ must be $VWY$.

For $x>1/2$ only $Y$ makes one, also the remainder after $V+W=3$. Neither supplement of $V,W$ is an integral multiple of $x$ under the exclusions. A half turn of small angles other than $YY$ would require $3x=2$. For $x<1/2$ write a group sum as

$$
[Y]+2[U]+[V]+2[W]+\tfrac x2 d,\qquad
d=2[X]-2[U]+[V]-[W].
$$

Since $U,W>3/2$, at most two occur together. If $d<0$ then $-1<-2x\le dx/2<0$, contrary to integrality. The $d$ sum globally to zero, so all vanish. Inspecting the integer part at one, two and four with $V,W$ gives the claimed groups.

The two neighbors of $Y$ in a corner tile must be $X,U$ since both lie on the frame. Use order $X,Y,U,T,Z$ with $\{T,Z\}=\{V,W\}$. Let $B=|XY|$, $S=|YU|$. Only these edges can lie on a wall. At either wall joint $XU$ the inward arms lead to $Z,T$. If one ended first it would give a forbidden half turn with $Z$ or $T$. They therefore end together, with a single further $Y$ there.

Opposite the corner tile's $TZ$ the two ends are consequently occupied by $Y$ angles. No edge can pass an obtuse endpoint here, so a string of whole edges fills the opposite side. All internal joints are $YY$ or $XU$, allowing only $XY,YU$. Starting at $Y$, arrival at $X$ requires $U$ next and vice versa, returning to $Y$ in two steps. The other end is also $Y$, giving $|TZ|\ge B+S$.

Along $U\to T\to Z\to X$ the two positive exterior turns add to a right angle since $T+Z=3$. The three vectors have pairwise nonnegative dot products. Thus

$$
|TZ|^2<|UX|^2=B^2+S^2<(B+S)^2,
$$

a contradiction.

## Three isolated angle lists

Write $A$ for the acute angle, $R$ for the right one, and $B,C,D$ for the obtuse angles in increasing order, retaining distinct labels on ties. The remaining tuples $(A,B,C,D)$ in degrees are

$$
(60,120,120,150),\qquad (45,112.5,135,157.5),\qquad (30,120,135,165).
$$

Each wall contains $AR$. Name the cyclic positions $A,R,P,Q,S$ and the side lengths $x,y,z,w,v$ in that order. Put $AR$ horizontally rightward with the tile above. With $e(\theta)=\cos\theta+\mathrm i\sin\theta$, the two paths from $A$ to $P$ give

$$
x+\mathrm i y=v e(A)+z e(90^\circ-P)+w e(S+A-180^\circ).
$$

If superposed arms starting in the same direction differ in length, the first end is a half turn. When this group has exactly two corners, the completing tile continues one arm along the line and matches its other arm against the other arm of the first tile.

### The first list

Let $O$ denote either $B,C$. In units of $30^\circ$, $A,R,O,D$ are $2,3,4,5$. Only $R$ occurs at a frame corner. The half turns are $RR,AO,A^3$, so $D$ can occur neither on the frame nor inside an edge. The corner tile has $RP$ along the wall, so call $P=B$. With $r=\sqrt3$ the projections are

| $(Q,S)$ | $2x$ | $2y$ |
| --- | --- | --- |
| $(D,C)$ | $rz+2w+v$ | $rv-z$ |
| $(C,D)$ | $r(z+w)+v$ | $rv-z+w$ |

The wall end $B$ of $RB$ meets $A$. In the first order $z<rv$, so $2x>(r+1/r)z>2z$. The inward $z$ leading to $D$ cannot face $x$, so faces $v\le z$. In the second order the arm $v$ of $A$ leads to $D$ and must go inward, giving $z\le v$.

If $z\ne v$, the first end $C$ needs $A$. In both orders $|z-v|<v$, so before reaching the original $D$ the continuing arm can only be $x$, with $x\le|z-v|$. This already excludes the first order. In the second the transverse arms $C\to D,A\to D$ must end together, giving $w=v$, whereas projection gives $x>v$. Thus normalize $z=v=1$ and set $t=w$.

Let $\mathcal S$ be the points where $C,D$ meet along their unit arms $Q\to B,S\to A$. As $C+D=270^\circ$, a single $R$ remains with its arms against the length-$t$ arms $C\to D,D\to C$. Every corner tile's $Q$ belongs to $\mathcal S$.

Some point has $C\to D$ against $y$. Otherwise this arm always faces $x$, giving $t\ge x$ and forcing the second order. There

$$
t-y\ge x-y=1+(r-1)t/2>1.
$$

Along $D\to C$ the $B$ end of $y$ comes first. The completing $A$ cannot continue its unit arm, since that would place $D$ inside an edge. It continues $x$, and the transverse $B\to C,A\to D$ give another point of $\mathcal S$. Thus from each frame corner and each point of $\mathcal S$ send the tile with the incident $R$ to its $Q$ end in $\mathcal S$. The unique $Q$ at the image determines the tile and its $R$, an injection from $|\mathcal S|+4$ points into $\mathcal S$, impossible.

Where $C\to D$ meets $y$, we have $y\le t$. If $y<t$, then $x+y>t$ in both orders, so the completing $A$ at $B$ must continue $v$ and use $x$ transversely. In the first order the unit $B\to D$ cannot face $x>1$. In the second the continuing $v$ also leads to $D$, so $t=y+1$.

In either case $x>t$, from horizontal projection in the first order and $x-y>1$ in the second. If $t=y$ then vertical projection gives $t<1$. If $t=y+1$ then $t>1$.

The unit arm $B\to Q$ cannot end earlier than an edge against it. In the first order $Q=D$. In the second, early arrival at $C$ would put $BC$ along the through line and the inward $C\to D$ against an arm of the completing $A$. Against $x$ this puts $D$ inside an edge since $t<x$. Against the unit arm both far ends are $D$ and must coincide, contradicting $t\ne1$.

For $t=y+1$ the transverse unit arm $B\to C$ at the previous $B$ faces $x>1$, impossible. For $t=y$ the simultaneous $D,B$ require $R$. The unit arm $B\to Q$ cannot face $x>1$ and must face $y<1$. The earlier $B$ needs $A$, yet the remainder $1-y<1$ fits neither arm of $A$. This excludes the first list.

### Rational arm ratios in the last two lists

Put $j=90^\circ/A\in\{2,3\}$, $a=A/2$ and

$$
E=90^\circ+2a,\qquad U=180^\circ-3a,\qquad D=180^\circ-a.
$$

For $j=2,3$ respectively, $(E,U)=(C,B),(B,C)$. In units of $a$ the five angles $A,R,E,U,D$ are $2,2j,2j+2,4j-3,4j-1$. Frame corners are $R,A^j$. Half turns are $RR,EA^{j-1},RA^j,A^{2j}$.

For every length coloring as in [Appendix A](seams.md#length-colorings) we claim $p_A=p_E=p_R=0$. Otherwise use the following group weights, writing position letters for their counts in the weight column. The last two columns list all negative full turns, each of weight $-1$.

| Condition | Group weight | $j=2$ | $j=3$ |
| --- | --- | --- | --- |
| $p_A=1$ and either $p_E=0$ or $j=3$ | $A-D$ | $ADD,RBD$ | $ADD$ |
| $p_A=0,\ p_E=1$ | $(2A-B-D)/j$ | $BBC,RBD$ | $BBB$ |
| $p_A=p_E,\ p_R=1$ | $(2A+B-2C-D)/4$ | $RCC$ | $RCC$ |
| $j=2,\ p_A=p_E=1,\ p_R=0$ | $(2A+4R-B-2C-3D)/4$ | $BBC,ADD$ | — |

To check the lists, a full turn has zero or two of $U,D$ together. After $DD,UD,UU$ the remainders are $2,4,6$ respectively, to be completed by $A,R,E$. With neither $U,D$, there are at most $j$ copies of $E$ and $[A]+[E]\equiv0\pmod j$. Substitution gives the table. At $RBD$ the mixed parity equals $p_A+p_C$ modulo two since a tile has an even number of color changes. Elsewhere inspect the positions with odd multiplicity. All negative groups have mixed parity one.

Each row has zero weight per tile and nonnegative frame corner weights. The half turn $RR$ has even mixed count and nonnegative weight. The other three have weight at least one except for $AC$ in rows three and four at $j=2$, where the weight is zero and $p_A=p_C$. Lemma A.1 forces zero weight throughout the frame. In the first two rows a wall $AR$ gives positive weight at $A$. In the last row every frame corner has positive weight. In row three frame corners must be $R$, and every monochromatic wall contains $AR$. The two arms at a frame corner therefore agree, contrary to $p_R=1$. This proves the claim and implies rational arm ratios at $A,E,R$.

### From the wall to all five lengths

Take $AR$ white. If the coloring is nonconstant, the two mixed corners are exactly $U,D$, also the only odd angles in units of $a$. Thus half and full turns have even mixed parity. A length coloring has no pure contrast, so Lemma A.1 excludes mismatched ends at full turns.

Two superposed white arms leading to odd angles must end together since a half turn admits no odd angle. They reach a full turn, with only $A,R,E$ possible in the remainder. If the arms of $E$ are white, the two odd corners have unmatched remaining black arms. Even if those of $E$ are black, a pair $DD$ is impossible, since it leaves just one $A$.

If $P=E$ both arms of $E$ are white. At a frame corner $A^j$ the two outside tiles put $AR$ on the walls and send $AS$ inward. At a frame corner $R$, follow the wall edge $RE$ to $EA^{j-1}$. The last $A$ can put only $AR$ on the wall, so the outside tiles send $EQ,AS$ inward. In both cases those white arms lead to odd angles. They either meet each other or one meets the middle tile's $AS$, both impossible.

If $P\ne E$, then $P$ cannot be on the frame, so frame corners are $A^j$. A wall consists of $n$ copies of $AR$ and $m$ copies of $AS$, the latter possible only when $S=E$. The $m$ occurrences of $E$ take distinct intermediate joints and cannot meet $R$. Only $n-1$ positions remain for $n$ occurrences of $R$, forcing $RR$. The two inward white arms $RP$ give $PP$. If $S=E$ its arms are white, a contradiction already. If $Q=E$, a frame corner also gives $SS$ as before. One of $PP,SS$ is $DD$, again impossible.

Every length coloring is therefore constant. Normalize $x=1$. All lengths are rational, since an irrational one could receive a sign opposite to one by a rational-linear functional avoiding all zeros.

Finally $\zeta=e(a)$ is a primitive $8j$-th root of unity. Since $\gcd(4j+1,8j)=1$, the cyclotomic field admits the automorphism $\zeta\mapsto\zeta^{4j+1}=-\zeta$. In the two-path identity the directions $0,90^\circ,A$ are even multiples of $a$, while at least one of $90^\circ-P,S+A-180^\circ$ is an odd multiple. Subtract the conjugated identity. The odd-power terms must sum to zero, yet all have positive real part. This eliminates the last two lists and proves Theorem C. $\square$
