# Five marked positions in the seven case

[Main theorem](00-theorem.md) · [Common proof for quadrilaterals](03-quadrilaterals.md) · [Finite checks](08-seven-checks.md) · [Angle fan tables](../../Code/Dyadic-Areas/seven_tables.py)

**Proposition.** Suppose a nonrectangular parallelogram is tiled by finitely many similar convex quadrilaterals with pairwise disjoint interiors. Reflections and partial edge contacts are allowed. In units of $\pi/8$, the angles $A,B,E,D$ of the prototile measure $2,4,7,3$, respectively. Put $c=\sqrt2$ and normalize the side lengths up to similarity by

$$
 AB=w=1+z,\quad BE=1,\quad AD=\ell=c+z,\quad DE=m=\sqrt{2-c}\,z,\qquad z>0.
$$

Then one of the **nonzero** polynomials over $\mathbb Z[c]$ specified in Section 6 vanishes at $z$. The same family of expressions works throughout the parameter range. The proposition requires no hypothesis on area fractions or valuations.

## 1. Comparison groups and the angle count

Each corner of the parallelogram is made up of genuine tile angles, so an acute corner can measure only two or three units. If it measures three, a single $D$ occupies it, and $DE$ runs along the boundary to an $E$. This angle cannot be completed to a straight angle and exceeds even the obtuse corner of the parallelogram. Thus the corners measure two and six units. An interior point at which genuine tile angles make a full turn is a *full vertex*. At an *interior T-junction*, an edge passes straight through the point and genuine angles on the other side make a straight angle. Our *targets* are full vertices of types $AEE$ and $DDDE$ and interior T-junctions of type $ADD$. Let $P$ be their total number.

Give each point weight equal to the number of genuine $A$ angles minus the number of genuine $E$ angles there. The sum over all tiles is zero. Exactly the two target types of full vertex have negative weight, each of weight $-1$. The only straight fans are $BB,AAB,ADD,A^4$, of weights $0,2,1,4$, respectively. Let $R$ count the interior T-junctions other than $BB$, let $B_+$ be the sum of the nonnegative weights at full vertices, and let $B_\partial$ be the total boundary weight. Then

$$
 P-2R=B_++B_\partial+2n_{A^4}, \tag{1}
$$

where $n_{A^4}$ counts only interior T-junctions. There is no $E$ on the boundary, and each acute corner contributes one.

Along a straight interior seam, start a new comparison group wherever both sides reach endpoints of original edges simultaneously. In each group, read the lists of whole edges on the two sides in opposite directions and with opposite signs. They form a cycle with signed sum zero. Compare the absolute values of consecutive terms. At the group ends this compares arms on the same ray, and at internal division points it compares consecutive arms along the axis. At each interior $BB$, combine the two axial edges into a single sum of like-signed terms. If the two perpendicular arms on the same ray have unequal lengths, call the point a *double mark*. At the corresponding end of the perpendicular group, also combine the two perpendicular arms into a signed difference. Each edge has at most one $B$ endpoint, so these combinations are disjoint. Label each original edge by the absolute value of the term containing it. The only comparisons lost in these combinations are at interior $BB$ points.

If group $G$ has $r_G$ internal division points other than $BB$ and undergoes $j_G$ difference contractions, then $q_G+2$ terms remain, where $q_G=r_G-j_G\ge0$. Indeed, at least two terms are needed for nonzero terms to have signed sum zero. Writing $Q$ for the number of double marks, we have $\sum_G q_G=R-Q$. A two-term group is *static*, with equal labels. All other groups are *positive*. At each target compare the two arms on every shared ray between consecutive angles, and at an interior T-junction also compare the two outer arms. These comparisons occupy distinct positions in the contracted cycles. A target is *entirely static* if all its comparisons lie in static groups. **Every comparison in a positive group counts, even when the labels are equal.**

## 2. Four far endpoints and five designated positions

Put

