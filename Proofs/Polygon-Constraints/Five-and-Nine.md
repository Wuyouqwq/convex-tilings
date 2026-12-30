# When fivefold and ninefold angles both close

**You Wu**

A rectangle is tiled by finitely many closed convex polygons of positive area. Interiors are disjoint. Partial side contacts and T-junctions are allowed. Keep every side length but multiply the angle of its directed edge with the horizontal by an odd integer $m$. When does each tile still close?

For an angle $\theta$ write $u(\theta)=e^{i\theta}$. For a vector $s=\ell u(\theta)$ put $T_m(s)=\ell u(m\theta)$. Orient the boundary of each face $F$ counterclockwise and set

$$
 C_m(F)=\sum_{s\in\partial F}T_m(s).
$$

We say the tiling **closes at $m$** if all these sums vanish. We take the frame horizontal and vertical. An **oblique direction** is a line direction, counted modulo $180^\circ$, parallel to neither frame axis. Throughout the paper a side is maximal after merging consecutive collinear segments. A step is one of the segments obtained by subdividing at all junctions.

Closure at $1$ is automatic. [Closure at both $5$ and $7$](Adjacent-Multipliers.md) forces every piece to be a frame-parallel rectangle. Moving from $7$ to $9$ changes the answer.

**Theorem.** Among tilings that close at $5$ and $9$ and have an oblique edge, let $N_{\min}$ be the smallest number of pieces. Then

$$
 8\le N_{\min}\le13.
$$

The minimum number of oblique directions is **six**. A square with **21 pieces** attains this direction minimum. After ninefold redirection it is again tiled by convex polygons in the same frame with the same incidences. A separate **13-piece** square has just one piece with more than six sides, a heptagon. Both constructions have no T-junctions.

![The thirteen-piece square, the six-direction square with twenty-one pieces and the latter after ninefold redirection.](Five-Nine-Squares.svg)

*Figure 1.* The order of the outer faces and the interior edge pairings in the two right-hand squares agree. All thin regions have positive area. The exact construction below supplies their lengths.

| Question | Argument |
|---|---|
| Why are six directions necessary? | §§1–3 below |
| How can one draw the two squares? | [Six chains, two rounds of swaps and a certified real root](Five-Nine-Constructions.md) |
| Why are seven pieces insufficient? | [Exit chains and the last two planar graphs](Five-Nine-Lower-Bound.md) |
| Which other multipliers can close simultaneously? | [Two full spectra and a family of pairs](Five-Nine-Other-Frequencies.md) |
| How far from the frame axes can every oblique edge stay? | [The nine-degree threshold and its limits](Five-Nine-Separation.md) |
| Which finite checks enter the proofs? | [Reproducible exact calculations and figures](../../Code/Five-and-Nine/README.md) |

The lower bound uses short finite sign tables. The 13-piece example uses an isolated zero of 21 equations. Neither calculation searches the space of all tilings. The 21-piece example and the direction minimum have elementary proofs.

## 1. Boundary potentials and the middle multiplier

An assignment of increments to directed steps is called closed if it changes sign on reversal and sums to zero around each face. It is then the difference of a single-valued potential on the vertices. Indeed a simple circuit bounds a union of faces, whose interior steps cancel. General circuits split into simple circuits. An increment zero on the frame gives a potential constant there, which we normalize to zero.

All odd $T_m$ commute with reversal and are additive on straight subdivisions. If $C_m=0$ on every piece, the redirected edges thus give new vertex coordinates. They need not give a planar tiling. For $m\equiv1\bmod4$ all frame vectors are unchanged.

**Height test.** Suppose a closed real increment vanishes on the frame. If the directions on which it is strictly positive lie in one open semicircle, it vanishes everywhere.

Choose a linear coordinate increasing strictly on all those directions and constant on no step, using a small perturbation if necessary. On a step increasing that coordinate the potential cannot decrease. If the maximum of the potential is positive, choose a maximizing vertex with largest coordinate. It is interior. Some outgoing step increases the coordinate, since otherwise all rays at the vertex would belong to an open semicircle and some face would have an angle greater than $180^\circ$. This contradicts the choice of vertex. Applying the argument to the negative potential rules out a negative minimum.

**Middle multiplier lemma.** Let $k\equiv1\bmod4$ and suppose the tiling closes at $k$ and $2k-1$. If at each interior vertex the outgoing $T_k$ vectors lie in no common open semicircle, then

$$
 (k-1)\theta\equiv0\pmod {360^\circ}
$$

on every edge.

Indeed

$$
 G(s)=T_k(s)-\tfrac12\bigl(T_1(s)+T_{2k-1}(s)\bigr)
      =(1-\cos((k-1)\theta))T_k(s).
