# One centrally symmetric filler

[Theorems](README.md) · [Directions and signed area](Directions.md) · [Rotational symmetry](Rotation.md)

We prove Theorem B. Denote the filler by $Q$. It is a proper convex subset of the rectangular frame, even if it meets all four walls. Its perimeter is **strictly** smaller than the perimeter of the frame. To see this, cut the frame successively by the supporting half-planes of $Q$. Each genuine cut replaces a bent path by its chord. The proof will use this inequality only once.

Angles are in units of a right angle. In the notation of [the common construction](Directions.md), the interior angles at a vertex, after discarding straight angles, number $b$ and sum to $h$. The formal turn variables have true values $\alpha_j$ and satisfy the equations defining $V$. Opposite turns on $Q$ are identified.

## 1. At most five sides

Let the $n$ designated tiles have $s$ sides each and $Q$ have $p$ sides. Summing the contributions of the genuine corners gives

$$
n(12-2s)+12-2p=\sum_v(4b_v-3h_v)\ge4.
$$

In fact $b\ge1,2,3$ for $h=1,2,4$ respectively, and the four frame corners contribute at least one each. If $s\ge6$, then $p\ge4$ forces equality. There can be no subdivision along any wall, and each frame corner belongs to one piece alone. Following the frame would give one convex piece containing all four corners, which is impossible. Thus $s\le5$.

## 2. A perimeter argument fixes the angles

Choose **any** rational solution in $V$ and an allowed odd multiplier $q$. Call a side horizontal or vertical for this paragraph according to its formal integer label. A side with any other label is suppressed. The retained steps give formal coordinates $X,Y$ on the vertices.

Suppose no designated tile has four sides that alternate horizontal, vertical, horizontal, vertical in cyclic order. Then all vertical steps of a given tile lie at one value of $X$. Otherwise the two arcs joining vertical steps at different values of $X$ would each contain a horizontal step. At every value of $X$ the net vertical contribution of this tile is therefore zero.

Write the frame dimensions as $W,H$. Cancel internal steps at each fixed $X$. At $X=0,W$, the filler alone must supply net vertical lengths $-H,H$. Exchanging the axes shows that it must also supply at least $2W$ of horizontal length. Its perimeter would be at least $2(W+H)$, a contradiction.

Some tile thus has four alternating sides. A noninteger label would require its opposite as well by length balance, making at least six sides. Hence that tile has only integer labels. Differences of labels within every designated tile are integral by similarity. To obtain absolute labels, join an interior point of each tile to the frame by a ray pointing away from $Q$, slightly perturbed to avoid vertices. Such a ray exists by separation. Propagating inward along the ray makes every label on the tile integral. Every side of $Q$ meets either the frame or a tile along a segment, so its labels too are integral. All designated tiles inherit the alternation.

If any coordinate were nonconstant on $V$, impose the additional equation that this coordinate is $1/2$. The resulting consistent rational system would have a rational solution, and multiplying the prescribed half by an odd $q$ would give a noninteger increment. Thus the angle equations have a **unique** solution. This uniqueness concerns the full affine system, without any positivity constraints.

For $s=4$, the alternating sides give two equal pairs of opposite lengths. The actual tile is a parallelogram. All pieces are now centrally symmetric. If a sloping side existed, choose one outermost in a fixed normal direction among the sides parallel to it. The neighbor on the outer side of an open subsegment has a still more distant parallel opposite side. The chosen side cannot be on the frame. This contradiction proves the assertion for $s=4$, and alternation already excludes $s=3$.

## 3. The excess in a pentagonal tiling

Suppose $s=5$. Among the three sides with one formal axis, two are consecutive. Call these two the roof and the isolated one the base. The other two sides, the legs, are equal by balance.

Make a trial assignment of **interior** angles. At a change of formal axis put one, and otherwise put two. Let the excess at a vertex be the sum of the trial values there minus $h$, always omitting straight angles.

The number of axis changes at the vertex has the parity of $h$. Indeed, the formal interior increments are $q(2-x_j)$ modulo four, and an axis change means precisely that this increment is odd. Hence the excess is even. It is nonnegative since the trial sum is at least $b$ and, in the exceptional case $b=3,h=4$, it is even and at least three.

Each pentagon changes axis four times and has trial sum six, the true sum. The axis sequence of $Q$ repeats after half a circuit. The number of changes on a half circuit is even, so its total $t$ is a multiple of four. On $Q$ the trial sum is $2p-t$, and the true sum is $2p-4$. The total excess is therefore $4-t$.