$$
 M=m^2,\quad S=1+w^2,\quad s=S/w^2,\quad h=\ell/w,\quad d=\ell/m,\quad
 u=h/d^2,\quad v=hd^2,
$$

$$
 (W_0,W_1,W_2)=(u,h,v),\quad W=\{u,h,v\},\qquad
 Z=\{md^j:j=-3,-1,1,3\}.
$$

At a double mark the short perpendicular arm ends in the interior of the long one. A straight fan cannot contain an angle of seven units, so the short arm is $BA$. Set $i=0$ or $1$ according as the long perpendicular arm is $BA$ or $BE$, and let $k>1$ be the ratio of the long to the short perpendicular length. The *multiplier* of an edge is its label divided by its original length. The ratio of the axial edge lengths of the two tiles, long-arm tile to short-arm tile, is $kw^{2i}$. The four marked positions are the far endpoints of the following arms.

| Position | Arm | $i=0$ | $i=1$ | Multiplier |
|---|---|---|---|---|
| $\mathrm S$ | Short perpendicular | $A$ | $A$ | $k-1$ |
| $\mathrm L$ | Long perpendicular | $A$ | $E$ | $1-1/k$ |
| $\mathrm E$ | Axial edge of the short-arm tile | $E$ | $E$ | $1+kw^{2i}$ |
| $\mathrm O$ | Axial edge of the long-arm tile | $E$ | $A$ | $1+1/(kw^{2i})$ |

Each difference contraction corresponds to a division point other than $BB$, namely the end of the short perpendicular arm. These points are distinct because the long edge passing through such a point has only one $B$ endpoint. Thus at an $ADD$ without a short perpendicular arm, henceforth an *ordinary* $ADD$, the axial comparison necessarily lies in a positive group. The only target that can contain a short perpendicular arm is an $ADD$, where it is the outer arm of the unique $A$.

Traverse the angle fan of a target. For each angle divide the label of its outgoing arm by that of its incoming arm, and let $L$ be the product. At a full vertex go once around the vertex, and at an interior T-junction go from one outer arm to the other. If all comparisons give equality, then $L=1$. If exactly one comparison gives inequality, then $L$ is the label of the outgoing arm just before that comparison divided by the label of the incoming arm just after it. Choose the direction in which $A$ is entered along $AB$ and left along $AD$. With $a,e$ the respective multipliers on $AB,EB$, the factor for $A$ is $h/a$, that for $E$ entered along $EB$ is $m/e$, and that for $D$ entered along $DE$ is $d$. Reversing the traversal takes reciprocals. In particular, at an $ADD$ denote the two $D$ angles in order by $D_1,D_2$. Put $\epsilon_j=0$ for entry along $DA$ and $\epsilon_j=1$ for entry along $DE$. Then

$$
 L=W_{\epsilon_1+\epsilon_2}/a. \tag{2}
$$

**Restriction for a static difference term.** Suppose $\mathrm S$ is a target and the group containing the difference term is static. The only term opposite the difference is the single original edge leaving $D_2$. Its other endpoint lies at $\mathrm L$ and carries the angle $E$ or $A$ of the $D_2$ tile according as $\epsilon_2=0$ or $1$. Thus if $\mathrm L$ is a target, it must be an $AEE$, and for $i=0$ we must have $\epsilon_2=0$. Since $d>1$, the numbers $u,h,v$ are distinct. If $i=0$, $k=1+v$, and $\mathrm S$ is entirely static, then (2) gives $\epsilon_2=1$, so $\mathrm L$ cannot be a target.

At any double mark we designate at most one position other than $\mathrm S$ to receive zero credit. We designate only the following five positions.

| $i$ | $k$ | Designated position | Additional condition |
|---|---|---|---|
| $0$ | $1+u$ | $\mathrm L$ | $\mathrm S$ is an entirely static target |
| $0$ | $1+h$ | $\mathrm O$ | None |
| $1$ | $1+u,1+h,1+v$ | $\mathrm O$ | None |

