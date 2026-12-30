# Appendix B. Several regular pentagons and similar triangles

**You Wu**

[Odd orders](odd-orders.md) · [Previous. Two right angles](odd-right-angles.md) · [Independent calculation](../../Code/Regular-Polygon/many.py) · [Verification guide](../../Code/Regular-Polygon/README.md)

**Theorem.** A rectangle is tiled by at least one regular pentagon and a nonempty family of triangles similar to a common triangle. Let the triangle scales be pairwise commensurable. In primitive integral units their sum is even. In particular an odd number of congruent triangles is impossible.

The regular pentagons may be of arbitrary sizes with no commensurability assumption, and arbitrary orientations. All pieces have positive area. The tiling is finite, with disjoint interiors. Any contacts with each other or with the frame are allowed, including T-junctions. There are no other pieces. Only §B.5 uses the parity assumption, and the final lemma there permits additional rectangles.

## B.1. A common direction parity

We first prove a lemma allowing regular polygons of different odd orders. Suppose the other pieces are triangles with commensurable circumdiameters, at least one triangle is present, and all edge directions lie in $\mu_d$ with $4\mid d$. Each regular polygon order divides $d$. Orient the frame with one side horizontal and write $\zeta=\exp(2\pi i/d)$. To a triangle edge in direction $\zeta^r$, opposite an angle of index $t$ in units of $2\pi/d$, assign the parity

$$
 r+t\pmod2.
$$

**Lemma.** The three edges of a triangle have the same parity, and this parity is common to all the triangles.

Normalize the circumdiameters to positive integers. Triangle lengths belong to the real subfield of $K=\mathbb Q(\zeta)$ by the sine rule. We show more specifically how to recover each polygon length from triangle lengths. Let $m$ be the least common multiple of the polygon orders, hence odd. Choose an edge direction $u$ of one polygon and keep just the directions in $\pm u\mu_m$. A polygon has all or none of its edges retained. The frame has at most one axis retained since $m$ is odd.

Take any rational-linear functional $\chi$ vanishing on the triangle edge lengths in the retained directions. For each segment in those directions keep its unit direction and replace its length $\ell$ by $\chi(\ell)$, setting all other steps to zero. Each triangle now has zero steps on its whole sides. Each retained regular polygon closes because all its side lengths are equal. Apply the [signed area addition argument](odd-lengths.md) of §2.1. The frame area is zero, and each retained polygon of side $s$ contributes a positive constant times $\chi(s)^2$. Thus $\chi(s)=0$ for each. By linear duality, each such $s$ is in the rational span of just those retained triangle lengths. In particular all polygon and frame lengths belong to $K$.

Let $\sigma(\zeta)=-\zeta$. This is an automorphism since $1+d/2$ is coprime to $d$. It preserves the real subfield. For an oriented complex step $z$ take the two assignments

$$
 X(z)=(z+\sigma z)/2,\qquad Y(z)=(z-\sigma z)/2 .
$$

Project any subsegment lengths outside the real subfield rational-linearly into it while fixing whole lengths. For fixed direction each resulting step is a real multiple of that direction, and both assignments preserve closure.

Write $\epsilon=(-1)^{d/4}$. Then

$$
 \sigma\big(\sin(2\pi t/d)\big)=\epsilon(-1)^t\sin(2\pi t/d).
$$

The difference of adjacent direction indices has the parity of the angle between the two sides because $d/2$ is even. The three angle indices sum to $d/2$. Hence $r+t$ is constant modulo two around each triangle, independently of the choice of orientation on individual segments. By the sine rule a triangle is retained entirely in $X$ or entirely in $Y$, with its true positive area in the corresponding assignment.

For the $j$th polygon, all direction indices have the same parity because $d/n_j$ is even. The two assignments split its side $s_j$ as $x_j+y_j=s_j$, with the same two real coefficients on every side. Write $F_j>0$ for the unit-side area. Let the horizontal and vertical frame lengths split as $p+q$ and $r+s$ respectively. If the triangle areas in the two assignments total $A,B$, area addition and subtraction from true area give

$$
 pr=A+\sum_j F_jx_j^2,\qquad qs=B+\sum_jF_jy_j^2,\qquad
 ps+qr=2\sum_jF_jx_jy_j .
