# Six-sided targets and the two sides of a seam

[Interior holes](holes.md) · [Pentagonal targets](pentagon-classes.md)

We exclude $n=6$ under the hypotheses of Theorem D. The same proof excludes a hexagon for any number of strictly separated holes if $E\le16$. By [(1) in the common reductions](holes.md#2-counting-genuine-corners),

$$
 E=4\#\{j:p_j=4\}-2\sum_{p_j\ge8}(p_j-6).
$$

It is a multiple of four. With at most six holes it is at most 24. Equality means six parallelogram holes, and 20 means five parallelograms with at most one hexagonal hole. We use right angles as units, including in arguments of trigonometric functions, and read integer labels modulo four.

## 1. All four frame corners shared

The corners cost at least 20 in total. We first note a length test. If the angles at the ends of one side of the target sum to at most one, the other five side vectors lie in a sector of width at most one. Indeed their total variation in direction is the sum of the two end angles. Squaring their vector sum shows that the square of the chosen length is strictly greater than the sum of the other five squares. All cross terms are nonnegative and some are positive. In particular this side cannot have an equal-length partner.

If $E\le20$, each frame corner has exactly two angles, there is no division point on the walls and no T-junction inside. Opposite walls match by length. Each of the four wall sides has two end angles, and these eight angles sum to four. At least one side passes the length test, contradicting [balance by length](holes.md#1-direction-labels-and-the-sides-on-a-wall). With $E=24$, a frame corner containing three angles would again leave no division point and no T-junction. The eight end angles would sum to less than four, giving the same contradiction.

Hence $E=24$, every frame corner has two angles and $s\le2$. At least two walls have no division point, so each of these is a single side with acute ends. If the target had three nonobtuse angles, their sum would exceed two and any two different positions among them would sum to more than one. Each frame corner would then require two copies of the same position of angle $1/2$, with only one such position possible. This cannot furnish the different end positions of an undivided side. Thus there are just two nonobtuse positions, both acute, say $p,q$. If $p+q\ne1$, the same argument about repeated positions applies. Hence $p+q=1$.

Write $G$ for their joining side of length $a$. Three axis classes would give a partner of equal length for $G$, contrary to the length test. There are two classes. The sides immediately before and after $G$ are perpendicular, so the classes differ by one. All turns and angles consequently have integer labels, which excludes $p=q=1/2$. Each corner uses one $p$ and one $q$.

If $s=1$, exactly two genuine angles meet at the division point. At least one of the two wall sides must be $G$, since otherwise two obtuse angles meet there. The wall is longer than its opposite. If $s=2$ there are no interior T-junctions. Two division points on one wall would force its length to be $a$ by the opposite wall. Neither end side could be $G$, so the middle side would have to supply two acute angles, making it $G$ and giving excessive length. If two walls are divided once each, both are longer than $a$ and must be opposite. Each has a segment $G$ and the remaining lengths agree. Balance by length again contradicts the length test.

### A square with one target along each wall

We have $s=0$ and a square of side $a$. Write the boundary sides of the prototile in order as $G,U,V,W,Z,T$. The seam from each frame corner pairs $U$ with $T$. If their lengths differ, the four shorter ends give four T-junctions with the straight sectors on four distinct wall targets. This exceeds the remaining cost four. So $U,T$ have equal length $c$. Their directions are perpendicular. The directions of $V,W,Z$, of lengths $x,y,z$, are strictly between them. Each unit direction inside this quadrant has projections on the two boundary directions summing to more than one. Therefore

$$
 a^2>2c^2+x^2+y^2+z^2+2c(x+y+z).
$$

In particular $a>c+\max(x,y,z)$. Exactly one of $U,T$ has the class of $G$. To balance $G$ at least two of $V,W,Z$ must have its opposite label. The other class needs at least one of the three, so exactly two have the label opposite to $G$.

Let the four turns along $U,V,W,Z,T$ be $\delta_1,\ldots,\delta_4$, summing to one. We have $\delta_2\ne\delta_3$. Otherwise $V,Z$ differ in label by twice an integer, so they are in the same class and both opposite to $G$. The steps from $V$ to $W$ and from $W$ to $Z$ would be opposite odd residues modulo four, which cannot be equal.

### Four necessary exceptional junctions, counted with multiplicity

At the inner end $D$ of the seam from a frame corner, the two wall targets leave an acute gap $r=\delta_1+\delta_4$. Their next sides are $V,Z$ with far ends $C_V,C_Z$. We assign a mark for this frame corner to a T-junction or a full meeting of four genuine corners. These are the only interior meetings of positive cost that fit the remaining four units.

If $D$ is such a meeting, mark it. Otherwise one piece fills $r$.

* A target must use $p$ or $q$. One of its arms has length $a$, so it passes the corresponding $C_V$ or $C_Z$ and creates a T-junction there.
* For a hole compare the two contacts with the full lengths of $V,Z$. Any premature end or overrun gives a T-junction. When both contacts end exactly at the two $C$'s, use an exceptional meeting there if available.
* In the only remaining case the parallelogram hole contributes $2-r$ at each $C$, and the wall targets contribute $2-\delta_2,2-\delta_3$. Each meeting has three genuine angles, and separation requires a target to supply each missing angle. They are $1-\delta_3,1-\delta_2$. Since $p+q=1$, both $\delta_2,\delta_3$ belong to $\{p,q\}$. Their sum is less than one, forcing both to equal the smaller, already excluded.

Each mark uses an obtuse corner. At $D$ or a $C$ use the wall target there. The four obtuse positions of any wall target belong individually to the two seam ends and the two different $C$'s associated with its two frame corners. For a prematurely ending hole use its obtuse corner. The straight sector at that T-junction is unique and its side belongs to only one of the searches from the frame corners. Thus the four marks use distinct angle occurrences. A T-junction holds at most one obtuse angle and a four-corner meeting at most three. A cost of four cannot accommodate the marks.

## 2. A frame corner occupied by a single target

By [the corner count](holes.md#2-counting-genuine-corners) the only nonobtuse positions are adjacent angles $R=1$ and $\alpha<1$. Starting at $R$, and reflecting the model if needed, name the sides counterclockwise, with lengths in parentheses,

$$
 G(a),\quad U(c),\quad V(x),\quad W(y),\quad T(d),\quad B'(b).
$$

Here $G$ joins $R$ to $\alpha$ and $B'$ joins an obtuse angle $\beta$ to $R$. On a wall the supplement of $\beta$ must be a positive number of copies of $\alpha$, so $\alpha+\beta\le2$. The directions of $U,V,W,T$ span $\alpha+\beta-1\le1$. Since the two frame sides through $R$ are perpendicular,

$$
 a^2+b^2=\lVert U+V+W+T\rVert^2>c^2+x^2+y^2+d^2.
 \tag{1}
$$

Balance by length would require separate equal partners for $G,B'$ among the other four sides. The same holds if there are three axis classes. Thus only two classes occur, differing by one, and all angle labels are integers.

At any shared frame corner we need $\ell$ copies of $\alpha$, so $\alpha=1/\ell$ and $\ell$ is odd, at least three. For $f$ shared corners we find

$$
 24\ge E\ge4+4(\ell-1)f+2s\ge12+(4\ell-8)f.
$$

If $f>0$ and $\ell\ge5$, necessarily $\ell=5,f=1,s=2$. The two walls through the shared corner are undivided since the other two walls need division points. Each undivided wall joins $\alpha$ to $R$, hence is $G$. The square then has a third undivided wall because the opposite single target also has a whole $G$ on the frame. This is impossible.

If $\alpha+\beta<2$, every single-target frame corner gives a distinct wall point where $\beta$ requires at least two $\alpha$'s. Each costs four more than the minimum for a division point. The preceding bounds give $E\ge12+4f+4(4-f)=28$, with the same inequality when $f=0$. Thus $\alpha+\beta=2$.

Place $G$ east and $B'$ south. The directions of $U,T$ are $2-\alpha,3-\alpha$, with labels $t,t+1$. The labels of $G,B'$ are $0,3$. If $f>0$ then $\ell=3$, so $\alpha$ has label three and $t=3$. This gives $U,T$ the same labels as $B',G$ respectively. Hence $V,W$ must each be longer than the corresponding frame side, contrary to (1). This argument excludes $t=3$ in all cases. Now $f=0$ and $4\le s\le10$. Besides the eight wall sides from the four corner targets there are $s-4$ additional wall sides.

## 3. Two end turns that cannot equal the acute angle

Let the turns between $U,V,W,T$ be $\delta_1,\delta_2,\delta_3$, with sum one, and set $\psi=1-\alpha$. Projecting closure on $T$ gives

$$
 a\cos\psi-b\sin\psi>d,\qquad a>d .
$$

The strict inequality follows from the positive projections of $V,W$.

**First end.** Suppose $\delta_1=\alpha$. Then $V$ points west. Subtract $x$ from $a$ to obtain $p=a-x$, preserving closure and opposite-label balance. The same projection gives $p\cos\psi-b\sin\psi>d$, in particular $p>0$. Write the direction of $W$ as $2+\omega$ with $0<\omega<\psi$. Closure reads

$$
 p=c\sin\psi+y\cos\omega+d\cos\psi,\qquad
 c\cos\psi=b+y\sin\omega+d\sin\psi .
$$

* For $t=0$, $W$ must have label two, so $y=p+c$. The equations give $y(1-\cos\omega)>c>y\sin\omega$, impossible in the open quadrant.
* For $t=1$, we have $c>b$, so $W$ must help balance $U,B'$ and $p=d$. This contradicts the projection.
* For $t=2$, $W$ has label one, $y=b+d$ and $p=c$. Set $K=(1-\sin\psi)/\cos\psi$. Elimination of $c$ gives

$$
 Kb=y(\cos\omega-K\sin\omega)+d(\cos\psi-K\sin\psi)
 >K(y+d)>Kb.
$$

Indeed $\cos\psi-K\sin\psi=K$ and the function $\cos u-K\sin u$ decreases on this interval.

**Last end.** Suppose $\delta_3=\alpha$. Then $W$ has label $2t-1$. For $t=0$, $V$ has label two, $x=a+c$ and $d=b+y$, contradicting (1). For $t=2$, $V$ has label one, $x=b+d+y$ and $c=a$, again impossible. For $t=1$, the labels of $U,W,T$ are $1,1,2$. A label zero or three on $V$ gives $d\ge a$. A label one gives the [four runs](holes.md#4-a-consequence-for-runs-of-equal-labels) $0,1,2,3$. A label two gives the full list $0,1,2,1,2,3$. In the last case assign the representatives one to five interior angles and three at the step from label two back to one. These are the correct residues, sum to eight and have adjacent sums at least two. The dyadic map and [half-boundary lemma](holes.md#3-extending-angle-assignments-across-separated-holes) exclude this last list. For the integer residues here the common odd denominator multiplier in the map can be chosen congruent to one modulo four.

We have proved $\delta_1\ne\alpha$ and $\delta_3\ne\alpha$.

## 4. Unequal lengths on the inward seam

Suppose $c\ne d$. The $\beta$ end of each original $B'$ must meet one $\alpha$. If its wall side is $G$, the inward sides have lengths $c,d$. If it is $U$, they have lengths $a,d$. Both comparisons are unequal. Hence there are four distinct T-junctions where the shorter sides end. The straight sector is unique there and its long side has a specified starting end on the wall. In particular a given occurrence of that side cannot serve two of the comparisons. Thus $4+2s+8\le E$ and $s\le6$.

For $s=5,6$ every division point can have only two genuine angles. A wall side $U$ is impossible since its far obtuse angle would need supplement $\alpha$, giving $\delta_1=\alpha$. If all extra sides lie on one wall, each of the other three walls has one original $\alpha$ end and one original $\beta$ end. So does the wall with extra sides, making it longer than its opposite. If one extra side lies on each of two walls, neither of these walls can have two original $\beta$ ends. The intervening side would need two $\alpha$ ends. Counting the four original ends of each type shows that each wall must therefore have one $\alpha$ and one $\beta$. Each extra side would itself need ends $\alpha,\beta$, which are not adjacent positions on the prototile. It follows that $s=4$.

Now the four corner targets are successive quarter-turns of one another, since every wall has a $G$ and a $B'$. If $E\le20$, the four T-junctions already exhaust the interior allowance. Cut each longer inward side into lengths $\min(c,d)$ and $|c-d|$. The changes to the signed tables by length cancel under the half-turn pairing the cuts on opposite sides of the frame. All cut segments now match by length in the interior and opposite walls match. Balance by length for the original side lists follows, contradicting (1).

It remains to treat $E=24$. Let $\delta_*=\delta_1$ for $c<d$, and $\delta_*=\delta_3$ for $d<c$. It is the exterior turn at the far end of the shorter inward side. Only four units of cost remain after the four compulsory T-junctions. At most one of these T-junctions has more than two genuine angles. At each ordinary one the acute gap $\delta_*$ is occupied by a hole, since $\delta_*\ne\alpha$.

We can choose such a hole whose boundary contains no exceptional junction apart from the ordinary compulsory T-junctions. Indeed, if all four are ordinary, at least three parallelograms are used. Adjacent acute sectors differ by a quarter-turn and cannot belong to the same parallelogram. Opposite sectors have the frame center as midpoint of their vertices, so two different holes cannot each take an opposite pair. At most two further exceptional points can occur, each affecting at most one hole by separation. If one compulsory junction has more than two genuine angles, there is no remaining allowance and at least two holes occupy the other three gaps. Choose one missing the exceptional junction.

One side of the chosen acute hole angle follows the rest of the longer inward side. The other follows the next side of the target whose inward side ended first. Both contacts must end simultaneously at genuine vertices of the hole and target, since any mismatch would create another T-junction. An ordinary compulsory junction already uses an acute hole corner and cannot supply such an end at an adjacent obtuse hole corner or on a straight hole side.

At both ends the hole contributes $2-\delta_*$ and the corner target contributes an obtuse angle. For the two remaining turns $\delta_i$ the gaps are $\delta_*+\delta_i<1$. Each must be one target angle $\alpha$. Hence both remaining turns equal $\psi$ and $\delta_*=2\alpha-1$. Adding the turns gives the following labels for $V,W$.

| Condition | Label of $V$ | Label of $W$ |
| --- | --- | --- |
| $c<d$ | $3-t$ | $2$ |
| $d<c$ | $2t-1$ | $3t-2$ |

For $t=0$ both rows give $3,2$, hence $d=b+x,\ y=a+c$, violating (1). For $t=1$ both compress to the four forbidden runs. For $t=2$ and $d<c$ the pair $3,0$ leaves $B'$ without an opposite label. For $t=2$ and $c<d$ the pair $1,2$ gives $x=b+d,\ a=c+y$. Since $d>c$, the cross terms between the two inside directions and the two outer directions contribute more than $2c(x+y)$ in the squared closure. Thus

$$
 (c+y)^2+b^2>c^2+d^2+x^2+y^2+2c(x+y),
$$

contradicting $x>b$.

## 5. Equal lengths on the inward seam

Suppose $c=d$. The projection estimate for the open quadrant gives

$$
 a^2+b^2>2c^2+x^2+y^2+2c(x+y). \tag{2}
$$

If $V,W$ were in different classes, balance would give $a,b$ at most $c+x,c+y$ in some order, contradicting (2). Let $L$ be the frame side length in their common class. The other class has just two sides, so the other frame length is $c$. Equation (2) gives $L>c+x$ and $L>c+y$. Hence both $V,W$ oppose the label of the side of length $L$, and $L$ is either $c+x+y$ or $x+y-c$.

For $t=1$ the two inward sides oppose their respective frame labels, giving the forbidden four runs. For $t=2$ the class of $B'$ has two sides of label three already and must contain $V,W$. Then $a=c=d$, impossible. We are left with $t=0$ and the label list

$$
 0,\ 0,\ 2,\ 2,\ 1,\ 3 .
$$

Here $\alpha$ has label two. At any meeting of $G,B'$ through $\alpha,\beta$ the two inward sides match exactly. At their inner end the two obtuse angles leave a gap

$$
 \rho=\delta_1+\delta_3=1-\delta_2
$$

of label one. The inner ends of different such meetings are distinct. Two pairs of obtuse angles would exceed a full turn, and each occurrence belongs to only one meeting.

Start with cost twelve for the four single-target frame corners and one division on each wall. Each extra wall side costs two, and each extra genuine angle at a division point costs four. Suppose an original $B'$ meets a wall side $U$ at $\beta,\alpha$. The turn at the other end of $U$ is $\delta_1$ of label two, unequal to $\alpha$. As the gap is acute and $\alpha$ has label two, at least three copies of $\alpha$ are needed. The extra angles cost at least eight. The extra side costs two and the T-junction due to $a>d$ costs two. This reaches 24 with just one extra side, impossible by the opposite wall lengths as in Section 4. Thus all four original $B'$ sides meet $G$ sides.

Let $e$ count original $G$ sides whose $\alpha$ ends do not meet a wall side $B'$. Each such division has at least three genuine angles. Indeed a single supplement would have to equal $\beta$. The only other possible position of the same label is between $U,V$, excluded by $\delta_1\ne\alpha$. The side $T$ incident with $\beta$ cannot be a wall side, since its other end has an obtuse angle with odd supplement label, incompatible with copies of $\alpha$. At most two original $G$ ends occur at any division, so the extra cost is at least $2e$. At least $e$ additional $G$ sides are also required to meet the four original $B'$ sides, costing another $2e$.

There remain $4-e$ corner targets both of whose wall ends participate in the specified $G,B'$ meetings. At each inner end of the matching seams the gap $\rho$ has odd label. A hole and possibly several copies of $\alpha$ must fill it, since $\alpha$ has even label. There is only one hole there, with an acute angle of odd label. Each inserted $\alpha$ costs four and can separate the hole from at most one of the two adjacent target sides. On each of the $4-e$ targets, the two sides $V,W$ run from the two seam ends to a common vertex. At least one contact must be separated by an inserted angle or end prematurely on its side. Otherwise two holes meet, or one convex hole meets the same convex target along two noncollinear sides.

A parallelogram hole cannot end prematurely. Its next corner would leave a gap equal to the starting acute angle, with odd label, to be filled by copies of $\alpha$. Thus if all holes are parallelograms we need at least

$$
 12+4e+4(4-e)=28 .
$$

For $E=20$ there may also be one hexagonal hole. It has at most two acute corners by central symmetry and the total exterior turn. At each such corner at most one incident side can end prematurely. The two adjacent exterior turns sum to the starting interior angle, since three consecutive turns sum to two. If both ends were premature, both turns would be filled by copies of $\alpha$ and hence have even label. Each premature end still costs two, at a T-junction with a unique straight target side. Thus the saving from 28 is at most four, insufficient. Finally if $E\le16$, even charging only two for every required interruption gives $12+4e+2(4-e)\ge20$. This completes the hexagonal case.

[Continue with pentagonal targets](pentagon-classes.md)
