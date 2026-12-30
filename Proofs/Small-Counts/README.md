# Congruent polygonal dissections of a square

The tiles are closed regions bounded by finite simple polygonal curves. Their interiors are disjoint and their union is the specified rectangle. Reflections, point contacts, partial edge contacts, reflex vertices and T-junctions are allowed. Coordinates are real. Adjacent collinear sides are merged into a single **edge** before any common subdivision is made.

## Strip results and a proposed extension

* **Five copies.** The following statement is proposed in the general nonconvex case. Every dissection of the unit square into five congruent tiles consists of five parallel rectangles of width $1/5$. Read [the common lemmas](Foundations.md), [the exclusion of nonorthogonal tiles](Five.md) and [the orthogonal argument](Orthogonal.md).
* **Seven orthogonal copies.** Every such dissection into seven congruent orthogonal polygons consists of seven parallel rectangles of width $1/7$. See [the orthogonal argument](Orthogonal.md) and [the seven-copy conclusion](Seven.md).
* **Seven nonorthogonal copies.** The [reduction to four angle lists](Seven-Angles.md) also rules out three or more entire walls. Elimination of the remaining cases is outside this collection.

An orthogonal polygon has all its sides parallel to two mutually perpendicular lines. In a strip dissection the strips are unique up to square symmetries and relabelling.

For convex tiles, the [odd rectangle theorem](../../Paper/Odd-Congruent-Tilings/odd-rigidity.md) settles both counts. See [scope and corrections](../../Guide/Scope-and-corrections.md) for the distinction between these cases.

## Further restrictions

[Prime counts, nine copies and hidden corners](Obstructions.md) gives separate necessary conditions. At nine, a $3$ by $3$ array of squares already gives a second rectangular pattern. The question there concerns nonrectangular tiles. No classification for nine or for arbitrary odd primes is asserted here.

The arguments in this section use no search tables. Each claim is restricted to its stated hypotheses.
