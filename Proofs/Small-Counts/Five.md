# Five copies and a nonorthogonal prototile

This is the proposed exclusion for simple polygons. See [the status of the five-copy argument](../../Guide/Scope-and-corrections.md).

Use the notation and lemmas of [Foundations](Foundations.md). Assume the five congruent tiles are nonorthogonal. We first determine the uncancelled angles and then derive a contradiction from four paths of length one.

## Three uncancelled angles

Here $n+2m=3$ and $E=h-1-2m\ge2$. Thus $m=0$ and at least three consecutive walls are entire. Choose any such run, even if $h=4$. An obtuse leaf would need five places among three straight groups, each accommodating at most one. Without a right angle at least $4\cdot2+3\cdot3=17$ leaves would be needed. Hence the list is $1,a,b$ with $a+b=1$. Equality $a=b$ gives a dyadic replacement by summing subtrees, so take $a<1/2<b$.

The middle entire wall has two acute prototype endpoints $A,B$, since both corners split. If some other corner is unsplit its source $C$ is right, exhausting the three possible sources. Now $h=3,E=2$. One of the two middle-wall corners contains a $b$ leaf, since otherwise they need at least six copies of $a$. That corner has exactly the two leaves $a,b$. Both are genuine angles there, so the sources are $A,B$ and their angles are complementary.

An entire wall incident to $C$ has other endpoint, say, $A$. Thus both arms at $A$ have length one. At the two-leaf corner each tile supplies an entire wall. Their remaining arms along the internal ray have equal length, since otherwise the longer arm's subdivision equation contains a fixed unit term, forbidden by the two-row criterion. Thus both arms at $B$ also have length one. In the prototype the two arms on the same side of $AB$ intersect strictly inside both arms at the right vertex of a triangle with hypotenuse $AB$. This violates simplicity.

If all four corners split, the same count works for $h=3$ and $h=4$. The five right leaves occur in the three straight groups with counts $2,2,1$. The four corners and the remainder of the last group share ten acute leaves, exactly two per place. Each pair is $a,b$. Replace both acute values by $1/2$. Only the three-leaf straight group can have a nontrivial expansion. Its two-leaf subtree has value $1,1+a$ or $1+b$, replaced respectively by $1,3/2,3/2$. Equal values remain consistent, contradicting the dyadic obstruction.

## Four uncancelled angles

Now $n+2m=8$ and $2m\le h+2$. If $m\ge3$ then $h=s=4$, contrary to the turn bound. Thus $m\le2$. The surplus over the minimum leaf count is $m$, leaving at least two single-leaf corners. If only one prototype leaf were right, no two nonright leaves could sum to two, since the other two leaves would then also sum to two. Minimum-size corner and straight groups would consume at least $4+2n-2m\ge8$ right leaves, exceeding five.

The list is therefore $1,1,a,2-a$ with $0<a\le1$. Values $1,1/2$ for $a$ give dyadic replacements. In each root group the leaf count minus the angle sum equals $1-a$ times the excess of acute over obtuse leaves. The differences sum to zero. A negative difference requires a three-leaf full turn, with an excess of two or three obtuse leaves. These force $a=1/2$ or $a=2/3$ respectively. In the latter case three genuine $120^\circ$ angles meet.

If every difference is zero, corners, straight groups and full turns have one, two and four leaves respectively. Only a full turn can contain an expansion, of at most two leaves. The expanded convex value can only be $2a$ or $1+a$. Unless $2a=2-a$ occurs in such a subtree, replacing all leaves by one is consistent. At this collision $a=2/3$, and the two remaining leaves of that turn are obtuse. Restoring the expanded angle gives three genuine $120^\circ$ angles again.

Thus $m=1$ or $2$. Visible convex angles and reflex gaps are among $60^\circ,90^\circ,120^\circ,150^\circ$. Each corner is unsplit, so at most two walls are entire and these must be opposite. If their prototype edges differed, the three-source bound would force a shared right endpoint. The other two endpoints of the perpendicular unit edges would be at distance $\sqrt2$, impossible. Call the common prototype edge the base.

## A geometric bound when there is an entire wall

Put an entire wall at the bottom. An interior vertical unit edge would hit its open edge. A horizontal unit edge spans the square. There is at most one such interior level, since three bands among five tiles force a rectangular singleton. In a band adjacent to an entire wall the wall tile cannot contain a far corner. Otherwise diameter forces every tile of the band to contain a band diagonal, impossible because the two near corners are exclusive. Thus both vertical sides of that band must split. Counting the two ends of a spanning edge, these extra splits and the nonentire horizontal walls gives $k\ge4+h$ whenever a spanning edge occurs.

For an oblique unit segment directed along $(c,s)$ with $c,s>0$, the sum of possible perpendicular lengths from the two ends to the same side, or from one end to opposite sides, is at most

$$
\frac{1-c}{s}+\frac{1-s}{c}=\frac{2}{1+c+s}<1.
$$

For instance, going northwest from the lower end is limited by the left wall and from the upper end by the top wall. The other bounds follow by the same coordinate estimates.

**Two entire walls force $k\ge4$.** Otherwise the other three base copies are oblique. The vertical arms of the bottom tile have lengths $a,b$ with $a+b<1$ by the perpendicular bound applied to an oblique copy. One side has only two pieces. This excludes a half-turn between the top and bottom tiles, so they are horizontal mirror images. The bottom interior cannot cross the mirror line. Say $a=1/2$ and $b<1/2$. One edge fills the opposite gap of length $1-2b$.

