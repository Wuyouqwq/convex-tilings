# Net angles and bounds on the number of sides

[Polygon constraints](README.md)

**Abstract.** A tiling by copies of one simple polygon has two different angle counts. Its actual corners control the geometry. After canceling each reflex deficit against an equal convex corner whenever possible, a much smaller list controls the junction equations. We give the reduction to four finite tests, identify the kernel left by invisible corners and derive a separate, explicit bound on the number of sides from a minimum length.

## 1. The angle system

Use a right angle as unit, so a full turn has measure $4$. Fix a cyclic correspondence for each of the $N$ copies of an $n$-gon. Give each prototype corner its own variable. At each physical vertex sum the incident sectors to the angle of the region there, counting a through-going side as the constant $2$. Call a solution **dyadic** if every coordinate lies in $\mathbb Z[1/2]$. A formal solution need not be positive.

A convex corner contributes its actual value to the list of small angles. A reflex corner $\rho$ contributes the deficit $4-\rho$. Join two prototype positions whenever they form an ordinary interior two-tile junction with neither side continuing straight. This joins one convex and one reflex position of the same small angle. A component is **visible** if at least one occurrence belongs to any other kind of junction, including the boundary. Write $h$ for the number of remaining components.

### An obstruction to dyadic solutions

Let $a_i$ be the area fractions and $A=\mathbb Z[a_1,\ldots,a_N]$. Assume that

$$
S_d=\sum_i a_i^d \text{ is not nilpotent in } A/2A,
\qquad 1\le d\le\lfloor n/2\rfloor .
$$

For a nonorthogonal tile in an orthogonal region the junction equations then have no dyadic solution. The hypothesis holds for an odd number of congruent tiles. More generally, a unital map $A\to\mathbb F_2$ sends every $S_d$ to $1$.

**Proof.** Suppose a formal solution $\widetilde\theta$ has common denominator $D$, a power of two. Record a turn of size $\theta$ by its two coordinates

$$
(D\widetilde\theta,\theta-\widetilde\theta)
\in\mathbb Z/(4D)\times\mathbb R,\qquad R=(D,0).
$$

The first coordinate is read modulo $4D$. The actual direction is recovered by dividing it by $D$ and adding the second coordinate modulo $4$. The sector equations close around each vertex. Their sum over all vertices also preserves the prototype angle sum, since every position occurs $N$ times. Thus the turn records close around each tile and each orthogonal boundary component. Starting with a base ray, propagate labels across the subdivision, reversing a ray by adding $2R$. Consistency follows because the face boundaries generate the cycles.

For an oriented prototype side of label $u$, enter its terminal point with sign $+1$ and its initial point with sign $-1$ in each frame $u+jR$, $0\le j<4$. Use coordinates in that frame. Normalize the prototype area to the total area. A placement of scale $s_i=\sqrt{a_i}$ and orientation sign $\epsilon_i$ acts on labels by $u\mapsto b_i+\epsilon_i u$ and on frame coordinates by
$(x,y)\mapsto s_i(x,\epsilon_i y)+t_i(u)$. Reversing a reflected boundary contributes a further sign $\epsilon_i$. The sum of placed records is zero. Interior segments cancel after subdivision, while the four labels are the same set all the way around each orthogonal boundary component.

Only finitely many real label coordinates and their images matter. Preserve their addition and subtraction relations and their strict distinctions by a nearby rational solution of the finite rational linear system. Clear denominators and reduce modulo a sufficiently large power of two. The induced label permutations $P_i$ on a finite set of size $m$ generate a 2-group, since each cyclic coordinate admits only translations and sign changes. This replacement leaves the actual point coordinates unchanged.

Write $M_{pq}$ for the vector of signed moments of $x^py^q$ by label. The degree-zero moments vanish. If all lower degrees vanish, the translated terms disappear on expansion, giving

