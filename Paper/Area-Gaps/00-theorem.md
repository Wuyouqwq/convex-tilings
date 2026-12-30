# Area gaps in odd tilings by similar convex sets

[Contents](README.md) · [Next — Boundary identities](01-boundary.md)

The later chapters distinguish [fixed shapes and varying frames](refinements.md). For isosceles right triangles in a rectangle, the [sharp inequality and equality counts](pell.md) lead to the Pell equation. The [two-size problem](two-sizes.md) instead prescribes a ratio and asks which multiplicities are possible.

## 1. The problem and the results

Let $P$ be a nondegenerate parallelogram, including the case of a rectangle. A tiling is a finite cover of $P$ by compact convex sets with nonempty, pairwise disjoint interiors. All tiles are similar to one prototile $T$. We allow reflections, T-junctions and contacts along proper subsegments of edges. There are no holes or supplementary tiles. Write $s_i>0$ for the linear factors and put

$$
p_i=\frac{s_i^2}{\sum_j s_j^2},\qquad
R=\frac{\max_i p_i}{\min_i p_i},\qquad t=\sqrt R.
$$

The case of a parallelogram prototile must be set aside. Its sides are parallel to those of the frame. Indeed an outermost tile edge in any other direction would have a tile on its outer side sharing a positive interval and having a still farther parallel edge. Equal strips show that every number of pieces can occur with $R=1$ in this class.

**Theorem 1 (half in the area ring).** If $T$ is not a parallelogram, then for every $N$,

$$
\frac12\in\mathbb Z[p_1,\ldots,p_N].
$$

In particular an equal-area tiling has even cardinality. For similar tiles, equal area means congruence. The polynomial assertion concerns all scales. It places no requirement on the existence of a collection of whole tiles of area $|P|/2$.

**Theorem 2 (uniform gap).** Under the same exclusion, if $N=2m+1\ge3$, then

$$
\boxed{R-1\ge\frac{1}{m^2}=\frac4{(N-1)^2}.}
$$

Equality holds precisely for a tiling by three isosceles right triangles with shares $1/2,1/4,1/4$ in some order. The constant $4$ is therefore best for this inequality on the full range of odd $N$. Along any sequence with $N\to\infty$, even with varying frames and shapes, $\liminf N^2(R-1)\ge4$. Whether this asymptotic bound is attained is a separate question.

**Theorem 3 (two sizes suffice to defeat an inverse-linear bound).** Fix $1\le\Lambda<\infty$ and $0<\kappa<1/13$. There are sequences with odd $N\to\infty$, one in rectangles and one in nonrectangular parallelograms, with

$$
R-1\ll_\kappa\frac1{N(\log N)^\kappa}.
$$

Each tiling uses similar right triangles of exactly two areas, with exactly two unordered pairs of perpendicular leg directions. The long-to-short leg ratio tends to $\Lambda$. If $L,F$ are the diameter and area of the frame and $d_*$ is the largest tile diameter, the same sequences satisfy

$$
(R-1)\frac{L^2}{d_*^2}\to1,\qquad
\frac{L^2}{F}N(R-1)\to2(\Lambda+\Lambda^{-1}).
$$

These are sharp limits for the two scales specified in [Part 9](08-diameter.md). The frames become thin. Both the triangle and the frame may vary. The two sequences can have different counts. The theorem gives subsequences and leaves open the optimal order in the general problem. The logarithmic estimate alone also holds with the leg ratio tending to infinity.

### Why the two obstructions have different sizes

Suppose some whole tiles make half the frame area. The smaller of the two groups has $r\le m$ members. Taking the ratio of the two group means gives

$$
R\ge\frac{N-r}{r}\ge\frac{m+1}{m}.
$$

Equality requires $r=m$ and constant area within each group, which also suffices. In contrast, the boundary argument in [Part 2](01-boundary.md) often gives equality of two *sums of squares of signed length sums*. A unit defect between squared norms can be repaired with a relative change of order $m^{-2}$. The distinction matters even for tilings with only two areas, by Theorem 3.

### A construction for every odd count

Let $u=\lfloor\sqrt m\rfloor$ and $b=m-u^2$. Use a right triangle with legs $u,1$. In $[0,m]\times[0,u]$ separate the left rectangle of width $u^2$ along $x+uy=u^2$.

1. Divide one half into the usual triangular grid of order $u$. Dividing each side into $u$ equal intervals and drawing parallels gives $u^2$ unit-scale copies.
2. In the other half drop the altitude to the hypotenuse. The two children have scales $u^2/\sqrt{u^2+1}$ and $u/\sqrt{u^2+1}$. Grid the larger to order $u$ and retain the smaller. The $u^2+1$ copies all have scale $u/\sqrt{u^2+1}$.
3. Bisect each remaining unit-width vertical strip diagonally, adding $2b$ unit-scale copies.

The count is $2m+1$. A translation by $(m,0)$ of the lower left half, with its subdivision intact, gives the same list in the oblique frame

$$
0\le y\le u,\qquad u^2\le x+uy\le u^2+m.
$$

Each half of the left rectangle, with one triangle from each extra strip, accounts for half the total. Thus in both frame classes

$$
R-1=\frac1{\lfloor\sqrt m\rfloor^2}=\frac1m+O(m^{-3/2}).
$$

When $m$ is a square this realizes the lower bound for a half-area subset. For $m=1$ it realizes equality in Theorem 2.

### A fixed triangle and a fixed frame

For legs $a,b$ integral and $D=a^2+b^2$, put two copies together by half-turn about the midpoint of the hypotenuse or of a leg. This gives, respectively, a rectangle or an oblique parallelogram. In one half use a grid of order $p$. In the other half take the altitude and grid the children to orders $aq,bq$, respectively. The two scales are $1/p$ and $1/(q\sqrt D)$ and the counts are $p^2,Dq^2$. When $|p^2-Dq^2|=1$, the half-area bound is attained. For example, taking $a=2,b=1$ and $p+q\sqrt5=(2+\sqrt5)^j$ gives $N=9,161,2889,\ldots$ in either fixed frame.

### Proof organization

[Boundary identities](01-boundary.md) and [the angular reduction](02-angles.md) prove Theorem 1 for all counts. They prove the bound in Theorem 2 except for short lists handled in [Parts 4](03-triangles.md), [5](04-eight-directions.md), [6](05-sixteen-directions.md) and [7](06-pentagons.md). [Part 8](07-equality.md) identifies equality. The proof of Theorem 3 in [Parts 9](08-diameter.md), [10](09-staircases.md) and [11](10-parameters.md) is independent of the lower bound.

The stronger valuation statement for nonrectangular frames is treated in [Dyadic Areas](../Dyadic-Areas/00-theorem.md). We use elementary angular and geometric lemmas common to both arguments. No valuation bound is used to infer a real area gap.
