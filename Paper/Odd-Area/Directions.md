# Balancing lengths with square-root weights

[Theorems](README.md) · [Rotational symmetry](Rotation.md) · [One centrally symmetric filler](One-Filler.md)

## A weighted compass

Let $P_1,\ldots,P_n$ permute the $2^k$ equally spaced points of a circle by rotations or reflections. Let $a_i$ be positive integers with odd sum. Then

$$
\sum_{i=1}^n \sqrt{a_i}\,P_i
$$

is invertible over the reals.

**Proof.** First work over the field of two elements, giving weight one to the odd $a_i$ and zero to the others. Suppose an entry vector is in the kernel and is nonzero. Add opposite entries to pass to a circle of half the size. The induced symmetries respect this operation, so the shorter vector still solves the equation. If all the sums are zero, opposite entries agree. Keep the common value in each pair instead, obtaining a nonzero solution. In either case we can go on to a single point, where an odd number of ones would add to zero.

Now put $F(X)=\det(\sum_i X_iP_i)$ and take the product

$$
\prod_{\epsilon\in\{-1,1\}^n} F(\epsilon_1 X_1,\ldots,\epsilon_n X_n).
$$

This integer polynomial is even in each variable, so it is an integer polynomial in the squares. Modulo two it is $F(X)^{2^n}$. Substitute $X_i^2=a_i$. The product is an integer, and its reduction modulo two can be evaluated by substituting $X_i=a_i\bmod2$, since squaring fixes both field elements. The first paragraph makes it odd. In particular, none of its real factors can vanish at $X_i=\sqrt{a_i}$. No independence among the square roots is required. $\square$

## Varying the turns

Take a right angle as unit and take directions modulo four. Traverse each piece counterclockwise. Use a variable $x_j$ for each exterior turn at a genuine corner. Split sides at junctions when adding lengths, with turn zero at the new subdivision points. The **sides** themselves are maximal straight segments.

Impose the following equations.

* The turns on each piece sum to four.
* At a vertex, discard any straight angles. If the remaining $b$ interior angles have sum $h$, require the sum of the corresponding turns to be $2b-h$. At a frame corner $h=1$. At a point on a wall $h=2$. In the interior $h=4$ unless a side runs straight through, in which case $h=2$.
* Choose a similarity from the prototile to each designated tile and identify the variables of corresponding corners. Keep the turns of rectangular fillers equal to one in Theorem A. On each rotational filler identify turns corresponding under the prescribed rotation. In Theorem B impose only equality of opposite turns on the filler, even if it happens to be a rectangle.

Call the real solution set $V$. It contains the true turns $\alpha$. There is no sign restriction on the other solutions. All the equations have rational coefficients, so there is a rational solution.

The turns determine compatible formal directions. To see this, join the midpoints of successive boundary segments inside each tile by arcs, using disjoint interiors for the arcs. On the arc across corner $j$ write $x_j-\alpha_j$ in the direction of traversal, with the opposite sign on reversal. Use zero at a subdivision. The resulting plane graph is connected by adjacency across segments. Its bounded faces run around pieces or around interior vertices of the tiling. The sum around either kind is zero by the first two sets of equations. Hence the sum around any circuit is zero.

Start with correction zero at a boundary midpoint and add along paths. All boundary corrections are zero by the vertex equations there. Add the correction at each midpoint to the true direction of its segment. Opposite orientations still differ by two, and a turn at $j$ now adds $x_j$.

## Labels and area

For a rational solution choose an odd integer $q\equiv1\pmod4$ clearing the odd parts of all denominators, for instance the square of their product. Multiply the formal directions by $q$ modulo four and call the results *labels*. Starting on the frame and using the increments $qx_j$, we see that every label belongs to a common compass with $2^k$ points. The four frame directions have kept their original labels $0,1,2,3$.

For each piece form a vector indexed by compass points. At label $s$ put the total length with this label minus the total with label $s+2$. The vectors sum to zero by cancellation on internal segments and on opposite sides of the frame. Each filler has vector zero. Its half-turn pairs equal sides, and the turns between them sum to two, since the two halves of the turn sequence agree.

The designated tiles have the vectors of one unit-area prototile, permuted by compass symmetries and multiplied by $\sqrt{a_i}$. Under reflection we must reverse the order of traversal as well, which adds a half-turn to the reflected directions. Subdivision points need not correspond because the label is constant along each whole side. The weighted compass lemma now gives **zero on every piece separately**.

Keep the steps with labels $0,1,2,3$, using their true lengths and sending them east, north, west and south respectively. Replace every other step by zero. Every walk closes. As before, addition around the tiles inside a circuit gives zero displacement. Starting from the lower left corner we can therefore assign formal coordinates $(X,Y)$ to all vertices, leaving the frame fixed.

For each piece put

$$
J=\sum_{\text{north}}X\ell-\sum_{\text{south}}X\ell,
$$

where $\ell$ is the step length. This is signed area even for a self-crossing walk. A change of origin has no effect. Cancellation along interior edges gives

$$
\sum J=\operatorname{area}(\text{frame})=\sum A,
$$

where $A$ denotes ordinary area. The central issue is whether an individual $J$ can exceed $A$.