$$

Integrate $G$ to a potential $H$ zero on the frame and $T_k$ to coordinates $Z$. If $H$ is nonzero, choose a real linear functional $\lambda$ with $\max\lambda(H)>0$ and nonzero on every $T_k$ step. Among the maximizing vertices take one with largest $\lambda(Z)$. It is interior. Some outgoing step increases $\lambda(Z)$ and hence does not decrease $\lambda(H)$. This contradiction proves the lemma.

For $k=5$ the conclusion forces all edges to be frame-parallel. The hypothesis holds, for example, if every face in the fivefold image still traverses a counterclockwise convex polygon in its original boundary order. The sectors at an interior vertex then turn in order through angles at most $180^\circ$ and cover at least one turn. The 21-piece example shows what happens when only the **ninefold** image has this convexity.

## 2. A minimum of six oblique directions

Assume closure at $5$ and $9$. The following two complex increments together will be used throughout.

$$
 \ell\mathcal D(\theta)
 =\frac1{2i}\bigl(T_5(s)-s,\ T_9(s)-T_5(s)\bigr),
 \qquad
 \mathcal D(\theta)=\sin(2\theta)\bigl(u(3\theta),u(7\theta)\bigr).
 \tag{1}
$$

Let $P$ be their potential, zero on the frame. A step has zero increment precisely when it is frame-parallel.

### Four directions from the first coordinate

This argument needs only closure at $5$. It works even if the increments $T_5(s)-s$ are retained on just a subset of the steps and replaced by zero elsewhere, provided the resulting assignment is closed and nonzero.

First, the retained differences cannot all be parallel. Otherwise write them as signed multiples of a fixed vector $e$. The identity

$$
 s\cdot(T_5(s)-s)=-\tfrac12\lvert T_5(s)-s\rvert^2
$$

puts all steps of strictly positive coefficient in the open semicircle $s\cdot e<0$, contrary to the height test. Consequently any nonzero real projection of the retained complex differences is nonzero somewhere.

For $0\le a\le30^\circ$ compare the projection on unit steps and a linear coordinate increment

$$
 f_a(\theta)=2\sin2\theta\,\sin3(\theta-a),\qquad
 g_a(\theta)=\sin(120^\circ+a-\theta).
$$

Here $f_a$ is the determinant of $iu(3a)$ and $T_5(u(\theta))-u(\theta)$. For $0<\theta<180^\circ$ the signs are opposite precisely on

$$
 (0,a)\quad\text{and}\quad(60^\circ+a,90^\circ).
$$

Where $g_a$ vanishes, so does $f_a$. If the retained directions missed both intervals, the height test would force the projection to vanish. Taking $a=30^\circ$ gives a smallest first-quadrant direction $\alpha<30^\circ$. Taking $a=\alpha$ then forces a direction between $60^\circ+\alpha$ and $90^\circ$. Rotating through a right angle gives the second pair. Thus there are four directions

$$
 A=\alpha,\quad B=90^\circ-\beta,\quad
 C=90^\circ+\gamma,\quad D=180^\circ-\delta,
 \qquad
 \alpha+\beta<30^\circ,\quad\gamma+\delta<30^\circ,
 \tag{2}
$$

with all four parameters positive. They cannot be congruent modulo $36^\circ$. Otherwise each of $B-A,D-C$ would be $72^\circ$, and $C-B$ would be at least $36^\circ$, giving a total span of at least $180^\circ$.

### Eliminating a possible fifth direction

Suppose there are at most five oblique directions. If there is a fifth beyond (2), take it for $c$. Otherwise choose $c$ outside the four congruence classes modulo $36^\circ$. Apply to (1) the real-linear map

$$
 (x,y)\longmapsto\frac{y-u(10c)\bar x}{2i\,u(5c)} .
$$

The resulting column per unit length is

$$
 d(\theta)u(2\theta),\qquad d(\theta)=\sin2\theta\,\sin5(\theta-c).
 \tag{3}
$$

The fifth direction disappears. At least one column remains by (2).

Each scalar projection nonzero somewhere must be nonzero on at least three directions. With at most two, orient the supporting lines to have positive increment and place the resulting rays in an open semicircle. This violates the height test. The nonzero columns in (3) cannot all be collinear, since one line through the origin meets at most two of the distinct $u(2\theta)$, $0<\theta<180^\circ$. Projecting perpendicular to any nonzero column now shows that **all four** survive and no two are collinear.

For three ordered angles between $0$ and $180^\circ$, the three nonzero signs of such a scalar projection must alternate. Any other sign pattern has at most one change, so reversing the negative directions puts the positive rays in an open semicircle.

