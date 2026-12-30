# Axes and edge labels for seven nonorthogonal copies

[Common reduction](Seven-Frontier.md) · [Entire walls](Seven-Frontier-Walls.md) · [Angle table](Seven-Angles.md)

We now eliminate the last entire-wall case and derive the data needed for the two remaining systems of length equations. Keep the fixed correspondence of genuine edges under the seven isometries. We use $A,R,C,D$ for convex angles of $60^\circ,90^\circ,120^\circ,150^\circ$. A minus sign denotes the reflex angle with that gap, so $-C$ is $240^\circ$ and $-D$ is $210^\circ$.

Here are the inputs from the preceding reductions.

* The uncancelled list is $A,R,R,C$. All square corners are single. Straight groups are $RR,AC,AAA$. The possible reflex junctions are $-C,A,A$ and $-D,A,R$. There is at least one convex full turn $CCC$.
* We have $n=k+t=12-2m$. With no entire wall $m=1$ or $2$. If an entire wall exists there are two opposite ones, and $m\le3$. In that case the standard projection preserves the axes. When $m=3$ at least one convex full turn contains adjacent right angles. These last assertions use the [five distinct junctions](Seven-Frontier-Walls.md).
* Call the vertices other than ordinary two-tile bends **marked**. In a count by angle and unordered incident edge labels, a convex angle counts positively and a reflex gap negatively. At ordinary bends the two contributions cancel whenever matching segments have equal labels. If corresponding genuine edges also have equal labels, every such signed count over the marked points is a multiple of seven.

## 1. A projection preserving both axes would single out one axis

Assume that some [compatible projection](Seven-Frontier.md) has no axis interchange. All its directions are nonzero. A genuine edge and all its copies use the same projected axis. Edges sharing a segment also use the same axis. Thus the projected axes themselves serve as labels in the signed counts.

At a marked point the two rays of $A,C,-C$ have the same axis and those of $R,D,-D$ have different axes. This follows by reducing the angles in units of $30^\circ$ modulo two. There are exactly seven marked $A$ angles and no marked $-A$, so all seven use a single axis. A $-C$ at a reflex junction uses that axis as well, by its two adjacent $A$ angles.

Any $C$ using the other axis would have to occur at a convex full turn, since in an $AC$ straight group the two angles share a ray. The number of these exceptional $C$ angles must be divisible by seven. When $m\le2$ there are at most six. When $m=3$, the turn with adjacent right angles cannot supply one. If it contains a $C$, its remaining $60^\circ$ must be a single $A$ adjacent to the $C$. Again the bound is six. Hence every marked $C$ uses the axis of $A$.

Call the other axis vertical, rotating the notation for the square if necessary. A vertical straight line at a marked point can have only $RR$ on the other side. In particular this applies to a vertical carrier at a T-junction. By the angle counts of [Seven angles](Seven-Angles.md), the total number $f$ of $RR$ straight groups is at most five.

## 2. Positive formal lengths on the vertical axis

Work first with actual lengths. At either end of a genuine edge projecting vertically, give score $+1$ for a convex angle and $-1$ for a reflex angle. Ordinary bends cancel in the total. At marked points $A,C,-C$ contribute no vertical ends. Each $R,D,-D$ contributes one signed end. The net total is fourteen by the list $A,R,R,C$.

For each length $l$ let $W_l$ be half the total signed score of all vertically projecting genuine edges of length $l$. It is a multiple of seven because corresponding edges have the same length, projected axis and endpoint signs. Its sum over $l$ is seven. An edge with two convex ends contributes one, an edge with two reflex ends contributes minus one, and a mixed edge contributes zero. Call the first two kinds positive and negative.

### Expanding the negative edges

A negative edge has neither end on the square boundary nor at a T-junction. The opposite tile cannot continue straight past a reflex end. All opposite sectors there are convex. At any interior subdivision point on this edge, the opposite sectors form $RR$. Thus the opposite side consists of one positive edge of the same length or a chain of shorter positive edges.

Delete every whole matched negative-positive pair. The remaining negative edges each contain a distinct T-junction with an $RR$ group, since a T-junction has only one straight sector. There are at most five such edges, so $W_l\ge-5$ at every length. Divisibility by seven now gives