$$

If $pr,qs$ are both positive, the terms $ps,qr$ have the same sign. Since $A+B>0$, Cauchy's inequality yields

$$
 |ps+qr|\ge2\sqrt{(pr)(qs)}
 >2\sqrt{\left(\sum_jF_jx_j^2\right)\left(\sum_jF_jy_j^2\right)}
 \ge 2\left|\sum_jF_jx_jy_j\right|,
$$

a contradiction. One projected area vanishes and all triangles therefore occur in the other assignment. This proves the lemma.

## B.2. A separate enumeration for several pentagons

Measure angles in units of $18^\circ$. Let the sorted triangle angles be $0<x\le y\le z$ with $x+y+z=10$. Keep different positions distinct also for equal values. After removing straight sectors a vertex gives a row

$$
 ix+jy+kz=h,\qquad i,j,k\in\mathbb Z_{\ge0}.
$$

The possible pairs $(h,\text{minimum }i+j+k)$, in order for a corner, half turn or full turn without a pentagon, a half turn with one pentagon, and full turns with one, two or three pentagons, are

$$
 (5,1),\ (10,2),\ (20,3),\ (4,1),\ (14,2),\ (8,1),\ (2,1).
$$

Each corner and each junction with a pentagon corner contains at least one triangle angle. Summing the actual rows gives the three coefficients $(N,N,N)$ and right side $10N$, where $N$ counts triangles. Thus at any point of the closed angle domain the sum of actual residuals is zero.

Start at the average of the three domain vertices, $(10,25,55)/9$. If an independent row occurs, one independent row must have nonpositive residual there. This bounds each of $i,j,k$ because the trial coordinates are positive. Eliminate $z$ and normalize the equation

$$
 (i-k)x+(j-k)y=h-10k
$$

to primitive integer coefficients with positive first nonzero entry. For a nontrivial line intersect it with the closed triangle bounded by $x=0$, $x=y$, $x+2y=10$. If the intersection has positive first coordinate somewhere, take its midpoint, using the point itself for a singleton, and repeat the nonpositive residual enumeration for a second independent row. There are 166 normalized first-stage candidates and 2,094 distinct positive intersections.

A line may itself give the complete row space. At the midpoint retain only rows identically satisfied on that line. At an isolated point retain all rows satisfied there. Associate to each row the vector $(i-k,j-k)$. Those used in the tiling have a positive zero sum. For each line through zero and a nonzero candidate vector, if all vectors lie on one closed side, delete those strictly on that side. If the remaining nonzero vectors share a single ray, delete those too. These deletions preserve every actual row by the zero-sum identity. Require that a frame corner and at least one row containing a pentagon corner remain.

The [recomputation](../../Code/Regular-Polygon/many.py) finds no surviving free line. All three angles are rational in turns. Let $d$ be their least common denominator. The corner row gives $4\mid d$. A row with one, two or three pentagon corners subtracts respectively one, two or three copies of $3/10$ of a turn, giving $5\mid d$. Hence $20\mid d$. All directions lie in $\mu_d$ by propagation from the frame. The computation leaves **38 angle triples**, independently of the number of pentagons. The groups below account for all of them.

## B.3. Nineteen exclusions at the frame

In indices modulo $d$ the three angles have two odd indices and one even index, since their sum is even and $d$ is minimal. Denote the even-index angle by $\gamma$, its opposite side by $c$, and the other two angles and sides by $\alpha,\beta$ and $a,b$. Use the unit-circumdiameter triangle for side lengths. By B.1 all $c$ edges share a direction parity and all $a,b$ edges the other. Each pentagon's edges share one parity.

On a frame side consisting of $l$ whole edges, suppose every edge has a designated end that cannot fit a frame corner and no two such ends can occur at the same half turn. This demands $l$ endpoints at only $l-1$ intermediate junctions, impossible.