Take the determinant with $u(2A)$ as first argument. On $B,C,D$ the first and last signs must agree. Since $\sin2(B-A)>0$ and $\sin2(D-A)<0$, $d(B)$ and $d(D)$ have opposite signs. Now take the determinant with $u(2C)$. On $A,B,D$ the last two signs must differ. Since $\sin2(B-C)<0$ and $\sin2(D-C)>0$, $d(B)$ and $d(D)$ have the same sign. This contradiction proves the lower bound of six. [The 21-piece construction](Five-Nine-Constructions.md) attains it.

## 3. Local restrictions for counting pieces

### Three increments and a component of nonzero potential

The real planes

$$
 W_c=\{(x,y)\in\mathbb C^2:y=u(10c)\bar x\}
$$

are indexed by angles modulo $36^\circ$. Distinct planes intersect only at zero. A nonzero column of (1) lies in $W_c$ precisely for $\theta\equiv c\bmod36^\circ$. Two columns on distinct oblique axes are linearly independent over $\mathbb R$, since proportionality would make both $3$ and $7$ times their angle difference multiples of $180^\circ$.

**Three-step lemma.** Three nonzero length-weighted increments of (1) adding to zero have directions congruent modulo $36^\circ$.

Their first and second coordinates form two triangles with equal corresponding side lengths, allowing degeneracy. Pairwise dot products are therefore equal. Cancelling the nonzero length and sine factors gives, for every angle difference $\eta$,

$$
 \cos3\eta=\cos7\eta,\qquad \sin5\eta\,\sin2\eta=0 .
$$

If a pair is perpendicular, the third direction must be parallel to one of that pair, since otherwise two multiples of $36^\circ$ would differ by a right angle. The resulting two independent columns cannot cancel. This leaves just one class modulo $36^\circ$.

A vertex of nonzero potential has at most one edge to a zero vertex. Two such edges would have identical nonzero increments, forcing identical rays. If two adjacent nonzero vertices each have a zero neighbor, their values belong to the same $W_c$ by the three-step lemma, or are equal if their joining step has zero increment.

**Component lemma.** No connected component of the graph induced by the vertices with $P\ne0$ has all its vertex values in a single $W_c$.

Otherwise retain $P$ on that component and replace it by zero everywhere else. Each increment either stays the same or becomes zero. Some nonzero increment remains, and every such increment lies in $W_c$. The retained first coordinate contradicts the four-direction result (2).

### Triangles and quadrilaterals

A convex polygon that closes at $1,5,9$ cannot be a triangle. If it has four genuine sides, then either it is a parallelogram or its directions are congruent modulo $36^\circ$ and its angles are

$$
 72^\circ,\quad72^\circ,\quad72^\circ,\quad144^\circ .
$$

We call the second possibility **type II**.

For each side put $z=u(4\theta)$ and $w=\ell u(5\theta)$. The three closures are equivalent to

$$
 \sum w(1,\Re z,\Im z)=0.
$$

With at most three distinct $z$ the distinct real columns are independent, since three distinct points of a circle cannot be collinear. Each group of equal $z$ closes separately. The fivefold map on a group is a common rotation, and the directions differ by multiples of a right angle. The ordinary vectors in the group therefore cancel in opposite pairs of equal length. This excludes triangles and gives parallelograms for four sides.

With four distinct $z$ the real matrix has rank three. Thus the real and imaginary parts of the four weights lie on the same one-dimensional nullspace, so the four complex weights lie on one real line. The side directions are congruent modulo $36^\circ$. The unique affine dependence of the four $z$ has alternating signs in circular order, by intersection of the diagonals. Rotate to take the four unoriented directions as $0^\circ,36^\circ,72^\circ,108^\circ$, indexed from zero. Their $z$ occur in the order $0,3,1,2$. With the first weight positive on its line, the directed angles in boundary order are $0^\circ,108^\circ,216^\circ,252^\circ$, up to simultaneous reversal. This gives the stated angles.

## 4. What remains open

The two bounds on the number of pieces leave the counts 8 through 12 undecided. The [last section of the lower-bound proof](Five-Nine-Lower-Bound.md) excludes one possible outer ten-cycle at eight pieces. The 13-piece construction does not decide rigidity when **every** face has at most six genuine sides. The middle multiplier lemma also leaves open the case in which every interior vertex violating its semicircle condition lies on a single internal seam.

A different extremal problem asks for the largest possible minimum angular distance of any oblique direction from a frame axis. [The separation estimates](Five-Nine-Separation.md) give a sharp supremum of $9^\circ$ for at most nine oblique directions and a general upper bound of about $9.285^\circ$.

[The two square constructions](Five-Nine-Constructions.md) · [The eight-piece lower bound](Five-Nine-Lower-Bound.md) · [Polygon constraints](README.md)