$$
W_{l_0}=7\quad\text{at one length }l_0,\qquad
W_l=0\quad(l\ne l_0).
$$

Injectively pair each remaining negative edge with a remaining positive edge of equal length. Exactly seven positive edges are unpaired, all of length $l_0$. Replace a paired positive edge by the chain opposite its negative partner. Length decreases strictly on descent. Each child edge can be in only one such chain, since its whole opposite side there belongs to that one negative edge. A boundary edge cannot be a child.

It follows that all the remaining positive and negative lengths are integer multiples of $l_0$. Each of the two vertical walls consists of positive edges. Expanding them gives disjoint collections of terminal edges for the two walls, without repetitions even within one wall. Each collection has the same size $p$ since the wall lengths agree. Thus

$$
l_0=1/p,\qquad 2p\le7 .
$$

### The other vertical lengths

Let $R_7$ be the ring of rationals with denominator prime to seven in lowest terms. Identify vertically projecting genuine edges by actual length, and fix the multiples of $l_0$ just obtained. These fixed values belong to $R_7$.

Read a straight seam between simultaneous ends of genuine edges on its two sides. Within this interval every intermediate break is a T-junction. Equate the two sums of genuine lengths, retaining the actual order of their breakpoints. A whole matched pair gives only an identity. In any other such equation, a still unfixed edge must be mixed, since it was neither an edge in a deleted whole pair nor a positive or negative edge just fixed. Its reflex end must be an endpoint of the interval. Each endpoint admits at most one reflex sector. Hence at most two unfixed terms occur, counted with multiplicity.

Propagation along these equations writes each dependent variable as $\pm x+c$ for a component parameter $x$ and $c\in (1/p)\mathbb Z$. Closing an equation gives coefficient $0,\pm1$ or $\pm2$ for that parameter. Fixed parameters therefore belong to $R_7$. For free parameters choose values in $R_7$ sufficiently close to their actual ones. All strict comparisons between the two ordered lists of partial sums along a seam persist. Their successive differences give **positive** elementary lengths in $R_7$. Whole matched pairs whose lengths are still free may be handled in the same way.

The length systems on the two axes are independent because no placement interchanges axes. Choose any rational solution on the horizontal axis. The redraw of [the common reduction](Seven-Frontier.md) gives consistent vertex coordinates, and all the resulting heights belong to $R_7$.

## 3. Heights have only one positive orbit

Arrange the projected unit square with the bottom directed right and the left side going up. The action of a placement on height is $y\mapsto\eta_i y+v_i$, with $\eta_i=\pm1$. Along the prototype boundary traversed in actual counterclockwise order let $f(y)$ be the sum of the redrawn horizontal increments at height $y$. Set

$$
F=\sum_y f(y)X^y,\qquad
L=\sum_{\eta_i=1}X^{v_i},\qquad
M=\sum_{\eta_i=-1}X^{v_i}.
$$

A horizontal increment read in the boundary order of the copy acquires factor $\eta_i$. Indeed the horizontal sign of the diagonal matrix is multiplied by its determinant when the traversal is corrected. The seams cancel and the two horizontal walls give

$$
LF-MF^*=1-X .
$$

Here the star negates exponents. Since $F(1)=0$, comparing first moments of the exponents gives $7\sum_y y f(y)=-1$. All heights are in $R_7$, so the least common denominator of the coefficients of $F$ is divisible by seven. Eliminating $F^*$ gives

$$
(LL^*-MM^*)F=L^*(1-X)+M(1-X^{-1}).
$$

Clear the coefficient denominator of $F$ and reduce modulo seven as in the [direction lemma](Seven-Frontier.md). This gives $LL^*=MM^*\pmod7$. The two-valued character argument there shows that the shifts in each sign group are constant. The identity placement is present. Consequently the only height maps are the identity and possibly $y\mapsto s-y$ for a single $s$.

