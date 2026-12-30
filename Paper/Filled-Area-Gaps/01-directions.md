# 1. From corners to direction tables

[Theorems and contents](README.md) · [Next section](02-orders.md)

The two kinds of direction data used here serve different purposes. To study ordered pairs of placements we need the **actual** rotations. For the area bounds we are free to change direction labels while keeping every length, incidence and choice of handedness. The geometric reason that both arguments work is a restriction on which collections of edges can close separately.

## 1.1. The algebra of directed edges

Identify the plane with $\mathbb C$. Write a chosen correspondence from the prototile to target $i$ as

$$
 z\longmapsto s_i a_i z+b_i\quad(i\in I),\qquad
 z\longmapsto s_i a_i\overline z+b_i\quad(i\in J),
 \qquad s_i>0,\quad \lvert a_i\rvert=1 .
$$

Changing a correspondence may change its handedness when the prototile has symmetries. We fix all correspondences first. Our conclusions apply to each such choice satisfying the hypotheses.

All pieces are polygons. Indeed, separate each pair of compact convex pieces with disjoint interiors by a line. For a given piece intersect its closed sides of these lines with the frame. No interior point of that intersection can belong to another piece. Taking closures recovers the given piece. Merge collinear consecutive sides and call the remaining sides and corners genuine. For bookkeeping subdivide the drawing at all endpoints of sides and all points of contact.

Use a symbol $[u]$ for each unit complex number, with the rules

$$
 [-u]=-[u],\qquad [u][v]=[uv],\qquad [u]^*=[\bar u].
$$

These are finite real linear combinations with one independent basis vector per unoriented axis. Extend multiplication by bilinearity and $*$ by linearity. The identity is $[1]$. For the counterclockwise prototile boundary with side lengths $\ell_j$ and unit tangents $u_j$ put

$$
 F=\sum_j\ell_j[u_j],\qquad
 U=\sum_{i\in I}s_i[a_i],\qquad V=\sum_{i\in J}s_i[a_i],
 \qquad D=UU^*-VV^*.
$$

A reflected tile contributes the negative of the reflected boundary record, since the traversal must also be reversed. Interior segments cancel in pairs, and the frame and each centrally symmetric filler have equal opposite edges. Hence

$$
 UF=VF^*,\qquad U^*F^*=V^*F,\qquad DF=0 . \tag{1}
$$

For an axis represented by $w$, the coefficient of $[w]$ in $D$ is $C_I(w)-C_J(w)$. The algebra admits zero divisors, so (1) alone does not allow cancellation of $F$.

For any odd integer $k$, evaluation $[u]\mapsto u^k$ preserves multiplication and changes $*$ to complex conjugation. Write $F(k),U(k),V(k),D(k)$ for these evaluations. On a record supported on $p$ distinct axes with representatives $u_1,\ldots,u_p$, the evaluations at $1,3,\ldots,2p-1$ determine the record. After extracting $u_j$ from column $j$, the evaluation matrix is a Vandermonde matrix on the distinct numbers $u_j^2$.

## 1.2. Changing the angle labels

For the moment a filler may be a rectangle or any convex polygon invariant under a quarter-turn. Use one right angle as angular unit. Give the genuine exterior turns of each piece variables, retaining zero for turns at subdivision points of a straight side. Use the following simultaneous equations.

* The turns on a piece sum to four. Corresponding positions of the target copies use the same variables, with reversed order for reflected copies. Genuine turns of rectangles are one.
* On a quarter-turn invariant filler identify the variables in each orbit of corners. Choose a side and its three images. Between consecutive members of this orbit the turns sum to one. This then holds for every choice of side, since advancing the starting side by one removes and adds equal variables.
* At a vertex with $b$ genuine corners let $m$ be the sum of their actual interior angles, after discarding straight angles. If $b>0$, then $m=1,2$ or $4$, according to the sector available. Require the sum of the $b$ exterior turns to be $2b-m$.

The affine solution space $\mathcal A$ is defined over $\mathbb Q$ and contains the true turns $x_0$. There is no requirement that a new labeling give a new geometric tiling.

