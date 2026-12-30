# Four types of rows at the prime seven

**You Wu**

[One convex junction](Seven-Single.md) · [Next. The binary kernel](Seven-Single-Parity.md)

## 3. Rank and residues

Keep the notation of [§§1–2](Seven-Single.md). Thus $M$ has six rows, $p$ unfixed columns and at most three signed unit contributions per row. We know that $Mz=\mathbf1$ is consistent over $\mathbb R$ but insoluble over $R_7$, and that $[M\mid\mathbf1]$ has a left relation modulo seven with every entry nonzero.

### 3.1. Short determinants

Consider square integer matrices whose rows have sum of absolute values at most three. Write $21$ and $111$ for the lists of absolute values of the nonzero entries in a row.

* No nonzero minor of order at most two is divisible by seven. With a zero entry the determinant is a product of small entries, and without one a two-row determinant is at most five in absolute value by the product of the row norms.
* A nonzero determinant of order three divisible by seven has magnitude seven and every row is $21$ or $111$. Indeed one can expand at a row or column with one nonzero entry. For a row with two units one can first add or subtract one column from the other to cancel a unit and then expand. The sums of absolute values in the remaining rows do not increase. Either reduction would leave a smaller determinant divisible by seven. The remaining bound is $(\sqrt5)^3<14$.
* No nonzero determinant of order at most five is divisible by $49$. For a counterexample of smallest order the same reductions leave only $21$ and $111$, with at least two entries in every column. A $111$ row gives the upper bound $\sqrt3(\sqrt5)^4<49$. Otherwise every column has exactly two entries. Make a multigraph on the columns with one edge for each row. It is a disjoint union of cycles, allowing double edges. A cycle of length $s$ has two possible determinant products with magnitudes multiplying to $2^s$. Their sum is at most $2^s+1$. With at most five rows no cycle contributes a factor $49$, and two cycles contributing seven would need at least six rows.

### 3.2. The two ranks and the lift

Let $r$ be the real rank of $M$. Every nonzero minor of order $r$ is divisible by seven. Otherwise keep just its columns, put the other variables zero and solve on its rows. Consistency gives a solution of the whole system in $R_7$. If one such minor contains exactly one factor seven, then

$$
 \operatorname{rank}_{\mathbb F_7} M=r-1,\qquad
 \operatorname{rank}_{\mathbb F_7}[M\mid\mathbf1]=r. \tag{3}
$$

Indeed if the minor had rank at most $r-2$ modulo seven, integer row additions and exchanges could make two rows divisible by seven. If the augmented rank were $r-1$, replacing any one column of the minor by the right side would still give a determinant divisible by seven. Cramer's rule would cancel the only factor seven in the denominator.

Suppose $r=6$. The given augmented relation excludes (3), so every nonzero six-row minor is divisible by $49$. In one such minor the reductions of §3.1 are impossible. Every row has type $21$ or $111$ and all eighteen slots have been used, leaving no fixed slot, cancellation or other column. Thus the RN indicator makes the determinant even. Its magnitude is at least $98$. A $111$ row gives at most $\sqrt3(\sqrt5)^5<98$. In the remaining case every column has at least two entries by the given relation. The connected slot graph then gives just one six-cycle, with determinant at most $65$ in magnitude.

At the other end $r\ge3$. If $r=3$, a nonzero three-row minor uses every slot of its rows in the three selected columns and has magnitude seven. Since these rows span all rows, every other column has zero net coefficients. Each row is nonzero by consistency and extends to a row basis. Applying the same three-row argument to each basis excludes fixed and cancelled slots everywhere. Only the three selected columns remain, contradicting the nonzero binary kernel of a matrix with an odd three-row minor.

Consequently

$$
 4\le r\le5
$$

and (3) holds. In the augmented matrix choose an $r$-row minor invertible modulo seven. Prescribe integer lifts of the coefficients of the given relation $q$ on all other rows. Solve for the remaining coefficients on the chosen columns. This is possible over $R_7$ and gives the prescribed residues. The columns used span all columns over the reals. Clearing denominators by a multiple congruent to one modulo seven yields

$$
 \lambda[M\mid\mathbf1]=0,\qquad
 \lambda\in\mathbb Z^6,\qquad \lambda\equiv q\pmod7. \tag{4}
$$

All six coefficients are nonzero. Every column with nonzero net coefficients must occur in at least two rows. When $r=5$ any five rows are independent, since (4) spans the left kernel.

### 3.3. Four types

Choose any real column basis and put the other variables zero. Solving on a nonzero minor of order $r$ gives $z\in\frac17 R_7^p$. The vector $w=7z\bmod7$ is nonzero and $Mw=0$ modulo seven. This is a formal solution, which need not give the physical lengths. Reverse signs of columns as needed to use the representatives $0,1,2,4$. A fixed slot has residue zero.

Count each slot with its sign. Delete zero-residue columns and add together columns with the same nonzero residue. Any row with a zero slot disappears in this operation, because its other residues either cancel or are both zero. Call such a row **vanishing** and every other row **active**. Up to order of the slots and reversal of an entire row, the nonzero triples with sum divisible by seven are precisely the following.

