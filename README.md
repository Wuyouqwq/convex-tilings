# Convex Tilings

**Wuyouqwq** · [Papers](Paper/README.md) · [Proofs by topic](Proofs/README.md) · [Exact computations](Code/Dyadic-Areas/README.md) · [BibTeX](citation.bib) · [中文](README.zh-CN.md)

Can a rectangle be cut into an odd number of congruent convex pieces of any shape other than a rectangle? What changes if the pieces are allowed to have different sizes?

![Five congruent strips, three isosceles right triangles in a square, and three similar right triangles in a nonrectangular parallelogram.](Figures/three-tilings.svg)

*The three examples show five congruent strips, equality in the real area bound and equality in the dyadic bound, respectively.*

## I. Odd congruent tilings of a rectangle

**Every dissection of a rectangle into an odd number of congruent convex pieces consists of rectangles parallel to the frame.** Reflections, partial edge contacts and T-junctions are allowed.

The [short proof](Paper/Odd-Congruent-Tilings/odd-rigidity.md) uses direction labels and opposite edge lengths. The [full paper](Paper/Odd-Congruent-Tilings/README.md) also determines the continuous families of prototiles for a square at each fixed tile count. If the frame can vary, every convex shape that tiles some rectangle by congruent copies can do so with exactly twelve copies. Twelve is the least universal count.

[Background and references](Paper/Odd-Congruent-Tilings/references.md) · [Prototile spaces](Proofs/Prototile-Spaces/README.md) · [Tiling spectra](Proofs/Tiling-Spectra/README.md)

## II. How close can an odd tiling come to equal areas?

Let $N$ similar convex pieces tile a parallelogram, possibly a rectangle. Exclude parallelogram tiles. Write $p_i$ for the fraction of the frame covered by tile $i$ and $R=\max_i p_i/\min_i p_i$. For every $N$ we have $1/2\in\mathbb Z[p_1,\ldots,p_N]$. For odd $N\ge3$,

$$
\boxed{R-1\ge \frac{4}{(N-1)^2}.}
$$

Equality occurs precisely for three isosceles right triangles of area fractions $1/2,1/4,1/4$. Can the lower bound be raised to $c/N$ with an absolute $c>0$? **No.** Mirrored staircases give odd sequences with $N(R-1)\to0$ in rectangles and in nonrectangular parallelograms. Each tiling uses just two tile areas. The optimal asymptotic order remains open.

[Theorems](Paper/Area-Gaps/00-theorem.md) · [Proof](Paper/Area-Gaps/README.md) · [Staircase construction](Paper/Area-Gaps/09-staircases.md) · [Further bounds](Proofs/Area-Refinements/README.md)

## III. A sharp dyadic bound

Keep the assumptions on the tiles and let the frame be a **nonrectangular** parallelogram. For every additive valuation $\nu$ of $\mathbb Q(p_1,\ldots,p_N)$ with $\nu(2)=1$,

$$
\boxed{\Delta=-\min_i\nu(p_i)\ge1.}
$$

The bound is sharp for every $N\ge2$. If all shares are rational, at least one has an even denominator in lowest terms. For fixed $N$, a single integer polynomial can take the value $2^{-n}$ on every admissible list, with minimum total degree $n+O_N(1)$.

The proof combines a geometric reduction to three angle sequences with exact finite computations. The [pentagon exclusion](Paper/Dyadic-Areas/02-pentagons.md) works in every parallelogram and is independent of the valuation.

[Theorem](Paper/Dyadic-Areas/00-theorem.md) · [Proof and dependencies](Paper/Dyadic-Areas/README.md) · [Degree theorem](Paper/Dyadic-Areas/06-degree.md) · [Reproduce the computations](Code/Dyadic-Areas/README.md)

## Further reading

The [topic guide](Proofs/README.md) collects shorter proofs, constructions and partial results. Each section gives its own hypotheses.

- [Area fields](Proofs/Area-Fields/README.md) studies prescribed shares, realizability and denominators.
- [Small counts](Proofs/Small-Counts/README.md) treats polygonal tiles, including nonconvex ones. It proves strip theorems for five pieces and seven orthogonal pieces and gives necessary conditions for other cases.
- [Polygon constraints](Proofs/Polygon-Constraints/README.md) uses angle counts, truncations and side lengths.
- [Extensions](Proofs/Extensions/README.md) includes centrally constrained dissections, boxes, tiles with holes and equal-area, equal-perimeter tilings.

To cite a specific paper, use its individual entry in [citation.bib](citation.bib). To identify the exact text, include the commit hash of the version used.
