# Exact checks of exceptional tiling orders

[The theorem through forty](../../Paper/Odd-Congruent-Tilings/ten-tiles.md) · [Proof of the finite test](../../Paper/Odd-Congruent-Tilings/ten-frames.md) · [Three rotations by hand](../../Paper/Odd-Congruent-Tilings/ten-rotation.md) · [Equal arms by hand](../../Paper/Odd-Congruent-Tilings/ten-arms.md)

Python 3.9 or newer, standard library only. From this directory run the following commands, one at a time.

~~~text
python -B verify.py --order 10
python -B verify.py
python -B verify.py --plain
python -B verify.py --through-40
~~~

The first checks ten copies. The next two check 10, 14, 22 and 26, with and without two optional search reductions. The last checks every even order through forty in the families where the usual four- or six-tile construction does not apply. Every command is single-process. In order, the expected totals are

| Orders | Frames excluded | Recursive visits |
| --- | ---: | ---: |
| 10 | 21 | 163 |
| 10, 14, 22, 26 | 629 | 20,760 |
| Same four, plain | 629 | 188,093 |
| Through 40 | 3,134 | 230,052 |

Every run first tests factor extraction on 10,878 unordered products of two quadratics, including repetitions. The individual factors range over $i+jz+kz^2$ with $-3\le i,j\le3$ and $1\le k\le3$. It also requires successful tilings of six positive controls. The three-rotation controls use six tiles at $z=3$ and $z=6-2\sqrt6$. The equal-arm controls use four tiles at $z=1/3$ and $z=\sqrt5-2$, each in a rectangle and an oblique frame. In both families the controls include rational and irrational lengths.

## How to inspect the calculation

* [exact.py](exact.py) extracts all real roots of degree at most two from nonzero integer polynomials of degree at most four. It implements arithmetic and comparison in a single real quadratic field, using the rational subfield whenever possible.
* [frames.py](frames.py) generates the bounded wall counts, applies the area equation, recovers the shapes and merges repeated frames. Running it directly prints the pair, parameter and frame counts at the four default orders, including the wall witnesses at ten.
* [corners.py](corners.py) places one tile at a time in a convex sector of the free region. Both orientations are allowed. A vertex on another tile's side is recorded even when it is strictly between the endpoints. Unit directions, incidence, separation and order along a line are all exact.
* [verify.py](verify.py) runs the controls and exclusions, aborting on an unexpected completion. It rebuilds the inputs from the integer orders. Use `--no-table` to run without reading any results file. The command `python -B verify.py --through-40 --write` replaces [frames.tsv](frames.tsv) after a successful full run.

## Rows and counts

The family codes are `T` for three rotations in a $60^\circ$ frame, `U` for equal arms in an oblique frame and `Ur` for equal arms in a rectangle. Reid's quadrilateral is handled [separately by hand](../../Paper/Odd-Congruent-Tilings/ten-tiles.md#reids-quadrilateral).

In [frames.tsv](frames.tsv), $z$ is the parameter from the [finite test](../../Paper/Odd-Congruent-Tilings/ten-frames.md), $a,b$ determine the sides $(a,b,b,1-a)$ or $(a,b,1,1)$, and $X\le Y$ are the lengths of adjacent walls. The number `wall_pairs` counts the unordered pairs of wall descriptions giving this particular shape and frame, after solving the area equation. In the console summary `pairs` counts all pairs of wall descriptions tried **before** the area test, once per pair regardless of how many roots they give.

Each visit includes a call at the empty frame or after a placement, including repeated states. A leaf is a direct failure at a sector with no available placement. A hit is a return from a previously failed state. Depth is the largest number of placed tiles reached. Counts in the default mode are compared with all corresponding records in the table. With `--plain` the search omits both the wall-position filter and the reuse of failed states. Only the generated frame data and witness counts are compared then, since the visits change.

The search covers fixed-order congruent tilings by the two stated families. It does not classify arbitrary prototiles, assume a lattice of contacts, or calculate the unrestricted spectrum.
