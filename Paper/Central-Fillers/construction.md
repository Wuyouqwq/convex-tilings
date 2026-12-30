# Constructing every denominator in a square

[The statements](README.md) · [The obstruction](denominators.md) · [A fixed pentagon](fixed-pentagon.md) · [The angle bound](scan.md)

Fix an odd integer $n\ge9$ and a power of two $r=2^s$, $s\ge0$. We construct a tiling with least denominator

$$
q=nr.
$$

There will be an odd number of congruent convex pentagons and only parallelograms as fillers. The pentagons may be reflected. A parallel construction uses congruent convex heptagons without reflections. In both constructions every side direction is a multiple of $\delta=\pi/(2q)$. The fact that no smaller denominator works for the *equations* will require a separate argument.

Two difficulties arise in passing from lengths to a tiling. First, an identity of directed lengths must be realized using exchanges that move a boundary in only one direction. Second, the two sides of a square initially provide just two directions. We will construct two families of polygonal paths, starting at those sides, and prove an ordering inequality that leaves room in the middle for the required odd number of substitutions.

## 1. The prototile

Use an integer $i$ for the direction $i\delta$ and put

$$
h=4r,\qquad b=2r+1,\qquad
c=\frac{1-\cos(h\delta)}{\cos\delta+\cos(b\delta)},\qquad
\eta=\frac{c(\sin\delta+\sin(b\delta))}{\sin(h\delta)} .
$$

The bottom side is a horizontal segment of length one. From its left endpoint draw the upper chain with directions and lengths

$$
\begin{array}{c|rrrr}
i& h& b& 1&-h\\ \hline
\text{length}&(1-\eta)/2&c&c&(1+\eta)/2 .
\end{array} \tag{1}
$$

We have $1<b<h$ and $h\delta=2\pi/n<\pi/4$. The sum and difference formulas give

$$
\eta=\tan(h\delta/2)\tan((b+1)\delta/2).
$$

In particular $c>0$ and $0<\eta<1$. The horizontal displacement is $\cos(h\delta)+c(\cos\delta+\cos(b\delta))=1$ and the vertical displacement is $-\eta\sin(h\delta)+c(\sin\delta+\sin(b\delta))=0$. Strictly decreasing slopes give a strictly convex pentagon. Reflection in the perpendicular bisector of the base negates the offsets and reverses the order, keeping the lengths attached to their respective reflected directions.

For the direct version use the average of the two directional length lists. Take the offsets $\pm h$ with lengths $1/2$ each, and $\pm1,\pm b$ with lengths $c/2$ each, in decreasing order. This chain has the same endpoints and gives a reflection-symmetric convex heptagon. A single expansion now produces both signs of each offset.

## 2. Paths and permitted exchanges

Write $m=\lfloor q/2\rfloor$ and use the interval of letters

$$
I=\{-m,-m+1,\ldots,2q-m-1\}.
$$

These are $2q$ consecutive directions, exactly one of each antiparallel pair. Their projection on the bisector of the first and last directions is strictly positive, since the angular span is $\pi-\delta$. Use that bisector as a temporary horizontal axis and its counterclockwise quarter-turn as vertical. A word of letters with attached positive lengths is a polygonal path read from left to right in these coordinates. Its letters are ordered by slope. We write $i(a)$ for a segment of length $a$ and $RX$ for the reverse list of a word $X$, keeping the same directions and lengths.

Consecutive equal letters can be split or merged at will. We allow two upward operations.

1. Exchange adjacent $i(a)j(b')$ with $i<j$ into $j(b')i(a)$. The region added is a nondegenerate parallelogram.
2. Replace the increasing lower chain of a rotated target by its decreasing upper chain, both read from left to right. In particular, when $k-h,k+h\in I$, we can expand a unit $k$-segment into (1) with $k$ added to every letter. In the pentagonal version its mirror image is also available.

The operations preserve both endpoints. Each increases the height precisely on the open interval of its substitution, in the sense that the new path lies strictly above the old one there. We aim to pass from

$$
0(L)\,q(L)\quad\text{to}\quad q(L)\,0(L),
$$

the two boundary paths of a square. Any finite sequence of the above operations between them gives an actual tiling. On every vertical line the successive heights divide the interval inside the square into adjacent intervals. The regions have disjoint interiors, and taking their closures includes the boundary. In particular, there is no need to impose any edge-to-edge condition.

A half-turn of an upward operation $X\longrightarrow Y$ gives the upward operation $RY\longrightarrow RX$. A downward operation is the reverse of an upward one. Thus descending exchanges and expansions into increasing lists are available in a growth process starting from the upper path. Reversing the letters of an entire downward process makes it an upward process, with the same number of targets.

## 3. A central substitution with exactly $n$ targets

