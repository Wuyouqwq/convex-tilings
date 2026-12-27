# Pythagorean triangles at all heights

Fix a primitive Pythagorean triple $p<q<L$ with $p^2+q^2=L^2$. A tile is the corresponding right triangle. Let $\langle\cdot\rangle$ denote nonnegative integer combinations and write

$$
\mathcal S=\langle p,q\rangle,\qquad
\mathcal H=\langle p,q,L\rangle,\qquad
\mathcal W=\mathcal S\cup(p^2+\mathcal H).
$$

Each wall belongs to $\mathcal H$ since it is a sum of whole tile sides. By the [leg divisibility argument](Triangles.md), each leg divides at least one dimension, possibly the same one. When both dimensions belong to $\mathcal S$, these conditions suffice. Assign the two legs to different dimensions and use a rectangular grid if possible. If both are assigned to one dimension, it is a multiple of $pq$. Write the other dimension as a sum of legs and tile each resulting strip by diagonal cuts in $p\times q$ rectangles.

If a width $m$ lies outside $\mathcal S$, neither leg divides it, so the height must be $pqk$ for a positive integer $k$. In particular only one dimension can lie outside $\mathcal S$. Choosing $0\le b<p$ with $bq\equiv m\pmod p$ gives $m\le bq-p\le pq-p-q$.

**Theorem.** For each of the finitely many $m\in\mathcal H\setminus\mathcal S$, the set

$$
K_m=\{k\ge1:\ m\times pqk\text{ admits a tiling}\}
$$

is computable as an empty set or a finite table of arithmetic progressions. With

$$
H_m=\left\lfloor\frac{4mL}{pq}\right\rfloor,\qquad
V_m=(12L)^{H_m},
$$

a nonempty table has a modulus $d_m\le V_m$ and least representatives $r_{m,j}<d_m V_m$ in its attainable residues, with $r_{m,0}=0$ by convention. For $k>0$, membership is equivalent to the presence of residue $j=k\bmod d_m$ and $k\ge r_{m,j}$. The tile count is $2mk$.

## 1. A band that passes beyond the two-leg semigroup

For any integer $s\ge1$ the box $(p^2+sL)\times pq$ has a tiling. Take the triangle with vertices $(0,0),(p^2,0),(0,pq)$ and its half-turn about the box center. Each is a copy at scale $p$ and splits into $p^2$ tiles by equal subdivision and parallels to the sides.

The intervening parallelogram has side vectors $su,Lv$ with

$$
u=(L,0),\qquad v=(-p^2/L,pq/L).
$$

For $0\le r<s,\ 0\le t<L$, take the cell based at $(p^2,0)+ru+tv$ spanned by $u,v$. Cut along its $u+v$ diagonal. The lengths of $u,v,u+v$ are $L,p,q$, respectively, so each cut gives two congruent tiles. There are $2p^2+2sL$ tiles altogether. Additional widths in $\mathcal S$ can be appended and the entire box stacked. Thus every positive width in $\mathcal W$ occurs at height $pq$.

For $p=5,q=12,L=13,s=1$, the construction yields **$38\times60$ with 76 tiles**. Here $38=5i+12j$ would require $j\equiv4\pmod5$, impossible with $0\le j\le3$. Even though all lengths are integers, no subdivision into strips of widths from the two legs can account for this example.

## 2. A finite set of sections

Use the strip $0\le x\le m$. At integer height $j$ record the set of all tiles with interior crossing $y=j$, translated down by $j$. Store the coordinates of their vertices, without labels. The bottom and top states are empty.

Two observations make the state set finite.

1. Along any maximal continuous straight internal seam, both sides start and end at the same extremes, with whole tile edges on each side. Otherwise the seam continues. All edge lengths are integers. Hence any two endpoints on the seam have integer signed separation along it, even if one is a T-junction.
2. Every tile meeting a given horizontal line lies in a band of height $2L$ about that line. Area bounds the number with interior met by $H_m$.

Here is an enumeration independent of the final height. Include the empty state. To enumerate the rest, list possible chains cut by the line $y=0^+$, meaning every sufficiently small positive ordinate. Endpoints of a section are affine in that ordinate, so compare constant terms first and slopes second. The chain includes the desired state and possibly tiles starting at zero.

