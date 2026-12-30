# Polygon constraints in finite tilings

The papers below study what can be recovered from a finite tiling when the lengths, the angles or the number of pieces are allowed to vary. Two distinctions recur throughout. An angle may occur twice at different positions of a tile. Also, an edge of one tile can be covered by several shorter edges of its neighbors.

| Paper | Question | Main device |
| --- | --- | --- |
| [All convex quadrilaterals and triangles](All-Quadrilaterals.md) | Can a congruent convex pentagon tile any such frame? | The full angle classification and length exclusions, including the nonparallel case |
| [The angle threshold](Obtuse.md) | Without acute corners, how many $135^\circ$ angles are needed? | Eight supporting directions and the classification with four critical angles |
| [Two neighboring odd multipliers](Adjacent-Multipliers.md) | Why do five and seven together force rectangles? | Monotone edge increments, with two optimal scalar tests |
| [Net angles and bounds on the number of sides](Net-Angles.md) | Which angle variables are determined by junctions in an orthogonal region? | Cancellation of reflex deficits, positive angle counts and separation of repeated edge sequences |
| [Pentagons in a convex quadrilateral](Pentagon-Obstructions.md) | How far can a common cyclic angle order constrain the boundary? | Counts of triple junctions, endpoint weights and synchronized lengths |
| [Small dissections and area rigidity](Small-Dissections.md) | Which frames admit a small number of pentagons, and when is a realization unique? | The contact graph, explicit coordinate families and a second-moment argument |
| [Similar pentagons cut from rectangles](Truncations.md) | What do the cut and the range of scales tell us? | Forced contacts, signed area and polynomial minors |
| [The third edge moment](Third-Moment.md) | What can one deduce from a single boundary tile? | A length-weighted moment and an inequality for adjacent angles |
| [Why three is special](Odd-Multipliers.md) | Which odd angle multipliers force rectangular tiles? | Closure, a five-piece dissection and a diagonal cut |

The [scope notes](../../Guide/Scope-and-corrections.md) distinguish direct constructions from classifications that still depend on finite exclusions.

## Conventions

A **tiling** is a finite cover by closed positive-area polygons with pairwise disjoint interiors. Reflections, partial edge contacts, shared frame corners and T-junctions are allowed unless stated otherwise. A **side** is maximal after merging consecutive collinear segments. Subdivision at the vertices of neighboring pieces leaves the side count unchanged. A polygon called strictly convex here has each interior angle strictly below a straight angle.

A common **cyclic angle order** means equality up to rotation of the list and reversal. Side lengths can vary independently subject to closure. Similar copies have one positive scale per tile. Congruent copies have one scale throughout. When equal angles have distinct neighbors, their labels must be transported with the whole cyclic order.

A **frame** is the boundary of the region being tiled. A list of frame angles in cyclic order specifies an order up to reversal and cyclic shift. A multiset specifies no order. A statement about the minimum over all shapes with given angles need not hold for each fixed shape.

## Reading the proofs

Each paper distinguishes direct arguments from classifications that require a finite case analysis. A reduction gives the hypotheses and the remaining test. Tables identified as depending on a classification or an enumeration give its conclusions and scope, without claiming that the displayed argument alone verifies every case. A locally compatible list of angles or lengths does not establish a tiling. The coordinate constructions provide positive examples independently of the larger exclusion tables.

## Simultaneous closure

If the fivefold and ninefold changes of angle close every piece, can the original tiling have an oblique edge? [Yes](Five-and-Nine.md). Six oblique directions are necessary and sufficient. The smallest number of pieces is between eight and thirteen. See [the exact checks and constructions](../../Code/Five-and-Nine/README.md).
