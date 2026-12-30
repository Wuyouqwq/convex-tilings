# A proof by hand of the sharp dyadic area bound

**You Wu** · [Dyadic areas](../README.md) · [Begin the proof](01.md) · [The computer-assisted proof](../00-theorem.md)

**Theorem.** Let $N$ similar convex pieces tile a nonrectangular parallelogram, and suppose their common shape is not a parallelogram. Let $p_i$ be the area of piece $i$ divided by the area of the frame. For every additive valuation $\nu$ on $\mathbb Q(p_1,\ldots,p_N)$ with $\nu(2)=1$,

$$
\Delta=-\min_i\nu(p_i)\ge 1.
$$

The value group may be any totally ordered abelian group. Reflections and partial edge contacts are allowed. For every $N\ge2$ equality is possible even with the same frame. One half of a parallelogram stays intact, while the other is repeatedly subdivided into similar right triangles in the area ratio $1:4$. The coordinates are in [Chapter 1](01.md).

For rational shares, one of the reduced denominators is even. In the equal-area case this says that $N$ is even. The theorem places no parity restriction on $N$ itself when the areas vary. For a rectangular frame the conclusion changes. See [the sharp bounds for rectangles and squares](../rectangular-frames.md).

## Reading the proof

Suppose $\Delta<1$. A change in the relative lengths of the tiles usually changes the boundary equations as well. The first step is to retain enough of those equations to restrict the angles of a single tile. Only three cyclic orders remain. The pentagon is ruled out by examining a smallest tile. For the quadrilaterals we have to use the strict inequality again.

| Chapter | Argument |
| --- | --- |
| [1. From a tiling to three angle sequences](01.md) | Extend the valuation, extract angle relations and reduce to $24756$, $1465$ and $2374$. |
| [2. The pentagon](02.md) | The angle order $24756$ cannot tile any parallelogram by similar copies, regardless of their areas. |
| [3. The two quadrilaterals](03.md) | Normalize the lengths, bound a signed parameter, then pass to a suitable real conjugate. |
| [4. The acute case](04.md) | For $1465$, assign ends to groups and count the resulting incidences. |
| [5. The seven case](05.md) | For $2374$, analyze the possible ends of three-term groups. The final table gives the contradiction in each case. |

Digits are angles in units of $\pi/8$. Cyclic shifts and reversal give the same order. In the labeling $A,B,E,D$ used for the lengths, the two quadrilateral orders read $6415$ and $2473$. The name *seven* refers to the angle at $E$. In Chapter 3 the signed parameter $h$ equals $x$ in the first case and $-x$ in the second. Chapter 5 writes $z=x$ and uses $h$ for the new ratio $\ell/w$. Equation numbers are local to each chapter or appendix.

## Local arguments used in Chapters 4 and 5

The appendices prove the incidence and length comparisons cited in the two counts. They form part of the proof. The counts can be read first to see where each comparison enters.

| Acute case | Seven case |
| --- | --- |
| [4A. Edges receiving two registrations](04A.md) | [5A. Ordinary full vertices and single leaves](05A.md) |
| [4B. Registrations in a single group](04B.md) | [5B. Two full vertices and the same-sign case](05B.md) |
| [4C. Connections between groups](04C.md) | [5C. The perpendicular difference and short ends](05C.md) |
| [4D. A leafless double mark](04D.md) | [5D. The vertex $DDDE$](05D.md) |
| | [5E. The vertex $AEE$](05E.md) |
| | [5F. The extra axial sum in Class II](05F.md) |

The finite case analyses here are given explicitly. They do not call the programs used in the [other proof](../README.md). The two versions share geometric ideas. Agreement of their conclusions does not constitute an independent check of every step. The [corrections](../../../Guide/Scope-and-corrections.md) include a detail in Appendix 5A.
