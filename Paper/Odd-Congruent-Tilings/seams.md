[Contents](README.md) · [Quadrilaterals](quadrilaterals.md) · [Pentagons](pentagons.md) · [Opposite right angles](opposite-angles.md)

# Appendix A. Two colors on straight seams

A whole edge runs between consecutive genuine corners of a convex polygon. At each location of a tile corner collect the incident genuine angles, ignoring straight sectors. Call this a **group** and let $r$ count its angles, with sum $m$ in right angles. A frame corner has $m=1$, a half turn $m=2$, and a full turn $m=4$. Half turns include interior T-junctions as well as points on open frame sides. Distinguish positions even if their angle measures coincide. Weights on the corner positions summing to zero per tile give group sums $f$ with $\sum f=0$.

Call an angle small if at most right. On a frame side made of $l$ edges neither end admits an obtuse angle, and each of the $l-1$ intermediate joints admits at most one. Thus **each frame side has an edge with two small ends**.

## The counting lemma

Color the whole edges black or white by their positions on the prototile. Write $p_X=1$ when the two arms at corner $X$ have different colors, and zero otherwise. A corner with $p_X=1$ is called mixed. Let $p$ be the parity of the mixed corners in a group.

Follow a straight interior seam, cutting it exactly where whole edges terminate on both sides. A resulting segment has a string of whole edges on each side. At an end call the two initial edges mismatched if they have different colors. Let $E$ count the mismatched ends at a point, counting each ray separately. Put $C=1$ when the side changing tile at a T-junction changes color, and zero otherwise. A **pure contrast** is a segment with a black string on one side and a white string on the other. Let $J$ be the number of these segments.

**Lemma A.1.** For any coloring and any zero-sum corner weights,

$$
\sum_{\text{groups}}(E-C+f)\le2J.
$$

If $J=0$ and $f\ge0$ at frame corners, $f\ge p$ at half turns and $f\ge-p$ at full turns, then $E=f=0$ everywhere on the frame and each frame side is monochromatic. If $J=0$ and $p=0$ at every half and full turn, full turns have no mismatched ends either.

**Proof.** Along a segment, agreement of colors switches exactly at a color change, since the two strings have no simultaneous interior joint. If some open portion agrees, each mismatched end requires a change between it and that portion, with distinct changes for the two ends. If no open portion agrees, the segment is a pure contrast and has two mismatched ends. Summation gives the inequality.

At a full turn, pair the arms on each internal ray. At a T-junction also pair the two arms on the side that changes tiles along the through line. Counting black arms modulo two gives

$$
E+C\equiv p\pmod2.
$$

Thus $E-C\ge p$ at full turns and $E-C\ge-p$ at T-junctions. Under the weight bounds the summands are nonnegative, and if $J=0$ they all vanish. On the frame $C=0$ and $f\ge0$, so $E=f=0$. At open frame joints $p=0$ too, making the two arms along the frame agree because all internal ray pairs agree. For the last assertion use zero weights. $\square$

In the equality case with $J=0$, equality holds separately on every segment between its number of changes and its number of mismatched ends. In particular if the colors agree at one end, there is at most one change in total along both strings.

## Length colorings

Take a rational-linear real functional on the rational span of the edge lengths, nonzero at every edge length. Color by the sign of its value. Then $J=0$, since two strings of the same total length cannot have strictly opposite signs throughout. If two lengths have irrational ratio, prescribe opposite signs on them by linear independence and add a sufficiently small multiple of the identity to avoid zeros on the remaining lengths. Thus two edges that agree under all length colorings have rational length ratio.

## Two consequences for quadrilaterals

**Lemma A.2.** For a quadrilateral with at most one right angle, suppose each three-angle full turn has odd mixed count and each two-angle half turn has even mixed count. Then there is a pure contrast. If also each three-angle half turn has odd mixed count, one can choose a pure contrast all of whose intermediate joints have just two genuine angles.

**Proof.** Give each angle $X$ weight $1-X$, so $f=r-m$ with zero sum per quadrilateral. The only negative case is a three-angle full turn, and among half turns only the two-angle groups have weight zero. Thus the bounds of Lemma A.1 hold. All terms are nonnegative. Some term on the frame is positive. Indeed, equality everywhere there would force every frame corner to be a single right angle and every open joint to be a two-angle half turn with matching arms. If the quadrilateral has at most one right angle, a tile occupying a frame corner then has a nonright angle at the next joint, which must have a supplementary partner. With exactly one right angle a supplementary pair among the other three would force the last angle right, and a repeated nonright angle cannot be its own supplement. With no right angle even the frame corner is impossible.

It follows that $J>0$. At a T-junction inside a pure contrast, $C=0$. If $r\ge3$, then $E-C+f\ge2$, using the extra parity condition for $r=3$. If every pure contrast had such a point, choosing one per segment would give $J$ distinct points, since the through line is unique. The strict frame contribution would violate the inequality. $\square$

**Lemma A.3.** If exactly one angle is right and every three-angle full turn is $XXW$ for a fixed position $W$ and variable $X$ (possibly $W$), then the two arms at $W$ have rational length ratio.

Otherwise use a length coloring making $W$ mixed. Every $XXW$ has odd mixed count. A two-angle half turn can only consist of two right angles, giving even count. Lemma A.2 contradicts $J=0$. $\square$