Take $n$ rotations of the target by $ah\delta$, $a=0,\ldots,n-1$. Read the lower and upper chains using $I$. Over the $n$ copies, the lower and upper lists have equal total length at each letter.

To verify this, first use directed indices modulo $4q$, writing $E_i$ for a formal unit at index $i$. In counterclockwise order the difference between the forward bottom and the forward upper list of the original pentagon is represented, with antiparallel indices interpreted as negatives, by

$$
E_0-\tfrac{1-\eta}{2}E_h-\tfrac{1+\eta}{2}E_{-h}
      -c(E_1+E_b).
$$

To read lower minus upper after rotation, reduce each term to $I$ by changing $E_{i+2q}$ into $-E_i$. This is valid even when the original bottom side is no longer on the lower chain. A counterclockwise side going forward is a lower segment, and one going backward gives the negative of an upper segment.

Adding the $n$ shifts by $ah$ spreads each term over its full residue class modulo $h$, since $nh=4q$. The first three terms cancel. The last two classes interchange under $i\mapsto i+2q$, because

$$
2q\equiv 2r\pmod h,\qquad b-1=2r .
$$

They cancel on reduction to $I$. Negating offsets gives the same identity for the reflected list. Averaging proves the heptagon identity.

Collect the lower chains of these $n$ copies and sort their combined lengths in increasing order, giving a word $S$. From $S$ we can reach any prescribed ordering of these lengths by upward exchanges, splitting the letters as necessary. In particular we can concatenate the lower chains. Replace each by its upper chain and then sort in decreasing order. The result is

$$
S\longrightarrow RS \tag{2}
$$

using exactly $n$ targets. What remains is to insert (2) into a path from one square boundary to the other.

## 4. Two paths that force the denominator

From a pure $0$-segment we can generate words by upward operations. From a pure $q$-segment we can generate words by downward operations. Words generated on the same side can be concatenated by starting with the sum of their initial lengths. Whenever a letter occurs, enough repetitions and a sort in the permitted direction give a segment of that letter longer than one. Thus we can expand a unit of it while retaining some of that letter and all the other letters. The initial lengths can always be integers, starting with a unit interval and using concatenations.

We require one particular word $G$ generated upwards from $0$. In its construction use only the handedness in (1), or only the heptagon.

* Expand a $0$-segment to get a subsegment of direction $h$ directly.
* Independently start at $0$ and follow the child of offset $+1$ for $h$ successive expansions. Before each step repeat and sort as necessary to obtain unit length, taking the next unit segment to overlap the tracked subsegment in positive length. All centers $0,\ldots,h-1$ are legal, since $m\ge h$ and $2h\le\max I$.
* Concatenate the two results and sort in decreasing order, so their $h$-segments are in one run. Append a decreasing word whose first letter exceeds $h$. Such a letter results from expanding $0$ and then $1$. Move this first letter to the left across all letters smaller than $h$ in the preceding word. Exchange it with the **entire merged $h$-segment in one parallelogram**. Call the resulting word $G$.

We claim that whenever the construction of $G$ is included in the planned odd tiling, every common denominator of the equations must be a multiple of $q$. Use the correspondences given by the prescribed copies. For any solution of the equations, take the corrections $D$ of the [correction and balance lemmas](denominators.md). Let $\tau_j$ be the difference in correction from the unit base to the side with offset $j$ in an expansion of the chosen handedness. This difference depends only on the corner positions of the prototile. An exchange carries the correction on each tracked segment to its new position, since opposite sides of the parallelogram have equal corrections. Positive overlap with a whole side transmits its correction even at a T-junction.

In the two-entry balance of a single target, a partner of the unit base must have offset satisfying

$$
j/q\in4\mathbb Z_{(2)},\quad\text{equivalently}\quad 4r\mid j .
$$

The only choices are $h,-h$. Each length is less than one, so both sides must participate. Equality of the second entries gives $\tau_h=\tau_{-h}=0$. The two initial $0$-segments have correction zero on the frame. The one parallelogram covering both final $h$-segments equates the corrections reached by the two paths. Hence

$$
h\tau_1=\tau_h=0 .
$$

On the target boundary, traversing the unit base to the right and the upper chain backwards, the actual turn from the base to the offset $+1$ side is $2+1/q$ in right angles. The corresponding formal sum equals this number, since $\tau_1=0$. Any common denominator must therefore be divisible by $q$. All sides used in the construction lie on the $\delta$ grid, so the true turns supply denominator $q$. It remains to realize both $G$ and (2) in the same tiling.

## 5. When letters first appear

Two families of words will make the one-way exchanges possible. Put

$$
u=m-h,\qquad v=q-m-1-h,\qquad
E=\{-h,-b,-1,0,1,b,h\}.
$$