At $A$ and $E$ positions unaffected by double marks, the multipliers belong to $\{1,2,s\}$ and $\{1,2,S\}$, respectively. Indeed, when the perpendicular arms have equal lengths, axial edges of the same type have equal lengths, and those of different types have length ratio $w^2$. Including the zero-credit multipliers from the table, put

$$
\begin{gathered}
 a_y=1+\frac1{w^2(1+y)},\qquad e_h=1+\frac1{1+h},\\
 I'_A=\{1,2,s,a_u,a_h,a_v\},\qquad I_A=I'_A\cup\{u/(1+u)\},
 \qquad I_E=\{1,2,S,e_h\}.
\end{gathered}\tag{3}
$$

If $\mathrm L$ in the first row is a target, it can only be a full vertex. Thus a zero-credit fan at an ordinary $ADD$ uses only $I'_A$. The entries within each set are distinct by $w>1$ and $0<u<h<v$.

## 3. Equalities to be excluded

Products and quotients of sets are taken elementwise, and $D^\pm=D\cup D^{-1}$. For every entry below we retain all the angle fans and positions giving rise to it, even when their values coincide. In particular, we distinguish identities of rational functions from equalities at a particular parameter value.

**Dangerous keys.** Put

$$
 V=I_E\cup M/I_E,\quad X_A=hV^2/M,\qquad X_E=Z\cup V(h/I_A)^\pm.
$$

The dangerous multipliers for $\mathrm S$ are those in $W$. At the other three positions use $X_A$ or $X_E$ according to the angle type. Here only full vertices need be considered. Indeed, at an entirely static full vertex where all positions except the one under consideration have multipliers from (3), solving $L=1$ for the remaining multiplier gives precisely these forms. For a multiplier $x$, solving for $k$ in the four rows of the first table in Section 2 gives, respectively,

$$
 1+x,\qquad 1/(1-x),\qquad (x-1)/w^{2i},\qquad 1/(w^{2i}(x-1)).
$$

Only a well-defined value greater than one gives an actual *dangerous key* $(i,k)$. The first equality to be excluded is a coincidence of dangerous keys from **two different positions** for the same $i$. Every key used for a designation already occurs at $\mathrm S$, so this also excludes danger at a designated position.

**Allocation of credit.** Give designated positions zero credit and spend nothing on nontargets. Give one unit to an entirely static target at $\mathrm S$. If an entirely static full vertex has only one undesignated position arising from a double mark, give that position one unit and denote it by $M_*$. Give every other undesignated target position half a unit. If the presence of an $M_*$ makes the total exceed two, change the allocation at $\mathrm S$ to zero.

An entirely static target at $\mathrm S$ and a position $M_*$ are both dangerous, so there cannot be two such allocations at one double mark. Whenever $\mathrm S$ is an entirely static target, either some position is designated or $\mathrm L$ is a nontarget. Thus each double mark spends at most two units. The change to zero credit at $\mathrm S$ occurs only when **all four endpoints are targets, no position is designated, and one of the other positions is an $M_*$**. This change affects only the $ADD$ at the short perpendicular arm and leaves unchanged the full vertices that determine the positions $M_*$.

**Fan products at zero credit.** The products at ordinary $ADD$ targets and at full vertices belong, respectively, to

$$
 U=W/I'_A,\qquad H=(X_A/I_A\ \cup\ Z/I_E)^\pm,
$$

where both directions of traversal are allowed at a full vertex. For a short endpoint receiving zero credit on account of an $M_*$, include the forward ratio from (2),

$$
 J=W_{\epsilon_1+\epsilon_2}/(k-1),
$$

in $Y$, retaining the position of $M_*$ and the source from which $k$ was recovered. If $M_*$ is an axial endpoint, initially allow all of $W$ in the numerator. If it is at $\mathrm L$, use only the following table, with $a\in I_A$ and $e,g\in I_E$.