Now collect the vertical endpoint scores of Section 2 at each redrawn height. Each height receives a nonnegative even total. To see this, at a point with no straight sector, pair the two sectors on each internal vertical ray. At most one is reflex, so a pair contributes zero or two. At a vertical carrier the two ends on the genuine-angle side of the straight group contribute two, since this group must be $RR$. At a horizontal carrier any vertical ray is internal and has the usual pair of sectors. Wall splits are counted in exactly the same way. Each corner contributes one, with two corners together at height zero and two at height one.

A height orbit receives all seven copies of every contributing prototype endpoint. Its score is therefore divisible by seven and even. The total is just fourteen. Both zero and one receive positive scores, so there is one positive orbit and it is exactly $\{0,1\}$. In particular the second height map must occur and $s=1$.

An interior subdivision of a vertical wall would contribute two at a height strictly between zero and one by positivity of the vertical lengths. Hence both vertical walls are entire. Apply [the entire-wall geometry](Seven-Frontier-Walls.md) with these walls as bases. The remaining five bases cannot all be matched whole, so one has an interior T-junction. Its ends are images of the ends of the exterior base and have heights zero and one in some order. Every segment of this base projects in the same vertical direction with positive formal length. Its cut point contributes two strictly between the two allowed heights. This is impossible.

We have proved that **every compatible projection has an axis interchange**. An entire wall would force the standard projection to preserve the axes by the previous chapter. Thus $h=0$. Since $2m\le5+h$ and $m\ge1$, only $m=1,2$ remain. This proves the numerical and projection assertions of the common reduction.


## 4. What an edge label can distinguish

Give the same label to corresponding genuine edges and to genuine edges sharing any positive-length seam. One may identify further labels. At a marked point the label of a ray is unambiguous, and both directions of a T-junction carrier have the same label. Record each genuine angle by its size, or gap size for a reflex angle, and the unordered pair of labels on its arms.

**Label theorem.** After renaming labels, the net pairs $\alpha$ at $A$, $\gamma$ at $C$ and $\rho_1,\rho_2$ at the two copies of $R$ have just the following possibilities. Each net pair represents seven occurrences, with multiplicity.

| $\alpha$ | $\gamma$ | $\{\rho_1,\rho_2\}$ |
|---|---|---|
| $XX$ | $XX$ | $\{XX,XX\}$ |
| $XY$ | $XX$ | $\{XY,XX\}$ or $\{XY,YY\}$ |

Here $X\ne Y$ in the second row. All rays at marked points use the displayed labels. A label occurring only between ordinary bends is outside the assertion.

### The repeated pair at $C$

Let $w$ count the straight groups $AAA$, and let $u,e$ count the reflex junctions $-C,A,A$ and $-D,A,R$. When $m=2$ denote the other convex full turn besides a chosen $CCC$ by $M_0$, with $a$ genuine angles. The leaf excess is $m$. Each $AAA$ and each expansion of a reflex gap adds one leaf. The chosen $CCC$ has three genuine angles. It follows that

$$
\begin{aligned}
m=1 &\quad\Longrightarrow\quad w+u=1,\quad e=0,\\
m=2 &\quad\Longrightarrow\quad w+u+e+a=5.
\end{aligned}
$$

For the first line a $D$ could not occur at the sole $CCC$, and no straight group or corner can contain a $D$. Thus neither can a gap of that size occur. In particular $u+e\le2$ in both cases.

At the marked points the $A$ count is seven and the right angle count fourteen. The signed counts by label pair give the pairs $\alpha,\rho_1,\rho_2$. At $C$ there are $7+u$ positive occurrences and $u$ negative ones. Since $u<7$, no pair has negative net count. There are seven ordinary positive contributions of one pair $\gamma$, and $u$ further positive occurrences paired by label with the $u$ gaps. Call the latter occurrences exceptional. Every such gap has equal labels on its arms. Indeed its two neighboring $A$ angles share a ray and have the same unordered pair $\alpha$. Their other two rays therefore agree and use a label from $\alpha$. Similarly every $D$ is paired by label with a $-D$.