For any $x\in\mathcal A$ we can assign direction labels modulo four to all oriented elementary segments, starting at zero on the bottom of the frame. Reversing a segment adds two, and crossing a sector around a vertex adds its assigned interior angle. To check consistency replace each vertex by a small circle, with one point for each ray. Connect corresponding points along the original segments. The increment around each circle is zero modulo four by the vertex equation, using the true exterior sector at the boundary. Around each truncated face it is zero by the turn sum of that face. Each closed walk is a sum of face boundaries with signs, proving independence of path. The frame directions stay fixed. Collinear subdivisions of a side retain one label throughout.

On the prototile fix one directed side as reference direction zero, choosing coordinates accordingly. The labels on each target are obtained from this labeled prototile by one rotation or by conjugation and one rotation, with the sign from reversing the traversal as in (1). Write labels as unit complex numbers via $\theta\mapsto\exp(\pi\mathrm i\theta/2)$. All phases, and all directions, have angles given modulo four by rational affine functions of $x$, as seen by using fixed paths. With the **original lengths** attached, (1) holds at every $x$ because opposite filler and frame edges retain opposite labels and equal lengths.

We will choose a rational $x$ arbitrarily close to $x_0$ with the following property. For any distinct genuine prototile sides consider the sum $L$ of the turns along the counterclockwise arc from the first to the second. Then

$$
 L\text{ nonconstant on }\mathcal A
 \quad\Longrightarrow\quad L(x)\text{ has even denominator in lowest terms}. \tag{2}
$$

There are finitely many such functions. Express the solution by rational elimination in free parameters and approximate the actual parameters by rationals. Perturb each free parameter in turn by $2^{-a}$ with $a$ large enough to keep the required accuracy and to give each nonzero change in the listed functions strictly smaller $2$-adic valuation than its current value and than zero. This is possible for the finitely many nonzero coefficients of this parameter, using infinite valuation for zero. The final change to any nonconstant function proves (2). If there are no free parameters, the actual solution is rational.

## 1.3. The obstruction to separate closure

Write a common denominator of the rational direction angles as $d=2^a q$, with $q$ odd. Put

$$
 \zeta=\exp(2\pi\mathrm i/(4d)),\qquad h=2^{a+1}.
$$

An edge labeled $\zeta^j$ belongs to the class $j\bmod h$, equivalently to $q\theta\bmod2$ for its angle label $\theta=j/d$. Opposite labels are in the same class. Labels a quarter-turn apart belong to antipodal classes, those differing by one in the latter notation.

**Lemma 1.** For a nonrectangular target and a labeling satisfying (2), there is no integer $k\equiv1\pmod4$ such that

$$
 \sum_{j\equiv r\pmod h}\ell_j\zeta^{kj}=0
 \qquad\text{for every }r\bmod h . \tag{3}
$$

In (3) the index denotes the exponent of the direction, with one summand for each side, including repeated exponents.

**Proof.** Suppose (3) holds. Replace each direction by its $k$th power and retain the lengths. The sides of a target close separately in each class. Rotations translate the classes and reflections reverse their order, so the assertion holds on every target. Opposite edges give the same closure on every filler. Here the classes always refer to the labels before raising to the $k$th power.

Keep just the horizontal components of vectors in class zero and the vertical components in class one, using the notation $q\theta\bmod2$. Set all other vectors to zero. Every face still closes. Adding the vectors along paths therefore gives well-defined coordinates throughout the graph. The frame remains unchanged, since $k\equiv1\bmod4$. Faces may degenerate, backtrack or cross themselves. Their signed areas still sum to the area of the frame by cancellation of opposite elementary segments in the shoelace formula.

A rectangular filler either disappears or has both side lengths multiplied by the same absolute projection factor, at most one. For a quarter-turn invariant convex filler of perimeter $p$, let $a',b'$ be the total lengths of the steps to the right and upward in its new closed walk. Closure gives $2(a'+b')\le p$. Translate its minimum horizontal coordinate to zero. Its horizontal range is at most $a'$, so integration of $x\,dy$ gives signed area at most $a'b'\le p^2/16$.

Its actual area is at least $p^2/16$. In fact let $v_1,\ldots,v_s$ be its consecutive edge vectors on one half of its boundary. The second half consists of their negatives in the same order. For their arguments $\theta_j$ in radians the shoelace formula and convexity give

