# Pentagons with two nonobtuse angles. Following the sides

[Classification](triangle-pentagons.md) · [Angle table](triangle-two-angles.md) · [Main theorem](triangle-case.md)

We eliminate the remaining angle lists for pentagonal tiles, with no restriction on the parity of their number. Sections 1 and 2 also give an independent stronger statement for two of the lists.

**Two-triangle lower bound.** Suppose the pieces are congruent genuine convex pentagons together with equilateral triangles, whose sizes are arbitrary. If the multiset of pentagon angles is either

$$
 (30,90,120,150,150)\qquad\text{or}\qquad(60,90,120,120,150),
$$

then a rectangle requires at least two equilateral triangles.

As elsewhere the angles are in degrees. Assume at most one equilateral triangle for the first two sections and exactly one thereafter. Write $H$ for a triangle angle, of measure 60. The two nonobtuse pentagon positions are adjacent by the [wall count](triangle-case.md#1-the-number-of-sides). Use **cyclic** order and side lengths

$$
 B,A,R,Q,P,\qquad
 BA=u,\quad AR=r,\quad RQ=s,\quad QP=t,\quad PB=v .
$$

Here $B=90$ and $A=a$ is acute. In particular $t$ now denotes a length. With $BA$ directed east and $BP$ north, the five successive directed sides point at angles

$$
 0,\quad 180-a,\quad 360-a-R,\quad P+90,\quad 270 .
 \tag{1}
$$

Reflections of this model are allowed. A subscript identifies a tile. For instance $P_1=A_2$ means the two vertices coincide. The arms at a vertex are the two incident sides.

At a junction omit straight sectors. Besides the frame corners, this leaves half-turns and full turns. If two sides start along the same ray, the shorter one's endpoint in the interior of the longer side is a half-turn. The longer side may have other junctions. We call an angle *forbidden* if no half-turn can contain it. A side ending in a forbidden angle cannot be overrun by a side along the same ray. An interior T-junction produced this way really is off the frame, since pieces already lie on opposite sides of a positive interval of the line.

## 1. An acute angle of 30 with obtuse angles 120, 150, 150

Give each angle the following score.

| Angle | 30 | 60 | 90 | 120 | 150 |
| --- | ---: | ---: | ---: | ---: | ---: |
| Score | 1 | 2 | 1 | 0 | $-1$ |

The pentagon scores zero, and each equilateral triangle scores six. Scores at junctions are nonnegative. At a half-turn a 150 requires a 30. At a full turn two 150's leave 60, and one 150 leaves 210 which cannot be filled by 120's alone. A half-turn containing a 120 scores exactly two. Each frame corner scores three unless it is occupied by a single $B$, when it scores one.

We show that a single $B$ at a frame corner forces the 120 **of its own tile** to occur at a half-turn. Follow the wall to $P$. If $P=120$ this suffices. If $P=150$, the directions of $AR,QP$ are $150,240$ respectively, and the direction of $RQ$ is 180 or 210. The horizontal and vertical projections of (1) give

$$
 \begin{array}{c|cc}
   &r&u\\ \hline
 Q=120&2v+\sqrt3\,t&s+\sqrt3\,v+2t\\
 R=120&s+2v+\sqrt3\,t&\sqrt3(s+v)+2t .
 \end{array}
$$

Thus $u,r$ are both longer than $t$, and in the second row both are longer than $s$. The $A$ completing $P$ on the wall sends either $u$ or $r$ along $PQ$. It passes $Q$, making $Q$ a half-turn. If $Q=120$ we are done. Otherwise $Q=150$ needs another $A$. Its arm along $QR$ passes $R$, making the remaining angle $R=120$ a half-turn.

Different single corners belong to different tiles as each has only one $B$. Their forced half-turns are distinct since a half-turn holds at most one 120. Charging these two points to the corresponding frame corner, we obtain at least twelve points in all. One triangle would supply only six.

## 2. An acute angle of 60 with obtuse angles 120, 120, 150

Every frame corner must be a single $B$. The angle 150 is forbidden. Starting from each frame corner we shall locate a different $H$.

Write 1 for the corner tile. On the wall $P_1$ must be 120. Use the $H$ there if present. Otherwise the missing 60 is $A_2$ of a second tile. We consider the two orders separately.

### 2.1. The order with $Q=150,\ R=120$

The directions in (1) are $0,120,180,210,270$. Thus

$$
 u=s+(v+2t)/\sqrt3>\max(s,t).
$$

The inward side $P_1Q_1$ of length $t$ ends at the forbidden angle $Q_1$. Tile 2 can only put its arm $r$ there, with $r\le t$.

If $r<t$, then $R_2$ is a half-turn. It must receive $H$. Otherwise the completing $A$ would extend its arm $u$ toward either $Q_2$ or $Q_1$. Both are forbidden and their respective distances $s,t-r$ are too short.

If $r=t$, we have $Q_1=R_2$ with angle sum 270, leaving exactly one $B_3$. Its two arms follow $Q_1R_1$ and $R_2Q_2$, both of length $s$. The longer-than-$s$ arm $u$ cannot pass $Q_2$, so it passes $R_1$. At this half-turn $R_1$ must receive $H$. Indeed, suppose $A_4$ fills the gap. Along $R_1A_1$ the arm $u>r$ would cross the frame at $A_1$. The other arm $r$ lands exactly at $A_1$. Then $R_4+A_1=120+60$ fills the wall angle, putting $R_4Q_4$ along the wall. Its endpoint $Q_4=150$ is forbidden.

For each starting corner the $H$ is paired with a 120 at $P_1$, at $R_2$ if $r<t$, or at $R_1$ if $r=t$. A given $R_2$ recovers the start by following its tile to its unique $A_2$ and then the unique $P_1$ there. In the other cases the angle belongs to the corner tile itself. Since two 120's cannot occupy a half-turn, the four $H$'s would be distinct.

### 2.2. The order with $R=150,\ Q=120$

The directions are $0,120,150,210,270$. Thus

$$
 2u=r+\sqrt3(s+t),\qquad 2v=\sqrt3\,r+s-t .
$$

Tile 2 cannot put $r$ on the wall, since it ends in the forbidden angle $R_2$. It must put $r$ inward against $t$, with $r\ge t$.

If $r>t$, then $Q_1$ is a half-turn. In the absence of $H$, an $A$ there must extend its arms along $Q_1R_1,Q_1R_2$ of lengths $s,r-t$ respectively. Both end in forbidden angles. Its arm $r$ is too long for the second and must match the first exactly, since its own end is also forbidden. Thus $r=s$, which gives $u>r$. This overruns the second segment. Hence $H$ is necessary at $Q_1$.

Suppose $r=t$. We now have

$$
 u-v=r+(\sqrt3-1)s/2>r,\qquad 2v>s.
$$

At $Q_1=R_2$ only $B_3$ can complete the full turn. Its arms run along the two sides of length $s$ toward $R_1,Q_2$.

**Reaching $Q_2$.** Unless we use an $H$ at $P_3$ first, $Q_2$ must be a half-turn. For $u>s$, the arm $u$ cannot pass $R_1$, hence must pass $Q_2$. For $u\le s$, the end $P_3$ of the arm $v$ lies in the interior of one of the two sides of length $s$. In the absence of $H$ it needs an $A$, with one arm along the remaining segment of length $s-v$. Since

$$
 r<u-v\le s-v<u,
$$

the arm $r$ would end too soon with a forbidden angle. The arm $u$ must pass the far end, which can only be $Q_2$.

**From $Q_2$ to the frame.** Unless $H$ occurs at $Q_2$, an $A$ completes this half-turn. Consider its arm along $Q_2P_2$.

* If the arm is $r=t$, it places a 150 at $P_2$ beside a 120. A right angle is needed. Its arm along $P_2B_2$ cannot be $u>v$, since that would cross the wall. With $v$ it would place a 120 next to $B_2=90$ on the wall, also impossible.
* If the arm is $u>t$, it passes $P_2$, making that vertex a half-turn. This needs $H$. Another $A$ along $P_2B_2$ cannot extend $u$ across the wall. Its arm $r$ would either cross the wall, put a forbidden 150 on the open segment, or land at $B_2$ with $150+90$.

Here $A_2B_2$ lies along the wall and $P_2B_2$ is perpendicular to it, justifying the wall comparisons.

**Recovering the start.** Each selected $H$ is at a half-turn with a unique 120. If $r>t$, the 120 is the corner tile's own $P_1$ or $Q_1$. If $r=t$, a selected $Q_2$ leads via $A_2$ to $P_1$. For a selected $P$, inspect the position of $B$ on that same tile.

| Position of $B$ | Selected angle | Way back |
| --- | --- | --- |
| Frame corner | $P_1$ | The corner is $B_1$. |
| Open wall | $P_2$ | Follow $A_2$ to $P_1$. |
| Interior | $P_3$ | Follow $B_3$ to the unique $Q_1$ there. |

Indeed a selected $P_2$ lies inside the side of length $u$ passing through it, off the frame. Hence $B_2$ cannot be a frame corner, for then both its arms would be on walls. Also $B_3$ belongs to a full turn. These alternatives recover a unique starting corner. Thus four different $H$'s would be required. This proves the two-triangle lower bound. $\square$

## 3. Two further lists with $a=30$

From now on there is exactly one equilateral triangle. With $\theta=R-150,\ \phi=P-90$, closure in (1) gives

$$
 u=\frac{\sqrt3}2 r+s\cos\theta+t\cos\phi,\qquad
 v=\frac12r+s\sin\theta-t\sin\phi .
 \tag{2}
$$

In the following lists the angles 105, 135 and 165, when present, are forbidden. Every frame corner is $B$, $AAA$ or $AH$.

### 3.1. Obtuse angles 105, 150, 165

At each junction give the score

$$
 w=\#A+2\#H-\#150+\frac{\#105-\#165}{2},
$$

where the symbol $\#$ counts occurrences of the indicated angle. The total is six. Each junction has nonnegative score. The combined number of 105's and 165's is even by reduction modulo 30, so it is zero or two. Two 165's require an $A$, two 105's pay for a possible 150, and one of each leaves 90. With neither present, a 150 at a half-turn or two at a full turn have their negative scores cancelled exactly. A single 150 at a full turn leaves 210, which cannot be made of right angles alone.

An $AAA$ or $AH$ frame corner already scores three. At a single $B$ the wall forces $P=150$, completed by an $A$ whose arm on the wall must be $u$, since $R$ is forbidden. Thus $r$ meets $t$ going inward. Both far ends $R,Q$ are forbidden, so $r=t$. Equation (2) yields

$$
 u=(\sqrt3/2+1/2)r+s\cos\theta>r,\qquad
 v=(1/2-\sqrt3/2)r+s\sin\theta<s .
$$

At their common end $Q+R$ leaves 90. If $AAA$ or $AH$ fills it, we have found three points. If a $B$ fills it, its arm $v$ ends at $P$ in the interior of one of the two sides of length $s$. Again $P$ needs an $A$. The arm $u>t$ cannot go along $PQ$ since $Q$ is forbidden, so $r=t$ gives another junction with $Q+R$.

Every step can be reversed. At the new junction follow the unique $Q$ back along its side $t$ to $P$. The $B$ of this tile was the preceding junction. All successor junctions are interior full turns. Hence paths from different corners cannot merge, and a path from a frame corner cannot enter a cycle. Finiteness makes each path end with three points. This would require twelve points.

### 3.2. Obtuse angles 120, 135, 165

We again associate a different $H$ with each frame corner. An $AH$ corner gives one immediately.

**A single $B$.** We have $P=120$, so $\theta=\pm15$ and $\phi=30$. From (2),

$$
 t<r+s,\qquad u\ge\frac{\sqrt3}2(r+s+t)>t .
$$

Without $H$ the 120 at $P$ needs two $A$'s. The one next to the wall has $u$ on it, since $R$ is forbidden, and extends $r$ inward. The one next to $P$ cannot put $u$ against $t$, because it would pass the forbidden $Q$. Putting $r$ against $t$ forces $r=t$ since both far ends are forbidden. On the seam between the $A$'s, the first one's $r$ must be at least the second one's $u$, impossible since $u>t=r$. Thus $H$ occurs at $P$.

**An $AAA$ corner with $R=120$.** Now $\theta=-30$ gives

$$
 r>s,\qquad u\ge\frac{\sqrt3}2(r+s)>s .
$$

If either outer tile puts $r$ on the wall, its $R$ must receive $H$. Otherwise an $A$ would extend $u$ or $r$ along $RQ$, passing the forbidden $Q$. If both outer tiles put $u$ on the walls, they send $r$ inward. One of these arms coincides exactly with the middle tile's $r$. The double $R$ at its end leaves 120. Without $H$ the possible completions are $AAAA$, $AB$, or a single $R$. In the first two cases at least one of the two sides of length $s$ meets $u$ or $r$ from an $A$. In the last case one meets $r$ from the added $R$. Each would pass the forbidden $Q$. Thus an $H$ is required at the double $R$.

**An $AAA$ corner with $R$ forbidden.** Both outer tiles must put $u$ on the walls and $r$ inward. The middle tile matches them with $u,r$. One seam forces $r\ge u$ and the other gives a double $R$. With $\theta=\pm15$, equation (2) gives

$$
 \begin{aligned}
 s&\le(2/\sqrt3-1)r,\\
 t\cos\phi&\le(1-\sqrt3/2)r,\\
 t\sin\phi&<(r+s)/2\le r/\sqrt3 .
 \end{aligned}
$$

The first two inequalities follow by bounding $s\cos\theta+t\cos\phi\le(1-\sqrt3/2)r$ and using $\cos\theta>\sqrt3/2$. The last follows from $v>0$. Squaring and adding the two bounds on $t$ gives $t<\sqrt3\,r/2$. Thus $s,t<u\le r$.

The double $R$ leaves 30 or 90. If it has no $H$, the only completions are $A$, $AAA$ or $B$. At least one of the two outgoing sides of length $s$ meets an arm $u$ or $r$. This makes its $Q$ a half-turn, so $Q=120$. Here two $A$'s cannot supply the missing 60. An arm $u$ or $r$ against the other incident side of $Q$ would overrun its forbidden end, since $s,t<u\le r$ and both $R,P$ are forbidden. Thus $Q$ receives $H$.

**Distinctness.** At a half-turn $120+H$, the 120 is the only tile angle. If it occupies position $P,Q,R$ respectively, following the same tile to $B,A,A$ respectively recovers the frame corner. At a double $R$ receiving $H$, both $A$'s of those tiles are at the starting corner. There cannot be two disjoint such pairs at a point, and sharing a tile identifies the same starting corner. The $AH$ cases use the corner itself. We would need four $H$'s.

## 4. Two lists with $a=45$

Write $C,D,E$ for the obtuse angles in increasing order, independently of the cyclic order. Assign the following scores.

| $(C,D,E)$ | $A$ | $B$ | $C$ | $D$ | $E$ | $H$ |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| $(120,135,150)$ | 1 | 2 | 0 | $-1$ | $-2$ | 4 |
| $(105,135,165)$ | 3 | 6 | $-1$ | $-3$ | $-5$ | 8 |

The pentagon scores zero. Each frame corner is $B$ or $AA$ and scores the value of $B$. The following are all possible half-turns and full turns up to permutation, with each pair $AA$ interchangeable with $B$. Write $A^j$ for $j$ copies of $A$.

| List | Turn | Score | Combinations |
| --- | --- | ---: | --- |
| First | Half | 0 | $AD$ |
| First | Half | 4 | $A^4,\ CH$ |
| First | Full | 0 | $EEH,\ CCC,\ A^2DD,\ A^2CE$ |
| First | Full | 4 | $A^5D,\ ACDH$ |
| First | Full | 8 | $A^8,\ A^4CH$ |
| Second | Half | 0 | $AD$ |
| Second | Half | 12 | $A^4$ |
| Second | Full | 0 | $DEH,\ ACCC,\ A^2DD,\ A^2CE$ |
| Second | Full | 12 | $A^5D,\ A^3EH,\ A^2CCH$ |
| Second | Full | 24 | $A^8$ |

To obtain the table place at most three obtuse angles, remove zero or one $H$ from the gap and check whether the remainder is a nonnegative multiple of 45. Replacing any two $A$'s with a $B$ preserves the score. This also proves that all scores are nonnegative.

### 4.1. Two single corners and equal arms

The available scores away from frame corners are respectively $12-8=4$ and $24-24=0$. At most one half-turn is exceptional, meaning different from $A+135$. At least three walls have no positive interval of the filler, and each contains an $AB$ side by the wall count. If its $B$ end is on the open wall, it gives the exceptional half-turn. Thus on at least two walls a $B$ end is a single frame corner. These are distinct since each such $B$ has just one $AB$ side.

Each single $B$ leads on the wall to $P$. These are distinct half-turns, so $P=135$ and each is completed by an $A$. Suppose the latter sends $r$ along the wall. It ends at $R$, giving an exceptional half-turn. Otherwise $r$ and $t$ meet inward. If unequal, their first endpoint $R$ or $Q$ also gives an exceptional half-turn. Such exceptions from different starts are distinct. A half-turn holds at most one obtuse angle, $Q$ belongs to the starting tile, and $R$ belongs to the tile whose unique $A$ completed $P$. Hence $r=t$.

In (1) put $d=R-135$. Closure gives

$$
 u=\sqrt2\,r+s\cos d,\qquad v=s\sin d.
$$

Positivity forces $R>135$. Thus $(Q,R)=(120,150)$ or $(105,165)$, with $d=15,30$ respectively. In both cases

$$
 u>r,\qquad v\le s/2,\qquad u+v>s.
$$

Now $R$ is forbidden. At every single corner the $A_2$ at $P_1$ must therefore send $r$ inward along $t$, giving $Q_1=R_2$. The remaining 90 is filled by $B$ or $AA$.

### 4.2. The completion by $B_3$

The arms of $B_3$ follow the two sides of length $s$ toward $R_1,Q_2$. If $u>s$, it can only pass $Q_2$, since $R_1$ is forbidden. If $u\le s$, we have

$$
 r\le(1-\cos d)s/\sqrt2<s/2,\qquad r<s-v<u .
$$

In the latter case $P_3$ is in the interior of one of those sides and needs an $A$. This $A$ cannot send $r$ along the rest of the segment, for it would stop early at a forbidden angle. It must send $u$ past the far endpoint, again necessarily $Q_2$. In both cases $Q_2$ is a half-turn. The only possible one is $120+H$ in the first list, consuming four points.

### 4.3. The completion by $AA$

The internal seam of the two $A$'s cannot match $r$ with $u$, for the shorter $r$ would stop at a forbidden $R$.

**Suppose $u>s$.** The internal seam cannot consist of two arms $r$, for the two outer arms $u$ would pass $R_1$ on one side. Thus the internal seam consists of two arms $u$, whose ends give two $B$'s at one junction. This costs at least four points in the first list and is impossible in the second with zero points to spare.

Under the four-point bound a junction containing two $B$'s contains exactly two, by the table. Their arms $u$ determine the two $A$'s and hence their junction with $Q_1,R_2$. This determines the starting tile. A junction charged in Section 4.2 instead has $120+H$, with $Q_2$ leading via $A_2$ to $P_1$. Consequently each single frame corner requires a distinct four-point junction. At least two such corners exceed the available score.

**Suppose $u\le s$.** Then $r<s$, so the two outer arms cannot be $r$ since they would end early with a forbidden $R$. The internal arms are therefore two $r$'s and their common end gives a double $R$. In the second list this leaves an impossible gap of 30. In the first list the remaining 60 must be $H$.

If a frame corner itself is $AA$, its two arms along the frame must be $u$ since $R$ is forbidden. This too gives a double $R$ at the common end of the two arms $r$. Thus every frame corner, single or split, forces an $H$ at a half-turn $Q_2$ or at a double $R$. The two types of junction differ. At a double $R$ following the two arms $r$ back to their $A$'s gives either the original frame corner or the full turn with $Q_1,R_2$, which identifies that corner. Four different filler corners are again required. This eliminates both lists.

## 5. Following both walls from the same corner

The [angle table](triangle-two-angles.md) now leaves the paired family with $a\ne30,45,60$ and the five fixed possibilities. Call the position of angle $180-a$ the partner of $A$. The remaining two obtuse angles are as follows.

| Case | Remaining obtuse angles |
| --- | --- |
| Paired family | $120,150$ |
| $a=40$ | $110,160$ |
| $a=75$ | $120,150$ or $127.5,142.5$ |
| $a=80$ | $120,150$ or $130,140$ |

In the paired family the multiplicities of $A$ and its partner agree at every junction. Thus only $B$ can occupy a frame corner. A half-turn is $BB$, $A$ with its partner, or $120+H$. The same follows for the fixed cases by inspection, with the single additional possibility $AAAH$ when $a=40$.

Follow the wall from each $B$ to $P$. At most three of these four half-turns could use $H$, since each has a unique obtuse angle from its own corner tile. Hence $P$ is the partner and

$$
 P=180-a,\qquad Q+R=270.
$$

### 5.1. Two length consequences

At each frame corner the $P_1$ on the wall needs $A_2$. If the latter sends $r$ along the wall, $R_2$ needs $H$. Otherwise the sides $r,t$ meet inward. If unequal, the first endpoint $Q_1$ or $R_2$ also needs $H$. No two starts could use the same $H$, since the unique obtuse angle there is either the corner tile's own $Q_1$ or an $R_2$ whose $A_2$ recovers $P_1$. Thus $r=t$.

Put $c=180-R$ and $d=a-c$. Equation (1) gives

$$
 \begin{aligned}
 u&=(\cos a+\sin a)r+s\cos d,\\
 v&=(\sin a-\cos a)r+s\sin d .
 \end{aligned}
 \tag{3}
$$

In particular $u+v>s$. For $0\le d<90$ this follows by addition. If $-90<d<0$, then $v>0$ gives $(\sin a-\cos a)r>s\sin(-d)$, so $u>s(\sin(-d)+\cos d)>s$.

### 5.2. The paired family and the angles 75 and 80

From the same frame corner go along the two walls to $P_1$ and $A_1$. The latter cannot be another frame corner, since all four are occupied by $B$. The completions are $A_2$ and $P_0$ respectively.

* If $A_2$ sends $r$ along the wall, use the $H$ at $R_2$. If $P_0$ sends $t$ along the wall, use the $H$ at $Q_0$.
* Otherwise both pairs send the equal arms $r,t$ inward, giving $Q_1=R_2$ and $R_1=Q_0$. Both junctions already contain 270. Each needs exactly one $B$. In the paired family inserting an $A$ would also require its obtuse partner, absent among $Q,R$. For 75 and 80 a gap of 90 likewise allows only $B$.

In the latter case consider the whole side $Q_1R_1$ of length $s$. On the opposite side the two ends start with $B$'s. Thus the intervening segment is covered by a chain of whole sides. No side can continue past an end, as both ends are full turns.

**Some filler corner lies in the relative interior of this segment.** Otherwise the intermediate junctions of the chain can only be $BB$ or $AP$. Every side in it has both ends among $A,B,P$, hence must be $u$ or $v$. The chain starts and ends at $B$ and has equally many $A$ and $P$ ends in between. Each $u$ supplies one $A$ and each $v$ one $P$. The chain is nonempty, so it has at least one of each. This contradicts $s<u+v$.

Thus we can select an $H$ for each frame corner. On the wall the unique obtuse angle $R_2$ or $Q_0$ leads to $A_2=P_1$ or $P_0=A_1$ respectively, recovering the start. At an interior selection only one straight sector passes through the point, since there is also a genuine $H$. It identifies the side $Q_1R_1$ of the corner tile. The selections are distinct and four are impossible.

### 5.3. The angle 40

Here $Q,R$ are 110 and 160 in some order. Both are forbidden. We cannot have $c=70$, since (3) would give $v<0$. Thus $c=d=20$. From $P_1=A_2$ the inward arms lead to $Q_1=R_2$, where the remaining 90 requires $B_3$. Both arms of $B_3$ go along sides of length $s$ with forbidden far ends. Hence $u,v\le s$. By (3),

$$
 \frac rs\le\frac{1-\cos20}{\cos40+\sin40}<\frac12,\qquad
 \frac vs<\sin20<\frac12 .
$$

Therefore $P_3$ lies in the interior of a side of length $s$ and requires an $A$. Along the remaining segment we have $r<s-v<u$. The short arm $r$ would end in a forbidden angle and the long arm $u$ would pass one. This final contradiction eliminates every pentagon with only two nonobtuse angles. Together with the [three-angle case and construction](triangle-pentagons.md), it proves the classification. $\square$