Suppose $\gamma$ has unequal labels. At a $CCC$ at least one $C$ must be exceptional, since three rays cannot cyclically alternate between two labels. If $M_0\ne CCC$, then $a+e\ge4$. Indeed a three-angle full turn with no $D$ requires three angles of $120^\circ$. The preceding leaf identities now give $w=0$, exactly one exceptional $C$ in each $CCC$ and none elsewhere. In case $M_0\ne CCC$ we also have $a+e=4$.

Use the [dyadic angle obstruction](Foundations.md), assigning replacements by the angle or gap and the two labels together. In right-angle units replace $A,R$ and the normal $C$ by one, and the exceptional $C$ and $D$ by two. Normal and exceptional $C$ have different pairs under the assumption. Replace reflex angles by complements. A class occurring only at ordinary bends may be assigned zero for a convex angle and four for its complement. Ordinary bends still cancel. Straight groups now sum to two, each $CCC$ sums to four and the two reflex junction types also sum to four. If $M_0\ne CCC$ its new sum is $a+e=4$. Corresponding prototype angles receive consistent values. This would force orthogonality.

Thus $\gamma=XX$. At least one straight $AC$ group contains a normal $C$. Indeed, if $v$ counts $AC$ then $v\ge n-5-w$, and the identities give $v>u$ for both $m=1$ and $m=2$. Its shared ray shows $\alpha=XX$ or $XY$.

### Two colors would produce a forbidden projection

In a graph of labels identify all the labels of $\alpha,\gamma$ as a single vertex and leave the other labels separate. Use the two pairs $\rho_1,\rho_2$ as two undirected edges. At least one edge must be a loop.

For if neither were a loop, a graph of two such edges, possibly parallel, could be colored with two colors so that their ends differ. Color the genuine edges accordingly. At marked points the two arms of $A,C,-C$ have the same color and those of $R$ have different colors. At a junction $-D,A,R$ the two changes around the $A$ and $R$ force different colors at $-D$, hence at all $D$ by the pairing.

Give each angle class, including its unordered label pair, a residue modulo four. For a class meeting a marked point keep its angle in units of $30^\circ$. For any other convex class use zero for equal colors and one for different colors. Give a reflex angle the negative of its gap record. The sector sums are still zero modulo four. Ordinary complementary pairs cancel, and the marked records are unchanged. The prototype turn sum remains zero because its seven copies have unchanged total record and seven is invertible modulo four.

The [direction integration](Foundations.md) applies. At every angle the parity of the residue detects a change of color. This is also true for the exterior of a square corner, with residue nine modulo four, and for straight sectors. In fact the two outer rays of a straight group always have the same color, since $RR$ switches twice and $AC,AAA$ never switch. By connectedness the parity of the integrated direction agrees globally with the coloring up to exchanging the colors. All seven copies of each genuine edge have the same color. This is a compatible projection with no axis interchange, contradicting Section 3.

### Completing the pair table

Every label occurs an even number of times among the four pairs $\alpha,\gamma,\rho_1,\rho_2$. Count both ends of every genuine edge on the whole tiling, then delete complementary pairs at ordinary bends and the matched positive and negative angle classes at marked points. These deletions preserve parity. What remains consists of seven copies of the four pairs.

If $\alpha=\gamma=XX$, then the two right pairs are both equal-label pairs or are both the same unequal-label pair. The latter has no loop after the identification just made. Thus each right angle has matching labels on its arms. At $RR$ the two pairs coincide, since the two angles share a ray. The groups $AC,AAA$ use only $X$. At a square corner the label is unchanged, so the boundary uses a single label.

That boundary label must be $X$. Otherwise every wall split and every T-junction on a carrier with the boundary label would have type $RR$. The total excess over two terms for this label's wall and subdivision equations is at most $f-4\le1$. The [short-equation argument](Foundations.md) gives a solution in $R_7$ for those equations. Give all other labels length zero. This solves the original length system in $R_7$, which is impossible.

If $\alpha=XY$ and $\gamma=XX$, the parity condition gives either $XZ,YZ$ for a third label $Z$, or $FF,XY$ for some label $F$. The first pair of choices gives two parallel nonloop edges after identifying $X,Y$, again impossible.

