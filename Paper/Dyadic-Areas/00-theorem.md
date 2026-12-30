# A sharp dyadic bound for similar convex tilings of a nonrectangular parallelogram

[Contents](README.md) · [Angle reduction](01-angle-reduction.md) · [Polynomial consequence](06-degree.md)

## The theorem

Let a nonrectangular parallelogram of positive area be tiled by $N$ mutually similar compact convex sets with nonempty, pairwise disjoint interiors. Assume that the common prototile is not a parallelogram. Reflections, partial edge contacts, T-junctions and multiple vertices are allowed. For a dissection with a convention assigning boundary points to particular pieces, take the closures of the pieces.

Write $p_i$ for the area of tile $i$ divided by the area of the frame. For **every** additive valuation $\nu$ of $\mathbb Q(p_1,\ldots,p_N)$ above $2$, normalized by $\nu(2)=1$, we have

$$
\boxed{\qquad \min_i\nu(p_i)\le -1,\qquad
\Delta:=-\min_i\nu(p_i)\ge 1.\qquad}
$$

The value group may be an arbitrary totally ordered abelian group. We use $\nu(2)$ as the unit and pass to the divisible hull when needed. There is no parity assumption, no restriction on the side ratio of the frame and no algebraicity assumption on the tiles.

* For rational area fractions, at least one reduced denominator is even.
* For equal areas, $\Delta=\nu_2(N)$, so $N$ must be even.
* The bound is attained for every $N\ge 2$. Bisect the parallelogram with vertices $(0,0),(1,0),(0,2),(-1,2)$ along the vertical diagonal. Keep one half intact. In the other half repeatedly split one triangle by the altitude to its hypotenuse. Each split replaces a right triangle by similar triangles in the area ratio $1:4$. The original share $1/2$ persists and every other share has the form $4^a/(2\cdot5^b)$.
* The exclusion of parallelogram tiles is essential. Equal parallel strips in odd number have $\Delta=0$.

**Uniform consequence.** For each fixed $N\ge 2$ there is a single polynomial in $N$ variables with integer coefficients that takes the value $1/2$ on every ordered list of area fractions in the theorem. For the target $2^{-n}$ the least total degree is $n+O_N(1)$. See [the degree theorem](06-degree.md). For the real ratio of extreme areas see [Area gaps](../Area-Gaps/00-theorem.md).

## Proof

Suppose $\Delta<1$. If the similarity factors are $u_i$, the link between geometry and arithmetic is

$$
p_i=\frac{u_i^2}{\sum_j u_j^2}.
$$

1. [Reduction to three cyclic angle sequences](01-angle-reduction.md). A finite tiling first reduces the problem to polygons with three to five sides. Angle relations give labels to rays and assign each side length of a prototile to a projection position. The valuation hypothesis rules out a nonzero remainder supported on at most three positions. Up to reversal and cyclic shifts, the surviving angle sequences in units of $\pi/8$ are $1465$, $2374$ and $24756$.
2. [The pentagon](02-pentagons.md). Choose a minimal contact along the boundary and compare endpoints along successive tile edges. This excludes $24756$ in every parallelogram, without a valuation hypothesis.
3. [The two quadrilaterals](03-quadrilaterals.md). A signed parameter $h$ puts the two direction equations into the same strict dyadic interval. Applying linear functionals to the scales and counting changes along interior seams forces algebraicity and bounds every real image of $h$. Sums and differences supply restrictions at odd primes.
4. [The acute case, $1465$](04-acute.md). At the least real root, degree-one constraints restrict individual objects and degree-two constraints join them into a graph. Counting forces at least six paths with two endpoints. Neither possible endpoint type can reach the first admissible internal double mark. The [local checks](07-acute-checks.md) supply the finite exclusions.
5. [The seven case, $2374$](05-seven.md). Five marked positions work for all real values of the parameter. Counting forces at least one length relation that is not an identity. The [finite checks](08-seven-checks.md) exclude every possible relative minimal polynomial arising from such a relation.

All three cases lead to contradictions. This proves the bound. The last two cases exclude tilings satisfying $\Delta<1$. Whether the two quadrilateral shapes can tile at other values of $\Delta$ is a separate geometric question. $\square$

The proof in Chapters 1–5 uses exact finite computations. A [second proof](Hand/README.md) carries out the reductions and local exclusions by hand. The chapters specify the possible configurations and prove that the lists cover every case needed. The [programs](../../Code/Dyadic-Areas/README.md) generate the finite lists and check the arithmetic directly.

## Extending a valuation

**Lemma.** Let $(R,\mathfrak m)$ be a local subring of a field $L$. There exists a valuation ring of $L$ dominating $R$, meaning that it contains $R$ and its maximal ideal contracts to $\mathfrak m$.

**Proof.** Order the local subrings of $L$ dominating $R$ by domination. Unions of chains are upper bounds. Choose a maximal member $(A,\mathfrak n)$. For $0\ne z\in L\setminus A$ we have $\mathfrak n A[z]=A[z]$, since otherwise localization at a maximal ideal containing this ideal would strictly enlarge $A$. Write

$$
1=\sum_{j=0}^s b_jz^j,\qquad b_j\in\mathfrak n.
$$

Multiplication by $z^{-s}$ and division by the unit $1-b_0$ give a monic equation for $z^{-1}$. Hence $B=A[z^{-1}]$ is a finite $A$-module and $\mathfrak n B\ne B$. Indeed, equality would yield $v=Mv$ for a column of generators $v$ and a matrix $M$ with entries in $\mathfrak n$, whereas $\det(I-M)$ is a unit. Localizing $B$ as before and using maximality gives $z^{-1}\in A$. Thus $A$ is a valuation ring. $\square$

If $R$ is already a valuation ring of a subfield $K$, then $A\cap K=R$, since the inverse of every element of $K\setminus R$ lies in $\mathfrak m$. We may therefore extend the original valuation to a field containing all lengths and the required algebraic elements, preserving its order and normalization. For a conjugate image one can first transport the valuation along the field isomorphism and then extend it in the same way.
