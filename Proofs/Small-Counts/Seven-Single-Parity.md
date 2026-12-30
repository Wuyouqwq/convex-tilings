# The binary kernel and a test with six integers

**You Wu**

[One convex junction](Seven-Single.md) · [Previous. Rank and residues](Seven-Single-Rank.md) · [Next. Right-angle ends](Seven-Single-Ends.md)

## 5. Binary rank

By [§4](Seven-Single-Rank.md), $p=4$ or $5$, the real column rank is $p$, there is no cancellation and the three nonzero residue classes are present. Each vanishing row consists of one zero slot and a difference between two distinct columns in one residue class.

### 5.1. An unfixed zero residue

If a column $O$ has residue zero, it must occur in two rows by (4), so it takes both available zero slots. The remaining columns include a split class, hence there are four of them and $p=5$. The two differences join the same pair. A binary kernel vector zero on $O$ agrees on that pair. After merging the pair, any three active types are invertible modulo two. The vector therefore vanishes and $d_2\le1$.

Here and below, references to a column always mean an unfixed variable. A fixed slot has no column in $M$.

### 5.2. Only fixed zeros

Otherwise all zero slots are fixed. Each vanishing equation in the homogeneous system is a difference. Contract the difference, identifying its columns and deleting its row, and repeat. If a second difference has already become zero, simply delete it. The resulting matrix $B$ has the same binary nullity as $M$. After further merging by residue the rank is three modulo two.

For $p=4$ this gives nullity at most one, and zero if any slot is fixed. For $p=5$ two differences must be independent, since any five rows are independent. Contracting them leaves three columns and again nullity zero.

It remains to prove that for $p=5$ with zero or one difference the binary rank of $B$ is at least four. Here $B$ has size $6\times5$ or $5\times4$. It has full real column rank, since the homogeneous contractions are reversible. Restricting (4) gives a real left relation with all entries nonzero. This spans the real left kernel. Thus there are no identical rows after normalizing the signs as in §3.3, and every column occurs in at least two rows.

Suppose the binary rank is three. Merging by residue is then injective on the binary row space. Rows of the same type must agree modulo two. Type $D$ cannot repeat, since its three single entries are then determined. In a repeated $A_i$ the single slot of class $i+1$ is determined as well. If the two positive slots used different columns their binary record would determine both of them. Thus in each row of this type both positive slots use the same column, and different rows of this type double different columns.

If there are only three types, each occurs twice, so the three repeated types would require at least six columns. Otherwise take one row of each of the four types. Their sum vanishes modulo two by injectivity after merging. For a repeated $A_i$, its two positive slots contribute zero modulo two. Thus the single slots in class $i$ in $D$ and $A_{i-1}$ must occupy the same column, with indices read cyclically. They do so for every choice of representatives. At least one of the doubled columns of $A_i$ now occurs in only one row, impossible. This proves the claimed rank.

### 5.3. Consequences for the colours

Without fixed slots the nonzero RN indicator therefore spans the binary kernel. With fixed slots the kernel is zero. Since fixed colours cannot coexist, a fixed RR class would leave the RN indicator as a nonzero binary kernel vector. Thus every fixed slot is RN. All such slots have a single name $h$, because length $1/2$, colour pair RN and increment zero determine the actual class now that there is just one label.

By real column independence, $\eta=0$ in [§2.2](Seven-Single.md). Whenever there is no NN slot, the lower bounds from (2) are now

$$
 \begin{aligned}
 H=0&\quad\Longrightarrow\quad g\ge f+4-j+\ell\ge f+2,\\
 H>0&\quad\Longrightarrow\quad g\ge f+5-j+\ell\ge f+2 .
 \end{aligned} \tag{5}
$$

Indeed $j\le3$, and when $H=0$ and $j>0$ at least one complementary pair uses distinct names. To verify the hypothesis of (5), it will often suffice to connect all single-colour columns by pure rows. The members of a pure row have the same colour pair, and there is an RR class on the all-R wall.

## 6. Exclusion with no fixed slot

Assume $H=0$. In (4) every coefficient is nonzero. For $p=5$ no two normalized coefficient rows coincide. For $p=4$ three identical coefficient rows would give two relations supported on just those three rows, independent of the full-support relation. This contradicts rank four. Thus three identical rows are impossible in either case.