Pulled back to the bottom tile, this is an oblique supporting edge. The hull contains $(0,0),(1,0),(0,1/2),(1,b)$ and lies in the lower half-square. Only a normal with both components positive can support an oblique segment there. Comparison with $(1,b)$ places the segment at heights at least $b$. Writing its unit tangent as $(u,-v)$ with $u,v>0$ gives $(1-2b)v\le1/2-b$, hence $v\le1/2$. But the projection width in this tangent direction is at least $u+v/2>1$ by the points $(1,0),(0,1/2)$. The edge cannot be placed on a wall.

If $m=2$ then $n=4$ and $E\ge2$ requires $h=2$. Thus $k=4,t=0$. The other walls have two and four pieces, excluded by the two-row criterion, or three each. In the latter case assign one to unit lengths and $1/3$ to all others, violating the length obstruction.

## Replacing entire walls

We have $m=1,n=6$. Colour genuine right and reflex right angles R and all other genuine angles N. The argument above produced a full turn of three genuine $120^\circ$ angles. Since $m=1$, it is the only all-convex full turn. Straight groups are two right angles, $60^\circ+120^\circ$, or three $60^\circ$ angles. A straight group may hide a $120^\circ$ subtree in a triple of sixties. It cannot hide a $150^\circ$ subtree, as the remaining $30^\circ$ is too small. Neither a corner nor one of the three genuine angles of the full turn can hold such a subtree. A reflex junction thus has sectors $240^\circ,60^\circ,60^\circ$. Ordinary bends have complementary sectors. Hence each point has one colour, ignoring straight sectors. The ten right leaves give four corners and three double-right groups. Of the six wall and T points three are R and three N.

Suppose $h>0$. Call a unit edge with two R endpoints a U edge. Score each endpoint $+1/2$ if convex and $-1/2$ if reflex. The total $F$ is divisible by five, by congruence. The walls contribute $h$. Internally, whole matched U edges occur in pairs. At ordinary bends their endpoint scores cancel. A double-right group contributes one on its shared ray. Write $e$ for such contributions on the walls and $q$ for those at T-junctions. The former are ends of a horizontal spanning edge, so $e\le2$.

Two disjointness checks control all remaining U edges.

1. Charge a subdivided U to its own subdivision equation. Charge an undivided U strictly contained in an opposite edge to that longer edge's equation. These charges are injective since a parent of length at most $\sqrt2$ cannot hold two disjoint unit pieces, and a unit parent cannot strictly contain another unit edge.
2. No T point on a charged parent contributes to $q$. Otherwise a matched perpendicular unit ray starts at that interior point. It must be oblique. The parent supplies opposite perpendicular extensions of combined length at least one, contrary to the bound above.

Consequently $|F-h-e-q|\le t-q$. With a spanning edge $k\ge4+h$, and without one $e=0$ and $k\ge h+2$ by the two-wall bound and the number of nonentire walls. Thus $h+e+t\le4$ and $F=0$. At least $h$ unmatched U edges have two reflex ends. They cannot be strictly contained in longer opposite edges, since a reflex sector and a straight sector exceed a full turn. Each is itself subdivided.

## Four paths

Identify variables by actual length and unordered endpoint colours. When $h>0$ fix the U class at one and replace the $h$ entire wall equations by the subdivision paths of $h$ distinct negative U edges just found. These paths sum to one. Together with the remaining walls we have four R-to-R paths, each of at least two segments. Each T point belongs to just one subdivided edge. Its subdivision point moves to a path precisely when that edge was selected as a substitute. Hence the internal path points and unused T points together still number six. All original equations follow, and the excess budget is two.

Two-piece paths pair complementary lengths without changing endpoint colour pairs. The two three-term equations $XXY,YYX$ are closed colour walks, traversing a parent backwards in a subdivision equation. Each has an even number of RN steps. Thus neither $X$ nor $Y$ is RN and both rows are entirely RR or entirely NN. If NN, both are subdivision equations and every path has two pieces. Assign zero to NN and $1/2$ to the other unfixed variables, keeping U fixed if applicable. This violates the length obstruction. So both rows are RR.

The three N points now lie on three distinct two-piece paths RNR. The fourth path is entirely R. If $h=2$, the two actual nonentire walls together have at most three subdivision points, since no path has four pieces. This contradicts $k\ge4$.

Mark all RN segments. For $h=1$ also mark the whole U class exactly when its substitute path is marked. A unit segment cannot occur in a positive two-piece path. Any further subdivision of a U edge, or strict containment of one in another edge, would put a fixed term in a remaining row. The budget would drop to at most one, giving a solution with denominators prime to five. Thus the substitute accounts for every subdivision of U. All other subdivisions are RR. Matching whole edges and the complement relations of two-piece paths preserve the unordered colour pair. Every genuine edge therefore agrees in marking with all its pieces. On restoring the square boundary exactly three walls are marked throughout. At a double-right group the two pieces along the straight line are unmarked, since a marked path splits only at N and all remaining subdivisions are RR.

Count convex right angles with both arms marked, minus reflex right angles with both arms marked. Ordinary bends cancel, double-right groups contribute zero, and the only contributions are the two corners between marked walls. The result is two, although congruence makes it divisible by five. This final contradiction excludes the nonorthogonal case. The [orthogonal argument](Orthogonal.md) completes the strip theorem.