- The first tile has a side of length $\ell\in\{p,q,L\}$ on the left wall. Its lower endpoint has ordinate in $1-\ell,\ldots,0$ by summing the wall edges. There are at most two orders for the remaining sides, giving at most $6L$ choices.
- At the right end of the current section, either the chain reaches the right wall or it crosses a nonhorizontal side of length $\ell$. Orient this side upward. The adjoining side has length $\ell'$ and its lower endpoint differs by an integer step $\delta$ along the line, with $-\ell'<\delta<\ell$. For each length and offset there are at most two third vertices on the opposite side. This gives at most $12L$ choices.
- Require consecutive positive sections, containment between the walls and disjoint interiors. Stop after at most $H_m$ tiles. Discard incomplete chains. Remove tiles only tangent to $y=0$ and identify equal vertex sets.

All calculations are rational. From a known rational unit vector along an edge, the parallel displacement to a third vertex follows from the cosine rule and its normal distance is $pq/\ell'$. The first edge is vertical. The number of states is bounded by

$$
1+6L\sum_{i=0}^{H_m-1}(12L)^i\le V_m.
$$

Extra states need not extend to a full tiling. The transition test deals with this issue.

## 3. Gluing unit layers

For states $U,V$, translate $V$ up by one to $V^+$, and form $Z=U\cup V^+$, merging only identical triangles. Draw an arrow $U\to V$ exactly when

1. the members of $Z$ strictly crossing height zero are exactly $U$, and those strictly crossing one are exactly $V^+$,
2. the triangles stay between the two walls and have disjoint interiors, and
3. the sum of their areas clipped to $[0,m]\times[0,1]$ is $m$.

The minimum width of a triangle over all directions is its shortest altitude. Indeed, between successive changes of the supporting vertices its projected width is a positive sinusoid and has no interior minimum. The minimum thus occurs with a supporting side. Here it is $pq/L>1$. Consequently every tile entering an open unit layer crosses at least one of its two boundary lines strictly. Every actual tiling therefore gives a walk from the empty state back to itself.

Conversely, restore each state along a returning walk to its recorded height. A tile crosses a consecutive interval of integer heights. The first test propagates the identical tile through every one of those states, and the empty end states prevent escape from the box. Any positive-area overlap would meet an open unit layer and contradict the second test there. The third test leaves no hole, since a nonempty relatively open complement of finitely many closed triangles has positive area. Thus each returning walk determines exactly one tiling, and its recorded states recover the walk.

For the zero-one adjacency matrix $T$ and empty state $o$, the number of unlabelled tilings at integer height $n$ in fixed coordinates is $(T^n)_{oo}$. Including the empty tiling, its generating series is the rational function

$$
\left((I-zT)^{-1}\right)_{oo}.
$$

This counting argument applies to any fixed positive integer width.

## 4. From walks to all heights

On the same vertices, replace the transition relation by existence of a walk of exactly $pq$ steps. In this graph the positive return lengths at $o$ are exactly $K_m$. If there is no return, the table is empty. Otherwise let the shortest positive return have length $d_m$. It can be chosen with no repeated intermediate vertex, so $d_m\le V_m$.

Augment each vertex by a counter modulo $d_m$, incremented on each step. Breadth-first search from $(o,0)$ gives $r_{m,j}$ as the first distance to $(o,j)$, omitting unreachable residues. This takes values below $d_m V_m$. Any length in that residue is at least this distance. Conversely one can append arbitrary copies of the shortest positive return, proving the claimed test. In particular a width admitting any height has a witness of height at most $pqV_m$.

This is a finite decision procedure. Its bound grows rapidly with the hypotenuse, and the proof does not require building large graphs.

## 5. Open conjectures

The following claims concern all primitive Pythagorean triples. Neither is needed for the finite decision procedure.

- **Width conjecture.** The positive widths admitting some rectangular tiling are exactly the positive members of $\mathcal W$. Equivalently, $K_m$ is empty for $m\in\mathcal H\setminus\mathcal W$.
- **Height conjecture.** For every $m\in\mathcal H\setminus\mathcal S$, if $K_m$ is nonempty then $1\in K_m$.

The width conjecture implies the height conjecture by the band construction. A return period of one by itself would not settle the height conjecture. The lengths of all positive returns can have greatest common divisor one without allowing a return of length one.
