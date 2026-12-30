# Odd area and rotational symmetry in tilings of a rectangle

**You Wu**

How should we count pieces when they have the same shape but different sizes? Counting area instead of tiles gives a condition that makes sense even for two pieces of area ratio $1:2$. The two linear scales are in the ratio $1:\sqrt2$, so repeating a piece an integer number of times will not remove the weights.

**Theorem A.** A rectangle is tiled by a nonempty family of similar convex tiles and some additional convex pieces called *fillers*. Suppose there is a unit of area in which the areas of the similar tiles are positive integers of odd sum. Each filler may be a rectangle or may have rotational symmetry of some even order $r\ge4$. Then **every piece is a rectangle with sides parallel to the frame**.

The orders may differ from one filler to another. Fillers may touch one another or the frame. In particular, even a single regular hexagon is impossible. Choosing all the integer areas equal to one gives the result for an odd number of congruent tiles. In the general case only the areas of the designated family count toward the odd sum. For commensurable areas simply reduce the list to relatively prime integers. By Bézout's identity any common rescaling that keeps them integral multiplies this list by an integer.

The word *even* includes more than multiples of four. A sixfold symmetry will force us to distinguish a half-turn from going straight. The case of a half-turn alone has a different answer.

**Theorem B.** The same conclusion holds when there is just one filler and it is an arbitrary centrally symmetric convex set, with no other fillers.

For both theorems, a tiling is finite, the pieces are compact with nonempty pairwise disjoint interiors, and reflections are allowed. Nothing requires the tiling to be edge to edge. Each piece is a polygon. Indeed, two different pieces meet on at most a line, and these finitely many lines together with the sides of the frame cover all the boundaries.

## Reading the proofs

1. [Balancing lengths with square-root weights](Directions.md) starts with a finite linear system for the turns. The same calculation supplies directions and an additive signed area for both theorems.
2. [Recovering right angles and comparing areas](Rotation.md) proves Theorem A. A four-step pattern in a formal walk suffices to recover four actual side directions.
3. [A single centrally symmetric filler](One-Filler.md) proves Theorem B. The perimeter of one convex piece is strictly smaller than the perimeter of the frame. This gives information that is lost when many such pieces are present.

For the case of congruent pieces without fillers see the [short rectangle proof](../Odd-Congruent-Tilings/odd-rigidity.md). A separate [test using the third edge moment](../../Proofs/Polygon-Constraints/Third-Moment.md) applies to pentagons even when the pieces at the boundary are unrelated.

## Two further questions

An ordinary regular hexagon splits into three congruent pentagons. Can just one of them serve as a filler? The [triple-angle argument](triple-angle.md) answers this question and gives a second proof for rotationally symmetric fillers. The [other odd multipliers](../../Proofs/Polygon-Constraints/Odd-Multipliers.md) explain what is special about three.

The [equilateral triangle constructions](triangular-holes.md) show why the parity of the rotational order matters. There is a construction with 21 congruent tiles and four strictly interior triangular holes. Its minimality over all possible prototiles remains unsettled here.

For a fixed regular hexagon, [one trapezoid works for both four and six copies](hexagon.md). It is unique up to congruence. Once the initial four are in place, each additional pair forms a strip.

## Which hypothesis changes the answer?

* **Arithmetic.** For similar targets with rectangular fillers, the [ring test](Ring.md) treats arbitrary real area shares. The converse question of writing $1/2$ as a polynomial leads to [exact degrees](../Area-Polynomials/README.md).
* **Symmetry.** For congruent targets the [centrally symmetric case](../Central-Fillers/README.md) gives an angle threshold and constructions. In the [triple-angle proof](triple-angle.md) minimality of one denominator now lets us use a single matching of lengths. Compare [five and seven together](../../Proofs/Polygon-Constraints/Adjacent-Multipliers.md).
* **Counts.** The [blue triangles](Blue-Triangles.md) give every count for a fixed unit base with equilateral fillers. With [one regular hexagon in a prescribed rectangle](hexagon-counts.md) we may choose the similar prototile. Requiring the hexagon to be [strictly inside](hexagon-interior.md) changes the answer.

## A single exceptional piece

A regular hexagon can be surrounded by four congruent right triangles. Which regular polygons can be surrounded by an **odd** number of congruent convex pieces? [Only a square](../One-Regular-Polygon/README.md). For odd orders this requires a different argument from the one above.

Several equilateral fillers change the answer. In a square, [five blue pieces and three equilateral triangles](Blue-Minimum.md) give the unique minimum with an odd number of congruent blue pieces of arbitrary convex shape. If we give up congruence, [an angle count](Blue-Angles.md) explains the special role of $150^\circ$.