| Type | Signed residues | Coefficients after merging |
|---|---|---|
| $A_1$ | $1,1,-2$ | $(2,-1,0)$ |
| $A_2$ | $2,2,-4$ | $(0,2,-1)$ |
| $A_3$ | $4,4,-1$ | $(-1,0,2)$ |
| $D$ | $-1,-2,-4$ | $(-1,-1,-1)$ |

Here $A_i,D$ denote row types. The four coefficient rows sum to zero and any three have determinant of magnitude seven. Multiplying $w$ by two modulo seven cycles the three classes. Whenever a row is reversed, reverse its weight and right side as well.

The sums of columns in the nonempty classes are real-linearly independent, since they use disjoint parts of the chosen basis. If there were fewer than three classes, a minor of full column rank in the merged matrix would be invertible modulo seven by §3.1, contrary to its nonzero residue kernel. Hence at least three types occur.

If only three occur, (4) forces the weights of each type to sum to zero. Each type then occurs exactly twice. If all four occur, their four weight sums are equal and nonzero, since some type occurs once. In particular at most two rows vanish. With two vanishing rows the active rows have the four different types and have equal weights in their displayed signs. Each residue class occupies four active slots, two positive slots in one type and two negative slots in two other types.

## 4. Recovering the original columns

For clarity, a **zero column** has every net coefficient zero. A **zero-residue column** has $w_i=0$, which is a different condition. A **free column** in this section has some nonzero coefficient but can be omitted without lowering rank.

### 4.1. No free column

Suppose $J$ is free. Choose the basis in §3.3 to omit it. It can occur only in vanishing rows and has a nonzero coefficient in at least two. Hence there are two vanishing rows $U,V$ and one active row of each type.

Both $U,V$ cannot have all residues zero, by connectivity of the slot graph. If just $U$ did, some basis column with zero residue must have nonzero coefficient in $U$, since the basis spans $J$. By (4) it must also occur in $V$. This would give $V$ two zero slots, forcing the third to be zero. Thus $U,V$ each contain exactly one zero slot, occupied by $J$. The other two slots give a difference between distinct basis columns of the same residue. They cannot cancel since the basis then vanishes on a row where $J$ is nonzero. This accounts for every slot. There is no fixed slot, cancellation or further omitted column.

