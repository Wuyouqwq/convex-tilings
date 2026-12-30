# Following the moving boundary

[The statements](README.md) · [The target and its two chains of sloping sides](scan.md)

This completes Theorem C. We retain the notation of [the base and its opposite chain](scan.md#3-the-base-and-its-opposite-chain). The base has length $L$. The chain parameters increase strictly from $-a$ to $b$, with $0<a,b<1$ and $a+b\le1$. There are at least two negative and two positive parameters. On each side of zero at least one parameter belongs to $4B$, where $B$ consists of the rationals with odd denominator. We call these sides partners. Every chain side is shorter than $L$, and one with parameter $\pm2/3$ is shorter than $L/2$. A perpendicular arm $D$ may occur at one end of the base.

## 6. The order in which we visit pieces

Choose $\varepsilon>0$ sufficiently small that $h=y+\varepsilon x$ increases with $y$ on every nonhorizontal side, with distinct values at all distinct vertices. For pieces with overlapping open $h$-intervals, order them from left to right along their common level lines, using increasing $x$ on each such line. The order cannot switch on the overlap. These comparisons are acyclic. Three mutually overlapping intervals have a point in common. A longer shortest cycle would have a chord, since the two neighbors of an interval with least right endpoint overlap just to the left of that endpoint.

Take any total order extending the comparisons and visit the pieces in that order. On each level line the visited part of the frame is an initial interval starting at its left end, possibly empty. Use the left endpoint itself for an empty interval. The right ends of the intervals, in order of increasing $h$, trace the **frontier**. At the finitely many levels containing vertices use the closed polygonal paths obtained from the adjacent levels. No side is contained in a level line. Visiting one piece replaces its left boundary chain by its right boundary chain, since on each intervening level the piece supplies exactly the next interval.

Measure frontier directions counterclockwise from north in right angles. Vertically up is $0$, horizontally right is $-1$, and sloping segments have directions in $(-1,0)\cup(0,1)$. The initial frontier consists of $0,-1$ and the final one of $-1,0$. We can merge consecutive segments with the same direction, but always retain their origins and lengths. Convexity makes each replacement take a strictly decreasing run of directions to a strictly increasing run. The run may start or end partway along a longer straight segment.

For a centrally symmetric filler the operation reverses the selected run with its lengths. A rectangle exchanges two directions differing by one. Every other filler reverses at least three directions. For a selected run $d_1>\cdots>d_k$ the gaps

$$
d_1-d_2,\quad d_2-d_3,\quad\ldots,\quad d_{k-1}-d_k,\quad
2-(d_1-d_k)
$$

are the exterior turns of one half of the filler. Each is at most $2/3$.

## 7. What a target needs

When the input chain of a target contains a vertical base, it outputs the increasing chain of parameters $y_i$. For a reflected copy the parameters are negated and read backwards. A perpendicular arm $D$, if present, is horizontal and is taken in or given out at one end. Call this operation an *insertion*.

**Any other target needs either a sloping input base of length $L$ or two sloping input directions of the same sign.** To see this, suppose the base is on the output side or is horizontal. Write $\theta\in[-1,1]$ for its direction in counterclockwise boundary traversal, measured from north. For a reflection use the negated reversed chain and interchange $a,b$. The chain sides with $-1<\theta+y_i<1$ are input segments, read in reverse boundary traversal.

If $\theta>a$, the negative parameters provide two positive input directions. At $\theta=a$ take the second negative parameter and any positive parameter other than the last. The inequality $a+b\le1$ makes both resulting directions strictly between zero and one. For $\theta\le-b$ the argument is reversed. In the remaining interval all the chain sides are inputs, with at least four different directions and at most one vertical direction, which again gives two of the same sign.

It will therefore suffice to prove the following invariant after any sequence of insertions and filler reversals.

* A strictly decreasing run has at most one positive and at most one negative sloping direction.
* A contiguous straight run of sloping segments has total length less than $L$.

These two assertions control the *number* of required directions and the *amount* of one direction separately. The length assertion must include segments that have joined after partial reversals.

## 8. The possible reversals

Put $M=\max(a,b)$ and $A=1-M$. Call the directions $\pm M$ extreme. The part of an inserted chain left after deleting its extreme directions will be called its inner chain. Its first direction is still negative and its last positive, since each sign originally occurred at least twice. If the inner chain contains a vertical segment, call it an inner vertical. All other vertical segments and all horizontal segments are called external.

We prove the invariant by induction together with a list of possible filler reversals involving sloping directions. The only such lists are

$$
(M,-A),\qquad (A,-M),\qquad (M,0,-M). \tag{8}
$$

The third requires $M=2/3$ and the vertical segment must be external. We will also show that every insertion takes its base from an external vertical. Initially all of this is immediate.

### The order left after deleting extremes

Assume all earlier reversals involving sloping segments are on the list and all earlier insertions use external verticals. After deleting extreme directions the inner chains remain intact and contiguous, separated by possibly empty strings of external segments. Indeed a two-direction reversal in (8) leaves at most one direction after deletion, and a three-direction reversal leaves only its original vertical. An inner vertical is still separated from the nearest external segments by inner slopes of both signs, one on either side. It is shorter than $L$ and cannot be part of a longer vertical run. Hence any next insertion must again use an external vertical.

A decreasing run can use at most one direction from an inner chain. When it passes from one inner chain to the next it can use only the positive end of the first and the negative beginning of the next. In particular, inner sloping segments from different chains cannot join into one straight run.

### A segment separating two slopes

It remains to exclude adjacent directions $M,q$ with $0<q<M$, and their negative counterparts $-q,-M$. We can follow arbitrarily small subsegments through the operations. Two surviving subsegments already in weakly increasing order can never switch order, because a reversal acts on strictly decreasing directions. In one insertion the direction $q$ precedes $M$, so the forbidden adjacency cannot come from that chain alone.

If $M,q$ come from different chains, choose a negative direction $r$ in the chain of $q$. For $M\ne2/3$ choose $r\ne-A$, possible since there are two different negative directions. For $M=2/3$ take a negative partner. It is neither $-M$ nor $-A$, since neither $2/3$ nor $1/3$ belongs to $4B$. By the induction list this $r$ cannot pass an external segment or be passed by $M$.

If $M$ precedes $q$ now, it did so as soon as both were present. The chosen $r$ then lay between them. If the chain of $q$ was inserted later, it brought $r$ with it. If the chain of $M$ was inserted later, no external vertical had ever entered the interval from $r$ to $q$, so the insertion could not have occurred inside that interval. The intervening $r$ can pass neither of the two segments. Thus the adjacency is impossible. Reversing order and negating the directions proves the negative counterpart. Two decreasing slopes of one sign would necessarily include such an adjacent pair, since there is no frame direction strictly between them. This proves the first assertion of the invariant.

For $M\ne2/3$ the same argument with $q=M$ and different chains shows that two positive extremes of different origins cannot join, and likewise for two negative extremes. Since no other inner slope can join a matching one from a different chain, the length assertion follows in this case.

### Reversals without a horizontal direction

A rectangle with a sloping input must exchange a positive and a negative direction differing by one. A nonrectangular filler must have at least three directions. The count just proved allows only a positive direction, zero, and a negative direction. The three gaps, each at most $2/3$, sum to two. Thus the directions must be $2/3,0,-2/3$.

In either case at least one of the two slopes must be extreme. Suppose both are inner. Their absolute values are both greater than $A$. For a rectangle this follows from their sum being one and both being less than $M$. For the triple we would have $M>2/3$. The two slopes come from different inner chains. Since $\min(a,b)\le A$, the chain on the left originally ended in $M$, and the chain on the right began with $-M$. The extreme of the later insertion was placed between the two slopes. It cannot have crossed either one. By (8) an extreme could pass an inner slope of opposite sign only at absolute value $A$. This excludes the proposed reversal.

It follows that the two-direction reversals have precisely the first two forms in (8), and that the triple requires $M=2/3$. The zero in such a triple cannot be an inner vertical. In its own chain a positive extreme started after that vertical. A positive extreme from a different chain would be separated from it by the negative partner of its chain, by the same argument as for $M,q$ above with $q=0$.

## 9. Horizontal segments and coincident extremes

The horizontal direction $-1$ can only be last in a decreasing run. If the preceding direction is nonnegative, only a vertical-horizontal rectangle exchange is possible. Indeed a nonrectangular filler would have a gap greater than $2/3$, and a rectangle needs a difference of one.

For $M\ne2/3$, every negative slope has a positive inner slope of its own chain between it and any later external segment. This was so on insertion and no earlier reversal could move a sloping segment across an external segment. An insertion also cannot put an external segment inside an existing chain. Thus a negative slope cannot immediately precede a horizontal segment. This completes the induction when $M\ne2/3$.

Assume now $M=2/3$. Each inserted chain has exactly one extreme, as $\min(a,b)\le1/3$. Let $z$ be its length, the same on every copy. We have $2z<L$ by [the length estimate](scan.md#3-the-base-and-its-opposite-chain). Choose one partner with nonzero parameter in each inserted chain and mark it. None of these marked segments participates in (8), since the extreme and the two possible smaller slopes $\pm1/3$ are not partners.

For the next part read only the marks, the extreme segments and the external segments. In each gap between consecutive marks, including the gaps at either end, maintain the following form as an additional induction hypothesis.

$$
M^p(-M)^q\, W\, M^u(-M)^v,\qquad
0\le p,q,u,v\le z . \tag{9}
$$

Exponents denote lengths and $W$ is a possibly empty string of external segments. The divisions are retained even if parts have zero length. Initially only $W$ is present.

If the direction just before a horizontal segment is negative, it must be $-M$. Deleting the extremes leaves every inner chain ending in a positive segment. The pair $-M,-1$ cannot be a rectangle exchange. A nonrectangular reversal would require at least one further direction before it. This cannot be another negative slope by the decreasing-run bound. It cannot be an inner vertical, since a positive inner slope separates it from the horizontal segment. Nor can an external vertical and the horizontal segment enclose $-M$, by the single external string in (9). Hence the additional direction would be positive and its gap to $-M$ greater than $2/3$. This excludes a reversal with both horizontal and sloping segments.

It remains to verify preservation of (9), including partial reversals.

* A rectangle exchange of frame directions changes only $W$. An exchange of two slopes in (8) does not change the recorded order in (9), since one slope is unmarked and nonextreme.
* A triple reversal must have $q=u=0$ and $W$ consisting solely of vertical segments. Its middle takes the entire intervening vertical run. If it takes a terminal part of length $\alpha$ from $M^p$ and an initial part of length $\beta$ from $(-M)^v$, the new string is

$$
M^{p-\alpha}(-M)^\beta\, W\, M^\alpha(-M)^{v-\beta}.
$$

All four lengths are still at most $z$.

* An insertion splits the external string, possibly taking in or giving out a horizontal segment at the cut. Its new mark splits the gap. A new negative extreme is at the right end of the left gap, while a new positive extreme is at the left end of the right gap. The new four exponents on the two sides are therefore

$$
(p,q,0,\epsilon_-z),\qquad(\epsilon_+z,0,u,v),
\qquad \epsilon_-,\epsilon_+\in\{0,1\},\quad \epsilon_-+\epsilon_+=1.
$$

If the external string is used up completely, keep the formal division between the two pairs of exponents. A run of identical extremes has length at most $2z<L$. A gap with no external vertical admits neither another insertion nor a triple reversal, so a merged length never has to serve as a single exponent in a subsequent triple reversal.

This proves (9) and the length assertion of the invariant. The induction is complete. By §7 no target other than an insertion can ever be visited. Each insertion introduces sloping segments, and every filler preserves the total length of sloping segments. There is at least one target, yet the final frontier has only the two frame directions. This contradiction proves Theorem C. $\square$

The proof uses the angle bound to limit consecutive gaps in a reversal and uses congruence for coincident endpoints and the common base length. It leaves open how far the angle bound can be lowered.