| $i$ | Multiplier at $\mathrm L$ | $\epsilon_2$ |
|---|---|---|
| $0$ | $hM/(eg),he/g$ | $0$ |
| $1$ | $hM/(ae)$ | $0$ or $1$ |
| $1$ | $Ma/(he)$ | $0$ |
| $1$ | $he/a$ | $1$ |

To see this, the difference term is static and the long endpoint is an $AEE$. For $i=0$ the immediately preceding $E$ is left along $ED$. Write $g$ for its multiplier. For $i=1$, if the $EB$ at the long endpoint faces $AD$, then this $EB$ is an incoming arm, and solving gives $hM/(ae)$ or $he/a$. If it faces $ED$, the two $E$ angles are traversed in the same direction, giving $hM/(ae)$ or $Ma/(he)$. In this case the other $E$ belongs to the $D_2$ tile. Multipliers outside the table are still included in the dangerous-key test.

Put $T=H\cup U^\pm\cup Y^\pm$. Start $G$ with $\{u,h\}/I'_A$ and adjoin those readings in $Y$ that allow $\epsilon_1=0$ and a static difference term. For $i=0$ this also requires $\epsilon_2=0$. The remaining relations to be excluded are

$$
\begin{gathered}
 1\in T,\qquad (1+U^\pm)\cap T\ne\varnothing,\\
 (1-G^{-1})\cap G\ne\varnothing,\qquad
 (1-H)\cap T\ne\varnothing.
\end{gathered}\tag{4}
$$

In the last relation we except the sources of the three pairs of identities listed in Section 4 and treated in Section 5. In what follows, suppose that none of the forbidden equalities holds.

## 4. Why only three pairs of identities remain for three-term groups

Since $1\notin T$, an entirely static full vertex cannot have all its double-mark positions designated. The allocation rule therefore gives every entirely static target at least one unit. At a target with less than one unit of credit, charge half a unit for each comparison in a positive group. If the target has zero credit and just one comparison in a positive group, charge a full unit for it. We call this a *full charge*. The total charge $C$ then satisfies

$$
 P\le C+2Q. \tag{5}
$$

At a target incurring a full charge, every other comparison is static. Thus $1\notin T$ implies that the charged comparison does give an inequality, and the ratios in both directions belong to $T$.

For a group with at least four terms the charge is at most $q_G+2\le2q_G$. For a three-term group to incur more than $2q_G=2$, all three comparisons must be charged, with at least two full charges. The absolute values of its terms are $a,b,a+b$. A difference contraction reverses the sign only of the original short perpendicular arm. Thus comparisons at full vertices still involve opposite signs. At an $ADD$ with a short perpendicular arm, the axial comparison changes to opposite signs, while the comparisons within the fan still involve opposite signs. The unique comparison of like signs lies on the axis of an ordinary $ADD$. Denote this point by $C_0$.

If a like-sign and an opposite-sign comparison both incur full charges, use the small term common to them as the denominator. The two ratios differ by one, contrary to the second exclusion in (4). Thus both opposite-sign comparisons incur full charges. Dividing each small term by the large one gives two ratios whose sum is one.

If both full charges occur at $ADD$ targets, all three terms must be original $AD$ edges. Indeed, at least one axial arm at $C_0$ starts at a $D$. It is uncombined and can end at the other $ADD$ only at an $A$. There the large term starts at a $D$ and likewise can end only at the $A$ of the third target. The same argument applies to the last small term. Both full charges therefore occur at a transition from $AD$ to $DA$, so $\epsilon_1=0$, and if a short perpendicular arm occurs, its difference term is static. The $AD$ arm of $A$ is small at one of the two targets and large at the other. The two ratios thus lie one in $G$ and one in $G^{-1}$, contrary to the third exclusion in (4).

Otherwise at least one full charge occurs at a full vertex, leaving only the identities in the following table. Here $x$ is the small term divided by the large one at the full vertex. We record the incoming arm of $A$ and its multiplier for the traversal giving $L=x$. The remaining columns specify the form of the ratio at the short endpoint and the associated $M_*$. Section 6 verifies the table for **all** sources.