Then $I=[-h-u,q+h+v]\cap\mathbb Z$, $u,v\ge0$, $|u-v|\le1$, and $u+v+1=q-2h\ge r$. For any available center $k\in[-u,q+v]$, we can produce all letters $k+E$ and keep earlier letters. Use repetitions, reserve some of $k$, and make both choices of handedness for pentagons. The heptagon needs just one choice.

**The $0$ side.** Starting at $0$, expand all centers $-u,\ldots,v$ in a preliminary stage numbered zero. The steps $\pm1$ let us work outwards from $0$. Next expand the centers $j=v+1,\ldots,q+v$ in order, assigning to center $j$ stage number $4\cdot3^j$. Record the finite word obtained at each stage. The union of the translates of $E$ by these centers covers $I$. In fact even the intervals given by offsets $-h,0,h$ overlap or abut.

**The $q$ side.** Start instead at $q$ and work downwards in the coordinate $i'=q-i$. Use the preceding prescription with $u,v$ interchanged. The set of offsets is symmetric. Both procedures use only the listed centers of expansion. Repetitions and sorting introduce no new letter.

Let $a_i,b_i$ be the first stage numbers at which the letter $i$ appears from the two sides, respectively. We prove

$$
(b_i-a_i)-(b_j-a_j)\ge4\qquad(i<j). \tag{3}
$$

The first $q$ letters, called the low half, have $i\le h+v$. From the $q$ side the first possible center in the reversed coordinate is $q-i-h\ge u+1$. It reaches $i$ by the longest step, giving

$$
b_i=4\cdot3^{q-i-h}.
$$

We show $a_i\le b_i/3$. If $i+u\ge h$, the center $i-h$ is in $[-u,v]$, so $a_i=0$. Otherwise choose consecutive elements $e<e'$ of $E$ with $e\le i+u<e'$. The letter $i$ is obtainable from center $i-e$. This center is at least $-u$, and

$$
2i-e\le 2e'-e-2u-2\le 6r-3-2u\le5r-1<q-h.
$$

Indeed the maximum of $2e'-e$ for consecutive elements is $2h-b=6r-1$, and $2u\ge r-2$. It follows that $i-e<q-i-h$, giving the claimed bound on its stage. On the low half the difference $b_i-a_i$ lies between $2b_i/3$ and $b_i$. These intervals are strictly decreasing and positive. The reversed construction gives strictly decreasing negative differences on the high half. All stage numbers are multiples of four. This proves (3).

## 6. Controlling every prefix

Add $G$ as a last word on the $0$ side, with stage number $T$ larger than all stage numbers used so far. This leaves (3) unchanged. Fix a large positive integer $M$. On each side separately concatenate batches numbered $t=0,\ldots,T$. Batch $t$ contains $M^{t-a}$ copies of each recorded word of stage $a\le t$, in any fixed order. Write $U$ for the result on the $0$ side and $V$ for that on the $q$ side. Their initial lengths are integers.

Write $A_i,B_i$ for the total lengths of letter $i$ in $U,V$. The earliest word containing $i$ gives a positive lower bound, and a geometric sum gives the upper bound in

$$
A_i\asymp M^{T-a_i},\qquad B_i\asymp M^{T-b_i}.
$$

The comparison constants depend only on the finitely many recorded words. For $i<j$, (3) therefore gives, for all sufficiently large $M$,

$$
\alpha=\frac{A_j}{A_i}<\frac{B_j}{B_i}=\beta . \tag{4}
$$

We need an inequality also at the very beginning of the paths, where their asymptotic slopes alone say little. Take any finite prefix of the repeated word $U^\infty$, allowing a cut inside a segment. Give it time $t$ equal to the batch number if it ends in the first copy. For an end in copy $l\ge2$ use $t=T+\log_M l$. Denote the amount of letter $i$ in the prefix by $p_i$. There are constants $c_0,C_0>0$ independent of $M\ge2$ and of the prefix such that

$$
c_0 M^{t-a_i-1}\le1+p_i,\qquad
1+p_i\le C_0 M^{t-a_i}\quad\text{if }p_i>0 . \tag{5}
$$

For the first lower bound, use the complete preceding batch if $t>a_i$, and use one otherwise. The first-copy upper bound follows by summing batches up to $t$. In later copies bound the prefix between $l-1$ and $l$ full copies and use $l-1\ge l/2$. This also proves the analogous bounds for $V^\infty$, writing $s,p'_i,b_i$ in place of $t,p_i,a_i$ and using common constants.

Choose $M>C_0/c_0$ large enough also for (4). If $p_j>p'_j$, the lower bound for $V$ and upper bound for $U$ at $j$ give

$$
s-t<b_j-a_j+2.
$$

If $p_i<p'_i$, the other two bounds give $s-t>b_i-a_i-2$. For $i<j$ these inequalities cannot hold together by (3).

