# The tiling graph and the permutations of its tiles

Use the fixed frame and metric of [Continuous sections](Continuous-Sections.md). We distinguish positions related by a frame symmetry. A label follows an entire moving tile, with no marked vertex or orientation. Two consequences of the graph description below are

* for irrational aspect ratio and even $N$, the first Betti number is $\tau(N/2)(2^{N/2}-1)$, where $\tau$ counts positive divisors,
* in each component the loop permutations form a product of full symmetric groups, determined by the seams present throughout the component.

The geometric inputs are the [fixed-square shape classification](../../Paper/Odd-Congruent-Tilings/) and the [grid theorem for the opposite-right-angle family](Local-Retilings.md). In a general rectangle, take as an additional hypothesis that only finitely many shapes lie outside the indicated arc families when applying the graph description to the entire tiling space. The ordinary open-arc argument below allows arbitrary partial contacts.

## Finiteness and the moving part

A fixed polygon has only finitely many tilings of this frame at fixed $N$. Directions propagate from the wall through a spanning tree of positive-length contacts, giving finitely many choices. The graph joining the endpoints of each **whole** tile edge is connected, even without connecting an interior subdivision point to that edge. All corners lie in one component by walking around the frame. In any other component maximize a generic linear functional. The true angles at the maximizing vertex lie in an open half-plane and sum to less than $\pi$. Away from frame corners their sum is at least $\pi$, even after dropping a possible straight angle. This contradiction proves connectedness. Summing edge vectors along the finite graph now gives finitely many locations.

Consider the open right-trapezoid arc with height $h$, base sum $w$ and base difference $wz$, $0<z<1$. Call the sloping leg special and the other edges ordinary. Away from finitely many parameters, **every** tiling on the arc pairs tiles by a half-turn along each special edge.

To prove this, follow a straight internal seam until both sides end simultaneously or reach the wall, splitting at every such common endpoint. Each resulting segment has two strings of whole edges. Their equality of lengths and the wall equations involve bounded integer counts of the two bases, height and special length $\sqrt{h^2+w^2z^2}$. Each nonidentity has at most two roots by strict convexity or linearity. Discard these finitely many roots. The number of special edges agrees on opposite strings, and no special edge lies on a wall.

Put $\theta=\arctan(wz/h)$. Modulo a right angle, write each direction as $k\theta$, propagating from the walls along a contact tree. On a tile the ordinary directions have one index and the special direction differs by one. Exclude parameters where $d\theta$ is a multiple of a right angle for $1\le |d|\le 2N+2$. This ensures the indices agree across every contact, since the tree paths use at most $N$ tiles.

Keep the edge vectors of tiles with **odd** ordinary index and set all others to zero. On even-index seams only special edges survive, on odd-index seams only ordinary edges survive. The modified totals on the two sides agree. Wall vectors vanish. Here is the justification for using these modified vectors at a T-junction. Assign each subdivision point its prefix sum along the string which ends a whole edge there. Consecutive differences, in the original order, define the new small edge vectors. Negative differences are allowed. They telescope on each whole edge, so each tile boundary closes. The bounded faces generate the cycle space of the planar subdivision, hence the vectors integrate to consistent vertex positions. Backtracking on one line does not affect signed area. Summing signed areas cancels interior seams and gives zero. Every retained tile still has positive area, so none was retained.

Consequently special edges meet only special edges. Equal lengths align them pairwise from the end of each segment. At every vertex the acute and obtuse angles occur equally often, since an imbalance would give an excluded multiple of $\theta$. If a pair of special edges put both obtuse angles at the same end, that end would be interior and the remaining sector would consist of two acute angles. Its outer rays are ordinary, so its bisector is a new paired special edge continuing the first one straight ahead. This repeats indefinitely, impossible in the frame. The facing angles are therefore complementary, giving a half-turn pair.

There are finitely many parent tilings and each family of standard cuts extends over a compact closed interval. Their union is closed. The exceptional parameters, together with the finitely many shapes outside the moving families, have finite fibers. Thus every tiling outside the closed standard families is isolated, including any such tiling whose *shape* lies on an arc.

## Counting cycles

Let $N=2M$, $D=2^M$. Write $A_M$ for the number of actual $M$-rectangle tilings over all shapes, $s_M$ for the indicator of a square parent tiling, and $f_N$ for the indicator that the four-tile square-cell family occurs. Then

$$
\beta_1=(A_M-s_M)(D-1)+s_M(D-1)^2+f_N(2^{N/4}-1).
$$

Omit the last term when the family is absent. For odd $N$ the tiling space is finite.

Indeed each nonsquare parent tiling has two rectangular bisections, one for each common choice of dimension, and $D$ independent diagonal choices. Every rectangular bisection joins every diagonal choice by one edge. This is $K_{2,D}$. For square parents each cell independently chooses the bisection axis too, giving $K_{D,D}$. The hypotenuse uniquely recovers the parent at the triangle end. The extra family gives $2^{N/4}$ parallel edges between the square grid and the radial triangle tiling, one for each choice of handedness in every cell. It attaches only at the square grid.