It remains to rule out an equal-label right pair $FF$ with $F$ outside $\alpha,\gamma$. In the first case the boundary already uses $X$ and at least one right pair is $XX$. In the second case a boundary containing $F$ could never leave $F$. A corner using $F$ would keep it, and a straight group touching $F$ would have to be $RR$ with both angles $FF$. Four corners and at least four wall splits would require at least twelve such angles, whereas there are only seven. Thus $F$ does not occur on the boundary in either case, and if there is such a right pair it occurs seven times.

At $-D,A,R$ the right angle shares a ray with $A$, so cannot have pair $FF$. Neither $-D$ nor the matching $D$ pairs involve $F$. No other nonright angle at a marked point can involve $F$. At an $RR$ group the pair $FF$ occurs twice if at all. At a convex full turn one such angle propagates around the shared rays, forcing all four angles to be $FF$. The total occurrence count would be even, contradicting seven. This proves the table, including its assertion about all marked rays.

## 5. Five straight groups in the single-junction case

Assume $m=1$. Now use the labels generated just by correspondence and positive-length contact, with no extra identifications. Color right angles and reflex right angles **R**, and all other genuine angles **N**. At an ordinary bend complementary angles agree in color. At a marked point the only groups are the corners, $RR,AC,AAA$, the single $CCC$ and possibly $-C,A,A$. Thus each point has a well-defined color, assigning a straight sector the color of the opposite group. Four corners use four of the fourteen right angles. There are exactly five R straight groups and five N straight groups.

### A wall with only R points

Use the standard projection and the [modulo-seven relation](Seven-Frontier.md). At a straight group $P$ let $g(P)$ be the common weight on the genuine-angle side of the two outer arms along its line. On a wall this is the wall weight. At a T-junction it is opposite to the weight on the carrier.

Eliminate elementary lengths by writing each internal straight seam between simultaneous ends as the equality of its two lists of genuine edge lengths. Weight the two sides oppositely. Substitute for each genuine edge its number of N endpoints. This is a valid test of the row relation because corresponding edges have the same number. On one side of a seam the substituted sum is the endpoint indicators plus twice the number of N breaks on that side. The endpoint contributions cancel between the two sides. Wall endpoints are R and the four constant terms cancel. Every N straight group contributes twice its weight, whence

$$
\sum_{P\text{ an N straight group}} g(P)=0\pmod7 .
$$

If every wall had an N split, choose one on each. The four selected weights cancel, leaving just one nonzero weight, impossible. At least one wall therefore has only R points, and every genuine edge along it has two R endpoints.

### What two labels force

If there are two labels at marked points, rename them so the two right pairs are $XX,XY$. The pair at $A$ is $XY$ and every $C$, exceptional or otherwise, has matching labels. In an $AC$ group the outer arms have different labels, since one angle changes the label and the other keeps it. At $AAA$ there are three changes, with the same result. But the outer arms at a T-junction share a single carrier edge and must have the same label. Hence **all five N straight groups lie on the boundary**, and all T-junctions are R.

There is also a homogeneous length solution. Assign to each genuine edge the number of its N endpoints with sign $+$ for $X$ and $-$ for $Y$. Give other labels increment zero. Along a wall the total is zero, since at an N split one term has each sign and the corners are R. On an internal straight seam both sides have the same label, all internal breaks are R and the two endpoint indicators agree. Their increments therefore agree. Taking differences of partial sums recovers increments on elementary segments. This solution is homogeneous, with zero change of every wall total. No positivity of increments is claimed.

## 6. Remaining systems

With $h=0$ a wall of $b$ genuine pieces costs $b-2$ units of excess, and a parent edge with $s$ interior cuts costs $s$. Their sum is $k+t-4=8-2m$. Splitting long sums into successive additions and eliminating two-term chains gives six units of excess for $m=1$ and four for $m=2$. In doing this one must remember which terms are pieces of one physical edge, where its actual breakpoints lie and which endpoints in the two seam lists coincide. The projected weights, the pair table and the five-group condition are simultaneous restrictions on these physical data.

The [single-junction analysis](Seven-Single.md) and the [double-junction analysis](Seven-Double.md) continue from this point. The common reduction alone excludes neither remaining system. In particular it places no bound on the number of ordinary bends along an interface.