$$
 \operatorname{area}
 =\sum_{i<j}\lvert\det(v_i,v_j)\rvert
 \ \ge\ \tfrac12\sum_{i,j}\lvert v_i\rvert\lvert v_j\rvert
                  \sin^2(\theta_i-\theta_j)
 =\frac{p^2}{16}.
$$

Indeed the half-boundary vectors pair under a quarter-turn with equal lengths. For fixed $i$ the two squared sines in each pair add to one, and the half-perimeter is $p/2$.

Consequently the projected target walks have positive total signed area. Some target has positive signed area. Its cyclic list of nonzero steps must contain horizontal, vertical, horizontal, vertical in that order. Otherwise all horizontal steps would form one run and all vertical steps another, each doubling back on a single line. Hence this target has four genuine sides alternating between two antipodal classes. The corresponding sides of every other target also alternate between two antipodal classes. On every filler we have four such sides from the quarter-turn orbit of a side, or the four sides of a rectangle.

Give the set of classes distance zero between identical classes, one between antipodes, and $1/2$ between other distinct classes. This is a metric. The perimeter of any triangle in it is at most two, since a class has only one antipode. Replace the exterior turn at each genuine corner by the distance $y$ between the classes of its adjacent sides. On a tile, each of the four arcs between consecutive alternating sides costs at least one. Thus the sum of the new turns on every tile is at least four.

At a vertex with $b$ genuine corners the new sum is at most $2b-m$. For $m=1,2$ we have $b\ge m$ and each term is at most one. For $m=4$ this also suffices when $b\ge4$. When $m=4,b=3$ use the triangle perimeter bound on the three ray classes. Summing these inequalities over all vertices gives at most four times the number of pieces. All inequalities are therefore equalities. The distances agree at corresponding target positions and on each orbit of a quarter-turn invariant filler. The four successive arcs on that filler must each cost one, and rectangle turns are one. We have obtained another solution $y\in\mathcal A$, with entries in $\{0,1/2,1\}$.

Take any genuine side of the prototile. By (3) some other side belongs to the same class. For their intervening turn sum $L$, we have $qL(x)\in2\mathbb Z$. Condition (2) and oddness of $q$ imply that $L$ is constant on $\mathcal A$. Hence

$$
 L(x_0)=L(x)=L(y)\in\tfrac12\mathbb Z,\qquad qL(y)\in2\mathbb Z.
$$

Since $0<L(x_0)<4$ for a convex polygon with its collinear sides merged, $L(x_0)=2$. In the actual tiling every target side thus has a parallel opposite side. The fillers have this property too.

If any side is oblique to the frame, take a side farthest in one fixed normal direction among all sides parallel to it. It is interior to the frame apart from possible endpoints. Across an open subsegment the piece on the outward side has a parallel opposite side still farther out, a contradiction. All sides are frame-parallel, making the convex prototile a rectangle. $\square$

## 1.4. The actual angular differences

We prove Theorem D. Normalize the scales by dividing them all by one of them, so they lie in a real number field $E$ of odd degree. No field restriction is imposed on the side lengths of the prototile or fillers.

Suppose $D\ne0$ in the actual drawing. For all sufficiently close labelings $D$ is still nonzero. Indeed the finitely many axes of the original terms cannot merge if originally distinct. If one axis splits into several, orient the new representatives near the old one. The sum of their coefficients is the old coefficient. Choose $x$ as in (2) within this neighborhood and take $d,q,\zeta,h$ as in §1.3, including the phases in the common denominator.

At this labeling $D$ has coefficients in $E$. After combining antipodes it is represented by a nonzero polynomial in $[\zeta]$ of degree less than $2d$. At some odd $k$ it is nonzero on substitution of $\zeta^k$, since there are $2d$ distinct odd powers. Conjugate if necessary so that $k\equiv1\pmod4$, and put $\xi=\zeta^k$.

