# Congruent polygonal dissections of a square

The tiles are closed regions bounded by finite simple polygonal curves. Their interiors are disjoint and their union is the specified rectangle. Reflections, point contacts, partial edge contacts, reflex vertices and T-junctions are allowed. Coordinates are real. Adjacent collinear sides are merged into a single **edge** before any common subdivision is made.

## Five or seven copies

In the unit square the proposed conclusion for $p=5,7$ is that the tiles must be parallel rectangular strips of width $1/p$. **The arguments for arbitrary simple polygons are research proofs under review.** The [convex case](../../Paper/Odd-Congruent-Tilings/odd-rigidity.md) is independent of them and works for every odd prime.

Start with [boundary geometry, the length obstruction and cancellation of angles](Foundations.md). An entire wall is one supplied by a single edge. An orthogonal polygon has edges in two perpendicular directions.

| Hypothesis | Proof |
|---|---|
| Five or seven orthogonal copies | [Total sections and two-piece walls](Orthogonal.md), followed at seven by [the box-corner cases](Seven.md). [Real sections](Real-Sections.md) gives a second approach at five. |
| Five nonorthogonal copies | [Four paths and the marking argument](Five.md). |
| Seven nonorthogonal copies | The three steps below. |

### Where the proof at seven branches

1. [Angle cancellation](Seven-Angles.md) gives four possible lists. The [common reduction](Seven-Frontier.md) deals with [entire walls](Seven-Frontier-Walls.md) and [direction labels](Seven-Frontier-Labels.md). It leaves a list of $60^\circ,90^\circ,90^\circ,120^\circ$ and either one or two all-convex interior junctions.
2. With **one** such junction, [the six rows](Seven-Single.md) lead to [rank](Seven-Single-Rank.md), [parity](Seven-Single-Parity.md) and [endpoints](Seven-Single-Ends.md). There is also a [proof using weights modulo seven](Seven-Single-Flow.md).
3. With **two**, [the four rows](Seven-Double.md) lead to [moment equations](Seven-Double-Moments.md) and [a final comparison on the four walls](Seven-Double-Walls.md).

The last two steps treat disjoint cases. Neither uses an enumeration of tilings. The [scope guide](../../Guide/Scope-and-corrections.md) distinguishes these arguments from stronger questions about individual proof steps.

[Section denominators](Section-Denominators.md) gives a general bound from the placement matrices. [A band of two congruent tiles](Two-Tile-Bands.md) gives a separate restriction on what can be placed next to it.

## Further restrictions

[Prime counts, nine copies and hidden corners](Obstructions.md) gives separate necessary conditions. At nine, a $3$ by $3$ array of squares already gives a second rectangular pattern. The question there concerns nonrectangular tiles. No classification for nine or for arbitrary odd primes is asserted here.

The arguments in this section use no search tables. Each claim is restricted to its stated hypotheses.
