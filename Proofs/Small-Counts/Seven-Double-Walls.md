# Seven tiles and two convex junctions · Four T-junctions

**You Wu**

[The four length equations](Seven-Double.md) · [Midpoint tests](Seven-Double-Moments.md) · [Small counts](README.md)

We finish the nonorthogonal case with two convex full turns. By [Sections 2–5](Seven-Double.md) and [Sections 6–8](Seven-Double-Moments.md), the sole remaining possibility has four T-junctions. In a square of side seven, every wall is divided into two genuine edges. Write $16,25,34$ for the unordered complementary pairs on walls. The four carrier equations are obtained from $115,124,133,223$ by choosing one digit in each row and replacing it by the actual carrier of complementary length. The short sides have row weights proportional to $+,-,-,+$ modulo seven. All four carriers use the same projected axis. If even one is axial in the actual drawing, they are all parallel.

## 9. Corner sources

The four corner tiles are distinct. A tile meeting two adjacent corners would fill a wall by [connected wall contact](Foundations.md#boundary-geometry), and a tile meeting opposite corners is excluded by the same boundary lemmas.

**The four projected corner matrices cannot sum to zero.** Otherwise the three remaining matrices would give a determinant of absolute value seven. If they all have the same handedness the absolute value is the squared norm of a sum of three Gaussian units, hence $1,5$ or $9$. With both hands it is the absolute difference of one and the squared norm of a sum of two Gaussian units, hence $1$ or $3$.

A **source** is a vertex of the model used at a square corner. Its two incident edges are called arms. Order them by going counterclockwise through its right-angle sector, starting at the first arm and ending at the second. At a square corner this puts the outgoing wall first in the counterclockwise traversal of the square. A reflection reverses the order. The model lies in the closed right-angle sector at each source, in fact in the square of side seven based there with axes along its arms.

By [the source bound](Foundations.md#boundary-geometry) there are at most three distinct sources. Each is a right-angle vertex of the convex hull. In cyclic order their first rays differ by at least $90^\circ$, since each consumes that much exterior turning. Equality places the two sources on one support line. The segment between them is a whole arm common to both, by connected wall contact in a placement using that support. Conversely a common arm gives equality.

### Two inequalities in the same frame

Let the excess of a successive ray difference over $90^\circ$ be $\gamma$. Put the first source at $(0,0)$ with arms on the positive axes. Let its first length be $p$. The next source $P=(x,y)$ has second length $q$ and unit rays

$$
d_P=(-\sin\gamma,\cos\gamma),\qquad e_P=(-\cos\gamma,-\sin\gamma).
$$

For $0<\gamma<90^\circ$, the second endpoint $P+qe_P$ lies above or on the horizontal axis. The earlier endpoint $(p,0)$ belongs to the right-angle sector at $P$, so its displacement from $P$ has nonnegative scalar product with $d_P$. Thus

$$
y\ge q\sin\gamma,\qquad x\ge p+y\cot\gamma.
$$

This gives $p+q\cos\gamma\le7$. Reversing the order and the handedness gives the analogous scalar inequality with $p,q$ interchanged. Hence

$$
\max(p,q)+\min(p,q)\cos\gamma\le7 .
\tag{8}
$$

If the model also lies in $x+y\le7$, we have the strict inequality

$$
7\ge x+y\ge p+q(\sin\gamma+\cos\gamma)>p+q.
\tag{9}
$$

### The possible patterns on the boundary

Take a repeated source $O$ and choose its lower left placement as model, with arm lengths $(a,b)$ in the order just defined.

**Opposite occurrences.** If $O$ recurs in the upper right with the same handedness, that tile is the half-turn of the model about the square center. The other two corners both have ordered lengths $(7-b,7-a)$. Opposite walls have the same pair.

With opposite handedness the two copies are mirror images across $x+y=7$. The model lies in $x+y\le7$. Indeed its connected interior cannot cross the axis of reflection since any interior point there would be interior to both tiles. The upper right has lengths $(b,a)$ and the other two corners have equal arms of lengths $7-a$ and $7-b$, respectively.

In this mirror situation there cannot be three sources without a common arm. For three sources the three excesses sum to $90^\circ$. If they are all positive, apply (9) to the two neighbors of $O$, interchanging the axes for the preceding one. The two rightmost sums $p+q$ add to $a+b+(7-a)+(7-b)=14$, a contradiction. This argument makes no assumption about which neighbor has the arms $7-a$. In particular $a,b$ cannot belong to different complementary pairs in the mirror situation. If they did, the three sources would have pairwise disjoint sets of arm lengths.

**Adjacent occurrences.** Put these at the lower two corners. Their bottom lengths are unequal, so the placements have the same handedness. Otherwise both bottom lengths would be $a$. Thus $a+b=7$ and the lower right copy is the counterclockwise quarter-turn about the square center. Read in counterclockwise order along each wall, the bottom and the two vertical walls all have lengths $a,b$. The upper right and upper left corner lengths in sector order are

$$
P:(c,b),\qquad Q:(a,d),\qquad c+d=7.
\tag{10}
$$

We use $P,Q$ also for their respective sources when distinct. We have reduced the boundary to two possibilities. Opposite walls have the same pair, or three walls have one pair $X$ and the fourth has a different pair $Y$.

## 10. Three sources without a common arm

We give a geometric exclusion in the two situations where it will be used, namely the pattern with one exceptional wall, and the pattern with $34$ on all four walls.

The excesses are positive multiples of $30^\circ$ by the [direction grid](Seven-Double.md), with sum $90^\circ$. Thus all are $30^\circ$ and the three first rays have directions $0^\circ,120^\circ,240^\circ$ in the $O$ frame. Put $r=\sqrt3$. For two successive sources call the earlier first arm and the later second arm a facing pair. Their lengths $p,q$ satisfy $p+q\le7$, since otherwise the left side of (8) would be at least $4+2r>7$.

If the four corner placements are all direct, their projected matrices sum to zero. In fact the first-ray indices of the three sources in units of $30^\circ$ are $0,4,8$, all zero modulo four, whereas the four actual corner indices are $0,3,6,9$, distinct modulo four. The four rotations after projection are therefore the four Gaussian units. This is the corner contradiction of Section 9.

### Three complementary facing pairs

For one exceptional wall put it on top. Its two incident corners have different unordered arm lengths, both different from the lower two. Thus the only repeated source is at the lower two corners, and (10) applies. The three sources' six arms sum to $21$. The same sum holds when all walls are $34$ and the repeated source has $a+b=7$. Indeed for adjacent occurrences use (10), and for opposite occurrences use the half-turn description, since the mirror was excluded by (9). Each facing pair must then sum to seven.

If all four corner orders are $(a,b)$, these facing sums force all three sources to have that same order on the model. Starting at $O$, the next second arm must have length $b$, then its first arm has length $a$, and so on. All four placements are direct, impossible.

Otherwise the repeated source is adjacent as in (10), with $c\ne a$. For the all-$34$ pattern this follows because the opposite half-turn gives identical corner orders when $a+b=7$. By a left-right reflection we may take $a\le3$. The next source after $O$ must provide second length $b$. Only $P$ can do so, since $Q$ has lengths $a,d$ with $d\ne b$. Thus the cyclic order is $O,P,Q$. If $c\ne b$, the second length at $P$ is $b$, and then the second at $Q$ must be $d=7-c\ne a$. Comparing with (10) makes both upper placements direct, again impossible.

The remaining case has $c=b,\ d=a$. In the fixed $O$ frame put $P=(x,y), Q=(u,v)$. The two neighboring sectors of $O$ give

$$
x\ge a+ry,\qquad y\ge b/2,\qquad v\ge b+ru.
$$

The first-arm endpoint of $P$ is $(x-b/2,y+rb/2)$. Its displacement from $Q$ has nonnegative scalar product with $(-1,-r)/2$, the first unit ray at $Q$. Hence $r(v-y)\ge x-u+b$. Since $v\le7$ and $u\le a/r$,

$$
7r+a/r\ge rv+u\ge x+ry+b\ge7+rb .
$$

Using $a+b=7$ gives $4a\ge7r$, contrary to $a\le3$.

### Equal arms at the repeated source

Only the all-$34$ pattern remains here, with opposite occurrences of $O$, of the same handedness, and $a=b$. The other two sources cannot both have lengths $4,4$, as they would give a facing sum eight. Hence $O$ has lengths $4,4$ and the others each have $3,3$.

Again let $P=(x,y),Q=(u,v)$ be the sources at first-ray directions $120^\circ,240^\circ$. The sector inequalities at $O$ give

$$
4+3r/2\le x,v\le7,\qquad 3/2\le y,u\le r.
$$

Compare $P$ with the actual image $Q'=(7-u,7-v)$ in the opposite tile. Writing $(X,Y)=P-Q'$ gives

$$
(3r-3)/2\le X,Y\le r .
$$

The first arms from $P$ and $Q'$ run in directions $(-1,r)/2$ and $(1,r)/2$, both for length three. Their intersection parameters are $X-Y/r$ and $X+Y/r$. The first is at least $(3r-5)/2>0$ and the second is at most $r+1<3$. The two genuine edges of different tiles cross transversely in their relative interiors, impossible. This completes the exclusion without common arms.

## 11. A single exceptional wall

Keep $Y$ on top. By Section 10 the three sources in (10) have a common arm between some two of them. The lengths at $P,Q$ are disjoint, so each common arm is incident to $O$. If both arms of $O$ are shared, the neighboring right-angle sectors enclose the model in $[0,a]\times[0,b]$. The other arms give $c\le a$ and $d\le b$, forcing $c=a$ since both sums are seven. This contradicts the different wall pairs.

With only one common arm, reflect left to right if necessary to make it the vertical arm of $O$. We no longer require $a\le3$. The common length is $b$, so the source at its other end is $P=(0,b)$ with its other arm of length $c$ pointing right. The upper right tile is the image of the model under

$$
(x,y)\longmapsto(7-x,a+y).
$$

The left wall division is $RR$ since the model ends there at the source $P$. At the bottom division $(a,0)$ the quarter-turned model also has the image of $P$, so the model angle there is right. The right division is right on both sides as well. Let $l$ be the length of the model edge going up from $(a,0)$. The two vertical edges going up from the bottom division have lengths $l,c$, by the quarter-turn. The two horizontal edges going left from the right division have lengths $l,a$, by the quarter-turn and the displayed upper right placement.

As $a\ne c$, at least one of these seams has unequal lengths on the two sides. The shorter edge ends in the interior of the longer, giving an axial T-junction. Hence all four carriers are parallel to one frame axis.

### Horizontal carriers

For each of the two lengths in $Y$, the number of rightward minus leftward occurrences in the four carrier equations is one modulo seven. This balances the single leftward edge on the top, by the modulo-seven weights. The two lengths together occupy four slots, so each net count equals one over the integers. One length occurs once and the other three times. The unique occurrence gives a rightward interior edge with one leftward top edge and no vertical occurrence after full matches cancel. This contradicts the [single-interior-edge test](Seven-Double-Moments.md).

### Vertical carriers

Rotate the whole square so the carriers are horizontal and $Y$ is on the right. Use the signed rows $T_i=\sigma_i(e_{p_i}+e_{q_i}-e_{L_i})$ of [Section 8](Seven-Double-Moments.md), now with four rows. Each length in $Y$ has the same horizontal net count modulo seven, the negative ratio of the upward and rightward weights. This is neither zero nor $\pm1$. Together they have only four occurrences, so each occurs twice with the same net count $\pm2$. For each of the other two complementary pairs the two horizontal net counts are also equal. They are congruent by the frame contributions, and their difference has magnitude at most four.

Give the two lengths in $Y$ opposite unit weights and all others zero. The weighted horizontal and vertical edge sums vanish separately. Each of these two lengths has three edges remaining after complete matches, counting the right wall. The [projected midpoint parity test](Seven-Double-Moments.md) makes $\operatorname{im}\mathcal L_2$ the real axis.

Now take **any** real weights with $w_{7-s}=-w_s$. The counts just proved balance both directions again. By [equation (5)](Seven-Double-Moments.md), $\operatorname{Im}\sum w_s vm=0$. The contributions cancel on each wall since this imaginary part uses the same normal coordinate along that wall. Thus for carrier heights $y_i$,

$$
\sum_i y_i T_i w=0.
$$

On the three coordinates of such weights any three rows $T_i$ are independent, while their sum vanishes by the equal net counts. Hence all four heights agree. Carrier interiors on a common line cannot overlap, since the longer edge at a T-junction faces two whole shorter edges and none of these is itself a carrier. The shortest possible carrier lengths in row order are $2,3,4,4$, with total greater than seven. This excludes the last exceptional-wall pattern.

## 12. Equal pairs on opposite walls

Let $v_i$ be the digit chosen for complementation in row $i$, and write $[s]=\min(s,7-s)$. Opposite walls cancel for each actual length in the modulo-seven weight relation. Use the row signs $+,-,-,+$. Before restoring the four carriers, the signed counts of $1,2,3$ are $0,1,-1$, respectively, equal to the counts of their complements. Restoring a carrier subtracts its row sign from both counts in its pair. The resulting signed counts vanish, since they vanish modulo seven and have magnitude at most four. Thus as multisets

$$
\{2,[v_2],[v_3]\}=\{3,[v_1],[v_4]\}.
\tag{11}
$$

For $v_3=1$ this forces $1412$ as the sequence of choices. For $v_3=3$ the possibilities $v_2=1,2,4$ give $1132,5232,5433$, respectively. The actual equations are

| Choice | First | Second | Third | Fourth |
|---|---|---|---|---|
| $1412$ | $6=1+5$ | $3=1+2$ | $6=3+3$ | $5=2+3$ |
| $1132$ | $6=1+5$ | $6=2+4$ | $4=1+3$ | $5=2+3$ |
| $5232$ | $2=1+1$ | $5=1+4$ | $4=1+3$ | $5=2+3$ |
| $5433$ | $2=1+1$ | $3=1+2$ | $4=1+3$ | $4=2+2$ |

If both complementary lengths occur in these equations then their pair must occur on the frame, by [Section 2](Seven-Double.md). The row $1132$ would require three pairs, whereas opposite walls have equal pairs. The rows $1412,5232$ force respectively the pairs $16,25$ and $25,34$. For these two rows assign to lengths one through six the respective formal values

$$
(1,0,1,0,1,2),\qquad (1,2,0,1,2,0).
$$

Each preserves the corresponding four equations and the opposite wall sums. The new wall lengths are $3,1$ and $4,1$, violating the integer rectangle test.

We have reached just four equations

$$
2=1+1,\qquad 3=1+2,\qquad 4=1+3,\qquad 4=2+2 .
\tag{12}
$$

At least two walls use $34$. If some other pair occurs, give lengths $1,2,3,4$ one label and $5,6$ a second label. They respect all contacts in (12), but the walls with $34$ cannot have a label change. This violates the four required changes. Hence **all four walls use** $34$.

## 13. Adjacent corners must have a common source

First exclude three sources. The case without common arms was excluded in Section 10. If just one arm is shared, put that arm vertically with $O$ here denoting its lower end, the model on its right. The two right-angle sectors confine the model to a horizontal strip of height at most four. The third first ray has direction $120^\circ$ or $150^\circ$, since its angular distances from $0^\circ$ and $270^\circ$ in the intervening arc must both exceed $90^\circ$. The vertical separation of its two arm endpoints is at least $3(1+\sqrt3)/2>4$.

If two arms are shared, put their common source at the origin. Its arm lengths $p,q$ bound the model in $[0,p]\times[0,q]$, with $p,q\le4$. The free arms from $(0,q)$ and $(p,0)$ are strictly shorter than $p,q$, respectively. Otherwise one reaches $(p,q)$ and the other must also reach it by connected wall contact in the placement using its source. The model would be a rectangle. Thus $p=q=4$ and both free arms have length three. The three unordered source pairs are $44,34,34$. The four corner occurrences use at least $8+3\cdot7=29$ units of wall length, exceeding $28$.

There are at most two sources. Without adjacent repetitions both opposite pairs must be repetitions. If both opposite pairs have the same handedness within each pair, their half-turns make the four projected corner matrices cancel. Otherwise take the lower left and upper right as opposite-handed copies of $O$. As in Section 9 the model lies in $x+y\le7$. The other two corners must use a single source, with arm lengths $7-a,7-a$ at one and $7-b,7-b$ at the other. Thus $a=b$. The two sources have different lengths and cannot share an arm. Interchanging the axes if necessary puts the second first ray at $120^\circ,150^\circ$ or $180^\circ$. The first two violate (9) with $p+q=7$. For $180^\circ$, if the second source is $(x,y)$, its two endpoints must stay in the first quadrant, requiring $x,y\ge7-a$. Its sector also contains the endpoints $(a,0),(0,a)$, requiring $x,y\ge a$. Thus $x,y\ge4$, contrary to $x+y\le7$.

We can therefore put two occurrences of $O$ at the lower corners. Their handedness agrees and their ordered lengths are $(a,b)$ with $\{a,b\}=\{3,4\}$.

### Order and far endpoints of the arms

The two upper corners also have order $(a,b)$. If both use the other source, their unequal top lengths force equal handedness, and the vertical sides determine the order. If one upper corner uses $O$, the remaining length on its vertical wall forces the same handedness as below, since $a\ne b$. The top wall then determines the fourth order.

Record on each arm whether its far endpoint is right. At a wall division the two records agree, since a straight group containing $R$ is $RR$. The two lower copies have the same two records in order, and the bottom division equates those two records. Both vertical divisions thus have the bottom record. If one upper corner also uses $O$, its arm gives the top division this same record. Otherwise the upper two copies use the same source and hand as one another, with their records equated by the top division. Again all four divisions have the same record.

There are exactly four $RR$ groups among eight straight groups. They now occur either at all four wall divisions or at all four T-junctions.

## 14. Angles and the last midpoint sum

We first need $\Delta_2\ne0$ to determine the phase in the fourth moment. It follows from the distribution of the angles outside the $RR$ groups.

### The second convex full turn

For a convex sector of $k$ units of $30^\circ$, let $j$ denote the initial ray index in counterclockwise order. For a reflex angle use its missing sector, counted negatively. The sum of the two projected ray vectors of a sector is

$$
(1+\mathrm i^k)\mathrm i^j .
$$

For a fixed sector size add these vectors, with signs, over all genuine angles of all seven tiles. The sum is annihilated modulo seven by the [left null row](Seven-Frontier.md) $\ell$ of the projected placement sum. Indeed a reflection interchanges the order of the two rays and carries their sum by its projected matrix. Ordinary bends cancel as opposite signs on the same rays. Thus the assertion holds on the marked angles alone. For $R,D$ respectively the two factors are $1-\mathrm i,1+\mathrm i$. In each case the four indices modulo four give the four vectors $(\pm1,\pm1)$, whose $\ell$-values are nonzero and distinct, since $\ell$ has coordinates proportional up to signs and order to $1,2$.

For a straight group use the first ray of its occupied half-plane. The projected first rays of the four $RR$ groups sum to zero. On the walls these are the four boundary directions. At T-junctions these are the short-side directions, whose weights have two equal positive and two equal negative representatives from the four-row relation. The four direction weights are distinct and opposite in pairs, giving the same cancellation. Each $RR$ contributes $-2\mathrm i$ times its projected first ray to the sum for $R$. The four square corners likewise cancel. The two remaining $R$'s must therefore have opposite first rays modulo four.

By [Section 1](Seven-Double.md) and $f=4$, the second convex full turn $M$ has exactly two angles from $R,D$. Each positive $D$ in it has a corresponding negative gap at a meeting $-D,A,R$.

* If $M$ has two $R$'s, their first indices differ by an odd number. In going from one to the other we cross one $R$ and only even-sized sectors otherwise. This contradicts the opposite projected rays.
* If $M$ has one $R$ and one $D$, the single positive and negative $D$ start at the same index modulo four by the vector test for $D$. The $R$ in $M$ differs in parity from the positive $D$, whereas the $R$ in the gap starts either at the gap start or two steps after it. The remaining two $R$'s would again differ in parity.

Thus $M=ADD$. Together with the two $-D,A,R$ meetings this uses three marked $A$'s. The four straight groups other than $RR$ use at least one $A$ each, accounting for all seven. They are all $AC$ in some order and no $-C,A,A$ meeting remains.

The positive $D$ first indices have opposite parity. Their two vectors sum to twice a projected axis unit. The two negative $D$ gaps start with the same parity, that of the two remaining $R$'s. If their starts were opposite modulo four, the positive sum would be killed by $\ell$, impossible. Therefore the two gaps start alike modulo four. One contains $R$ first and the other contains $A$ first, because the two $R$ starts are opposite. In particular the two $A$ starts in the gaps have opposite parity.

### The parity of placement indices

Keep the actual placement indices $l_i$ and signs $\epsilon_i$ of [Section 5](Seven-Double.md). Write

$$
a_+=\sum_{\epsilon_i=1}(-1)^{l_i},\qquad
a_-=\sum_{\epsilon_i=-1}(-1)^{l_i},\qquad
h_e=a_++a_-,\qquad h_o=a_+-a_-.
$$

For a given sector size $k$, give each occurrence the value $(-1)^j$, with reversed sign for a reflex gap. Again ordinary bends cancel. The total over marked angles is the model total multiplied by $h_e$ for even $k$ and $h_o$ for odd $k$. Indeed a reflected start becomes $l_i-j-k$, and a direct start becomes $l_i+j$.

For $D$ the signed total is $\pm2$, by the preceding description of both positive and negative starts. As $h_o$ is odd, $|h_o|=1$. If the four $AC$ groups are on the boundary, their $A$ starts split two of each parity. Passing a $C$ first adds four and does not change parity. The two $A$'s in the gaps cancel, leaving the single $A$ in $M$. Hence $|h_e|=1$.

If the four $AC$ groups are at T-junctions, their $C$ starts all have the same parity by the common projected axis, since passing an $A$ adds two. The three $C$'s at the other convex full turn $CCC$ also have a common parity. Thus $h_e$ divides $4+3$ or $4-3$ up to sign. In either case $3\nmid h_e$. It follows that

$$
\Delta_6=a_+^2-a_-^2=h_e h_o\not\equiv0\pmod3.
$$

The [triple-angle congruence](Seven-Double.md) gives $\Delta_2\ne0$. By the [weighted area argument](Seven-Double-Moments.md), $U_4=\bar V_4$.

### Four exterior edges and two carriers of length four

Use actual midpoints $m$ with the square center as origin. Restrict attention to genuine edges of length four, traversing every tile counterclockwise. Their total $\sum v^3$ is zero. Complete matches cancel. The four exterior edges have the four boundary directions. The two remaining edges of length four are the last two carriers in (12). Their row weights are opposite and so are their projected tangents $v^3$. By [the midpoint identity (5)](Seven-Double-Moments.md) with $j=3$ and $\Delta_3\ne0$,

$$
\sum v^3m\in\operatorname{im}\mathcal L_4\subseteq\mathrm i\mathbb R .
$$

Yet each wall is traversed in the same order of lengths $a,b$. Thus on all four walls the length-four edge is first, or on all four it is second. For an axial exterior edge $\operatorname{Re}(v^3m)=\operatorname{Re}(\bar v m)$ is the midpoint coordinate in the direction of travel. The four such terms are the same signed $3/2$, giving a total of $\pm6$.

Complete matches still cancel. If the remaining two projected tangents are $1,-1$, the actual tangents have horizontal component of magnitude at least $1/2$, by the $30^\circ$ grid. Each length-four edge therefore has midpoint horizontal coordinate in $[-5/2,5/2]$. The two real contributions together have magnitude at most five, being a difference of these coordinates. If the projected tangents are $\mathrm i,-\mathrm i$, the same argument uses vertical coordinates. Neither can cancel six.

This excludes four T-junctions and completes the proof of the [two-convex-junction theorem](Seven-Double.md). $\square$