| $x$ | $A$ in the full fan | Small-to-large ratio $1-x$ at the short endpoint | $i,M_*$ | Multiplier and parameters at $M_*$ |
|---|---|---|---|---|
| $u$ | $AD,s$ | $J=u/(k-1)$ | $1,\mathrm L$ | $Ma/(he)=u,\ (a,e)=(s,S)$ |
| $s/h$ | $AD,s$ | $1/J=(k-1)/h$ | $1,\mathrm E$ | $he/a,\ (a,e)=(s,S)$ |
| $h/e_h$ | $AB,1$ or $AB,2$ | $J=h/(k-1)$ | $0,\mathrm L$ | $he/g,\ (e,g)=(e_h,2)$ |
| $h/e_h$ | $AB,1$ or $AB,2$ | $J=h/(k-1)$ | $1,\mathrm L$ | $he/a,\ (a,e)=(2,e_h)$ |

In every row the full vertex is an $AEE$. In the second row $M_*$ also lies at an $AEE$, and $a,e$ are the multipliers of its other two angles. The table relaxes the ordering of the angles in the full fan, retaining only the direction through $A$ needed in the proof. For none of the three pairs does the right-hand ratio arise from an ordinary $ADD$ or another full vertex.

## 5. Three far endpoints

Let $X$ be the double mark giving rise to the short endpoint with a full charge in this group. In the rows with $M_*$ at the long perpendicular endpoint, the difference term is already static. In the second row, if the difference term belongs to a positive group, it participates in the unique fully charged comparison at the short endpoint. If it is the large term, its other endpoint $\mathrm L$ has nonzero credit and cannot incur a full charge. If it is a small term, $\mathrm L$ must supply an angle at $C_0$, yet that angle measures seven units. Thus the difference term is static in all four rows.

The full charge at the short endpoint can occur only on one of the two interior rays. The large term cannot be the $AD$ arm of $A$ at the short endpoint, for then its other end would have to be a $D$ at the full vertex. Thus the large term starts at a $D$ at the short endpoint and must be an original edge. If the small term at the short endpoint also starts at a $D$, it can only be $DA$, since its other end is at $C_0$. At the full vertex the large term is the incoming arm in the direction giving $L=x$. In the first two rows, if the large term reaches the $A$ of the full vertex, its $AB$ multiplier must be $s$. Such an $AB$ is the longer edge in an axial sum of different edge types with equal perpendicular arms. Its perpendicular $BE$ coincides along its entire length with the $BA$ of another tile. Similarly, at an $EB$ with zero credit and multiplier $S$, the perpendicular $BA$ coincides with the entire $BE$ of another tile. For multiplier two it coincides instead with the entire $BA$ of another tile. These conclusions follow directly from (3) and distinctness within each list.

**First row.** We have $(\epsilon_1,\epsilon_2)=(0,0)$ and the forward ratio $J$ is the small-to-large ratio, so the large term is the $DA$ of $D_1$. If it were the $DA$ of $D_2$, the small term would be the $DE$ of $D_1$, which we have excluded. The $AB$ multiplier at the other end of the large term is $s$. The long-end multiplier comes from $Ma/(he)$, so the $EB$ multiplier of the $D_2$ tile is $S$. At the short endpoint the $DE$ of $D_1$ and the $DA$ of $D_2$ coincide in full because their group is static. Their common far endpoint already has angles $E,A$. The two full perpendicular contacts just described add $A,E$, giving eighteen units, a contradiction.

**Second row.** At the short endpoint the large term is outgoing and the small term incoming. Thus the large term is the outgoing arm of $D_1$ and the small term is the $DA$ of $D_2$. Since $W_{\epsilon_1+\epsilon_2}=h$, we have $(\epsilon_1,\epsilon_2)=(1,0)$ and the large term is the $DA$ of $D_1$. At its other end the $AB$ multiplier is $s$.