$$
\left(\sum_i\epsilon_i^{q+1}s_i^d P_i\right)M_{pq}=0,\qquad d=p+q.
$$

For $F(X)=\det(\sum_i X_iP_i)$, simultaneous triangularization of a finite 2-group in characteristic two gives $F(X)\equiv(\sum_i X_i)^m\bmod 2$. Indeed a 2-group acting on a nonzero binary vector space has a nonzero fixed vector by orbit counting, and one proceeds on the quotient. The product of $F$ over all independent sign changes of the variables is an integral polynomial in their squares. At $X_i=s_i^d$ it reduces to $S_d^{m2^{N-1}}$ modulo $2A$, hence is nonzero. Every required matrix is invertible.

For a given label, adjacent marked sides cancel at their common endpoint. Unless every side is marked, at most $\lfloor n/2\rfloor$ runs remain. Project onto a line separating all distinct endpoints. The vanishing moments and Newton's identities identify the multisets of positive and negative endpoints. At a nonorthogonal corner the two sets of four labels are disjoint, and simplicity prevents another vertex at the same point. This contradicts cancellation. $\square$

The weaker hypothesis $1/2\notin A$ alone gives the power sums of degrees $2^j$ by Frobenius. The argument above needs all the indicated degrees.

## 2. Cancellation and the four finite tests

Assume the frame is simple, orthogonal and hole-free. Pair every reflex frame corner with a different convex frame corner, combining their *entire* groups into a full turn. Four convex corners remain because the turning number is one. Retain the original sum-one equation of each borrowed group. A resulting pair $3+1$ can be removed with its value fixed.

Cancel equal convex values and reflex deficits in the prototype, with multiplicity. Let $q$ count the surviving convex values and $b$ the unmatched deficits. The same operation on occurrences after deleting ordinary two-tile junctions gives $N$ times the same signed inventory. At a junction containing a reflex angle, the other convex angles fill its deficit. Replace a matched convex occurrence by that list. The small angles strictly decrease at a genuine expansion and injective matching prevents reuse. This produces a forest of additive expressions with $N$ leaves of each surviving type.

There are four roots of value $1$, say $s$ roots of value $2$, $m$ of value $4$ and $Nb$ deficit roots. A through-going side is removed before counting. Comparing totals and minimum leaf counts gives

$$
s+2m=N(q-b-2)-2,\qquad Nq\ge4+2s+3m+2Nb.
$$

Thus $q-b\ge3$ and $N(6-q-b)\ge s+2$. Only $(3,0),(4,0),(5,0),(4,1)$ survive.

### How to obtain a finite classification without a denominator cutoff

Order the surviving values $0<x_1\le\cdots\le x_q<2$ and write $\mathbf1$ for the all-ones vector. If $b=0$, impose $\mathbf1\cdot x=2(q-2)$. Otherwise put $g=\mathbf1\cdot x-2$ and require $0<g<2$, $g\ne x_i$. A root has nonnegative integer leaf counts $a$ and equation $a\cdot x=t$ with $t=1,2,4$ or $g$. The deficit row can be written $(a-\mathbf1)\cdot x=-2$.

Equal small-angle expressions must keep their equalities. For an equality $u\cdot x=v\cdot x$ witnessed inside two roots, take a small positive amount of each root and exchange the two subexpressions. The new rows together preserve all column totals and their differences from the original rows recover the equality. Keep every original row at positive weight. This also retains the borrowed sum-one equations. A dyadic solution would now give one of the original system by back-substitution.

The following is the finite case analysis for these root equations. Its numerical output is given separately from the reduction.