If $t=4$, the trial assignment satisfies every equation, including all correspondences. It changes the angle between the roof sides into a straight angle, contradicting uniqueness. Thus $t=0$, the filler walk lies on a single axis, and **at most two vertices** have positive excess. Call such vertices exceptional.

## 4. Why the roof must double back

The signed area of the filler walk is zero. Combining the two roof steps of each pentagon gives a rectangle in the formal drawing, possibly with a reversal along one side before the combination. The signed areas of the pentagons have a common sign, since reflection reverses both the formal picture and its traversal. Their sum is $WH$, so the sign is positive.

Name the corners in order $L,R,D,E,C$, with the base $LR$ formally east and $RD$ north. If the two roof steps point the same way, the formal interior residues on the pentagon are $(1,1,1,2,1)$, exactly the trial values. On $Q$ the formal residues are two at a continuation and zero at a reversal. Each reversal contributes a discrepancy of two modulo four from the trial value. Since the residue sum at a vertex is $qh\equiv h\pmod4$, each reversal requires at least two units of excess there. The closed walk of $Q$ must reverse at least twice. These two opposite corners exhaust the total excess four.

Change their trial values from two to zero. This restores all vertex equations and the total angle sum on $Q$, with all correspondences preserved. The pentagon still has a straight trial roof angle, contradicting uniqueness again.

The roof therefore doubles back. After reflecting and renaming if necessary, $DE$ goes east and $EC$ west in the formal walk. Balance now gives the following **true lengths**:

$$
LR=z,\qquad RD=LC=u,\qquad DE=d,\qquad CE=z+d.
$$

In particular $CD>z$ by the strict triangle inequality. In the trial assignment $L,R,D,C$ have value one, and $E$ and all corners of $Q$ have value two.

## 5. Four corners require four exceptional vertices

A nonexceptional frame corner is occupied by a single right angle at one of $L,R,D,C$. A nonexceptional junction in an open frame side has precisely two supplementary tile angles (their sum is two), both at changes of axis. We show that a tile occupying a nonexceptional frame corner has an **obtuse** neighboring corner on the frame which must be exceptional.

**A base corner.** Suppose $L$ is the right angle. In the actual tile put $LR$ horizontally with $C$ above $L$. Then $D$ is lower than $C$, since the legs are equal and equality of height would give $CD=z$. Thus $c_0=\angle LCD$ is acute. Also

$$
RC^2=z^2+u^2<CD^2+RD^2,
$$

so $d_0=\angle CDR$ is acute. In the quadrilateral $LRDC$ we have $R+c_0+d_0=3$, with $R$ denoting the angle at that vertex. Hence $R$ is obtuse, and its sum with either $c_0$ or $d_0$ exceeds two. Replacing $CD$ by the roof can only increase these two angles. Neither the right angle at $L$ nor a second copy of $R$ is supplementary to $R$. Thus the other endpoint of the base is exceptional. The case of a right angle at $R$ follows by interchanging the two legs.

**A corner at the foot of the roof.** Suppose $C$ or $D$ is a right angle. Its incident lengths sum to at most $u+z+d$, half the perimeter. At least one neighboring angle must be obtuse. Indeed, place the two incident sides on the positive axes with endpoints $(a,0)$ and $(0,b)$. If both neighboring angles were nonobtuse, the remaining convex chain from $(a,0)$ to $(0,b)$ would start without moving right and end without moving down. Its directions turn monotonically between those bounds, so it moves only left and up. With three distinct sides it has a sloping segment. Its length is then strictly smaller than $a+b$, contrary to the half-perimeter inequality.

If $E$ is obtuse, choose it. Its trial value two precludes a nonexceptional junction. Otherwise, after removing the right angle and $E$, the three remaining angles have sum at least four. Any two of them have sum greater than two, since the third is strictly less than two. The obtuse neighbor therefore has no supplementary angle at a change of axis.

In both cases the chosen obtuse angle is on an open wall, since it cannot fit in a frame corner. Two obtuse angles cannot fit at the same wall point. Nor can the same obtuse angle serve two frame corners, since then both its incident sides would lie on the same wall. The nonexceptional frame corners therefore require distinct exceptional wall points. Counting the frame corners that were themselves exceptional gives at least four exceptional vertices in all, contradicting the bound of two. This proves Theorem B.