Denote the short-arm tile by $T_0$. In the $AEE$ fan at $M_*$, enter $A$ along $AB$. The multiplier $he/a$ requires that the $E$ of $T_0$ be entered along $EB$ and that the other $E$ be left along $EB$. If the two $EB$ arms face each other, follow both axial sums back through their static two-term group. At the far endpoint one side gives the $A$ at position $\mathrm O$ of $X$, and the other also gives an $A$ because its multiplier is $S$. But position $\mathrm O$ of $X$ is a target and cannot contain two $A$ angles. Thus the $E$ of $T_0$ immediately follows $A$, and the two $ED$ edges coincide in full in a static group.

At the short endpoint the $AD$ of $T_0$ and the $DE$ of $D_1$ likewise coincide in full in a static group. Their far endpoint already has the $D$ of $T_0$ and the $E$ of the $D_1$ tile. The full $ED$ contact in the preceding paragraph and the multiplier $s$ on the $AB$ at the end of the large term add $D,A$. This gives $3+7+3+2=15$ units. The angle of seven units forces a full vertex, and the remaining one unit cannot be filled.

**Last two rows.** The traversal enters $A$ along $AB$, and the large term is an original edge starting at a $D$ at the short endpoint. Hence it must be $ED$ at the full vertex and $DE$ at the short endpoint. The forward ratio $J$ is the small-to-large ratio, so the large term is incoming. If it were the $DE$ of $D_2$, we would have $\epsilon_2=1,\epsilon_1=0$, and the small term would be the $DE$ of $D_1$, which is impossible. Thus it must be the $DE$ of $D_1$, with $(\epsilon_1,\epsilon_2)=(1,0)$. By the long-end table in Section 3 only the row with $i=0$ remains.

Now the two $DA$ edges at the short endpoint coincide in full in a static group, giving two adjacent $A$ angles at their far endpoint $R_0$. The $E$ immediately preceding the long-end angle belongs to the $D_2$ tile and has $EB$ multiplier two. The full contact of the perpendicular $BA$ edges therefore gives a third $A$ at $R_0$. In all these arguments, the genuine angles of the same type obtained at a point come from distinct tiles, since two convex tiles with disjoint interiors cannot share two noncollinear edge segments.

Let $b$ count the three-term groups of this kind that actually exceed their budget. Each incurs at most one extra unit. Following the shared edge of the given $AA$ pair at $R_0$ back recovers a unique short endpoint, which has just one comparison in a positive group. Each $A$ has only one $AD$, so a point can account for at most $\lfloor n_A/2\rfloor$ such groups, where $n_A$ counts its $A$ angles. An interior T-junction of this kind is an $A^4$ and contributes two units in (1). A full vertex of this kind has at most one $E$ and hence weight at least $n_A-1$. There is no $E$ on the boundary, and each of the two acute corners has one unused unit. Thus $P>2R+b$. On the other hand, (5) gives

$$
 P\le 2Q+\sum_G 2q_G+b=2R+b,
$$

a contradiction.

## 6. Generating the cross products and checking the identities

The [angle fan program](../../Code/Dyadic-Areas/seven_tables.py) uses arithmetic with fractions over $\mathbb Z[c][z]$, coefficient sign tests, and the quantities defined from the prototile. Each fraction is represented by lists of coefficient pairs for its numerator and denominator, in ascending powers of $z$. No precomputed parameter tables are used. The generation rules are as follows.

**Dangerous keys and sources at the short endpoint.** Generate $X_A$ in three columns $hM/(eg),he/g,heg/M$, with $e,g$ ranging independently over $I_E$. Generate $X_E$ in five columns $Z,hM/(ae),Ma/(he),he/a,ae/h$. For a dangerous key $k=N/D$, discard it in advance only if the nonzero coefficients of $N-D$ all have one sign, those of $D$ all have one sign, and these two signs are opposite. This guarantees $k<1$ throughout $z>0$. Within each position merge identical rational functions, keeping every source label. Use the long-end table in Section 3 to filter $Y$, keeping every source at axial endpoints. For $G$ further restrict the angle directions and require a static difference term. Distinct forms that may specialize to the same number at some parameter value are retained.