1. Begin with the closed ordered box, intersected with the sum plane or the slab $2\le\mathbf1\cdot x\le4$. Its vertices have a string of zeros, at most one constant intermediate block and a string of twos. In the slab use the two end sections. Discard faces forced onto a forbidden equality.
2. For a current rational generating set, order points decreasingly in lexicographic order. The first point has positive first coordinate. For the actual rows the positively weighted sum of residuals vanishes identically, by equal column totals. If some residual is nonconstant on this node and nonzero somewhere, the earliest nonzero column of evaluations contains a negative entry. Enumerate rows whose first nonzero residual is negative and whose maximum is nonnegative. Already at the first point $p$, $a\cdot p\le4$ bounds every integer coefficient.
3. Intersect with each corresponding equality. Retain zero points and the zero crossings between opposite signs. This gives the whole section by convexity, and each cut lowers dimension.
4. Separately collect the possible rows vanishing identically at the node. Reject missing required root types or a common dyadic solution. For a vector $v$ with $\mathbf1\cdot v=0$ in the no-deficit case, if all remaining row normals have nonnegative dot product with $v$, remove the strictly positive ones by the weighted sum identity. Testing $v\in[-3,3]^q\cap\mathbb Z^q$ and common solutions in $\{0,1,2\}^q$ supplies sufficient rejection certificates. A failed search gives no rejection. Every remaining node must be checked to be a point.

| $(q,b)$ | Nodes after boundary tests | After the first identity tests | Removed by charges or a common integer solution | Remaining spectra |
| --- | ---: | ---: | ---: | ---: |
| $(3,0)$ | 70 | 13 | 0 | 13 |
| $(4,0)$ | 146 | 21 | 7 | 14 |
| $(5,0)$ | 522 | 20 | 12 | 8 |
| $(4,1)$ | 1540 | 73 | 73 | 0 |

The classification gives **35 necessary spectra** and no unmatched deficit. Their reduced denominators are $3,5,6,7,9,10,12$. The entries count angle systems. No assertion of geometric realization follows from these numbers.

### Rigidity after cancellation

Given the finite classification, the rank of the original real system is exactly $n-h$. Indeed, perturb in either direction along any kernel vector and **rebuild the forest at every value**. An accidental equality is free to split. Each visible value is a sum of leaves below $2$ from a fixed finite set, so is constant along the perturbation. A purely hidden component is an $N$-regular bipartite multigraph. Its convex and reflex classes have equal size. Increasing one class and decreasing the other gives exactly one independent parameter.

At most 19 small values can be visible in one tiling and at most 57 across the list. For denominator $12$ the two numerator lists are $(3,5,16)$ and $(11,12,15,16,18)$. The latter lies in the semigroup generated by the former, which misses $1,2,4,7$ among the integers from 1 through 23. All other denominators are at most ten. The union of the seven grids has 63 members, of which the semigroup tests exclude

$$
1/12,\quad 7/12,\quad 1/10,\quad 3/10,\quad 9/10,\quad 11/10.
$$

In the five-value case with $s=N-2$, one gets $m=N$ and equality in the minimum leaf count. The corner, straight and full roots have one, two and three leaves respectively. The two surviving spectra in this layer are $(2,3,4,4,5)/3$ and $(3,3,4,4,4)/3$.

## 3. Geometric refinements and their hypotheses

Here **total concavity** means $\sum_{\rho>2}(\rho-2)$ in right-angle units. The following refinements use additional direction and area arguments. The larger finite exclusions are summarized here to specify what is required beyond the forest calculation.