### 6.1. The integer test

Use $x,y,z$ for single-colour columns of the three respective residue classes, and $X,Y,Z$ for the RN ones. Give all columns of a given letter the same integer value, as follows.

$$
 (x,y,z,X,Y,Z)=(4,-6,2,-3,1,-5).
$$

Give an unfixed zero-residue column value zero. For the active rows there are just four ways to obtain a nonzero value. The table lists every possible word, with the signs from the [four types](Seven-Single-Rank.md).

| Type | Nonzero word | Value | Zero words |
|---|---|---:|---|
| $A_1$ | $xxy$ | $14$ | $XXy,\ XxY$ |
| $A_2$ | $yyz$ | $-14$ | $YYz,\ YyZ$ |
| $A_3$ | $ZZx$ | $-14$ | $zzx,\ ZzX$ |
| $D$ | $XyZ$ | $14$ | $xyz,\ XYz,\ xYZ$ |

For example $XxY$ evaluates to $-3+4-1=0$. This table uses only the fact that a row has zero or two RN positions. It applies again after either cyclic change of the three classes. If there are no vanishing rows each test must be nonzero on at least two rows. Real column independence requires at least one and (4) prevents just one.

### 6.2. A zero-residue column $O$

As in §5.1 there are four active columns, one class split into two. If $O$ were single-colour, the RN indicator would be a binary kernel vector vanishing at $O$, impossible. Thus both vanishing rows join an RN to a single-colour column. Call the split pair $X,x$. Orient both differences as $X-x$. Their coefficients of $O$ have opposite signs because the two rows cannot be identical. By the $O$ column of (4) their weights are equal. Their combined weighted value in the integer test is nonzero since $X-x=-7$. Some active word must therefore be nonzero.

The repeated slots in $A_2$ force the third class to be $z$. If the second class were $Y$, all four nonzero words in the table would be absent. Hence it is $y$, and $D=xyz$ joins the three single-colour columns, all RR. Only the two vanishing rows and $A_1$ can be mixed. Thus $g\le3$ with $f=2$, contradicting (5).

### 6.3. All six rows active

First every class must contain a single-colour column. Suppose, after cycling, that $z$ is absent. For the test in the order $(y,z,x)$ the only possible nonzero word is $XXy$, which must occur at least twice. For the order $(z,x,y)$ only $xxy$ or $ZxY$ can be nonzero, so $x$ exists as well. If $Y$ exists, the five letters $x,y,X,Y,Z$ exhaust the columns. This forbids the repetition of $XXy$ by five-row independence. If $Y$ is absent, $xxy$ must occur at least twice, giving at least four rows of type $A_1$. This is impossible both with three types occurring twice each and with four types present.

Since $p\le5$, at most two classes contain RN columns.

**Two such classes.** Cycle to make them the first and second. The columns are precisely $x,y,z,X,Y$. The original integer test now requires both $xxy$ and $yyz$ since neither word can repeat. They join all the single-colour columns, so these are RR. A row of type $A_3$ must be pure. If there is no such row, only three types occur and the two distinct $D$ rows must include the pure word $xyz$. This gives a third pure row in either case, so $g\le3<f+2$.

**One such class.** Let it be the first. Only $XXy$ can be mixed, and $A_1$ occurs at most three times, so $g\le3$. There are at least two pure types other than $A_1$. With just three single-colour columns they connect all three. With four single-colour columns there are five columns in all and just one RN column. If the pure rows split the four columns into two pairs, each pair allows at most one pure row, since two residue classes determine the only possible doubling type. There are at least three pure rows. If there is an isolated column, it must occur at least twice in $XXy$, forcing two identical rows. Thus the pure rows again connect all single-colour columns, which must be RR.

If $f=2$ then $g\le3$ is already impossible by (5). If $f=1$ and $p=4$, three copies of $XXy$ would be identical. If $f=1$ and $p=5$, at most two columns have letter $y$ and rows may not repeat. Hence $g\le2$ in both cases, again contradicting (5).

This proves $H>0$. We have one fixed RN class and $H=1$ or $2$ occurrences of it in the six rows. All unfixed columns have nonzero residue. We finish by [counting actual right-angle ends](Seven-Single-Ends.md).

**Result entry.** [T260072](../../Results/Topics/G0140.md#t260072).