**A matrix consequence with a fixed slot.** Suppose simply that six rows have three slots each, either signed occurrences of variables or fixed zeros, that every variable occurs, and that the three conditions of §1.3 hold. One fixed slot already implies a unique real solution on four or five variables, without any colour assumptions. Indeed in §3.2 the cases $r=6$ and $r=3$ both excluded all fixed slots before invoking the binary kernel. The preceding argument now excludes every free column. A zero column is impossible too. It would have to occupy a cancelling pair in some row, with its third slot a variable $L$ by consistency. The zero column lies outside the basis and has residue zero, so all three residues in the row are zero. By (4) the column of $L$ has a nonzero coefficient in a second vanishing row. That row cannot have all residues zero by connectivity, so its only zero slot is $L$. Thus neither vanishing row has a fixed slot, a contradiction. Every column is therefore independent. This proves [D260032](../../Results/Topics/G0140.md#d260032).

**Return to a putative free column $J$.** We have already shown that it requires $H=0$.

On the basis columns let the two differences have rank $b$. As they vanish upon merging into three classes, $b\le r-3$. Modulo their span the four active rows have a nontrivial relation by (4), so $r-b\le3$. Hence $b=r-3$. The $b$ independent differences form trees spanning the columns within each residue class. Indeed incidence differences are independent precisely on forests, and $r-3$ forest edges on $r$ vertices leave three components. Merge along a leaf edge by adding its column to its neighbour and expanding the difference row at the remaining unit. Iterating proves that these differences with any three active types give a minor of magnitude seven.

It follows that the binary kernel has dimension one, since there are $r+1$ columns. Its generator, the RN indicator, must be nonzero at $J$ by the odd minor omitting $J$. The same reasoning holds for every free column. Each such column is therefore RN and occupies exactly two slots in different rows.

A row containing a free column contains at least two. Indeed a real homogeneous solution nonzero there can be supported only on free columns. By the two-slot rule there are exactly two. The indicator of the free columns is consequently in the binary kernel and must equal the RN indicator. Counting slots gives $g=f$.

Here is a rank observation we will also use below. Whenever $g>0$, the pure rows have rank at least $r-g+1$, since the mixed rows satisfy (4) modulo the pure span. If this lower bound equals the number $p-f$ of unfixed single-colour columns, **no NN column can occur**. Otherwise the pure NN rows involve only NN columns and come only from cut seams. NN lengths are never fixed or complemented on a two-piece wall. Their positive uncentred lengths, adjusting column signs, solve the pure homogeneous additions, giving a nonzero kernel on those columns. This is impossible at full pure column rank.

In the present case $r-g+1=p-f$. With no NN, (2) of [§2](Seven-Single.md) gives $g\ge f+1$ since $d_2=1$, $\eta\le1$, $j\le3$ and $j>0$ implies $\ell\ge1$ when no slot is fixed. This contradicts $g=f$.

**Only one original label remains.** The two-label increments of §1 would give a homogeneous solution by §2.2. On a wall of at least three pieces containing an N subdivision, the genuine RN edge arriving at the first such subdivision has increment $\pm1$. It cannot cancel in its wall equation. A genuine term of the opposite sign in its reduced column would supply the complementary length, exhausting the wall with two pieces. Private prefixes cannot cancel a genuine name. This nonzero coefficient would give a free column. Thus every retained actual class now occurs on a cut seam.

### 4.2. Vanishing rows with cancellations

All columns with some nonzero net coefficient are now independent. Call the columns with nonzero residue **active columns**. In the cyclic residue classes $1,2,4$ write $x,y,z$ for single-colour columns (RR or NN), and $X,Y,Z$ for RN columns. A letter denotes a class and colour, so distinct names may use the same letter. We suppress signs in words such as $XXy$ when the row type determines them.

Suppose some row $U$ has three zero residues or contains opposite signs of the same column. Give priority to a three-zero row if present. Its net equation uses only zero-residue columns and cannot vanish by consistency. Thus another vanishing row $V$ is necessary by (4). Connectivity excludes two three-zero rows, so $V$ has one zero slot $L$ and a difference of two active slots of the same residue. The net equation of $U$ must have the form $\kappa z_L=1$ with $\kappa\ne0$, since any other surviving column in $U$ would need a second occurrence with nonzero coefficient.

There are $r-1$ active columns. With three the difference in $V$ vanishes. With four it is nonzero since $r=5$ forbids proportional rows $U,V$. In either case contracting the difference leaves one column per class.

If $L$ is single-colour, the two terms of the difference have the same RN indicator. After contraction any three active types are invertible modulo two, so all active slots must be single-colour. Row $D$ connects the three classes, and $V$ connects the split pair, if any, to $L$. Thus they are all of the same colour. The required RN slots can only be in $U$. The all-R wall then forces the common colour to be RR, since every wall class occurs among the slots. This gives $g=1$ with no NN, contradicting (1) of [§2](Seven-Single.md), which gives $g\ge5-j\ge2$.

Thus $L$ is RN. The two active terms of $V$ have different RN indicators, giving four active columns. A cancelling pair in $U$ is now impossible by even RN parity. The other slots apart from occurrences of $L$ must be fixed. The only possibilities for $U$ are

$$
 L,h_N,h_R\qquad\text{or}\qquad L,L,h_R ,
$$

where $h_N,h_R$ denote fixed RN and RR half lengths. In the second case both signs of $L$ agree. Delete $U$ and eliminate $L$ over the reals. Both $g$ and $f$ decrease by one. In the homogeneous coefficients $V$ becomes a difference between an RN and a single-colour column.

### 4.3. Two fixed colours

Suppose instead there is no preceding anomaly but both fixed colours occur. Each then occupies the only zero slot of a vanishing row. The $h_R$ difference joins two columns of equal RN indicator and the $h_N$ difference joins columns of different indicators. These differences are independent, requiring at least five active columns and hence exactly five. Contract the $h_R$ difference and remove its row. If it joins two RN columns both $g$ and $f$ fall by one. Otherwise both remain unchanged.

Both reductions have left four active rows, one of each type, and one difference, on four columns. The remaining homogeneous rows still have the nonzero weights of (4) since the deleted row vanishes under the column substitution. Write the difference as $X-x$ by cycling the classes and reversing its row if needed. Normalize the four active weights to one.

The second class has only one column, so the two equal positions of $A_2$ force the third class to be single-colour $z$. Then $A_3=zzx$. If the second class were $Y$, we would have $A_1=XxY$, $D=XYz$. The active contributions in $X$ would cancel, leaving zero weight for the difference. Hence the second class is $y$, and $D=xyz$. The nonzero difference weight forces $A_1=XXy$, and its magnitude is two.

In the case $U=L,L,h_R$, the $L$ column would force the deleted row's weight to have magnitude one. Restoring the original signs, the six weights would have magnitudes $1,1,1,1,1,2$ in this normalization. No signed sum of them is zero, contrary to (4) on the right side. Thus all the eliminations used a unit. Contracting the remaining difference and using three active types gives an odd minor of full column rank by reversing the unit eliminations. Consequently $d_2=0$.

The reduced count is $g=2,f=1$, so originally $g=f+1$. The pure rank observation gives no NN. A fixed RN slot implies $\eta=0$. Inequality (2) now gives $g\ge f+5-j+\ell\ge f+2$, the last contradiction.

**Conclusion.** There are no cancellations, three-zero rows or simultaneous fixed colours. All $p=r$ unfixed columns are independent. Each vanishing row has one zero slot and a difference between two distinct columns in the same residue class. In particular $H\le2$. We next determine the [binary kernel and the possibilities without fixed slots](Seven-Single-Parity.md).

**Result entries.** [T260071](../../Results/Topics/G0140.md#t260071), [T260072](../../Results/Topics/G0140.md#t260072), [D260032](../../Results/Topics/G0140.md#d260032).