As $t$ runs from $0$ to $h-1$, the numbers $\zeta^{k+2qt}$ run through all $\eta\xi$ with $\eta^h=1$. They have the same order as $\xi$ because $\gcd(k+2qt,4d)=\gcd(k,4d)$. The resulting automorphisms of $K=\mathbb Q(\xi)$ fix its odd-order roots of unity coming from the odd part of the order of $\xi$. They lie in a group of order a power of two. Since $K/\mathbb Q$ is abelian, $E\cap K$ is Galois over $\mathbb Q$, and its degree divides the odd degree of $E$. The automorphisms in question thus fix $E\cap K$. They extend to automorphisms of $EK$ fixing $E$, by the restriction isomorphism for a Galois compositum. It follows that $D$ is nonzero at every $\eta\xi$.

Evaluate (1) separately at these odd powers. We apply no field automorphism to the real lengths. At every $\eta^h=1$ we obtain

$$
 0=F(k+2qt)
  =\sum_{r=0}^{h-1}\eta^r
      \sum_{j\equiv r\pmod h}\ell_j\xi^j .
$$

A polynomial of degree less than $h$ vanishing at all $h$th roots has all coefficients zero. This gives (3), contradicting Lemma 1. Hence $D=0$ in the original drawing, proving

$$
 C_I(w)=C_J(w)\qquad\text{for every unit }w .
$$

The algebraic step is slightly more general. For rational direction labels, any nonzero finite record with coefficients in $E$ annihilating $F$ forces (3) for some $k\equiv1\bmod4$. Indeed split that record by cosets of the group generated by $\zeta$. Multiplication by $F$ stays in each coset, and opposite directions belong to the same coset. Translate one nonzero part into the group itself by multiplying by the inverse of any one of its directions. The same odd-power argument applies.

### Consequences at relative angle zero

Choose a representative $a$ of each unoriented axis and let

$$
 u_a=\sum_{i\in I,\ a_i=a}s_i-\sum_{i\in I,\ a_i=-a}s_i
$$

and similarly $v_a$ for $J$. Evaluation of the coefficient at $[1]$ gives

$$
 \sum_{\{a,-a\}} u_a^2=\sum_{\{a,-a\}} v_a^2 . \tag{4}
$$

With one handedness only, the length differences vanish separately on every axis. For congruent targets this gives a pairing by half-turns, even if the partners are far apart in the tiling. For integer scales reduce (4) modulo two. Squares agree with their bases and subtraction agrees with addition, so the sum of all target scales is even. If within each class no two placements have the same or opposite phase, (4) says each class occupies half the total target area.

### A congruent tiling with twelve unpaired triangles

Take positive integers $p,q,r$ with $p^2+q^2=r^2$, and use the right triangle $(0,p,\mathrm i q)$. Write

$$
 X=pr,\quad Y=\mathrm iqr,\quad Z=X+Y,\quad
 B=X+\frac{q^2}{r^2}(Y-X),\qquad \lambda=\frac{q+\mathrm i p}{r}.
$$

Divide the rectangle $0,X,Z,Y$ along $XY$, then draw $ZB$ in one half. Indeed

$$
 Y-B=p^2\mathrm i\lambda,\qquad Z-B=pq\lambda,\qquad
 X-B=-\mathrm i q^2\lambda.
$$

Thus $B$ is the foot of the altitude, and the three large triangles have the following data in the vertex order of the prototile.

| Vertices | Scale | Handedness | Phase |
|---|---:|---|---|
| $0,X,Y$ | $r$ | direct | $1$ |
| $B,Y,Z$ | $p$ | reflected | $\mathrm i\lambda$ |
| $B,Z,X$ | $q$ | reflected | $\lambda$ |

Subdivide each triangle of scale $j$ by the parallels through its $j$ equal side divisions. Of its $j^2$ unit triangles, $j(j+1)/2$ have its phase and $j(j-1)/2$ the opposite phase. The net records of the $2r^2$ congruent triangles are $r[1]$ and $p[\mathrm i\lambda]+q[\lambda]$. The two reflected axes are perpendicular, so their cross terms cancel in the product with the star. Equality of the tables is exactly $r^2=p^2+q^2$. After cancellation within each handedness class there remain $r+p+q$ triangles, twelve out of fifty for $(p,q,r)=(3,4,5)$.

### Why the field assumption matters

For the triangle $(0,1,\mathrm i)$ divide a unit square along a diagonal and one of its halves along the altitude to that diagonal. Put $c=(1+\mathrm i)/2$. The direct copies with ordered vertices