* For $d\equiv4\bmod8$ both direction parities occur on the frame. This excludes 16 triples containing an obtuse angle. If $\gamma$ is obtuse, take a frame side whose triangle edges are of types $a,b$. If $\alpha$ or $\beta$ is obtuse take a side whose triangle edges are of type $c$. Every edge, including a pentagon edge, has an obtuse end.
* The two acute triples in that congruence class are $(18,78,84)$ and $(30,66,84)$ in degrees. On a side using $c$ edges and pentagon edges, designate respectively the $78^\circ$ or $66^\circ$ end and a $108^\circ$ pentagon end. Neither fits a frame corner with the available angles. Nor can two designated ends be completed to a half turn. For example two $66^\circ$ angles leave $48^\circ$, and $66^\circ+108^\circ$ leaves $6^\circ$. For the other triple two $78^\circ$ leave $24^\circ$.
* For $(18,63,99)$ we have $d=40$, $\gamma=18^\circ$, and the two frame axes have the same parity. A $c$ edge has an obtuse end, so that parity cannot be the $c$ parity by the preceding count. The frame thus uses only $a,b$ and pentagon edges. Designate the $63^\circ$ or $99^\circ$ end of each triangle edge and one $108^\circ$ end of a pentagon edge. A frame corner needs five $18^\circ$ angles. An internal junction with two designated ends cannot include a $108^\circ$ among them by the remaining angle sum. If both are odd-index angles, the inward rays just after the first and just before the last have $c$ parity. Thus the intervening angles include an even number of odd-index angles. Two more already exceed the half turn. The only possible small even-index angle, $18^\circ$, has both arms of $a,b$ parity and cannot start on a $c$ ray. A $108^\circ$ angle cannot fit, and no pair from $63^\circ,99^\circ$ sums to a half turn.

## B.4. Nine exclusions by ordinary area

When $8\mid d$ and $\gamma$ is obtuse, both frame axes have the same parity. They cannot use the $a,b$ parity by the obtuse-end argument. Thus every frame side uses only $c$ and pentagon edges. In the direction filter $\pm u\mu_5$ of B.1 the parity is constant, since $d/5$ and $d/2$ are even. Hence every pentagon side of frame parity is a rational multiple $k_jc$ of $c$. Every other pentagon side is $x_ja+y_jb$ with $x_j,y_j$ rational. Write the frame area as $Rc^2$, $R>0$ rational, and put

$$
 K=\sum k_j^2,\quad (X,Y,Z)=\sum(x_j^2,x_jy_j,y_j^2),\quad
 F=\tfrac54\cot36^\circ,\quad S=\sum\lambda_j^2 .
$$

The two sums describing pentagons are taken over their respective parity groups. The area identity is

$$
 Fa^2X+2FabY+Fb^2Z+Fc^2K-c^2R+\tfrac12abc S=0.
$$

Expand the six coefficients in the power basis of $\mathbb Q(\zeta_d)$. Rational row reduction gives the following fourth pivot rows, with angles listed in increasing order in degrees.

| Triples | Equation |
|---|---|
| $(3,51,126)$, $(4.5,49.5,126)$, $(9,45,126)$, $(15,39,126)$, $(22.5,31.5,126)$ | $K+S/5=0$ |
| $(4.5,31.5,144)$, $(13.5,22.5,144)$, $(15,21,144)$ | $K+3S/5=0$ |
| $(9,27,144)$ | $K+8R/5+3S/5=0$ |

For reproducibility, multiply all six columns by $32\sin36^\circ$ and write $2\sin t$ as $2\cos(90^\circ-t)$. This gives integer polynomials in a primitive root, reduced by $\Phi_{40},\Phi_{80}$ or $\Phi_{120}$. The program also checks row-span membership of the three displayed forms. All contradict $K\ge0$ and $S>0$.

## B.5. The last ten triples and four involutions

The remaining six right triangles and four other triples are

$$
 \begin{gathered}
 (6,84,90),\ (9,81,90),\ (18,72,90),\ (27,63,90),\
 (36,54,90),\ (42,48,90),\\
 (18,45,117),\ (22.5,63,94.5),\ (31.5,45,103.5),\ (45,63,72).
 \end{gathered}
$$