To check that different parents create no further cycles, replace each complete bipartite piece by a star from its parent to its rectangular bisections. Project onto the ordinary shape chains. At a nonsquare parent the two leaves have different shapes. At a nonsquare child, specifying the dimension to double forces its perfect pairing if one exists, since the possible partners form finite straight rows. A simple cycle would have two distinct extrema in the projected chain, each requiring a fold. Only a square parent or a square child can fold. Each is unique when present, and they cannot coexist since their side lengths differ by $\sqrt2$ and both would divide a wall. Hence the stars form a forest. Adding the individual cycle ranks gives the formula.

There are at least $\tau(M)$ parent grids. For irrational frame ratio $\rho$, scale the frame to $\rho\times1$. The rectangle test forces dimensions $\rho/i,1/j$ with $ij=M$. On a generic horizontal line, irrationality forces every intersected tile to present width $\rho/i$. Thus only the grids occur. There is no square or extra family. Writing $N=2^e m$ with $m$ odd, the moving graph has $\tau(m)$ components, one for each odd part of the column count. Each consists of $e$ consecutive copies of $K_{2,D}$, since a step doubles the columns and halves the rows. This proves the first formula in the introduction.

## Permanent seams determine the group

For a component $\mathcal C$ let

$$
F_{\mathcal C}=\bigcap_{P\in\mathcal C}\ \bigcup_{U\in P}\partial U.
$$

Let $\Omega_i$ be the components of the open frame minus $F_{\mathcal C}$, and $n_i$ the number of tile interiors in $\Omega_i$ at a base tiling. Then the $n_i$ are constant and the group of permutations induced by loops is

$$
G_{\mathcal C}=\prod_i S_{n_i}.
$$

**Proof.** At any tiling let $\delta>0$ be the minimum Hausdorff distance between two different tiles. Within distance $\delta/4$ matching to that tiling is unique. The forgetful map is an $N!$-sheeted covering, giving unique continuation of labels. An interior point stays interior under sufficiently small convex Hausdorff perturbations, as one sees by approximating a small surrounding triangle. Each tile interior lies in a single $\Omega_i$, locally constant along the motion. This gives the upper bound.

First work on the ordinary graph. At a rectangular base tiling join two labels if, after some path to a rectangular tiling, they can occupy the two halves of a common parent in an available parent tiling. Each edge of this auxiliary graph gives a single transposition. Pass from one bisection to the perpendicular bisection and back. Choose the same diagonals on both trips except in the chosen cell. There the two diagonal choices take the left half to opposite horizontal halves, producing a swap. Retrace the access path. Edge transpositions generate the full symmetric group of each connected component independently.

For each auxiliary component the union of its closed tiles stays fixed along every finite edge path. Each parent pairs labels of that component internally, and at a triangular vertex the same parents are forced on departure. Every point of the tiling graph is reached by such a path, possibly with a partial last edge. The boundary of this fixed union is therefore permanent. Distinct auxiliary components cannot share an $\Omega_i$, and the swaps already proved show that a single auxiliary component cannot meet two regions. Every open region contains a base tile interior. This proves equality, including the trivial isolated case.

The extra family attaches at an even-by-even square grid. Every neighboring pair of squares extends to a domino tiling. For example take two consecutive rows containing the desired pair, fill by vertical dominoes except for two stacked horizontal dominoes if the specified pair is horizontal, and fill all remaining rows horizontally. Each such parent tiling permits the transposition above. Grid connectivity gives $S_N$ before the extra paths are added, so equality persists. $\square$

With $k$ distinct labels and all other tiles unmarked, the number of components over $\mathcal C$ is

$$
k!\,[z^k]\prod_i\left(\sum_{j=0}^{n_i}\frac{z^j}{j!}\right).
$$

In fact an orbit records exactly the subset of labels in each region. For all labels the count is $N!/\prod_i n_i!$.

## One outward and return trip suffices on a prescribed chain

Fix a tiling by $B$ congruent large rectangles. In each one start with $2^t$ columns. At step $j$ use $2^{t-j}$ columns and $2^j$ rows, then bisect consecutive horizontal pairs the other way, passing through a diagonal. Every step preserves congruence across the frame. On this specified chain a single trip to the opposite end and back realizes every element of $(S_{2^t})^B$.

For a proof, number the starting columns by binary words. With negative-slope diagonals as reference transport, a step removes the final column bit and appends it to the row word. Choosing the other diagonal toggles the transported bit. Each pair is an independent two-way switch. For any requested permutation within a large rectangle form a bipartite multigraph from the input pairs to the output pairs, one edge per label. Every vertex has degree two, so alternating colors on each even cycle give one edge of each color at every vertex. Set the first and last switches according to those colors. The two colors now require independent permutations on $2^{t-1}$ slots, realized recursively by the intervening steps. The one-bit case is a single swap or the identity.

In particular if $q$ is the smallest number of trailing bits outside which every target agrees with its input, the minimum number of passages through triangle tilings on this route is $2q$. Reaching depth $q$ and returning suffices by the same construction in each prefix class. Shallower excursions never touch the necessary bit. This minimum concerns the prescribed route. The entire component may allow additional paths and larger orbits.
