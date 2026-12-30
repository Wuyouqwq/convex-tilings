# How reflections change the area gap in a rectangle

**You Wu**

Suppose an odd number of similar convex tiles occupy part of a rectangle. We may fill the rest with rectangles of any sizes and orientations. How close can the target tiles come to having the same area?

Write $N$ for the number of targets and $R$ for the ratio of their largest area to their smallest. The targets have one common shape, which may be chosen but must not be a rectangle. We allow finite tilings with partial side contacts and T-junctions. Throughout, a tile is a compact convex set with interior, and distinct tiles have disjoint interiors. Fillers contribute to neither $N$ nor $R$.

**Theorem A.** For odd $N\ge3$,

$$
 R\ \ge\ \left(\frac{N^D+1}{N^D-1}\right)^{2/D},
 \qquad
 D=\begin{cases}
 2&\text{if all copies can be obtained by direct similarities},\\
 4&\text{if reflections are allowed}.
 \end{cases}
$$

Both exponents give the exact asymptotic order. Even with the outer frame fixed to be the unit square,

$$
 \inf(R-1)=
 \begin{cases}
 \Theta(N^{-2})&\text{for direct similarities},\\
 \Theta(N^{-4})&\text{with reflections}.
 \end{cases}
$$

The lower bounds allow any rectangular frame. In each upper bound a **single fixed prototile** works with just two sizes for every sufficiently large odd $N$. For direct similarities it is an isosceles right triangle. With reflections it is a cyclic quadrilateral made from two right triangles on a common diameter.

### When the sizes satisfy arithmetic conditions

A linear scale is a multiplier of lengths. The area scales as its square. Commensurability of two linear scales therefore means that their area ratio is a **rational square**. Merely asking that the two areas be rational gives a different answer.

**Theorem B.** Use exactly two commensurable linear scales, normalized to coprime positive integers. Write $N=2m+1$.

| Allowed placements | Sharp lower bound on $R$ | Scales attaining it |
|---|---|---|
| Direct similarities | $(1+1/m)^2$ | $m,m+1$ |
| Reflections allowed, $m\ge2$ | $(1+1/L)^2$, where $L=m^2-(m\bmod 2)$ | $L,L+1$ |

In the second row equality requires $m+1+(m\bmod 2)$ copies of the smaller size and $m-(m\bmod 2)$ of the larger. For $N=3$ the only list is $1,1,2$. In each row a right triangle suffices. The direct case also admits a complete criterion for the two multiplicities.

**Theorem C.** Suppose instead that the targets have two distinct rational areas. Let $r$ be the odd multiplicity and $t$ the linear scale in that class relative to the other. Allow reflections. Then

$$
 R-1\ge r^{-4}\ge(N-2)^{-4},\qquad
 R-1\ge r^{-2}\quad\text{if }t\notin\mathbb Q(\sqrt2).
$$

Infinitely many negative Pell solutions give two consecutive integer areas with $R-1=\Theta(N^{-4})$. In this construction the quadrilateral may vary, whereas the fixed quadrilateral in Theorem A works for all sufficiently large odd counts.

### Actual rotations and the two handedness classes

Choose one similarity from the prototile to each copy. The *phase* $a_i$ is the unit complex number multiplying the variable, or its conjugate, after removing the positive linear scale $s_i$. For each handedness class $H$ define

$$
 C_H(w)=
 \sum_{\substack{i,j\in H\\a_i\overline{a_j}=w}}s_i s_j
 -
 \sum_{\substack{i,j\in H\\a_i\overline{a_j}=-w}}s_i s_j
 \qquad(\lvert w\rvert=1).
$$

This signed table counts ordered pairs, including the diagonal.

**Theorem D.** For any number of targets, if all scale ratios belong to a common number field of odd degree over $\mathbb Q$, the direct and reflected classes have the same table at every $w$. This includes commensurable scales. Here the fillers may also include arbitrary convex pieces invariant under a quarter-turn. With only one handedness the total scale at each phase equals the total at its opposite. With both handedness classes present even congruent copies need not pair off within their classes. In one tiling by 50 triangles, twelve copies remain after every possible such pairing.

**Theorem E.** Fix a scalene right triangle and allow arbitrary positive linear scales. There is a tiling of some rectangle with unequal tables precisely for the following smaller acute angles.

| Pieces allowed | All exceptional angles |
|---|---|
| Similar copies of the triangle alone | $18^\circ,\ 22.5^\circ,\ 30^\circ,\ 36^\circ$ |
| Similar copies and rectangular fillers | $18^\circ,\ 22.5^\circ,\ 30^\circ,\ 36^\circ,\ 270^\circ/7$ |

For the extra angle two rectangular fillers suffice. The examples establish existence, with no claim of minimal counts except where proved.

### Proofs

| Section | Contents |
|---|---|
| [1. From corners to direction tables](01-directions.md) | The common geometric argument, the actual phase law and the passage to a sparse finite set of directions |
| [2. The two sharp orders](02-orders.md) | Quadratic and quartic identities, a Pell construction, and a fixed quadrilateral from a quartic unit |
| [3. Two scales or two areas](03-two-scales.md) | Exact bounds, equality multiplicities, and consecutive rational areas |
| [4. The exceptional angles of a right triangle](04-right-triangles.md) | A level assigned to each segment, a real conjugation and the four-angle restriction without fillers |
| [5. Five explicit tilings](05-constructions.md) | A binomial path construction and the completion of each frame |

For the separate problem in which the whole frame is tiled by the similar targets, see [How close can an odd tiling come to equal areas?](../Area-Gaps/README.md) The role of rectangular fillers is especially visible in the fourth-order construction.