* Under $1/2\notin A$, in a hole-free orthogonal frame a nonrectangular tile has total concavity strictly greater than $50^\circ$. The reduction below $90^\circ$ uses separate closure and vanishing mixed areas for direction classes to rule out dyadic assignments. At the $50^\circ$ cutoff the effective angle list consists of the net numerators $U$ and pairs $2D-e,2D+e$ with $9\sum e\le5D$. The finite exclusion uses 293 such lists and 272,947 cyclic orders. Replacing hidden corners by straight angles in this accounting does not straighten the physical boundary.
* With the same ring hypothesis and finitely many axis-aligned holes, the real nullity is at most $\max(0,\lfloor(n-6)/2\rfloor)$. Through seven sides, the unique angles have odd denominators. For a hole-free frame and odd $N$, full rank extends through nine sides. The six-side classification leaves only an axis-aligned L. With exactly one reflex corner the angle is $270^\circ$ and $n\le8$. Through one hole the only possibilities with at most one reflex corner are a rectangle and an L.
* The remaining one-reflex heptagon would have cyclic angles $(15,8,7,6,4,1,9)/5$, at least three holes, $6\le N\le6b_{\rm holes}-10$ and scale ratio greater than $\cot(\pi/10)$. In a hole-free frame the heptagon bound is $90^\circ$. Equality leaves $(8,1,3,4,5,2,7)/3$ and is excluded if the frame is similar to a polygon with rational coordinates. The surviving two-reflex net lists before the geometric tests are $(1,1,4),(1,2,3)$ over $3$, $(1,4,5),(2,3,5)$ over $5$, $(1,4,9),(3,4,7)$ over $7$ and $(1,5,12),(3,4,11)$ over $9$.

**An elementary wall test.** On a straight frame side whose two endpoint angles are at most right angles, some whole tile side has both endpoint angles at most right angles. Otherwise its first small endpoint forces a large endpoint, which forces a small start on the next side because the available sector there is at most straight. This propagates to an impossible large final angle. An orthogonal outer boundary has at least four such walls, since the number of convex-convex walls exceeds the number of reflex-reflex walls by four.

**A limit of moment tests.** Set $r=3^{-1/3}$ and
$\mu=(\delta_0-\delta_1)*(\delta_0-\delta_r)*(\delta_0-\delta_{r^2})$.
The first three moments, starting at degree zero, vanish by finite differences. The third-degree moment is $-6r^3=-2$. Dilate the measure by $r$ and sum its translates by $0,1/3,2/3$. The last difference telescopes since $r^3=1/3$, recovering $\mu$ exactly. Thus finite endpoint relations can hold without giving any information about disjoint interiors.

### Some further restrictions on the local data

For an odd congruent tiling of a rectangle write $C$ for the matrix counting the occurrences of the prototype positions at each junction. The binary nullity $d_2$ obeys $n\ge2d_2+4$. Equality requires the sides to be pairable by equal lengths. With distinct lengths the stronger inequality is $n\ge3d_2+6$. These are parity restrictions on a different system from the real nullity above. A formal change of angles need not integrate to a deformation of a polygon.

For nonconvex tiles the visibility analysis under $1/2\notin A$ also forces at least one visible reflex position. A useful sufficient criterion for a rectangle in a finitely perforated orthogonal frame is the absence of both ordinary two-corner interior junctions and a single tile occupying a reflex frame corner. This criterion holds, for example, when the prototype has neither a pair of angles summing to $360^\circ$ nor an angle of $270^\circ$.

In the nonorthogonal eight-sided case with a dyadic assignment, the additional direction and mixed-area restrictions leave a candidate of the following form in complex coordinates,

$$
0,\ kv,\ a+kv,\ a-v,\ c-v,\ c,\ c+ih,\ ih,
\qquad 0<a<c,\quad h>0,\quad k=(c-a)/a,
$$

where $v$ is parallel to neither axis. The five axial segments project to a rectangle with a divided side, and the other three are parallel. For $a=1$, $c=h=2$, $v=(1+i)/4$ the polygon is simple and has area four. The successive nonaxial steps have coefficients $1,-2,1$ at projected positions $0,1,2$, so their total and first positional moment vanish. The example demonstrates the limitation of these low-order tests. No tiling follows from the normal form.

## 4. An explicit side bound

**Theorem.** Let a simple polygon in the unit square use the twelve directed multiples of $30^\circ$, at most $V$ distinct side lengths and no side shorter than $1/D$, with $D$ a positive integer. Then

