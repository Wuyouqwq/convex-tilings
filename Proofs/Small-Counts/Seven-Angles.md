# Seven copies with a nonorthogonal prototype

**Reduction theorem.** Suppose seven congruent nonorthogonal polygonal disks tile the square. Cancel convex and reflex angles as in [Foundations](Foundations.md). The remaining list must occur in the following table. Angles in the table are in degrees. The counts refer to the actual dissection, before any change of directions.

| Uncancelled convex angles | Entire walls $h$ | Convex interior junctions $m$ | Wall splits plus T points $n$ | Proof |
| --- | --- | --- | --- | --- |
| $30,60,90$ | $2$ | $0$ | $5$ | [Three leaves](#three-leaves) |
| $60,90,90,120$ | $0,1,2$ | $1,2,3$ | $12-2m$ | [Four leaves](#four-leaves) |
| $90,90,120,120,120$ | $2$ | $7$ | $5$ | [Five leaves](#five-leaves) |
| $60,90,120,120,150$ | $2$ | $7$ | $5$ | [Five leaves](#five-leaves) |

In the second row $2m\le5+h$. In the last three rows two entire walls must be opposite. In the first and last two rows every unit edge in the interior is matched to a whole opposite edge. These are necessary conditions. Neither realization nor elimination of all four rows follows from this reduction.

Use quarter-turns as angle units throughout the proof. Write $d$ for the length of the uncancelled list. A **visible** sector occurs anywhere except at an ordinary two-tile bend. The results in [Foundations](Foundations.md) give

$$
n+2m=7d-16,\qquad n-4+h-\nu\ge3,\qquad 3\le d\le5,
$$

where $\nu$ counts subdivision equations with a unit term. The angle expansion has seven copies of the list as leaves, grouped into four corner roots, $n$ straight roots and $m$ full turns. A dyadic change must preserve root sums and agree at subtrees of equal original value.

## Three leaves

Here $n+2m=5$ and $h\ge2+2m$. Thus $m=0$ or $m=1,h=4$. An obtuse leaf has at most $n+3m<7$ places, impossible. Without a right leaf at least $8+3n+5m=23-m>21$ leaves would be required. The list is $1,a,1-a$ with $0<a<1/2$ by the dyadic obstruction.

For $m=0$ we claim $a=1/3$. If any root has unequal counts of the two acute values, some root has $j$ more large than small acute leaves. Its total is at most two, so $1\le j\le3$, and integrality of that total gives $ja\in\mathbb Z$. This forces the claim. Otherwise each root has at most two pairs. Each subtree has value $i+ja$ with integers $i,j$ and $|j|\le2$. An equality between different such expressions gives a denominator at most four, of which only three is nondyadic. If there is no such equality, putting $a=0$ preserves every required sum and coincidence, also impossible.

The [entire-wall argument](#three-or-more-entire-walls) below eliminates $h\ge3$, including the case $m=1$ without any restriction on its acute value.

## Five leaves

The bound $7d\le28+m\le35$ is tight. Hence $m=7$, no reflex junction occurs, $n=5$, $h=2$, and the two walls are opposite by the turn bound. Every corner is single, each straight group has two leaves and each full turn three. There is no expansion. The list sums to six and the right angle $R$ has multiplicity $p$ between one and three.

If $p\ge2$ the nonright values contain no pair summing to two. Thus every straight group is $RR$, and at most one $R$ fits in a three-leaf full turn.

* For $p=3$ the other two angles are obtuse, each turn has one $R$, and both obtuse values may be changed to $3/2$.
* For $p=2$ the fourteen right leaves are exhausted. The remaining values $x,y,z$ sum to four. If exactly two are equal, every triple has the same multiplicities and the repeated value can be replaced by one and the other by two. If all are distinct, a triple $2x+y=4$ would imply $x=z$. Thus a triple other than $xyz$ would have three equal entries $4/3$. Each of the other two values occurs seven times, requiring all seven triples to be $xyz$. The replacement $1,1,2$ is again possible. The only surviving case is $x=y=z=4/3$.

For $p=1$ let $f\le1$ count the $RR$ straight groups. A remaining straight pair is $x,Y=2-x$ with $x<1$. The other two values $Z,W$ sum to three and are obtuse. Thus each of the $5-f$ nonright straight groups uses one $x$. Each of the $2+f$ remaining copies of $x$ needs two obtuse partners. It cannot use $Y$, since the third sector would be straight, or the pair $ZW$, whose sum is three. Relabel so these triples are $xZZ$. Consequently

$$
 Z=2-x/2,\qquad W=1+x/2.
$$

The value $x=1/2$ makes the whole list dyadic. If $Y\ne W$, the $3-2f$ remaining right angles can only occur in $RZW$ triples. Indeed two $Y$ partners require $x=1/2$, while a $Y$ with $Z$ would imply $Y=W$. This exhausts all seven $Z$ leaves. The remaining triples must be $YWW$ since $Y+2W=4$ and the values differ. Putting $x=1/2$ in all displayed expressions now preserves all sums, a contradiction. Thus $Y=W$ and $x=2/3$, yielding the last row.

## Four leaves

Now $n+2m=12$, $2m\le5+h$, and the excess over the minimum number of leaves is $m$. We first treat $m\le3$. At least one square corner is single. If there were only one right value, two nonright leaves summing to two would make the complementary pair of list positions sum to two as well, requiring a second right value. So every minimum-size straight root uses two right leaves. Even allowing $m$ overfull groups requires at least $4+2n-2m=28-6m\ge10$ right leaves, more than seven.

The list is $1,1,A=a,C=2-a$ with $0<a<1$ and $a\ne1/2$. In a root the leaf count minus its angle sum equals $(1-a)(\#A-\#C)$. These differences total zero. A negative difference requires a three-leaf full turn, with two or three excess $C$ leaves. The former gives $a=1/2$ and the latter $a=2/3$, with a genuine $CCC$ junction.

If all differences vanish, the roots have respectively one, two and four leaves. Only the last can have an expanded vertex, with children $AA$ or $RA$. Replacing all leaves by one is consistent unless the sum of two acute leaves actually coincides with $C$. Thus $2a=2-a$ and the other two leaves in that turn are $C,C$. Restoring the expansion again gives a genuine $CCC$ junction.

Hence $1\le m\le3$. Every corner is single and entire walls, if two, are opposite. In degrees set $A=60$, $R=90$, $C=120$, $D=150$. The straight groups are $RR,AC,AAA$. Possible expanded gaps are $C=A+A$ and $D=A+R$, so the reflex junctions have sectors $(240,60,60)$ or $(210,60,90)$. No nested expansion occurs.

For a useful finer count let $f,v$ count $RR,AC$ straight groups, let $b,c,e$ count appearances of $R,C,D$ at convex full turns and let $u$ count $240^\circ$ reflex junctions. Expanding every $D$ and $u$ of the $C$ occurrences gives

$$
2f+b+e=10,\qquad v+c-u=7.
$$

In particular for $m=1$ the sole convex turn is $CCC$, so five straight groups are $RR$. The remaining five are either four $AC$ and one $AAA$ with no reflex junction, or five $AC$ with one $240^\circ$ reflex junction.

The outstanding $m=4$ forces $h\ge3$ and is treated next.

## Three or more entire walls

Suppose $h\ge3$. Only the three-leaf case or $d=m=4$ is possible, since all shared corners of consecutive entire walls split, using at least two excess leaves, and the four-leaf case with $m\le3$ has single corners.

**A common base.** Put a tile supplying an entire wall at the bottom with base $AB$ from $(0,0)$ to $(1,0)$. No other unit edge of this tile is axis aligned. A vertical one would give opposite corners, and another horizontal one would close a rectangle by wall connectivity. Any other prototype edge capable of supplying an entire wall must share an acute endpoint with $AB$. Indeed, after a possible left-right reflection write the edge as $(x,y)+t(c,s)$ for $0\le t\le1$ with $c,s>0$ and $c^2+s^2=1$. The whole tile projects onto the interval between its ends along that direction. Inclusion of the origin gives $cx+sy\le0$, so $x=y=0$. Three pairwise incident such edges could only form the entire boundary of an equilateral unit triangle, of the wrong area.

If three consecutive walls used two different prototype edges, take the middle as bottom. Its other unit edge issues from the lower left along $(c,s)$. The right tile's other unit edge issues either from the lower right along $(-s,c)$ or from the upper right along $(-s,-c)$. In the first case the two segments cross at parameters $c,s$. In the second they cross at parameter $1/(c+s)$ on both unless $c=s$. At equality all three inward unit segments pass through the centre, impossible for three disjoint interior half-disks. Thus all entire walls use the same base. Both endpoints are acute since the middle wall meets two split corners. Every corner is therefore split, even for $h=3$.

**The exceptional four-leaf list.** For $d=m=4$ the four split corners exhaust the excess. Corner, straight and full roots have respectively two, two and three leaves, with no expansion. The corners require eight acute leaves and the full turns at least eight obtuse ones. Thus the list contains two acute and two obtuse values. Both acute positions occur at corners since one position supplies only seven copies. They sum to one, either as a mixed pair or because both are $1/2$. The obtuse values sum to three. Four straight groups consume four acute leaves, leaving only two for the four full turns. An all-obtuse triple cannot mix two distinct values, since $2x+y=4$ and $x+y=3$ imply $x=1$. Thus the obtuse values are $4/3,5/3$ and the straight groups force the acute ones to be $1/3,2/3$.

**Adjacent quarter-turns.** Orient the walls cyclically and label each base by its ordered endpoints $AB$ or $BA$. If three consecutive walls have no equally ordered neighbours, both $AA$ and $BB$ meetings occur. If all four walls are entire and their orders vary, both meetings again occur. In either event both endpoint angles are at most $1/2$.

For $d=m=4$ they would both be $1/3$ and fail to fill a two-leaf corner. For three leaves each such endpoint consumes a small acute leaf. Four entire walls would need eight. With three walls we have $m=0$ and the small value is $1/3$. The two common corners then need three small leaves each and the two other endpoints one each, again exceeding seven. Therefore some adjacent pair has equal order, and for four walls the order is constant. Equally ordered adjacent tiles are quarter-turn images about the square centre.

No oblique edge of length at least one can occur on such a tile. In fact any oblique unit segment crosses its quarter-turn image strictly. To see this take a centred square and a segment direction $(c,s)$ with $c\ge s>0$. The midpoint coordinates obey $|x|\le(1-c)/2$, $|y|\le(1-s)/2$. Its longitudinal and normal coordinates $u=cx+sy$, $v=-sx+cy$ satisfy

$$
|u|+|v|\le\frac{(c-s)(1-c)+(c+s)(1-s)}2=c-\frac12<\frac12.
$$

The original and rotated supporting lines meet at coordinates $(-v,v)$ in the segment frame, strictly inside both segments. Such a crossing forces overlap. Hence the base is the only prototype edge of length at least one.

If $d=3,m=1$ then $h=4$ and $E=n-4+h=3$. Every interior unit edge must be matched whole, impossible for the three remaining copies of the base.

**Projection for the remaining cases.** All visible angles are now multiples of $30^\circ$. Ordinary bends can still be arbitrary. In units of $30^\circ$, record grid angles by their residue modulo twelve and all nongrid convex angles and their reflex complements by zero. Nongrid angles occur only in ordinary complementary pairs, so those discarded values have balanced multiplicities in the prototype. The sector and turn sums are still zero modulo twelve. The direction integration in [Foundations](Foundations.md) therefore gives consistent labels $j$ modulo twelve, with the bottom directed right labelled zero and reversal adding six.

Replace a step of rational formal length $l$ by $l\,\mathrm i^j$. Placements induce signed permutation matrices $B_i$ of the same handedness $\epsilon_i$. Clear denominators to give integer steps in a projected square of side $L$. The prototype sum $w$ satisfies $\sum_i\epsilon_i B_iw=0$ by cancellation. The coefficient matrix is a permutation modulo two, so the steps close and integrate on the common graph.

For each lattice cell take the negative winding number of the projected prototype walk as its coefficient in a Laurent polynomial $P$. The sign compensates for the clockwise projected square. Self-intersections and backtracking cause no difficulty since winding is additive on oriented edge chains. Reflection and reversed traversal cancel signs. Thus the identity for $P$ is exactly the cell identity of [Orthogonal](Orthogonal.md), up to a monomial translating the square, with $P(1,1)=L^2/7$. The determinant proof there uses only this identity and integrality. Adjacent equally ordered bases interchange projected axes, so $V=\sum_i B_i$ satisfies $|\det V|=7$, with no zero entry.

If $h=4$ the four wall matrices cancel by quarter-turn symmetry. The other three terms give either a zero entry or determinant of magnitude at most five, impossible. If $h=3$ then $E\le4$, so at most one interior unit edge is cut. No edge is longer than one. Of the four interior base copies, every uncut one therefore matches another uncut one. Parity forces all four to match.

Finally choose a nonzero row vector $\ell$ with $\ell V=0$ modulo seven. Both coordinates are nonzero since each entry of $V$ is nonzero of absolute value at most six. Give the counterclockwise prototype base its projected right normal $z$. The corresponding normals on the actual counterclockwise tile boundaries are $B_i z$, since a reflection also reverses traversal. Their weights $\ell B_i z$ sum to zero. Matched internal bases cancel, whereas three wall normals sum to the negative of the fourth, of nonzero weight. This contradiction proves $h\le2$.

In the three- and five-leaf cases the table now gives $E=3$, so $\nu=0$ forces whole matching of every internal unit edge. This completes the reduction.

Continue with [the common reduction](Seven-Frontier.md).
