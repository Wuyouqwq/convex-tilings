# Odd rigidity of rectangles and the prototile space of the square

**Abstract.** An odd number of congruent convex tiles can cover a rectangle with disjoint interiors only when the tiles are rectangles parallel to the frame. For a unit square tiled by a fixed number $N$ of pieces we determine every continuous family of prototiles, including the identifications at their endpoints. The odd part of $N$ indexes the nontrivial components by its unordered factor pairs. Only finitely many isolated types remain. A classification of quadrilaterals with opposite right angles also yields a uniform result for variable rectangles. Every convex shape that tiles some rectangle can tile a rectangle with exactly twelve copies, and twelve is least possible.

## Questions and conventions

Croft, Falconer and Guy asked the odd dissection question for a square in [Problem C6](https://doi.org/10.1007/978-1-4612-0963-8_4). Rao, Ren and Wang considered the polygonal problem, treated right trapezoids and the upper bound on the number of sides, and asked about rectangular frames in [Conjecture 1 and Problem 2](https://doi.org/10.23638/DMTCS-22-1-21). Earlier small orders include five pieces in the work of [Yuan, Zamfirescu and Zamfirescu](https://doi.org/10.1016/j.disc.2015.08.009) and seven and nine in that of [Maldonado and Roldán-Pensado](https://doi.org/10.1016/j.disc.2022.112800).

A **tiling** is a finite covering of a positive-area closed rectangle by congruent compact convex sets with pairwise disjoint interiors. Reflections, real coordinates, T-junctions and partial edge contacts are allowed. A **prototile** is a congruence class of single tiles. In the variable-frame classification we may also rescale the whole picture. The term *proper right trapezoid* excludes rectangles. An *arc* means a space homeomorphic to the closed unit interval.

Write $\mathcal P_N$ for the prototiles of $N$-tile dissections of the unit square. Use the metric

$$
d([K],[L])=\min_{g\in\operatorname{Isom}(\mathbb R^2)} d_{\mathrm H}(K,gL).
$$

The orthogonal group is compact, and unbounded translations send the distance to infinity, so a minimum exists. A point in this space remembers no particular placement. The same tile can occur in a deformable tiling and in an isolated tiling.

## Results and reading order

1. [Odd rigidity, two proofs](odd-rigidity.md). Each tile of an odd dissection of a rectangle is an axial rectangle. The single-coordinate proof and the proof by two length identities are independent of the polygon classification below.
2. [The square at fixed order](square-space.md). Write $N=2^e M$ with $M$ odd and let $c(M)$ count the positive unordered factor pairs of $M$. When $e=0$ there are exactly $c(M)$ points. When $e>0$ there are exactly $c(M)$ disjoint arcs and finitely many isolated points. This chapter also gives the complete triangle orders and a sharp bound of six for the multiplicity of perimeter or diameter along an arc.
3. [Right trapezoids and exceptional tilings](trapezoids.md). The sum of the bases and the height stay fixed along each open trapezoid segment. We bound the remaining candidates by $O(N^4)$ and give an exact finite test. A twelve-piece example separates motion of a prototile from motion of a particular dissection.
4. [Opposite right angles](opposite-angles.md). One family and the Reid quadrilateral exhaust the possibilities for a rectangular frame. The chapter gives the frame dimensions for the family, proves that the Reid tile requires at least six copies and excludes eight copies.

The following proofs supply the polygon restrictions used in Chapters 2–4.

- [A. Two colors on straight seams](seams.md) develops a common counting lemma valid for T-junctions.
- [B. Quadrilaterals](quadrilaterals.md) proves that at least two angles are right.
- [C. Pentagons](pentagons.md) rules out five sides. The elementary bound in Chapter 1 has already ruled out six or more.
- [References](references.md) lists the literature used in the text.

## Twelve copies for a variable rectangle

Here the outer rectangle may depend on the tile and the number of copies. The following classification includes the minimum number in each case.

| Convex tile up to similarity | Minimum | A rectangle attaining it |
| --- | ---: | --- |
| Rectangle | 1 | The tile itself |
| Right triangle or proper right trapezoid | 2 | A pair related by a half turn |
| Exactly two right angles, opposite each other, with equal arms at one of them | 4 | A square made by successive quarter turns |
| Reid quadrilateral with vertices $(0,0),(3,0),(3,1),(2,2)$ | 6 | A $7\times3$ rectangle |

**Proof.** The polygon bound and Appendices B and C leave triangles and quadrilaterals. [Laczkovich's triangle classification](https://doi.org/10.1007/s00454-012-9404-x) forces a triangle that tiles a rectangle to be right. Two adjacent right angles give a rectangle or a proper right trapezoid. For the latter, rotate a copy halfway about the midpoint of the sloping side. The same construction at the hypotenuse works for a right triangle. The remaining case is exactly Chapter 4, which gives both lower bounds and constructions.

Repeat the indicated rectangular units in a row to reach twelve pieces in every case. An equal-arm tile has only orders divisible by four, and the Reid tile admits neither four nor eight. This proves minimality. $\square$

These variable-frame conclusions leave open the general problem of recognizing which proper right trapezoids tile a **square** as the order varies. The finite decision procedure in Chapter 3 takes the order as input.
