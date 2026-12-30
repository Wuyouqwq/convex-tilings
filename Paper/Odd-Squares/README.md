# What can be recovered from an odd tiling of a square?

**You Wu**

Give a tiler twenty-seven copies of a $1\times3$ rectangle and a square of side nine. There is room for nine horizontal rows of three tiles each. One can also turn a few tiles upright. Can every tiling be straightened out by turning smaller squares? If all the edges are erased and only the centers remain, can we tell which tiles were upright? What if we are given all the distances between centers, with repetitions?

![A striped grid, a grid with its central square turned, and the centers of a different tiling.](../../Figures/square-questions.svg)

The answers are **yes**, **yes** and **no**. The first answer changes when one replaces 27 by 135 and chooses the tile appropriately. The second holds for every odd number of tiles greater than one. For the last question even the complete list of $\binom{27}{2}=351$ distances can fail to distinguish two tilings that differ by a single turn.

The starting point is the [odd rectangle theorem](../Odd-Congruent-Tilings/odd-rigidity.md). In a dissection of a square into an odd number of congruent compact convex pieces of positive area, all the pieces are rectangles parallel to the sides of the square. We allow reflections and partial edge contacts. In the arguments below we treat the tiles as closed and count a common boundary on both sides. Throughout this paper a **grid** means a rectangular array with a common orientation in all cells.

## Results

| Question | Answer |
|---|---|
| [When must every tiling be a grid?](Grids.md) | For odd $N$, exactly when $N$ is squarefree or the square of a prime. |
| [When can a tiling resist every sequence of square turns?](Turns.md) | For odd $N$, exactly when $N=k^2pq$, where $k>1$, $1<p<q$ and $\gcd(p,q)=1$. |
| [What if the boundary as well as the seams has been erased?](Centers.md) | The unlabeled centroids determine the position and the size of the square and every tile, provided $N>1$ is odd. |
| [What if we know only the distances?](Distances.md) | The first odd order at which the full distance multiset fails to determine a tiling up to congruence is 27. |

Each proof after the reduction to rectangles is elementary. The geometric arguments work for even orders as well if the tiles are known to be rectangles. The two *first odd orders* refer to the original problem with arbitrary congruent convex pieces.

The [exact checks](../../Code/Square-Tilings/README.md) reproduce the finite examples. They are not needed for the proofs.

## Related work

For the history of the odd dissection problem see [references on rectangle tilings](../Odd-Congruent-Tilings/references.md). The corner argument in the first section is a form of the divisibility argument for rectangles discussed by S. Wagon. A related manuscript on [parallelograms and reconstruction from centroids](https://github.com/ABCDEFGCoder/Odd-Convex-Tilings-of-Parallelograms-and-Centroid-Reconstruction/blob/f0b77c4/Geometry.tex) treats the reconstruction question as well. The proofs here are given directly, without any claim of priority.

For a fixed rectangle, [orientation counts](../../Proofs/Tiling-Spectra/Rectangles.md) determine which numbers of horizontal tiles can occur. In that question the count is prescribed. A square turn need not preserve it.

## Losing points and forbidding seams

[Errors and erasures](Errors.md) gives the exact threshold for unknown nonstrip tilings at odd composite counts. In a different direction, [through seams and four-way junctions](Seams.md) can first be avoided together at 75 pieces among odd counts greater than one. See [the enumeration](../../Code/Square-Tilings/README.md) for all five symmetry classes.

## What changes after a turn?

In a $9\times9$ square, turning a smaller square changes the seams without moving the frame. Among the 37,160 tilings by $1\times3$ bars, how far apart can two pictures be? [Twenty turns](Turn-Graph.md), with just one unordered pair at that distance.

Erasing two centers can hide a turn. [Recovering the axes and dimensions](Recovery.md) treats an unknown frame, [minimum distance](Recovery-Distance.md) a fixed frame, and [list sizes](Recovery-Lists.md) the sharp number of possible originals. There are separate results for [projections](Recovery-Projections.md) and [rectangular frames](Recovery-Rectangles.md).