The three side lengths of each are rationally independent. In the right case a relation between $1,\sin t,\cos t$ puts the latter coordinates at the intersection of the unit circle with a rational line. They then lie in a field of degree at most two. Adjoining $i$ gives degree at most four, yet the resulting field contains $\mu_d$ by minimality of the angle denominator and the presence of $i$. This is impossible since $20\mid d$. In the other four cases $8\mid d$. The automorphism $\zeta\mapsto-\zeta$ negates $a,b$ and fixes $c$. A dependence would therefore make $a/b$ rational. But $\zeta\mapsto i\zeta$ is also an automorphism and sends the sines of the two odd-index angles to signed cosines. It would force $|\tan\alpha|=|\tan\beta|$, impossible since the angles are distinct and their sum is less than $\pi$. The program additionally verifies the ten ranks in the power basis.

We finish with a lemma which allows extra rectangular fillers. Suppose the triangle sides are rationally independent and one angle $\theta$ is $90^\circ,45^\circ$ or $22.5^\circ$. Choose a rational-linear functional on lengths taking values $1,1$ on the sides incident with $\theta$ and zero on the opposite side. Extend it by zero on the rest of a basis of the rational span of all segment lengths. Multiply by the smallest positive integer $m$ making all pentagon side values integral. Call this scaled functional $\chi$. Subsegments need only have rational values.

Group directions by their angles modulo $\theta$. Adding $72^\circ$ gives orbits of length five. Fix one orbit and assign to its classes in order $P_0,P_1,P_2,P_3,I$, assigning the identity everywhere else. Choose an integer $D$ larger than the number of pentagons, set $\omega=e^{2\pi i/D}$ and index a basis $e_j$ modulo $D$. Define

$$
 P_0e_j=\omega^{-j}e_{-j},\quad P_1e_j=e_{-j},\quad
 P_2e_j=\omega^{j-1}e_{2-j},\quad P_3e_j=e_{2-j}.
$$

Each $P_i$ is an involution and applying them from right to left gives $P_0P_1P_2P_3=\omega I$. Choose a positive orientation on each unoriented line direction. For an oriented segment let $t$ be the signed value of $\chi$ on its length, and assign the matrix

$$
 U_P(t)=\frac{I+P}2+e^{\pi it}\frac{I-P}2 .
$$

The two complementary projections show that $U_P(t+t')=U_P(t)U_P(t')$. Thus subdivision does not affect edge products and reversal inverts them. At integral $t$ the matrix is $P$ for odd values and $I$ for even ones. Every triangle has product $I$, since its two incident sides have equal parity of assigned length and the same direction class, and the third has zero value. Every rectangle, including the frame, has product $I$ since perpendicular directions belong to the same class and opposite sides cancel. The counterclockwise product around a pentagon is $\omega I$ if it belongs to the selected orbit and has odd side value, and $I$ otherwise. A cyclic change of starting point preserves a scalar product.

For clarity, scalar face products can be multiplied even though individual edge matrices need not commute. Modulo scalar matrices each face product is the identity. Every simple loop has identity product in this quotient by decomposing the region inside into faces, or by canceling shared edges along a dual spanning tree with conjugations for changes of starting point. Thus path products modulo scalars depend only on their endpoints. Choose matrix representatives $G_v$ of path products from a base vertex. For an edge $v\to w$ replace its matrix $U$ by $G_v U G_w^{-1}$. Every new edge matrix is scalar, and loop products change only by conjugation. Now ordinary cancellation gives the frame product as the product of all face products.

In every orbit the number of odd pentagon values is therefore a multiple of $D$, hence zero. In particular $m$ is odd, since otherwise dividing it by two would still clear all pentagon denominators.

Finally sum signed lengths along each actual unoriented edge direction. Internal segments and opposite rectangular sides cancel. Apply $\chi$ and reduce modulo two after recombining whole edges. All pentagon contributions vanish. On each orbit of unoriented directions under rotation by $\theta$ select every other direction, possible since the orbit length is $2,4$ or $8$. Exactly one of a triangle's two incident sides is selected, so the contribution of a tile of scale $\lambda_j$ is $m\lambda_j\equiv\lambda_j\bmod2$. Summing gives even total scale. This proves the lemma and the theorem.

The angle enumeration and ordinary area argument above assume no extra rectangles. Only the last independence-and-angle lemma admits arbitrary rectangular fillers. No enumeration bound on the number of pentagons or triangles was used.

**Result entries.** [T250167–T250168](../../Results/Topics/G0095.md#t250167), [D250088](../../Results/Topics/G0095.md#d250088).