$$
n\le(4D+1)^2(12V)^M,\qquad M=2D+\lfloor\sqrt{12D^2}\rfloor+1.
$$

**Proof.** Suppose the same sequence of $M$ actual edge vectors starts at two distinct vertices displaced by $t$, with $\|t\|<1/(2D)$. At corresponding internal corners let $u,w$ be incoming and outgoing unit vectors. Writing $t=\alpha u+\beta w$ gives $|\alpha|,|\beta|<1/D$ since $|\det(u,w)|\ge1/2$. If both coefficients are positive, the first outgoing and second incoming segments cross at $x+\beta w=x+t-\alpha u$. Both negative give the reverse crossing, and a zero gives a vertex in the interior of another edge. Hence the coefficients have opposite signs. Consequently $\det(t,u)$ and $\det(t,w)$ have the same strict sign.

All directions in the sequence therefore lie in an open semicircle. They span at most $150^\circ$, so their total projection on its bisector is at least $M\sin(15^\circ)/D>\sqrt2$. This exceeds the square diameter. Thus identical sequences have starting points separated by at least $1/(2D)$. Bin the square by coordinates $\lfloor4Dx\rfloor,\lfloor4Dy\rfloor$. A bin has smaller diameter, and there are at most $(12V)^M$ sequences. For $n<M$ the bound already holds. $\square$

**Extracting a length bound.** In a congruent square tiling merge equal actual lengths into $V$ variables. Write a sum of lengths equal to one on each wall. Along each maximal interior straight seam containing a T-junction, equate the sums of whole sides on its two banks, stopping where both banks end. Let $k$ count interior wall changes and $t$ count interior T-junctions. A seam with $s$ through points uses exactly $s+2$ sides, since each point starts one new side. The row norms in the sum norm are bounded by $s+2$ and $k_i+1$ on wall $i$. Hadamard's inequality bounds every nonzero square minor by $3^t2^k$. Full column rank thus gives $V\le t+4$ and $\ell_{\min}\ge2^{-k}3^{-t}$ by Cramer's rule. The length bound alone also holds if the shortest coordinate is determined, by setting free variables to zero in a basic solution.

**Why a scale hypothesis matters.** For an integer $q\ge2$, take bottom-aligned columns of width $1/q$ and heights $(j+1/2)/q$, $0\le j<q$. Opposite heights sum to one. The staircase and its half-turn about the square center tile the square with no interior T-junctions. The $2q+2$ sides have just four lengths and the shortest is $1/(2q)$. This leaves open whether each fixed odd tile count that admits a nonrectangular witness admits one with a computable side bound.

## 5. A common fixed point of the placements

**Proposition.** Normalize a congruent tiling of a square by taking the first tile as prototype, with the identity placement. If every placement fixes the same point $c$, then $N\in\{1,2,4,8\}$.

**Proof.** The square's points farthest from $c$ consist of one, two or four corners, by maximizing squared distance in each coordinate. Every image of the prototype's farthest set is contained in this corner set and the images cover it. With one corner there are at most two isometries fixing $c$ and sending a chosen farthest point to that corner. With two corners the same bound holds when the prototype contains both, since the two corners and $c$ are noncollinear. Otherwise each corner receives one or two copies through the same prototype point. Intersect with two sufficiently small disks centered at the corners. Each incident copy contributes the same positive area, and both quarter disks have equal area, so the two multiplicities agree. This gives two or four copies.

With four corners $c$ is the center, and every placement belongs to the order-eight symmetry group $G$ of the square. Summing the covering identity over $G$ gives $8=N\sum_{g\in G}\mathbf1_P(gx)$ almost everywhere in the square. Thus $N$ divides eight. The square itself, its diagonal halves, the four center triangles and their halves realize the four values. $\square$

In particular no odd nontrivial tiling has a finite group of placements, since a finite orbit has a fixed barycenter. A finite set of linear parts alone does not imply a finite group of motions.
