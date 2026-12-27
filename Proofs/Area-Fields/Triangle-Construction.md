# From an area list to an actual tiling

Given $b_1,\ldots,b_N>0$, the targets must have areas $\lambda b_i$ for **one freely chosen** $\lambda>0$. We may use finitely many rectangular fillers, at arbitrary scales and orientations, and the final frame is a square. The targets must be mutually similar right triangles. Reflections are allowed. Write $L_i=\sqrt{b_i}$ and $\mu_m=\{u\in\mathbb C:u^m=1\}$.

## Two tests

1. **Fixed isosceles shape.** There is a realization by right isosceles triangles if and only if
   $$
   \sum_i u_i L_i=0\qquad (u_i\in\mu_8).
   $$
2. **A freely chosen right triangle.** A sufficient condition is a partition $I\sqcup J$ and fourth roots of unity with
   $$
   \left|\sum_{i\in I}u_i L_i\right|
   =\left|\sum_{i\in J}u_i L_i\right|,\qquad u_i\in\mu_4 .
   $$

An empty group is allowed. Both constructions require at most two pairs of perpendicular axes for the fillers. Neither test fixes the fraction of the square occupied by all the targets.

For example, $1:1:2$ passes the first test by $1+\mathrm i-\sqrt2 e^{\pi\mathrm i/4}=0$. For $1:4:5$ the second test uses $U=1+2\mathrm i$ and $V=-\sqrt5$. The resulting triangles have legs in the ratio $1:2$.

## Necessity for the isosceles shape

Orient the frame along the coordinate axes. All directed edges have directions in $\mu_8$. This propagates from the frame along positive-length contacts, and a path missing all vertices shows that these contacts connect the tiling.

For a counterclockwise polygonal boundary, sum $\ell u^3$ over its edges of length $\ell$ and unit direction $u$. The sum is additive under subdivision and changes sign on reversing a segment. Rectangles contribute zero. With $\omega=e^{\pi\mathrm i/4}$ the triangle with directed sides $1,\sqrt2\,\omega^3,-\mathrm i$ contributes

$$
1+\sqrt2\,\omega^9+(-\mathrm i)^3=2+2\mathrm i.
$$

Every reflected copy can also be obtained by a direct similarity, by symmetry of the triangle. Each target contribution is therefore the same nonzero constant times $L_i$ times an eighth root of unity. Internal segments cancel, giving the first test.

## One construction for both tests

We first produce two sums $U,V$ of terms $L_i$ times fourth roots, using every index once, and numbers $\sigma,\gamma>0$ satisfying

$$
\sigma^2+\gamma^2=1,\qquad U+(\sigma+\mathrm i\gamma)V=0. \tag{1}
$$

For the first test split $\mu_8$ into $\mu_4$ and $\omega\mu_4$, extracting $\omega$ from the second group. This gives $\sigma=\gamma=1/\sqrt2$. For the second test take the two given sums. If both vanish, take the same equal legs. If $-U/V\in\mu_4$, multiply the second sum by this root and combine the two into a single zero sum, with the other group empty. Otherwise multiply one whole group by a fourth root so that $-U/V$ lies in the open first quadrant and take its real and imaginary parts.

Each target will have hypotenuse $L_i$ and legs $\sigma L_i,\gamma L_i$. Its area is $\sigma\gamma b_i/2$. Sum the lengths in each phase separately, writing

$$
U=p-r+\mathrm i(q-s),\qquad V=a-c+\mathrm i(d-b).
$$

All eight letters are nonnegative **group totals**. In particular $a,b,c,d$ correspond to $1,-\mathrm i,-1,\mathrm i$ in $V$. Resolve (1) into its two coordinates,

$$
W=\sigma a+\gamma b+p=\sigma c+\gamma d+r,\qquad
H=\gamma a+\sigma d+q=\gamma c+\sigma b+s . \tag{2}
$$

If one dimension vanishes then the four corner groups vanish, and two opposite groups have equal totals. Place their hypotenuses successively on opposite sides of the same segment with the leg directions specified below. This also handles a degenerate dimension after the exchange in the next step.

### Separating the corners

In the local rectangle $[0,W]\times[0,H]$ place the following rectangles flush with their corners, omitting zero groups.

| Corner | Width | Height |
|---|---:|---:|
| Upper right | $\sigma a$ | $\gamma a$ |
| Upper left | $\gamma b$ | $\sigma b$ |
| Lower left | $\sigma c$ | $\gamma c$ |
| Lower right | $\gamma d$ | $\sigma d$ |

Adjacent corners are separated by (2). Write $A=a+c$, $B=b+d$. Opposite corners can overlap in their interiors only in one of the two cases

$$
(W<\sigma A,\ H<\gamma A)
\quad\text{or}\quad
(W<\gamma B,\ H<\sigma B).
$$

If this happens, exchange the groups once as follows, keeping each group intact,

$$
(a',b',c',d')=(p,s,r,q),\quad
(p',q',r',s')=(b,a,d,c),\quad
(\sigma',\gamma')=(\gamma,\sigma).
$$

The legs have only exchanged roles. Substitution in (2) gives

$$
\begin{aligned}
W'&=\gamma W+\sigma H-\sigma\gamma A,&
H'&=\sigma W+\gamma H-\sigma\gamma B,\\
A'&=2W-\sigma A-\gamma B,&
B'&=2H-\gamma A-\sigma B.
\end{aligned}
$$

In the first case both pairs now separate vertically, since

$$
\begin{aligned}
H'-\sigma A'&=\gamma H+\sigma(\sigma A-W)>0,\\
H'-\gamma B'&=\sigma W+\gamma(\gamma A-H)>0.
\end{aligned}
$$

In the second case both separate horizontally, since

$$
\begin{aligned}
W'-\gamma A'&=\sigma H+\gamma(\gamma B-W)>0,\\
W'-\sigma B'&=\gamma W+\sigma(\sigma B-H)>0.
\end{aligned}
$$

Use the successful dimensions, dropping the primes.

### Placing the individual triangles

Cut each corner rectangle along the diagonal missing the original frame corner. Leave the outer half empty. In the inner half subdivide the diagonal into lengths $L_i$ from that group. On each segment place the triangle having it as hypotenuse, with legs parallel to the local axes and apex toward the interior of the large rectangle. These triangles are contained in the inner half and have disjoint open horizontal projections. Fill the remaining staircase there with local rectangles. The region of the large rectangle outside all four corner rectangles also splits into local rectangles by the grid through their sides.

The exposed corner diagonals are parallel to one of

$$
g=(\gamma,\sigma),\qquad g^\perp=(-\sigma,\gamma).
$$

The remaining top, right, bottom and left intervals have lengths $p,q,r,s$, respectively. Subdivide them into their prescribed lengths $L_i$. On each such segment place an **outward** triangle with that hypotenuse and legs parallel to $g,g^\perp$. The projections of a horizontal or vertical unit segment on these axes have absolute lengths $\sigma,\gamma$ in some order. The two orders of taking the projections give the two possible sides of the hypotenuse.

The foot of the altitude lies inside its own segment. Thus triangles on the same side have disjoint open projections, and triangles on different sides occupy disjoint exterior strips. The same projection argument applies to the zero-dimension case.

Only edges parallel to $g,g^\perp$ are now exposed. Rotate those directions to the coordinate axes and enclose the assembly in a square. Draw the grid through the endpoints of all exposed segments. Each open cell is wholly occupied or wholly free. Fill the free cells by their closures, then scale the entire square to unit side if desired. This argument allows holes and point contacts. It proves both sufficiency statements. $\square$

[Index](README.md)
