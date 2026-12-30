# Scope and corrections

**You Wu**

[Papers](../Paper/README.md) · [Proofs by topic](../Proofs/README.md) · [Exact computations](../Code/Dyadic-Areas/README.md)

The catalogue uses **T** for a mathematical statement, **D** for a proof or a step in a proof, and **Q** for a question or a gap in an argument. A T entry may record a conjectured bound, a conditional implication or a counterexample. Search for the identifier to find the precise hypotheses. When citing a result, include its identifier and the revision used.

The first two sections qualify claims in the [original English collection](https://github.com/Wuyouqwq/convex-tilings/tree/267453327431551f08a60876ef9ef881ca228075). The later sections also cover results beyond that collection. A construction proves existence. A minimum requires an exclusion of every smaller admissible count. Where a finite exclusion still needs verification, the construction remains available independently.

## How many pentagons, and how many shapes?

In [Small dissections and area rigidity](../Proofs/Polygon-Constraints/Small-Dissections.md), the pentagons are strictly convex and share a cyclic angle sequence up to reversal in the results below. Their side lengths may vary. Two shapes count as one similarity class even if a reflection is needed.

### Nine pieces, §1

For a quadrilateral with angles $144^\circ,72^\circ,72^\circ,72^\circ$, let $s$ be the least number of similarity classes in a nine-piece dissection of this kind. The bounds available independently of the four-class enumeration are

$$
3\le s\le5.
$$

The lower bound holds for every quadrilateral admitting such a dissection ([T180268](../Results/Topics/G0045.md#t180268)). The upper bound holds for **each** frame in the stated family ([T180251](../Results/Topics/G0045.md#t180251)). One example uses five similarity classes and six congruence classes ([T180246](../Results/Topics/G0045.md#t180246)).

The claim $s=5$ in §1 depends on [T180243](../Results/Topics/G0045.md#t180243). If four or fewer classes suffice, one can split them into four nonempty groups, keeping all pieces within each group similar. There are $7{,}770$ partitions of nine labels into four groups for each of two angle assignments. The reported exclusion of all $15{,}540$ cases still requires verification of the individual certificates. The contact graph alone cannot supply that exclusion.

### Classification tables, §6

| Question | What the constructions and proofs establish | What still depends on finite exclusions |
| --- | --- | --- |
| Which quadrilaterals admit at most ten pieces? | The seven listed families attain the indicated minima of eight, nine or ten ([T180287](../Results/Topics/G0045.md#t180287), [T180327](../Results/Topics/G0045.md#t180327)). | Exhaustiveness of the list uses the angle tests for 242 ten-piece models ([T180290](../Results/Topics/G0045.md#t180290)). |
| What if all areas agree? | The minimum over all nonrectangular quadrilaterals is ten. A right trapezoid attains it ([T180294](../Results/Topics/G0045.md#t180294)). | Restricting **every** ten-piece solution to a right trapezoid with base ratio greater than $5/4$ and the specified angle order relies on the classification in [T180295](../Results/Topics/G0045.md#t180295). Even a unique labelled map would allow a separate question about lengths. |
| What if the frame is a nonsquare rhombus? | A $60^\circ$ rhombus of side $58$ admits fourteen pieces ([T180022](../Results/Topics/G0047.md#t180022)). The small-map bounds give $13\le N_{\min}\le14$. | The sharper minimum of fourteen uses the additional classification and thirteen-piece exclusion in [T180024](../Results/Topics/G0047.md#t180024) and [T180027](../Results/Topics/G0047.md#t180027). |

For angles in degrees, write $P=(60,90,120,150,120)$ and $P'=(60,90,150,120,120)$. In a quadrilateral with angles $60,60,90,150$, distinguish adjacent from opposite $60^\circ$ corners. For $P$, splitting the $150^\circ$ corner gives minima nine and ten respectively ([T180311](../Results/Topics/G0045.md#t180311)). When a single tile occupies that corner, fourteen and fifteen are attainable ([T180309](../Results/Topics/G0045.md#t180309)). The corresponding lower bounds require [T180314](../Results/Topics/G0045.md#t180314). For $P'$, the opposite case is impossible ([T180315](../Results/Topics/G0045.md#t180315)). Thirteen pieces work in the adjacent case ([T180310](../Results/Topics/G0045.md#t180310)). The reported minima of thirteen there and fifteen in an equilateral triangle depend on [T180316](../Results/Topics/G0045.md#t180316).

The table for $B(u)=(120,60,60,u,300-u)$ also uses finite exclusions ([T180034](../Results/Topics/G0047.md#t180034)). For example, the thirteen- and fifteen-piece constructions for $u=150^\circ$ and side ratio $1<R<5/2$ stand independently ([T180036](../Results/Topics/G0047.md#t180036)). Ruling out fourteen is a separate step.

The ten-piece calculation for $P$ in a frame $ABCD$ with angles $(60,90,120,90)$ has a different verification status. Put $h=BC/(\sqrt3\,AB)$. The minimum number of congruence classes, five, six or eight according to $h$, has an independent exact check ([T180368](../Results/Topics/G0046.md#t180368), [D180189](../Results/Topics/G0046.md#d180189)). At $h=3/7$ one dissection has four similarity classes and five congruence classes simultaneously ([T180367](../Results/Topics/G0046.md#t180367)).

**A change of hypothesis matters in the last row of the direction table.** For angles $(2,4,7,5,6)\pi/8$ in a $45^\circ$ parallelogram, the reported lower bound of 26 with freely varying lengths still needs its computational certificates ([T180088](../Results/Topics/G0044.md#t180088)). The separate bound of at least four T-junctions relies on a finite enumeration of states that has yet to be independently repeated ([T180087](../Results/Topics/G0044.md#t180087)). The count by hand in [T180089](../Results/Topics/G0044.md#t180089) gives at least four tiles with an odd direction index for $AB$. For similar copies of a fixed pentagon, [the geometric exclusion](../Paper/Dyadic-Areas/02-pentagons.md) applies to every parallelogram and every count ([T180074](../Results/Topics/G0044.md#t180074)).

In [Truncations, §5](../Proofs/Polygon-Constraints/Truncations.md), the four-scale bound for the two orders denoted by $DBUVE$ and the five-scale bound under the extra hypotheses on the short sides and scale ratio depend on case analyses whose verification is incomplete ([T180160](../Results/Topics/G0044.md#t180160), [T180163](../Results/Topics/G0044.md#t180163)). The two-scale exclusion for $ABCED$ likewise depends on geometric pruning in the finite tests ([T180129](../Results/Topics/G0044.md#t180129)).

## Five and seven congruent pieces of a square

The [small-count arguments](../Proofs/Small-Counts/README.md) allow simple polygons with reflex angles. For five copies the proposed conclusion is five parallel rectangular strips of width $1/5$ in a unit square ([T260043](../Results/Topics/G0137.md#t260043)). The [nonorthogonal argument](../Proofs/Small-Counts/Five.md) and [orthogonal argument](../Proofs/Small-Counts/Orthogonal.md) should be checked separately. The general five-copy statement remains a proposed theorem. For convex tiles the independent odd-congruence theorem [T000001](../Results/Topics/G0001.md#t000001) applies.

At seven, [orthogonal tiles](../Proofs/Small-Counts/Seven.md) give seven strips of width $1/7$ ([T260067](../Results/Topics/G0139.md#t260067), [T260068](../Results/Topics/G0139.md#t260068)). For nonorthogonal polygons the [four lists](../Proofs/Small-Counts/Seven-Angles.md) are only the beginning. The [common reduction](../Proofs/Small-Counts/Seven-Frontier.md) is followed by proofs for [one](../Proofs/Small-Counts/Seven-Single.md) and [two](../Proofs/Small-Counts/Seven-Double.md) all-convex interior junctions. The full argument for [T260059](../Results/Topics/G0139.md#t260059) is available for scrutiny. We retain the proposed status of the general theorem. The unfinished alternative arguments in [Q260007](../Results/Topics/G0140.md#q260007) and [Q260008](../Results/Topics/G0141.md#q260008) are not steps of this proof.

## A seven-piece counterexample

![Four tiles of one shape and three of another fill a rectangle.](../Figures/seven-trapezoids.svg)

[Check the coordinates](../Code/Examples/README.md)

**[T350011](../Results/Topics/G0181.md#t350011), [T350012](../Results/Topics/G0181.md#t350012).** Two kinds of right trapezoid, with equal areas and a common acute angle, can tile a rectangle in seven pieces. This disproves both the proposed lower bound of nine and the proposed exclusion at $60^\circ$ when arbitrary orientations are allowed. The two families with multiplicities one and six in the earlier enumeration miss the split into four and three ([D210060](../Results/Topics/G0085.md#d210060)).

The triples of short base, long base and height are $A=(10,14,4\sqrt3)$ and $B=(2,10,8\sqrt3)$. In the table, $(u,v)$ denotes the point $(u,\sqrt3\,v)$. Read the vertices counterclockwise.

| Tile | Type | Vertices |
| --- | --- | --- |
| 1 | A | $(0,0),(14,0),(10,4),(0,4)$ |
| 2 | B | $(0,4),(2,4),(10,12),(0,12)$ |
| 3 | A | $(2,4),(10,4),(15,9),(9,11)$ |
| 4 | B | $(9,11),(21,7),(26,12),(10,12)$ |
| 5 | B | $(18,4),(28,4),(28,12),(26,12)$ |
| 6 | A | $(10,4),(14,0),(21,7),(15,9)$ |
| 7 | A | $(14,0),(28,0),(28,4),(18,4)$ |

Squared lengths in these coordinates are $u^2+3v^2$. Each trapezoid has area $48\sqrt3$. Split the sides of tiles 1, 2, 4, 5 and 6 at $(2,4),(9,11),(15,9),(21,7),(18,4)$ respectively. The internal segments cancel in opposite pairs, leaving the positively oriented boundary of a $28\times12\sqrt3$ rectangle. Thus the winding number is one throughout its interior away from the seams.

Tiles 3, 4 and 6 have oblique bases. The example does not address the restriction to frame-parallel bases. To conclude that seven is the **least odd** count, one also needs the three-piece argument ([T210137](../Results/Topics/G0085.md#t210137)) and the computer-assisted five-piece exclusion ([T210139](../Results/Topics/G0085.md#t210139)).

For an odd tiling of a rectangle by two types of right trapezoid with a common acute angle, the height ratio is algebraic even without equal areas. The stronger assertion that its degree over the rationals is at most two still needs a proof ([T770003](../Results/Topics/G0181.md#t770003)).

## Corrections to individual arguments

- **Matching corresponding sides ([T210018](../Results/Topics/G0079.md#t210018)).** In the four-quadrilateral example, read the distinguished tile backwards from its third vertex. The side order is $2,1,4,3$. A cyclic shift by two interchanges the acute and obtuse angles, invalidating the comparison. With the corrected order every proper subset passes the length test and the full set fails. The [sufficient condition](../Proofs/Area-Fields/Common-Angles.md) in [T210001](../Results/Topics/G0079.md#t210001) is unchanged.
- **Two scales ([T230200](../Results/Topics/G0078.md#t230200)).** The integer multiplicity criterion assumes that a common rescaling makes both lengths integers. Orientation-preserving similarities alone do not imply commensurability. Bisect a unit square along a diagonal and draw the altitude to the hypotenuse in one half. The three isosceles right triangles have hypotenuses $1,1,\sqrt2$ and can all be obtained by direct similarities.
- **Nine-piece endpoint counts ([T160114](../Results/Topics/G0035.md#t160114), [T160115](../Results/Topics/G0035.md#t160115)).** A whole-edge match can contribute two at its right-angle end and zero at its other end. The two divisibility conditions must be applied separately ([D160069](../Results/Topics/G0035.md#d160069)). Any case eliminated solely by equating the two contributions must be reconsidered. [T160115](../Results/Topics/G0035.md#t160115) gives a separate exclusion under an additional restriction on the second arm length.
- **Three seams and three T-junctions ([T160129](../Results/Topics/G0035.md#t160129)).** Of $191{,}239$ rows, $187{,}794$ have fixed lengths and $3{,}445$ retain a free parameter. The larger number counts both kinds.
- **Signed area ([T390022](../Results/Topics/G0344.md#t390022), [T390087](../Results/Topics/G0352.md#t390087)).** For the pentagon with angles $(A,B,E,C,D)=(2,4,7,5,6)\pi/8$, take $BE=1$ and put $t=2\cos(5\pi/8)$, $h=EC/t$, $b=t^2-2$, $d=h+b$ and $s=CD$. In the positively oriented basis of the ordered-area calculation, the prototile area is $P=(h^2+2bh-b-2ds)/(2\sqrt2)$. The omitted cross term satisfies $V(2bh)=7$ for $V=4\nu$ with $\nu(2)=1$. Restoring it corrects the exact identity and leaves the subsequent congruence unchanged.
- **The second angle of seven units ([T340055](../Results/Topics/G0249.md#t340055), [Q340002](../Results/Topics/G0249.md#q340002)).** For a quadrilateral of angle order $2374$ in units of $\pi/8$, a full vertex of type $AEE$ needs two distinct angles of seven units. In the residual configuration of [T340055](../Results/Topics/G0249.md#t340055), the known angle accounts for only one of them. A second short side could still end there. The argument therefore cannot force the shortest supporting side to have only the forward $AD$ configuration when $m>1$. The global area bound uses a separate argument.
- **Central fans ([T250117](../Results/Topics/G0132.md#t250117)).** For a regular $n$-gon divided into $N\ge2$ congruent convex pieces, the large-frame argument gives equal central sectors for $n\ge22$ with $2n\ge3N$, or for $n\ge24$ with $3n>4N$. The second inequality is strict. One case at $3n=4N$ remains open in this argument ([Q250005](../Results/Topics/G0132.md#q250005)). The [classification by the number of sides of each tile](../Proofs/Extensions/Regular-polygons.md) has different hypotheses.

## The rectangle theorem and the triple-angle argument

The [triple-angle argument](../Paper/Odd-Area/triple-angle.md) allows copies of a particular pentagon as fillers. Join the center of a regular hexagon to the midpoints of alternate sides to get three such pentagons. Each may occur on its own. The area condition counts only the designated similar tiles. Their areas must have odd **sum** in some common integral unit. The corresponding work on odd tilings of a rectangle is joint with Yubei Xiang.

Closing up after a change of direction is weaker than balancing lengths on each line of directions. Cut a square along its diagonal. Both triangles still close when every edge angle is multiplied by $-7$, even though their original sides cannot cancel in opposite pairs. The [classification for odd multipliers](../Proofs/Polygon-Constraints/Odd-Multipliers.md) concerns closure.

The proof chooses the smallest admissible denominator before matching lengths. Section 8 also gives the limiting argument if one prefers to choose the multiplier after solving the angle equations. [Neighboring odd multipliers](../Proofs/Polygon-Constraints/Adjacent-Multipliers.md) require two closure conditions on every piece.

For **centrally symmetric** fillers, the [six-hole proof](../Paper/Central-Fillers/holes.md) assumes positive separation between holes and from the frame. The proof for [two interior holes](../Paper/Central-Fillers/touching.md) allows them to meet one another. A different [winding and perimeter argument](../Paper/Central-Fillers/contact-perimeters.md) allows contact with the frame in a square, or in a rectangle satisfying the stated separator condition. The case of a general nonsquare rectangle with boundary contact remains open.

## Degrees of polynomials in the area shares

Consider five similar nonrectangular convex target pieces and rectangular fillers tiling a rectangle. Divide each target area by the sum of the five target areas. How large a total degree must one allow for a polynomial with integer coefficients that evaluates to $1/2$ on the resulting ordered list?

* If the polynomial may depend on the tiling, the worst case is degree **8** ([T230034](../Results/Topics/G0074.md#t230034), [T230058](../Results/Topics/G0074.md#t230058)).
* If one polynomial must work on **every** realizable ordered list, the minimum is **2888** ([T130323](../Results/Topics/G0022.md#t130323), [T230058](../Results/Topics/G0074.md#t230058)). The upper bound uses the contact enumeration in [D130160](../Results/Topics/G0021.md#d130160).
* For the larger arithmetic class of positive rational lists satisfying the sixteenth-root condition $E_{16}$, the upper bound is **2893** ([T130317](../Results/Topics/G0022.md#t130317)). The matching lower bound requires four dual certificates whose complete weight vectors have yet to be checked.

The [area-polynomial paper](../Paper/Area-Polynomials/README.md) gives the geometric and arithmetic proofs for actual area lists. The [two verification programs](../Code/Area-Polynomials/README.md) separately reproduce the five-label contact calculation and the finite-ring coefficient tests. Neither calculation supplies the four dual certificates for the larger arithmetic class.

For six similar nonrectangular convex quadrilaterals with opposite right angles tiling a square, the proposed cubic bounds for both $1/2$ and $1/4$ require 96 separate polynomial certificates, 32 for each of three templates ([T230175](../Results/Topics/G0076.md#t230175), [T230176](../Results/Topics/G0076.md#t230176)). A cubic example such as [T230151](../Results/Topics/G0076.md#t230151) settles its own instance. It does not verify all 96 certificates.

## Reading the area bounds

The [uniform gap](../Paper/Area-Gaps/00-theorem.md) assumes an odd number $N\ge3$ of similar convex pieces filling a parallelogram, with parallelogram tiles excluded. If $R$ is the ratio of largest to smallest area, [T230299](../Results/Topics/G0220.md#t230299) gives $R-1\ge4/(N-1)^2$. The [staircase construction](../Paper/Area-Gaps/09-staircases.md) allows the triangle and frame to vary along odd subsequences ([T230308](../Results/Topics/G0220.md#t230308)). A limiting leg ratio does not fix the triangle throughout the sequence. The [diameter estimate](../Paper/Area-Gaps/08-diameter.md) in [T230309](../Results/Topics/G0220.md#t230309) uses two specified scales satisfying a Pell equation.

For a finite tiling of a nonrectangular parallelogram by similar convex pieces other than parallelograms, let $p_i$ be the area shares. The [dyadic theorem](../Paper/Dyadic-Areas/README.md) states that $\Delta=-\min_i\nu(p_i)\ge1$ for every valuation above two normalized by $\nu(2)=1$, with no parity condition ([T240001](../Results/Topics/G0110.md#t240001)).

The computer-assisted proof uses [programs](../Code/Dyadic-Areas/README.md) for the angle, acute and seven branches. Their scope does not extend to the pentagon enumerations in the first section of this guide. The separate [proof by hand](../Paper/Dyadic-Areas/Hand/README.md) gives the local comparisons and finite case analyses explicitly. Neither route has undergone an independent check of the entire argument.

**Index correction in the [hand proof, Chapter 5, Appendix A](../Paper/Dyadic-Areas/Hand/05A.md), §A.2.** In the row of order minus one, compare the entries of $G$ with the second number $\delta/\ell$. The entries immediately too large are the **third and fourth**, $1/\ell$ and $\ell/S$, together with $1/(1+w)$. Indeed $\delta<1<D=\ell^2/S$ and $\ell-\delta(1+w)=(1-\delta)w>0$ on the positive axis. The first two entries, $1/R$ and $h/S$, require the subsequent degree and monotonicity arguments.

## One regular polygon and several triangles

The [single-polygon theorem](../Paper/One-Regular-Polygon/README.md) has exactly one distinguished piece. The proof for odd orders uses [two finite reductions](../Code/README.md). In the pentagon argument with an equilateral filler, counting only acute tile angles can miss an endpoint. In [the case of two nonobtuse angles](../Paper/One-Regular-Polygon/triangle-two-angles.md), $2y=60+a$ permits a pair of $Y$ angles to be paid for by one filler angle $H$ and one acute angle $A$. The count there charges one point to each, so the required two points are still available. See [D250095](../Results/Topics/G0095.md#d250095).

For the [blue minimum](../Paper/Odd-Area/Blue-Minimum.md) in a square, exactly three equilateral fillers imply at least five congruent blue pieces regardless of parity. For an arbitrary positive number of equilateral fillers the minimum of eight pieces in all requires an odd number of blue pieces. The [record check](../Code/Blue-Triangles/README.md) verifies the saved face data. Establishing search coverage also requires the geometric reduction and the full enumeration.

## Two finite counts

* **Turns of a square.** The graph on 37,160 bar tilings has **206,956** edges. Counting each of the 1,406 drawings admitting a turn to itself once in its own neighbor set and halving the degree sum gives 207,659. These self-neighbors must be removed. See [the count by square size](../Paper/Odd-Squares/Turn-Graph.md).
* **Quadrilateral orders.** The [spectrum through forty](../Paper/Odd-Congruent-Tilings/ten-tiles.md) assumes the upstream classification of quadrilaterals without parallel sides. The two exceptional parameters in the [ten-tile rotation argument](../Paper/Odd-Congruent-Tilings/ten-rotation.md) now have coordinate proofs. The new [frame enumeration](../Code/Ten-Tiles/README.md) bypasses [D310081](../Results/Topics/G0155.md#d310081). It does not certify that earlier pairing argument, nor does it decide the unrestricted spectrum.