**A single test for formal identities.** Take

$$
 n=1000000007^2,\qquad c\mapsto404504992771821330,\qquad
 z\mapsto126733272.
$$

The program checks $c^2\equiv2\pmod n$ and verifies that the denominator is a unit at every fraction evaluation. Different residues suffice to prove that two expressions are not identical. Within a set, any merger of entries with the same residue is preceded by a check of the identity by cross multiplication. All position and angle-direction labels are retained. This test concerns formal identities alone and imposes no modular condition on the actual parameter.

| $i$ | $\mathrm S$ | $\mathrm L$ | $\mathrm E$ | $\mathrm O$ |
|---|---:|---:|---:|---:|
| $0$ | 3 | 22 | 70 | 74 |
| $1$ | 3 | 65 | 21 | 15 |

For each $i$ the four columns have pairwise disjoint sets of residues. The remaining table sizes are

$$
 (\#H,\#U,\#U^\pm,\#Y,\#G,\#T)=(466,18,36,687,314,1858).
$$

The first three relations in (4) have no modular matches. The last has only the three pairs in Section 4, all confirmed as identities by cross multiplication. More precisely, a source $hxy/(Ma)$ is labeled as entering $A$ along $AB$, and its reciprocal as entering along $AD$. Both $Z/I_E$ and its reciprocals are labeled as containing $D$. For every match the program checks all these labels at the full vertex, verifies that the complementary ratio has no source in $H$ or $U^\pm$, and checks all its sources in $Y$ and $Y^{-1}$. Thus no table of matches between adjacent arms need be enumerated. If another pair of expressions gives the same two values at the actual $z$ without satisfying an identity, its cross product is still included.

**Input to the arithmetic checks.** The function `jobs()` supplies the left and right columns in the following table and takes their Cartesian product in each case. For entries $N/D,B/C$ the resulting relation is $NC-BD=0$.

| Name | Left column | Right column | Pairs |
|---|---|---|---:|
| Twelve names beginning with `d` | Earlier of two positions for the same $i$ | Later position | 11,804 |
| `unit` | $T$ | $\{1\}$ | 1,858 |
| `diff` | $T$ | $1+U^\pm$ | 66,888 |
| `G` | $G$ | $1-G^{-1}$ | 98,596 |
| `sum` | $T$ | $1-H$ | 865,828 |

There are 1,044,974 pairs in all. We skip only the three pairs of identities already handled. If we also identify pairs in $H\times H$ that differ only by interchange, retaining the diagonal, at most 936,626 nonzero expressions remain. All fractions used to recover actual dangerous keys are defined. In particular, $k>1$, so $k-1$ may occur in a denominator. When the formal representative and the actual source are unreduced, the representative may have an additional zero in its denominator at the given point. The following observation ensures that cross multiplication still covers this case.

Suppose a rational function has an expression $A/B$ at its actual source with $B(z)\ne0$, and let $N/D$ be an identical representative. Then $NB=AD$ identically, so even if $D(z)=0$ we have $N(z)=(A(z)/B(z))D(z)$. Equality of the two values still forces the difference of the cross products to vanish. If each representative is first reduced to a coprime fraction over $\mathbb Q(c)[z]$, the same identity guarantees that the reduced denominator does not vanish there. Thus Sections 1–5 force one of the listed nonzero polynomials to vanish. This proves the proposition.

**Conclusion.** If in addition $\Delta<1$, every possible minimal polynomial must satisfy the valuation and real-embedding conditions of the [common proof](03-quadrilaterals.md). The [finite checks in 08](08-seven-checks.md) show that there is no such minimal polynomial. Hence the seven case also satisfies $\Delta\ge1$.
