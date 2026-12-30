# Finite checks for quadrilaterals in parallelograms

These programs verify the finite steps in [Quadrilaterals in an oblique parallelogram](../../Paper/Odd-Congruent-Tilings/oblique-frames.md). The question concerns a strictly convex quadrilateral with neither pair of opposite sides parallel. A finite tiling of a nondegenerate parallelogram uses congruent copies, allowing reflections, partial side contacts and several tiles at a corner.

The paper proves the reductions to the cases checked here. In particular, it treats the continuous noncyclic angle family by hand and identifies the two remaining cyclic angle pairs. The programs test necessary local conditions. They neither enumerate tilings by order nor establish the classification without those reductions.

## Reproduce the main checks

Run these commands in this directory with Python 3.9 or later and the standard library. The checks were run with CPython 3.13.14. Leave assertions enabled. Omit `-O` and `-OO` and leave `PYTHONOPTIMIZE` unset. The commands below leave the supplied tables unchanged.

```sh
python -B -X utf8 angle_rows.py
python -B -X utf8 direct_check.py
python -B -X utf8 cyclic_grid.py
python -B -X utf8 cyclic_audit.py
```

| Program | Expected result |
| --- | --- |
| [angle_rows.py](angle_rows.py) | 15 segments and 49 points before the noncyclic inventory test, one segment and 17 points after it |
| [direct_check.py](direct_check.py) | 401 pairs, 401 searches, 50,249 nodes, greatest depth 17, no open pair |
| [cyclic_grid.py](cyclic_grid.py) | `covered 323 open 0` |
| [cyclic_audit.py](cyclic_audit.py) | `verified 323 nodes 87117` |

The two tables are records of individual searches. The first three commands generate their own cases. The fourth reads [cyclic-cells.tsv](cyclic-cells.tsv) and replays every row. To compare all of [noncyclic-wedges.tsv](noncyclic-wedges.tsv) with a fresh enumeration, run

```sh
python -B -X utf8 -c "import pathlib,subprocess,sys; data=subprocess.check_output([sys.executable,'-B','-X','utf8','direct_check.py','--tsv'],text=True); assert data==pathlib.Path('noncyclic-wedges.tsv').read_text(encoding='utf-8'); print('verified',len(data.splitlines())-1)"
```

This prints `verified 401`. To regenerate the tables, `direct_check.py --tsv` writes the first table to standard output and `cyclic_grid.py --save` replaces `cyclic-cells.tsv` beside the script.

## What a closed search proves

From the corner of a tiled parallelogram, translate the entire frame by all nonnegative integer combinations of its two side vectors. The result is a locally finite tiling of the infinite wedge between those vectors. Failure at one required corner therefore excludes a frame of **any** finite order.

At every known vertex the search records occupied sectors, including the exterior of the wedge. A tile side passing through a vertex occupies a straight angle. Each remaining gap must be a sum of tile angles and straight angles. In a gap strictly smaller than a straight angle, the next tile along its initial ray must have a true vertex there. Four vertex labels and two boundary directions give at most eight placements. All four vertices must lie in the wedge, and a separating line along an edge must certify disjoint interiors for each pair of tiles. Equality is allowed.

The search chooses a gap with few options. It first lists every option for one gap. When comparing another gap it may stop upon reaching the current minimum. Only a strictly shorter, fully enumerated list can replace the first one. Thus the chosen gap always has a complete list.

A contradiction closes a branch. Otherwise a branch remains **open** if it reaches a search limit or has no gap smaller than $\pi$ to extend. An open branch gives no tiling certificate. The Boolean result `True` means open. The result `False`, recorded as `DEAD`, requires every possible continuation to have failed. Depth counts the maximum number of tiles placed at once in this local argument.

## Noncyclic quadrilaterals

[angle_rows.py](angle_rows.py) uses rational angles in units of $\pi$. It forms the point intersections **before** filtering the segments, since an individual point can admit extra angle sums. Eight of the 17 points lie on the surviving segment, two fail the wall test and seven others remain. [direct_check.py](direct_check.py) carries all 17 through the calculation, so even the eight on the segment get their own half-turn sums.

| Step | Count |
| --- | ---: |
| Cyclic orders of the four angles, up to reversal and choice of start | 49 |
| Orders admitting a candidate frame angle | 40 |
| Primitive relations from [marked_seams.py](marked_seams.py), counted by order | 481 |
| Dependent relations or unresolved length signs | 0 |
| Distinct positive length vectors up to scale and symmetries of the order | 205 |
| Pairs of a shape and a possible smaller frame angle | 401 |

In [noncyclic-wedges.tsv](noncyclic-wedges.tsv), `angles_deg` gives the angles in boundary order. Edge $i$ starts at vertex $i$. The four entries of `relation` give a representative row $c$ with $c\cdot\ell=0$ for the length vector $\ell$. Take the first edge direction to be zero and turn by the exterior angle at each successive vertex. The two coordinate rows of the unit directions, followed by $c$, form a $3\times4$ matrix. Its alternating maximal minors recover the four lengths up to a common factor. [finite_count.py](finite_count.py) checks signs and proportionality. It uses the cyclotomic ring in [finite_nc.py](finite_nc.py) for exact equalities and rational bounds on trigonometric functions for signs.

`frame_angle_deg` gives the smaller frame angle. `tested_angle_deg` is the corner searched. Every tree closed at the smaller angle, so no supplementary corner was needed. [corner_wedge.py](corner_wedge.py) supplies the geometry. The direct check uses limits of 32 tiles and 25,000 nodes per search. The largest tree had 5,284 nodes. The last three columns give nodes, depth and outcome.

## Cyclic quadrilaterals

