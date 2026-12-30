# An alternative ending using the original edge weights

**You Wu**

[One convex junction](Seven-Single.md) · [The right-angle proof](Seven-Single-Ends.md) · [Axes and labels](Seven-Frontier-Labels.md)

## 10. Two fixed slots by a second method

This section replaces §9 for the case $H=2$. It keeps the original weights on lengths before complementary variables were merged. Starting with the two fixed RN differences and the four active rows, we can omit both the common parity record of §2.1 and the quadratic angle count of §9.3 in the rest of this case.

### 10.1. Two uses of the same weights

Use the [projected weights](Seven-Frontier.md) of §1. On a cut seam give each bank its own weight. Every genuine edge in the bank contributes its length with that weight. Opposite banks have opposite weights. For each actual class the weighted sum of its occurrences on the boundary and cut banks is zero modulo seven, because whole matches cancel. Count both edges of an $h+h$ wall, even when the class $h$ is subsequently eliminated.

In the original three-slot equations $z_x+z_y-z_L=1$ the row weight is the weight of the bank with the breakpoint between the two addends. Indeed, before centring the equation reads $x+y-L=0$. Thus the weight on this row is exactly the weight of the straight group at the corresponding T-junction. A wall group has the weight of its wall. Reorienting a row to match the residue table reverses its weight if the sign changes. We will always return to the original signs when counting groups.

For each actual class substitute its number of N ends in the original weighted sums. The sum on a chain counts the N indicators of the two outside ends once each and every internal N point twice. The outside contributions cancel between banks and vanish on the walls. Since two is invertible modulo seven we get

$$
 \sum_{P\ {\rm an\ N\ straight\ group}} q(P)=0
 \qquad\text{in }\mathbb F_7 . \tag{11}
$$

There are exactly five terms. This argument uses the colours of actual ends only.

### 10.2. Obtaining the four-slot bound

For $p=5$ use the two independent differences as in [§9.1](Seven-Single-Ends.md). For $p=4$ both differences join the pair $X,x$. The other two columns are $Y,z$ or $y,z$. The only case of §9.1 which used (5) was $y,z$ with $A_1$ pure. Here $D=xyz$ connects the single-colour columns, which are all RR. The two differences are the only mixed rows, so by (1) of [§2](Seven-Single.md)

$$
 2=g=5-j+e+a .
$$

Hence $j=3$ and $e=a=0$. The fourth wall is all R. The two other N groups are T-junctions, and each gives a mixed row because its two addends meet at N and NN is absent. They must be the two differences. In the original signs both differences have the same coefficients, since after substituting $h=0$ their homogeneous rows agree up to sign and their right sides both equal one. Here and below $h=0$ means zero in the centred coordinate. The $X$ column appears nowhere else, so their original weights sum to zero. Equation (11) would make the other three wall weights sum to zero, contrary to the nonzero weight of the fourth wall and cancellation of opposite walls.

This recovers the four-slot bound without (5). Apply the net counts and complementary-pair bound of [§§7.1–7.2, 7.4 and 9.2](Seven-Single-Ends.md). They require no angle-pair estimate. We obtain three two-piece RR walls and a single $h+h$ wall, of weight $v\ne0$. All RN classes have net count zero. Both $h$ slots are on cut seams and have reflex R ends. All six rows arise from T-junctions, and four of those junctions are N.

### 10.3. Five columns

Lift the original weights by [equation (4)](Seven-Single-Rank.md). Orient the four active types as in §3.3 and divide their common weight out, temporarily giving them weight one. Their common weight before division is nonzero modulo seven.

The independent differences are edges of trees in their respective residue classes. Cut either edge and sum the column relations on one side in that tree. The only difference crossing the cut is the chosen edge. Each class contains two positive and two negative active slots, so the normalized weight of this difference is one of $\pm1,\pm2$. Returning the rows to their original signs, the sum of all six lifted weights is zero by (4). The four unit terms have even sum, so the two difference weights have the same parity.

Suppose both have magnitude two. The cut at every difference edge must then separate both positive slots from both negative slots. In a path of length two the middle column has no active slot. Thus the active forms can be written

$$
 A_i=2u_i-v_{i+1},\qquad D=-v_1-v_2-v_3 ,
$$

with indices cyclic, allowing $u_i=v_i$ in an unsplit class. Even RN parity forces each $v_i$ to be single-colour. If some $u_i$ is RN, it is a leaf with exactly two active slots and one difference slot. It cannot be private, and the only two-piece RN wall is $h+h$. Its three actual occurrences give odd net count, impossible. Hence all active rows are pure. Their columns are connected through $D$ and the $A_i$. Any remaining middle column on a path is RN, since its two neighbours are single-colour and each difference joins opposite indicators. Thus all single-colour columns are RR by the all-R wall. The pure rows cannot supply N junctions, leaving only two possible N junctions instead of four.

The two weights therefore have magnitude one. Undoing normalization and row signs, all six original row weights are $\pm c$ modulo seven for some $c\ne0$. The original equation for class $h$ gives $2v\pm c\pm c=0$, so $v=\pm c$. The five terms in (11) are now all $\pm c$. Five signs cannot sum to zero modulo seven.

### 10.4. Four columns

If $X$ is the only RN column, the four-slot bound leaves $A_1=XXy$, and $D=xyz$ connects all three single-colour columns. Then $g=3$ and $j=1$ with no NN, contradicting (1). Otherwise the RN columns are $X,Y$ and the single-colour columns are $x,z$. The latter are both RR because $A_3$ connects them and there is an RR wall. The normalized active rows are

$$
 X+x-Y,\qquad 2Y-z,\qquad 2z-x,\qquad -X-Y-z .
$$

Every unfixed column has four slots, so none is private. The equal active weights cancel on $X$. The two difference rows agree in the original signs by consistency, as in §10.2, and their original weights are therefore opposite. In the equation for class $h$ its two slot signs must differ, since otherwise they cancel and leave $2v=0$.

Let $U$ be the row in which $h$ is an addend and $V$ the row in which it is the whole subdivided edge. Put $q_U=b$, $q_V=-b$. The original equation for $h$ is $2v+2b=0$. The R end of either $h$ is reflex and cannot be at a T-junction in this angle list. Hence $U$ joins its addends at N. In $V$ one addend is the RR edge $x$, so the meeting is R.

The four N junctions must now be $U$ and the three mixed active rows $A_1,A_2,D$. In original signs all six row weights sum to zero by the augmented relation. The two differences cancel. Thus the sum in (11) is

$$
 q_{A_1}+q_{A_2}+q_D+b+v=-q_{A_3}\ne0 .
$$

This last contradiction completes the second proof for $H=2$. For $H=1$ the proof of [§8](Seven-Single-Ends.md) uses the original weight of the half-length class and just the single coefficient $[X_h^2]F$.

**Proof entry.** [D260035](../../Results/Topics/G0140.md#d260035).