For a word $X$ and a fixed pair $i<j$, let $F_X(p)$ be the amount of $j$ before the point at cumulative length $p$ of the letter $i$. Use values of $p$ internal to $i$-segments, avoiding the finitely many cuts in any finite prefix being compared. The preceding conclusion gives

$$
F_{U^\infty}(p)\le F_{V^\infty}(p). \tag{6}
$$

Indeed if the reverse strict inequality held, moving the first cut a little earlier along its $i$-segment would make both forbidden inequalities hold.

**Exchange criterion.** For finite words $X,Y$ with equal total length at each letter, upward exchanges alone take $X$ to $Y$ exactly when $F_X(p)\le F_Y(p)$ for all $i<j$ and all such $p$.

An exchange can only increase the amount of a larger letter before a given point of a smaller letter. Conversely, subdivide each letter using the union of its cumulative endpoints in both words. Each resulting segment is identified by its letter and its own interval of cumulative lengths. No larger segment that originally preceded a smaller one ever has to go behind it, by the assumed inequalities. Move the segments to the front successively in the desired final order. Each crosses only smaller letters, proving sufficiency.

## 7. From the two boundary paths to the central word

Repeat $U$ and $V$ independently to equalize their integer initial lengths. Denote the common length by $L_0$, and use the same letters for the repeated words and their new totals. Inequalities (4) and (6) persist. With a second large integer $k$, put

$$
W=U^k(RV)^k,\qquad RW=V^k(RU)^k,\qquad T_i=k(A_i+B_i).
$$

Starting with the lower boundary of the square of side $kL_0$, grow $U^k$ on the $0$ part and $(RV)^k$ on the $q$ part as in §2. We reach $W$. The half-turn of this process takes $RW$ to the upper boundary, using exactly the same number of targets.

For a fixed pair $i<j$, the graph of $F$ in repeats of a fixed word differs from its slope times $p$ by at most the total amount of $j$ in a single copy. Thus, with errors bounded independently of $k$,

$$
\begin{aligned}
F_W(p)&=\max\{\alpha p,\ T_j-\beta(T_i-p)\}+O(1),\\
F_{RW}(p)&=\min\{\beta p,\ T_j-\alpha(T_i-p)\}+O(1).
\end{aligned} \tag{7}
$$

The change of slope occurs at $kA_i$ for $W$ and $kB_i$ for $RW$. Taking the four differences between the two pairs of affine expressions shows that the second main term minus the first is

$$
(\beta-\alpha)\min\{p,T_i-p,kA_i,kB_i\}.
$$

It exceeds both errors combined outside fixed neighborhoods of the endpoints for large $k$. In the initial neighborhood both prefixes consist of repetitions from $U$ and $V$, so (6) applies. Near the end read the remaining lengths backwards, interchanging the two words and subtracting from $T_j$. Again (6) gives the required order. Hence $F_W\le F_{RW}$ for every pair and all sufficiently large $k$.

We need more than the resulting exchange from $W$ to $RW$. Write $s_i$ for the amount of $i$ in the fixed central word $S$. In the cumulative interval of each letter mark its middle part

$$
\left[(T_i-s_i)/2,\ (T_i+s_i)/2\right].
$$

If $s_i=0$ keep the midpoint as a dividing mark. At every $p=T_i/2+O(1)$ the first main term of (7) is below $T_j/2$ and the second above it by amounts growing linearly with $k$. This follows from $\alpha<T_j/T_i<\beta$. The margin is uniform over any fixed bounded offsets from the midpoint. Thus all the marked $i$ lengths precede all the marked $j$ lengths in $W$ when $i<j$, and the order is reversed in $RW$. The inequalities also hold on both sides of a zero-length dividing mark.

Divide each letter into its early, middle and late parts. Stably sort the segments of $W$ by these three groups. This takes only upward exchanges. Indeed, for a larger letter $j$ to be forced behind a smaller one $i$ it would have to belong to the middle or late group while $i$ was early or middle. Such a $j$ could not already precede that $i$, by the strict separation of the middle parts in $W$. The resulting word is $L S H$ for some words $L,H$.

Apply (2), giving $L(RS)H$. We can now exchange upwards to $RW$. Within the early group and within the late group, the original order comparisons follow from $F_W\le F_{RW}$. Within the middle group the desired order already holds. If a larger letter is in an earlier group than a smaller one, its precedence is preserved in $RW$ by the reversed separation of the middle parts. The exchange criterion proves the assertion.

The square has now been tiled. Its two outer processes contribute equal target counts. The middle contributes the odd number $n$, and the first outer process includes the construction of $G$. Section 4 therefore forces the least denominator to be exactly $q$. All angles are on the prescribed grid and the targets are nonrectangular. This proves sharpness in both Theorems A and B. The remaining value $d=1$ is realized by a square alone. $\square$
