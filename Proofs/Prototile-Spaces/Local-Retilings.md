# Four tiles per cell and all finite local retilings

Consider the quadrilateral with successive vertices $A,R,B,S$ and angles acute, right, obtuse, right. Its successive sides have lengths $a,b,1,1$, where $a>b>0$ and $a^2+b^2=2$. Put $s=a+b$. One placement is

$$
R=(0,0),\qquad A=(a,0),\qquad B=(0,b),\qquad S=(s/2,s/2).
$$

Four quarter-turns about $S$ fill a square of side $s$. Reflecting gives a second pattern.

**Grid theorem.** Every tiling of an $ms\times ns$ rectangle by this tile splits on the standard grid of step $s$. Each cell independently has one of the two patterns. Consequently there are $2^{mn}$ unlabelled tilings in a fixed frame, with frame symmetries distinguished.

**Local consequence.** Take any finite set of tiles from a standard grid, allowing holes and disconnected unions. If it contains exactly $k$ complete cells, its union admits exactly $2^k$ retilings by the same tile. Indeed, complete the patch to a large standard rectangle and keep the added tiles fixed. By the theorem each incomplete cell has a fixed tile which determines the pattern throughout that cell. Each complete cell can be reflected independently.

For acute angle different from $60^\circ$ we use the quadrant theorem of [Laczkovich, Theorem 1.4](https://link.springer.com/article/10.1007/s13366-022-00663-x) in the form used in the [rectangle classification](../../Paper/Odd-Congruent-Tilings/). After periodic extension to the quadrant each grid cell is tiled by four tiles. The acute angle exceeds $45^\circ$, so a frame corner takes one right angle. The two right angles of a tile are $s/\sqrt2$ apart, so the four corners require different tiles. Each wall consists of the two corner edges. An $S$ corner would require a partner of length $s-1$, which equals none of $1,a,b$. Thus all corners are $R$ and each wall uses one long and one short arm. This forces the two patterns.

The rest of the proof handles the exceptional angle directly. Set

$$
r=\sqrt3,\qquad s=r,\qquad a=(r+1)/2,\qquad b=(r-1)/2,\qquad a=1+b.
$$

## Equality in a seam count

Color edges of lengths $a,b$ black and unit edges white. A pure black string has length an integer plus a positive integral multiple of irrational $b$, so cannot equal a pure white string. Split straight interior seams whenever whole edges on both sides end together. A segment has mismatched ends where the two outgoing edges differ in color. Along its interior only one side changes tile at a time. Count a color change when its old and new edges have different colors.

The number of changes on a segment is at least the number of mismatched ends. For one mismatched end this follows by parity. For two, the only possible failure would be opposite pure strings. At a vertex write $E$ for the number of incident mismatches, $C$ for the internal change indicator, and $f$ for the number of true angles minus their sum in right-angle units. Each tile contributes zero to the total of $f$. Hence $\sum(E-C+f)\le0$.

Every summand is nonnegative. At a full interior vertex with no straight angle the only three-angle case is $BBB$, where an odd number of changes across the individual angles forces a mismatch. Four or more angles need no compensation. At an internal T-junction three or more true angles give $f\ge1$. With two true angles the pair is two right angles or $AB$, and a color change along the straight line is equivalent to a mismatch on the inward ray. On the frame $C=0$ and $f\ge0$. Thus equality holds at each vertex and on each segment. In particular

* every wall is monochromatic and therefore black by its length. Starting at a corner it consists of pairs $a,b$ in either order, each pair bounded by right angles,
* the total number of changes along both sides of a segment is at most two. At an internal $AAA$ junction $f=1$, so $C=1,E=0$,
* at a mismatched end the two angles on its ray are either both right or both nonright. Indeed four true angles at a full vertex forbid mismatches, leaving only $BBB$ and the two-angle T-junctions.

**A restriction at $BBB$.** On a mismatched ray from $BBB$, the side starting black cannot stay black until the segment ends. Apply the additive functional $L(x+yb)=2x-y$ for rational $x,y$. It gives $1,-1,2$ on $a,b,1$. The first edges go from obtuse to right angles. Pair edges numbered $2,3$ then $4,5$ and so on. Each pair meets at nonright angles and has nonnegative total reading, since two obtuse angles cannot fit in a half-plane. An all-black pair has reading zero since $AAA$ requires a change. If the black side stays black its initial $-1$ and a possible unpaired last edge give total at most zero. The white-starting side gives at least $2-1=1$. This contradicts equality of lengths.

## A second tiling by conjugation

All directions are multiples of $30^\circ$, by propagation from the walls. Whole-edge vectors have coordinates in $\mathbb Q(r)$. The whole-edge endpoint graph is connected by the extremal-vertex argument in [Labelled motions](Labelled-Motions.md), so all vertices have coordinates in that field with the lower left corner at the origin.

Write a prime for $r\mapsto-r$ and put $D(x,y)=(-x',-y')$. This fixes grid points and cell centers. In the displayed standard tile the two ordinary arms exchange lengths and the acute and obtuse positions exchange roles, preserving orientation of the cyclic order. Conjugated orthogonal matrices are orthogonal with the same determinant, so all image tiles are congruent to the original and their orientations as boundary chains are preserved. Axial black edges keep their directions and exchange lengths, while axial white edges reverse.

Collinear subdivision points may reverse order, but the signed chains still telescope. The sum of the oriented image tile boundaries is therefore the boundary of the original frame. Winding number away from all edges gives coverage one inside and zero outside. Closure fills the edges. Thus $D$ yields another tiling, is involutive and exchanges the two standard cell patterns. We do not assume it preserves individual contacts.

## The first three tiles of the next cell

Proceed along the bottom row from left to right in both tilings. Once a whole row is proved standard, remove it and apply the wall count anew. Translate the current lower left cell corner to the origin. The left side is a wall or abuts completed cells. Interchange the tiling and its conjugate if needed so the first tile is

$$
R=(0,0),\quad A=(0,a),\quad B=(b,0),\quad S=C=(r/2,r/2).
$$

The bottom $AB$ joint forces the next tile with $A=(b,0), R=(r,0), B=X=(r,b), S=C$.

In the conjugate tiling, at $(0,b)$ the completed left side and the lower tile's obtuse angle leave $60^\circ$. The next tile must contribute $A$. An upward white edge would become a downward edge from $(0,a)$ to $(0,b)$ upon returning to the original tiling. Its direction would reverse while the boundary orientation stayed fixed, placing the interior in the left cell or outside the frame. Thus the upward edge is black of length $a$. Returning gives the upper left tile $R=(0,r), A=Y=(a,r), B=(0,a), S=C$.

At $C$ three $S$ angles leave a right angle. Four true angles forbid a mismatch there, so the last angle is $S$ with both its unit edges fixed. There are just two assignments of $A,B$ to their outer endpoints.

## Excluding the reversed assignment

The reversed choice puts $B=X,A=Y$ and

$$
R=Z=(3(1+r)/4,3(r-1)/4),\qquad
u=(r/2,1/2),\qquad v=(-1/2,r/2).
$$

At $X$ two obtuse angles already exclude a wall. The first bottom tile of the next cell cannot extend by $a$ vertically, since that edge would pass straight through $X$. It extends by $b$, giving a third obtuse angle. Along $u$ the upper side begins with $XZ=b$. The lower side has two white edges through $(3r/2,r/2)$ to $Q=(2r,a)$. Equality of the coefficients of irrational $b$ on the two sides forces a later black edge below. The segment therefore continues past $Q$, with a straight edge passing through $Q$ above.

If the following bottom tile extended vertically by $b$, its obtuse endpoint $(2r,b)$ would meet a straight edge and require an acute angle. An upward arm of length $a$ would run straight through $Q$ and an upward unit edge would end at $Q$ with a right angle, leaving only $30^\circ$. Both fail. Thus that bottom tile extends by $a$. The two acute angles and the straight angle at $Q$ force a third acute angle. The required color change starts a black edge of length $a$ below the ray.

Now $Z$ is interior to the first white edge. The remaining right angle above has arms along $u,v$. There are three possibilities.

1. It is $S$. The two changes at $Z,Q$ exhaust the allowance. Above comes $b$ followed by whites only, below two whites followed by blacks only. Comparing the coefficient of $b$ gives just one $a$ below, hence three whites above. The strings have four and three edges respectively. Each edge alternates the right and nonright endpoint types. The final mismatch has different endpoint types, which was excluded.
2. It is $R$ with length $b$ along $v$. Then $D(Z+bv)=(r/2-1,r/2)$ lies strictly inside a completed left cell or outside the frame. This is impossible.
3. It is $R$ with length $a$ along $v$. Then $Z+av=Y$. Three acute angles at $Y$ become three obtuse angles at $D(Y)=(b,r)$, already impossible on a wall. The new white edge pointing right from $Y$ now points left, mismatching the upper left tile's black edge of length $b$. The lower side stays black along completed cell tops all the way to the left wall, contradicting the restriction at $BBB$ even if the segment ends earlier.

Only the standard assignment remains. Induction completes the grid theorem and the local count. The row argument uses a finite rectangle with a first cell. It gives no classification of arbitrary infinite quadrant tilings at $60^\circ$.