$$
 (1+\mathrm i,\mathrm i,1),\qquad(c,0,1),\qquad(c,\mathrm i,0)
$$

have multipliers $-1,-(1+\mathrm i)/2,(-1+\mathrm i)/2$. Their scales are in the ratio $\sqrt2:1:1$ and no two of the specified phases are opposite. Thus (4) fails for this choice of direct correspondences. The prototile has a reflection symmetry, so fixing the correspondences is important.

## 1.5. A sparse record for unrestricted scales

For Theorems A–C we restrict the fillers to rectangles, but the linear scales may now be arbitrary positive reals.

**Lemma 2.** For any chosen correspondences there are a power of two $M\ge4$, a primitive $M$th root $\zeta$, and phases $v_i\in\mu_M$ such that, for all odd $k$,

$$
 L_{I,k}F_k=L_{J,k}\overline{F_k},\qquad
 L_{H,k}=\sum_{i\in H}s_i v_i^k,\qquad
 F_k=\sum_{j=1}^{p} b_j\zeta^{a_j k} . \tag{5}
$$

Here $1\le p\le5$, the $b_j$ are nonzero real numbers, and the $a_j$ are distinct modulo $M/2$. In particular at least one odd $k$ gives

$$
 \left|\sum_{i\in I}s_i v_i^k\right|=
 \left|\sum_{i\in J}s_i v_i^k\right|. \tag{6}
$$

The phases in this lemma are auxiliary. They need not be the actual phases $a_i$ of §1.1.

**Proof.** First bound the number $n$ of genuine sides. Temporarily remove all frame-parallel rectangular fillers. The closure of the remaining interior is a union of cells of an axis-parallel grid. On its highest horizontal line take a maximal nondegenerate interval. At its two ends the occupied sector is a single quadrant below the line. Along its interior the occupied sector below is a half-plane. No remaining rectangular filler has a horizontal side. The interval thus consists of $b$ full target edges. Their two extreme corners cannot be obtuse, and at each of the $b-1$ joins at most one endpoint angle is obtuse. Some edge has both endpoint angles nonobtuse. So the number $r$ of nonobtuse corners of the prototile is at least two.

Restore the fillers. At each vertex the sum $c$ of genuine target angles is an integer in right-angle units. If $l$ of the angles are nonobtuse and $j$ obtuse, then

$$
 c\le l+\tfrac32 j .
$$

For $j=1,2$ use integrality and $c<l+2j$. For $j\ge3$ use $c\le4$. Summation gives $2n-4\le r+\tfrac32(n-r)$, hence $n+r\le8$ and $n\le6$.

For $n\le5$ choose a labeling satisfying (2). Use the notation of §1.3. Choose an integer $b$ congruent to zero modulo $q$ and to one modulo $2^{a+2}$. Raise all direction and phase labels to the $b$th power. The new phases and directions lie in $\mu_M$, $M=2^{a+2}$. Opposites and quarter-turns are preserved. Two labeled directions $\zeta^j,\zeta^{j'}$ in the notation of §1.3 now occupy the same unoriented axis precisely when $j\equiv j'\pmod h$. Thus if their combined signed length vanished on every axis we would have (3) with $k=b$. Lemma 1 rules this out. The nonzero record has at most five terms.

For $n=6$ we have $r=2$, and the two nonobtuse corners are adjacent. The vertex inequalities just summed must all be equalities. Replacing both nonobtuse angles by one and the four obtuse angles by $3/2$ consequently preserves every vertex sum. Starting with the side between the nonobtuse corners, the consecutive direction labels are

$$
 0,\quad1,\quad3/2,\quad2,\quad5/2,\quad3 .
$$

They give eighth roots of unity, on at most four axes. The direction $3/2$ has no opposite $7/2$, so the signed record is nonzero.

In both cases write the final roots as powers of a primitive $M$th root, now denoted by $\zeta$, and combine antipodal directions with signs. Equation (1) at every odd power gives (5). The Vandermonde argument of §1.1 ensures that some $F_k$ is nonzero. Taking moduli and cancelling its absolute value gives (6). $\square$

[Next section. The two sharp orders](02-orders.md)
