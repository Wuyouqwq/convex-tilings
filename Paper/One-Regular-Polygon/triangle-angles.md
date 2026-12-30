# Quadrilaterals. A finite enumeration of junction equations

[The equilateral triangle case](triangle-case.md) · [The cubic direction test](triangle-moments.md) · [Exact checker](../../Code/Triangle-Filler/check.py)

Assume there is one equilateral triangle of side one and an odd number $N$ of congruent convex quadrilaterals in a rectangle. There are no other pieces. By the [signed length lemma](triangle-case.md#2-signed-lengths-on-direction-classes) each axis class of the prototile has rational signed length with odd denominator, and the sum of these lengths is one modulo two. In particular a parallelogram is impossible. A nonrectangular quadrilateral with two consecutive right angles is also impossible. Cutting off a rectangle along the shorter of the two parallel arms leaves a right triangle. Doing this to each copy would give an odd number of congruent right triangles, the filler and extra rectangles, excluded by [the isosceles reduction](triangle-case.md#the-two-class-case-is-isosceles).

This page contains the finite part of the proof. No upper bound on the tile count or the number of incident angles is assumed. The computation enumerates possible systems of linear equations, then cyclic orders, without constructing tilings.

## 1. Why the search terminates

Use a full turn as unit. Sort the four genuine tile angles as $v=(v_1,v_2,v_3,v_4)$, distinguishing the four positions even in case of equality. Put $e=(1,1,1,1)$, so $e\cdot v=1$. At a junction contributing genuine angles, omit all straight sectors. Write $k$ for the vector of multiplicities of the four tile positions. If the remaining tile angles sum to $b/a$, the associated row is $p=ak/b$, with $p\cdot v=1$.

| Type of junction | Full turn | Half-turn | Frame corner |
| --- | --- | --- | --- |
| $a/b$, no genuine filler corner | $1$ | $2$ | $4$ |
| $a/b$, one filler corner | $6/5$ | $3$ | $12$ |
| Minimum tile count at the junction without a filler corner | $3$ | $2$ | $1$ |
| Minimum tile count at the junction with a filler corner | $2$ | $1$ | $1$ |

The weights $b/a$ sum to $N$, the sum of all tile angles. The weighted sum of the rows is $Ne$, since each tile position occurs $N$ times. In particular $e$ is in the relative interior of the convex hull of the rows actually used.

Start with the equation for $e$ and maintain the row space of the augmented equations $p\cdot v=1$. Intersect each system with the closed region

$$
 0\le v_1\le v_2\le v_3\le v_4\le1/2.
$$

If nonempty, take the arithmetic mean $z$ of all vertices of this compact polytope. They are found by making enough of the five bounding inequalities tight to give rank four. If $z_1=0$ or $z_4=1/2$, every point of this polytope has the same defect. Discard the system.

Suppose the current space is contained in the augmented row space of a tiling but has smaller rank. Every actual row already in the space has $p\cdot z=1$. Among the actual independent new rows at least one has $p\cdot z\le1$, by the positive weighted mean. Enumerate all rows satisfying this last inequality, including equality. Each multiplicity is bounded by $b/(az_i)$ since $z_i>0$. A candidate with value strictly below one at every vertex cannot be attained and may be skipped. Adjoin every consistent independent row in turn, deduplicating row spaces. The rank can increase at most three times.

### Testing a possible terminal space

At every rank we also test whether the present space could be the full one. Collect all the rows in the table whose augmented equation belongs to the space. They have value one at $z$, so they occur in the finite list just computed. There must be at least one frame corner without a filler corner and at least one junction with a genuine filler corner. These are necessary because the triangle has three vertices and the rectangle four.

For a space of rank $s$, the vectors $p-e$ for the actual rows must span a space of dimension $s-1$ and contain zero in the relative interior of their convex hull. Indeed all $p$ have scalar product one with $z$ and the augmented row rank is the dimension of their affine span plus one. Adding other possible rows in the same space preserves this relative interior property. Drop the fourth coordinate, which gives an injective projection on $z^\perp$ since $z_4>0$. Positive rescaling of individual differences does not affect the test, so the checker uses the three coordinates $ak_j-b$.

In dimension one test for both signs. In dimension two take a normal to the span and cross it with each nonzero vector to obtain the normals to all possible supporting lines through zero. In dimension three take the cross product of every independent pair. For every tested normal the scalar products must include both signs. This suffices because a full-dimensional finitely generated cone contained in a proper half-space has a supporting facet through zero, containing enough independent generators to span that facet. The lower-dimensional cases are rejected if the required rank is missing.

The [Python checker](../../Code/Triangle-Filler/check.py) represents equations by primitive integer rows in echelon form, with pivot signs positive and all other entries in pivot columns zero. Its only nonintegral calculations use rational numbers. Running it with Python 3.9 or newer requires no external packages. From the repository root use

~~~sh
python Code/Triangle-Filler/check.py --list
~~~

The search visits **32,658** row spaces. The terminal test retains **18** of rank three and **122** of rank four. No lower rank remains. The optional list displays all the rank-three systems, including the right-hand column, and all orders entering the cubic or individual tests below.

## 2. The eighteen systems of rank three

Choose a formal solution on the affine line with no rational affine relations beyond the forced ones. One can take an irrational parameter in a rational parametrization. Corresponding lengths stay unchanged by the [formal angle argument](triangle-case.md#2-signed-lengths-on-direction-classes). We use formal coefficients to constrain junction multiplicities and signed lengths, and the actual angles for geometric comparisons. Degrees are used in the following table.

| Fixed positions | Number of systems | Sum of the two variable angles when applicable |
| --- | ---: | ---: |
| $30$ only | 4 | |
| $30,30$ | 1 | $300$ |
| $10,50$ | 1 | $300$ |
| $15,45$ | 1 | $300$ |
| $45/2,75/2$ | 1 | $300$ |
| $30,150$ | 4 | $180$ |
| $90,150$ | 2 | $120$ |
| $90,120$ | 3 | $150$ |
| $120,150$ | 1 | $90$ |

### Just one fixed position

The three variable positions have sum $330^\circ$. Their nonzero parameter coefficients have sum zero, with two of one sign, say those of $b,c$, and the opposite sign for $d$. A junction using any variable position must use $d$ and at least one of $b,c$. Any two distinct variable positions sum to more than $150^\circ$, since the third angle is less than $180^\circ$. In particular a frame corner without a filler corner consists of three $30^\circ$ angles. A junction of size at most $180^\circ$ cannot use all three variable positions. If it uses any it must use $d$ and at least two copies of one other position, since the magnitude of the coefficient of $d$ exceeds each of the other two.

For clarity, a variable angle must occur somewhere on the frame. If no variable angle occurred there, a wall without a filler side would require a tile side with both ends at the sole fixed position. At a boundary junction using variables, rename $b,c$ so that $2b+d\le180^\circ$. There is no $c$ there. Since $c$ and $d$ have equal total multiplicities, another junction has more $c$ than $d$. It must contain a $d$ to cancel the parameter coefficient, so $2c+d\le360^\circ$. Adding contradicts $b+c+d=330^\circ$. This argument only needs the existence of a variable boundary angle.

### Two variable positions

At every junction the variable angles occur equally often, since their parameter coefficients are nonzero and opposite. Write $t$ for their sum in degrees.

**$t=300$.** Each pair requires its own full-turn meeting. These consume $360N$ degrees out of a total $360N+180$ including the filler, leaving too little for the four frame corners.

**$t=180$.** The fixed positions are $30,150$. If they are opposite, the actual quadrilateral is cyclic. Its four formal axis classes are distinct. Indeed the steps across either fixed angle change class, and any separation involving a single variable angle and fixed angles has an irrational turn. All four lengths are therefore rational by the signed length lemma. The frame dimensions $W,H$ are rational as well. The square of the area of a cyclic quadrilateral with rational sides is rational, by Brahmagupta's formula. Here the area is $(WH-\sqrt3/4)/N$, whose square is irrational.

If the fixed positions are adjacent, the sides preceding and following them are parallel, traversed oppositely. The formal classes give a rational difference of these two base lengths and rational lengths for the two other sides, each in its own class. A zero difference gives a parallelogram. Otherwise translating the two legs to a common start forms a triangle whose third side is the absolute base difference. Its angle against that side is $30^\circ$ or $150^\circ$, so the cosine rule would give a rational value for $\cos30^\circ$.

**$t=120$ or $150$.** All four frame corners are single right angles. For $t=120$ the other fixed angle is $150$. It cannot occur on an open wall because the missing $30$ is unavailable. From either end of each wall the side starting at the right angle must therefore end at a variable position, since there is only one right position. Its pair requires a filler corner to complete the straight angle. Four different walls cannot each use a filler corner away from the frame corners. For $t=150$ the other fixed angle is $120$. No variable pair can complete a straight angle, yet at least one of the two neighbors of the right position is variable.

**$t=90$.** The fixed angles are $120,150$. Each frame corner consists of one variable pair. The two variable positions are adjacent, since otherwise every tile side would have an obtuse end, impossible on a wall with no filler side. Name them $b,c$ so that $b$ neighbors $150$ and $c$ neighbors $120$.

At a frame corner the arm from $b$ toward $150$ must point inward, since the deficit $30$ at its far end could not be filled on a wall. If the arm from $c$ toward $120$ is on a wall, it requires a filler corner at its far end. Otherwise the two arms start together toward the interior. The $150$ end cannot come first, and if the $120$ end comes first the straight sector again requires a filler corner. Each such use of the filler is distinct. A half-turn can hold only one $120$ angle, and that position has only one arm toward $c$. Thus at least one frame corner has equal arms, of length $u$ by congruence.

In the formal order the side $bc$ and the arm from $b$ to $150$ have singleton classes. The other two sides share a class, as the turn at $120$ is $60$ degrees. Hence $|bc|,u$ are rational and the remaining length $s$ between $120,150$ is rational too. The three successive vectors from $b$ to $c$ along the other chain turn through $30^\circ$ and $60^\circ$, so

$$
 |bc|^2=s^2+(1+\sqrt3)su+2u^2 ,
$$

which contradicts rationality.

## 3. The fixed systems

Each rank-four system gives a unique sorted angle vector. Let $d$ be its least common denominator in full turns and write $v_i=k_i/d$. All 122 retained vectors have $12\mid d$, checked before any cyclic-order filter. For every distinct cyclic order up to reversal use incoming edge $i$ at angle $k_i$ and outgoing edge $i+1$, with indices cyclic. The direction indices are given by

$$
 r_0=0,\qquad r_{i+1}=r_i+d/2-k_i\pmod d .
$$

Thus the actual directions, after rotation, are $\zeta_d^{r_i}$ with $\zeta_d=e^{2\pi i/d}$. All directions in the tiling are on this grid relative to the frame by propagation across positive contacts.

There are 348 cyclic orders before the following tests.

**Split corners.** At each junction let $j$ be the number of genuine angles, including a genuine filler corner if present, and $m$ their sum in right angles after deleting straight sectors. Over the tiling $\sum(j-m)=1$, since a quadrilateral contributes zero and the filler contributes one. The only negative terms are $-1$ at full turns of three angles. If no target angle is right, all frame corners are split. If in addition there is no full triple of tile angles alone, there are at most three negative terms, using filler corners. Equality forces exactly two angles at each frame corner and all three filler corners at full turns. In particular a two-angle frame corner without the filler must be available. This test removes 57 orders.

**Consecutive right angles.** Three further orders have adjacent right angles and have already been excluded by cutting off rectangles.

**A wall free of the triangle.** At least one wall has relative interior disjoint from the triangle. Each contact in a wall interior uses a triangle vertex there, unless a whole side of the triangle fills the entire wall. In the latter case two vertices are already at the ends of that wall and only one vertex remains to meet other open walls. This proves the assertion.

The free wall is a sequence of whole tile sides. Its first and last end angles $x$ have $d/4-x$ expressible as a nonnegative integer combination of the $k_i$, in units $1/d$. Indeed if a triangle corner is also at the frame corner, the tile angles there sum to $30^\circ$ and two copies of that sum replace the filler angle. For consecutive wall ends $x,y$ we need $d/2-x-y$ in the same semigroup. Compute all its elements up to $d/2$ by addition. Begin with both orders of every adjacent pair of vertex positions whose first end passes the corner test. Record the possible far ends. Keep adjoining another pair whenever the junction test passes, stopping when no new far end occurs. Some reachable far end must pass the final corner test. This removes 160 orders.

**Axis classes.** Write $d=2^a m$ with $m$ odd. Two direction indices are in the same axis class precisely when they agree modulo $2^{a-1}$. The representatives $1,\zeta_{2^a},\ldots,\zeta_{2^a}^{2^{a-1}-1}$ are independent over $\mathbb Q(\mu_m)$, by the degree ratio $\varphi(d)/\varphi(m)=2^{a-1}$. If the four classes are distinct, all lengths are rational and vector closure contradicts this independence. A single class cannot generate both frame directions, since all filler directions are in one class too and classes propagate along seams.

Suppose the distribution is $2+1+1$. Rotate the repeated class so its two vectors are signed lengths times $\tau,\bar\tau$ with $\tau\in\mu_m$. This uses the unique square root in an odd-order cyclic group. Its real projection is $p\operatorname{Re}\tau$ with $p$ rational. The two singleton lengths are rational. Their real projections use only the respective nonidentity classes and their inverses, so independence forces $p=0$. The two singleton projections cannot both vanish since the directions would then be parallel. For cancellation the singleton classes must be inverse, and comparison of the coefficients in one of these two classes gives equal lengths since the remaining factors have modulus one. This makes the total signed sum zero modulo two, a contradiction.

The class test removes 78 orders. Exactly 50 remain, distributed as follows.

| Test or case | Number |
| --- | ---: |
| Three sides in a class, cubic direction obstruction | 13 |
| Three sides in a class, rational wall obstruction | 10 |
| Two consecutive pairs, cubic direction obstruction | 11 |
| Two consecutive pairs, rational wall obstruction | 8 |
| Individual orders with $d=12$ or $24$ | 8 |

[The next part](triangle-moments.md) proves the tests for the first 42 orders. The [eight remaining orders](triangle-small.md) are handled individually.