For the two remaining angle pairs the four angles in boundary order are $\alpha,\pi-2\alpha,\pi-\alpha,2\alpha$. Put $s=2\cos\alpha$. Normalizing the first side to one gives

$$
(\ell_0,\ell_1,\ell_2,\ell_3)=(1,1-sr,r,s-r),\qquad 0<r<1/s.
$$

Indeed, for $z=e^{i\alpha}$ the closure equation is $1+\ell_1z^2+rz^3-\ell_3z=0$ and $z^2=sz-1$. A side vanishes at each excluded endpoint. Here $s=\sqrt3$ for $30^\circ$ and $s=(1+\sqrt5)/2$ for $36^\circ$.

In [cyclic-cells.tsv](cyclic-cells.tsv), `alpha` and the smaller frame angle `phi` are in degrees. The triple $(i,j,k)$ in either endpoint column denotes $(i+js)/k$, with $k>0$. An `interval` row covers an open interval. A `point` row checks an internal endpoint by itself, including any coincidence unique to that value.

| $\alpha$ | $\phi$ | Intervals | Points | Nodes | Largest tree | Depth |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 30° | 30° | 7 | 6 | 82 | 7 | 2 |
| 30° | 60° | 50 | 49 | 10,643 | 156 | 8 |
| 30° | 90° | 85 | 84 | 71,958 | 786 | 15 |
| 36° | 36° | 5 | 4 | 63 | 7 | 2 |
| 36° | 72° | 17 | 16 | 4,371 | 156 | 8 |
| **Total or maximum** | | **164** | **159** | **87,117** | **786** | **15** |

The limits are 36 tiles and 4,000 nodes per search. In the basis $(1,z)$ the rotation through $\alpha$ maps $(x,y)$ to $(-y,x+sy)$. Every side test has the sign of an affine expression

$$
u+vs+(w+xs)r,\qquad u,v,w,x\in\mathbb Z.
$$

[cyclic_grid.py](cyclic_grid.py) starts at a right limit, shortening the current interval at the first subsequent zero of any expression queried by the search. It also tests separation of distinct symbolic vertices. The entire tree remains valid throughout the resulting open interval. Integer approximations only order the gaps. At each interior breakpoint the search starts again with the exact point value. For each pair the chain runs from $0$ to $1/s$.

[cyclic_audit.py](cyclic_audit.py) replays each cell with an alternative sign test. At both ends it clears denominators and uses integer square roots to determine the sign of $a+b\sqrt D$. Opposite signs invalidate an interval. If one endpoint gives zero, the other determines the interior sign. Two zeros force an affine expression to vanish throughout. The replay checks the order and coverage of the cells and matches the node count and depth in every row. It shares the wedge geometry with the generator.

## Additional checks

```sh
python -B -X utf8 cyclic_grid.py --alternate
python -B -X utf8 wedge_controls.py
```

Changing the gap order gives 401 cyclic cells, all closed, with maximum depth 22 and at most 2,603 nodes per tree. These 401 cells have no connection with the count of noncyclic pairs. Both orders use the same geometry.

[wedge_controls.py](wedge_controls.py) retains a square, a $60^\circ$ parallelogram and a right kite in all 48 trials at depth 24. The cyclic audit also retains 80 trials with a square, three rhombi and the $T_{1/2}$ kite at a depth limit of 20. These controls vary the starting label, boundary direction and search order. They check for false exclusions on known examples. The audit separately checks the six congruent Reid tiles in a $3\times7$ rectangle, with 14 of the 84 elementary triangles per tile.

### An alternative noncyclic calculation

The direct enumeration above does not use the following area filters. These commands reproduce their intermediate counts.

```sh
python -B -X utf8 area_test.py
python -B -X utf8 finite_nc.py
python -B -X utf8 finite_count.py
python -B -X utf8 marked_seams.py
python -B -X utf8 corner_wedge.py
python -B -X utf8 independent_cone.py --compare
python -B -X utf8 independent_cone.py --certificates | python -B -X utf8 independent_cone.py --verify
```

* [area_test.py](area_test.py) checks 68 primitive short relations for each of three boundary orders of the continuous family. Clearing denominators gives degree at most twelve. Evaluation at $1/n$ for $2\le n\le14$ tests polynomial identities, even when the sample lengths are inadmissible. No admissible identity survives. This alone does not exclude isolated roots.
* [finite_nc.py](finite_nc.py) reports short relations passing a rational area test in six orders with a single possible wall edge. [finite_count.py](finite_count.py) separately takes 34 orders from twelve angle multisets and checks 1,970 relations, yielding 731 candidates with no unresolved signs. It flags two dependent relations, $(0,2,1,-1)$ for $(30,90,120,120)$ and $(1,-2,0,1)$ for $(60,60,90,150)$. A dependent row cannot fix a shape. Neither ambiguity occurs among the 481 marked rows of the direct calculation.
* [marked_seams.py](marked_seams.py) keeps 186 of the 731 candidates. It calls [nc_products.py](nc_products.py) to impose the frame-area condition by rational simplex. This leaves 48 shapes and 93 pairs. [corner_wedge.py](corner_wedge.py) closes all 93 in 17,142 nodes with maximum depth 14. This calculation shares the geometric search with the direct one.
* [independent_cone.py](independent_cone.py) recomputes the wall options and area systems for those 186 candidates. Rational projection and simplex agree on all 375 systems. There are 93 nonnegative solutions and 282 separating witnesses. For a rejected system $Mx=b$, $x\ge0$, a witness $y$ satisfies $y^TM\ge0$ and $y^Tb<0$. The last command reconstructs the systems and checks the witnesses by dot products. Expect `verified 282`. The verifier checks only the supplied records, so the count also matters.
