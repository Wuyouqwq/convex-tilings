# Degree-Two Paths in the Acute Case

[Main theorem](00-theorem.md) · [Common argument for quadrilaterals](03-quadrilaterals.md) · [Local checks](07-acute-checks.md) · [Verification script](../../Code/Dyadic-Areas/acute.py)

**Theorem.** Suppose that the angles of the prototile at $A,B,E,D$, in that order, measure $6,4,1,5$ in units of $\pi/8$. Under the hypotheses of the main theorem, $\Delta\ge1$.

Suppose to the contrary that $\Delta<1$. As in §3 of the common argument, we first choose the smallest real root for the entire tiling. **Only then** do we determine the seams, the relative lengths of the arms and the order of the vertices. Write

$$
 c=\sqrt2,\quad 1<h<c,\quad w=h-1,\quad \ell=c-h,\quad
 m=\sqrt{2-c}\,h,\quad F=1+w^2 .
$$

The lengths of $AB,BE,AD,DE$ in the prototile are $w,1,\ell,m$, respectively. We have $V(w,\ell,m,2,F)=(0,1,2,4,2)$ and $2<V(h^2-(2-c))<4$, and $h$ has at least two distinct real conjugates in $(1,c)$. All length comparisons below refer to the chosen tiling. The finite local checks appear in [07](07-acute-checks.md) in the order in which we use them.

## 1. Reducing an interior seam to a relation among sums and differences

Consider the comparison groups of §2 of the common argument. The original edges in the two rows have opposite signs, and their signed sum is zero. An interior $BB$ is a T-junction at which one edge passes straight through and two right angles meet on the other side. Combine the two abutting axial edges into a sum term. If the perpendicular arms on the same ray have unequal lengths, also combine them into a difference term at the end of the perpendicular group. Call this $BB$ a **double mark** $X$. Label each original edge involved in a combination by the absolute value of the new term, and every other edge by its actual length. The combinations are disjoint since each edge involved has just one $B$ endpoint. Comparisons of adjacent labels stay in their original positions. We delete only the comparison between the two terms being combined.

Let $R$ be the number of interior T-junctions other than $BB$, and $Q$ the number of double marks. If a group $G$ has $r_G$ subdivision points other than $BB$ and we form $j_G$ differences in it, then $q_G+2$ nonzero terms remain, where

$$
 q_G=r_G-j_G\ge0,\qquad \sum_Gq_G=R-Q . \tag{1}
$$

A group with $q_G=0$ is **static**. Its two terms necessarily have equal lengths. Every comparison in a group with $q_G>0$ is **active**, even when the labels are equal. At an interior full vertex we compare arms on each common ray. At an interior T-junction we also compare the two abutting arms on the axis. Forming a difference reverses the sign of the shorter perpendicular arm alone. Its far endpoint lies in the interior of the longer arm and must be an interior T-junction other than $BB$. These endpoints are distinct for distinct differences, since the edge passing straight through is unique and has only one $B$ endpoint. In particular, if the axial group is static, then $r_G=j_G$, so each of its subdivision points other than $BB$ is the endpoint of exactly one short perpendicular arm.

**Registrations.** The multiplier of an original edge is its label divided by its actual length. Let $k>1$ be the ratio of the long to the short perpendicular arm, and let $i,j$ be the indicators that the long and short perpendicular arms, respectively, are $BA$. Put $r=w^{2(j-i)}$. The ratio of the actual lengths of the axial arms of the corresponding tiles, in the same order, is $rk$. A double mark makes one registration at each of the four far endpoints. We number the marked positions from zero and use the angle codes $1,0$ for $A,E$.

| Position | Arm | Angle code | Multiplier $\eta_g$ |
|---|---|---|---|
| $0=\mathrm S$ | Short perpendicular arm | $j$ | $k-1$ |
| $1=\mathrm L$ | Long perpendicular arm | $i$ | $1-1/k$ |
| $2=\mathrm U$ | Axial arm of the tile with the short perpendicular arm | $1-j$ | $1+rk$ |
| $3=\mathrm O$ | Axial arm of the tile with the long perpendicular arm | $1-i$ | $1+1/(rk)$ |

The two ends of a single combined term are **paired positions**, either $\mathrm{SL}$ or $\mathrm{UO}$. There are also $H$ interior vertices $BB$ with equal perpendicular arms and both axial arms of type $BE$. Each such vertex registers a multiplier of two at each axial endpoint $E$. The two equal arms $BA$ give two angles $A$ at their common far endpoint, totaling twelve angle units. This must be a full vertex $AAB$ or $AAE^4$. Call these the **designated vertices**, with counts $H_B,H_E$, respectively, so that $H=H_B+H_E$. Tracing the two arms $AB$ back recovers the original $BB$, so there is no double counting. A designated $AAB$ carries no registration.

The multipliers of unregistered $AB,EB$ at their $A,E$ endpoints belong, respectively, to

$$
 I_A=\{1,2,F/w^2\},\qquad I_E=\{1,F\}.
$$

Indeed, when the perpendicular arms are equal, axial edges of the same type have equal lengths, while those of different types have length ratio $w^{\pm2}$. All other arms retain their original labels.

## 2. Drawing edges only for targets of degree two

Let the target set $\mathcal T$ consist of the interior full vertices $ADD,DDDE$, the interior T-junctions $AEE,DE^3$, and the designated vertices $AAB$. Give each vertex weight $(E-D)/2$, counting genuine tile angles. Write the total weight on the boundary of the parallelogram as $2+b$, with $b\ge0$. Indeed, for each of the three possible acute corner angles of one, two or three units, a pair of adjacent corners has total weight at least one, and straight boundary vertices have nonnegative weight. The only full vertices of negative weight are the first two target types, each of weight $-1$. Let $B_+$ be the sum of the positive weights at full vertices, and count only interior T-junctions in $n_{E^8}$. The straight fans $BB,AEE,DE^3,BE^4,E^8$ have weights $0,1,1,2,4$, respectively. Since the total weight is zero,

$$
 |\mathcal T|=2R+H+J,\qquad
 J=2+b+B_+-H_E+2n_{E^8},\qquad B_+\ge2H_E. \tag{2}
$$

We use three kinds of objects $Z$, each with capacity $c_Z$ and $s_Z$ positions.

| Object | Capacity | Positions |
|---|---:|---|
| Double mark $X$ | 2 | Four registrations |
| Object with equal perpendicular arms | 1 | Two registrations |
| Group with $q_G>0$ | $2q_G$ | $q_G+2$ comparisons |

Their total capacity is $2R+H$. The degree $d$ of a target counts all positions at that target, with multiplicity. A position outside the target set is a **vacancy**. Let $u$ be the total number of vacancies. **Target degrees are always measured in the original tiling.**

No target has degree zero. In the absence of registrations, take the product around the fan of the label of each incoming arm divided by the label of the corresponding outgoing arm. In the four ordinary target types each $A$ or $D$ contributes an odd valuation, and each $E$ an even one, so the product has odd valuation. At a designated $AAB$ the two tiles with angles $A$ have the same scale and share equal edges $AB$, leaving just $w^{\pm1}\ne1$ in the product. If all comparisons were static, the product would be one. The multiplier two of a registration from an object with equal perpendicular arms has even valuation and cannot by itself change the conclusion.

A target of degree one is a **leaf**. If its sole position is a registration, the registration belongs to a double mark. At an interior T-junction it can only be the short perpendicular position, giving a **short-arm leaf** $S$. At a full vertex it can only be one of the other three positions, giving a **full leaf** $M$. If the sole position is a comparison, we call the target a leaf of that group. We distinguish T-leaves and full-vertex leaves of groups according to the location of the vertex.

**Two uniqueness assertions.** Each double mark has at most one leaf. Each three-term group also has at most one leaf. See [07, §1](07-acute-checks.md) for the proofs. The three terms of a three-term group with a leaf are pairwise unequal. Otherwise their lengths would be in the ratio $1:1:2$, and a comparison of unequal terms at the sole active position of the leaf would give a ratio of two or one half, incompatible with the odd valuation or with $w^{\pm1}$ above. We make no uniqueness assumption for groups with four or more terms.

Draw an edge for each target of degree two, joining the objects that supply its two positions. Loops and multiple edges are allowed. Let $l_Z$ count the leaves of $Z$ and give $Z$ weight $b_Z=3c_Z-s_Z-2l_Z$. Let $\mathscr D$ be the current number of edges minus the sum of the current weights. Summing $3-d$ over all targets gives

$$
 \boxed{\ \mathscr D_0=3J+u+\Gamma,\qquad
 \Gamma=\sum_{v\in\mathcal T}(d_v-3)_+.\ } \tag{3}
$$

Indeed, counting by degree gives twice the number of leaves plus the number of edges minus $\Gamma$, while counting by position gives $3|\mathcal T|-\sum s_Z+u$. This is the only global identity for the difference that we need.

## 3. Two ways to cover a loss

Deleting an object also deletes all its incident edges. If the object has weight $b_Z$ and at most $e$ incident edges, $\mathscr D$ increases by at least $b_Z-e$. For each additional unit of loss below, we identify a previously unused contribution in (3).

**Static contacts.** In a static comparison of $DA$ with $DA$, trace the two coincident original edges to their far ends to obtain $AD$ against $AD$. If an axial sum at a double mark is compared statically with $DA$ and the other end of the sum is $A$, then at the far end we have an axial arm $AB$ against $AD$. Indeed, the two terms of a static group have the same geometric endpoints, and $DA$ retains its original label. Both cases yield two adjacent angles $AA$, necessarily at a nondesignated $AAB$ or a nondesignated $AAE^4$. Tracing back along the arm $AD$ on the unique ray shared by the two angles recovers the original comparison. Distinct sources therefore give distinct pairs $AA$.

A vertex of the latter type contributes two units to $B_+$. A vertex of the former type must have a vacancy in the original tiling. Otherwise there would be no registration and all comparisons would be static. Writing $d_0=\ell/w$ and denoting the multipliers at the two angles $A$ by $a_1,a_2\in I_A$, we would have

$$
 w^{\pm1}(d_0/a_1)^{\pm1}(d_0/a_2)^{\pm1}=1.
$$

If the last two exponents have opposite signs, equality of valuations forces $a_1=a_2$, which is impossible in this equation. If they have the same sign, then $V(a_1a_2)=2$, so $a_1a_2=F/w^2$. This leaves only $\ell^2=wF$ or $w\ell^2=F$. The first equation has at most one root in the interval, and the left side of the second is less than one.

**Order at a full leaf.** Let $f$ be the registered position at a full leaf $M$. Starting with the angle $D$ facing the registered arm, read the $n$ consecutive angles $D$, writing $+$ for entry along $DA$ and $-$ for entry along $DE$. If there are $a$ plus signs, then

$$
 y=\eta_f=
 \begin{cases}
  (\ell/w)(\ell/m)^{2a-2}&n=2,\\
  m(\ell/m)^{2a-3}&n=3.
 \end{cases} \tag{4}
$$

An occurrence of $-+$ in this word gives the first kind of static contact. If the first sign is $+$ and the paired endpoint is $A$, we obtain the second kind. For $f=\mathrm L$ the paired endpoint is at an interior T-junction, where two angles $A$ cannot fit at all. Call a full leaf **covered** if it supplies such a pair $AA$. Use just one contribution per covered leaf to delete the edge at the short perpendicular position of its double mark, retaining all other edges. If there is no such edge, we need no contribution. The word of an uncovered full leaf consists of plus signs followed by minus signs, with $a=0$ whenever the paired endpoint is $A$.

## 4. Deleting edges in a fixed order

Each local conclusion uses only the restrictions already in force at that step. We never charge a contribution for an edge that has already been deleted.

**Step 1.** Delete the groups with $q\ge2$. The net increase per group is at least

$$
 (5q-2-2l)-(q+2-l)=4q-4-l\ge3q-6\ge0.
$$

A three-term group without a leaf has weight three and may also be deleted. Delete the short perpendicular edges of covered full leaves as in §3. Each remaining group has one leaf, weight one and degree at most two. A double mark has weight zero if it has a leaf and weight two otherwise. Reduce the weight of each leafless double mark by one and delete its own short perpendicular edge, if present. At most one edge is deleted per mark, so there is no loss.

**Step 2.** An edge with two registrations must correspond to an interior T-junction with all comparisons static, since an ordinary full-vertex target has only one position available for a registration and a designated target has none. By §1 exactly one registration is at a short perpendicular position. The edge must now start at $X.\mathrm S$ for a double mark $X$ with an uncovered full leaf. Denote the other registration by $P$. The first three checks in [07, §3](07-acute-checks.md) and the check for two registrations $P$ show that $P$ can occur only at a position other than $\mathrm S$ of a leafless double mark $Y$, and that each $Y$ receives at most one such registration. This conclusion does not presuppose that $Y.\mathrm S$ is a target.

Objects with equal perpendicular arms now have no edge with two registrations. The check for equal perpendicular arms in [07, §2](07-acute-checks.md) shows that they have no edge to a three-term group with a leaf either. Deleting these isolated objects gains $H$. Next consider the designated vertices $AAB$. If such a vertex originally had degree two, delete its edge. If it was a leaf, delete its three-term group together with at most two edges. The remaining cases require no action. The loss is at most one per designated $AAB$, so the net gain is still at least $H-H_B=H_E$.

**Step 3.** Delete every leafless $Y$ for which $Y.\mathrm S$ is outside the target set, using the vacancy at that short perpendicular position to cover a loss of at most one. Here we count the original weight two, since $Y$ has at most three incident edges and no edge was deleted when its weight was reduced in Step 1. For a remaining double mark with a leaf, suppose that the registered long perpendicular arm faces a static term whose far endpoint, read in reverse, is $B$. Then $X.\mathrm S$ is an interior T-junction outside the target set. Use this vacancy to delete the edge at the long perpendicular position. We do this at most once per double mark. If the short perpendicular arm ends at $A$, every other angle at the interior T-junction must be $E$. We use this restriction as well when reading in reverse.

At any time we may delete a group of degree at most one, since its weight one suffices. In each remaining group both positions other than the leaf must have an edge, so both are ordinary targets. Write $W$ for a degree-two edge with one registration at a position other than $\mathrm S$ and one active comparison. If a group leaf or the target of a $W$ has a static contact as in §3, use the resulting $AA$ to delete the group at a loss of at most one. If an edge with two registrations has such a contact, use the $AA$ to delete the edge directly. We use each target only once, so none of these pairs $AA$ comes from the same source as a covered full leaf in §3.

For a $W$ at a **leafless** $Y$, the registered term itself can no longer participate in the active comparison. Otherwise its other endpoint would occur at the third position of the group, since the leaf has no registration. For a long perpendicular arm the third position would carry $Y.\mathrm S$, whose edge has already been deleted. For an axial arm the other position would carry the other axial registration of the same $Y$, and [07, §3](07-acute-checks.md) rules out both axial arms belonging to one group in this way. Thus we may read the static comparison in reverse here. At endpoints with leaves the registered term may still participate in the active comparison. We deal with this separately in [07, §4](07-acute-checks.md).

**Step 4.** Suppose that $P$ is not on the last arm of the fan at $X.\mathrm S$, that $i_X=1$, that the full leaf is not at $X.\mathrm L$, and that the last arm of the fan reads $AB,AD$ or $BE$ in reverse. The long perpendicular arm $AB$ at $X.\mathrm L$ then faces that arm. The angles there already exceed a straight angle, and there is a registration, so this is a full vertex outside the target set. Use the vacancy at this registration to delete the edge carrying $P$.

For the remaining edges with two registrations, the compatibility check for $P,W$ in [07, §3](07-acute-checks.md) leaves two possibilities. If there is no $W$, use the remaining weight one of $Y$ to delete $Y$ and its edge carrying $P$. If there is a $W$, there is just one, and $Y.\mathrm O$ is an available registration outside the target set. Use this vacancy together with the remaining weight one to delete $Y$ and the two edges. Section 5 proves that the various vacancies at full vertices can be used simultaneously.

No edge with two registrations now remains. If a leafless double mark still has three incident edges, it must have one $W$ at each of $\mathrm L,\mathrm U,\mathrm O$. The final check for three positions in [07, §3](07-acute-checks.md) excludes this possibility. Thus every remaining object of weight one has degree at most two.

## 5. Counting extra registrations and static contacts simultaneously

Here we also reserve the one additional vacancy needed in §6. It arises from the edge at the short perpendicular position of a double mark with full leaf $X=(f,i,j,n,a)=(2,1,0,2,0)$. We call this the **exceptional end**. By [07, §4](07-acute-checks.md), the long perpendicular arm $AB$ at $X.\mathrm L$ then faces $BA$. Moreover, since $1+k_X/w^2=m^2/(w\ell)$,

$$
 k_X=wm^2/\ell-w^2,\qquad k_X-1=wm^2/\ell-F .
$$

The same $X.\mathrm S$ cannot give both an edge with two registrations and an exceptional end.

All the extra vacancies in question are registrations at angles $A$ of full vertices outside the target set. In the first case of Step 4 a long perpendicular arm $AB$ faces $AB,AD$ or $BE$. In the second case, by [07, §3](07-acute-checks.md), the axial arm $AB$ at $Y.\mathrm O$ faces another registered $AB$ or a $BE$. At the exceptional end a long perpendicular arm $AB$ faces $BA$. We distinguish these vacancies by the position of the registration. An $AB$ against $AB$ does not give a pair $AA$ of the kind used in §3, and the long perpendicular $AB$ facing $AD$ cannot also be part of an axial sum. We need only check when a static contact in §3 calls for a further contribution at the same $AAB$.

If the common ray of the two angles $A$ carries an axial arm $AB$ against $AD$, the axial registration differs from the registration facing $B$. Otherwise the two edges $AD,AD$ coincide along their entire length on the common ray. The two tiles with angles $A$ then have equal scales, which we take to be one. Each of the arms $BE,BA$ at the single angle $B$ can face at most one of the registrations claimed above. In the absence of an additional vacancy, both comparisons against $B$ are static.

* If only a long perpendicular arm $AB$ facing $BE$ is claimed, put $y=1-1/k_X$. The tile with angle $B$ has scale $wy$, and the other angle $A$ requires $wy\in I_A$, contrary to $0<wy<1$.
* If only the exceptional end facing $BA$ is claimed, the tile with angle $B$ has scale $y_{\rm exc}=1-1/k_{\rm exc}$, and we need $y_{\rm exc}/w\in I_A$. Its valuation is two, so the only possibility is $F/w^2$. But $y_{\rm exc}/w<1/w<F/w^2$.
* If both claims occur and there is no third contribution, then $y_{\rm exc}=wy$. Among uncovered full leaves with $i_X=1,f\ne1$, only the four types below remain, directly from (4).

| $(f,i,j,n,a)$ | $k_X$ | $V(y)$ |
|---|---|---:|
| 21020 | $wm^2/\ell-w^2$ | 2 |
| 21130 | $m^4/\ell^3-1$ | 4 |
| 21131 | $m^2/\ell-1$ | 3 |
| 31131 | $1/(m^2/\ell-1)$ | 3 |

In the last three rows the valuation differs from that at the exceptional end. In the first row the equation becomes $y=wy$. Finally, [07, §3](07-acute-checks.md) proves separately that the axial arm at $Y.\mathrm O$ facing $BE$ supplies an independent vacancy. It requires $\ell F>wm^2$, whereas the exceptional end requires $\ell F<wm^2$, so the two cannot occur together. This accounts for all possible overlaps.

## 6. Six paths forced by the count

Split each double mark with a leaf into separate terminal vertices, one for **each incident end of a surviving edge**. These objects had weight zero, so the split leaves $\mathscr D$ unchanged. Every other vertex has weight one and degree at most two. Every component is therefore an isolated vertex, a cycle or a path. A cycle contributes zero to $\mathscr D$, and a path contributes the number of its terminal vertices created by the split minus one. Consequently at least $\mathscr D$ paths have such a terminal vertex at each end. The two ends may originally have belonged to the same double mark.

We may discard two further classes of these paths, charging each path at most once. If an intermediate fan with no registration and two comparisons has a static $DA$ against $DA$, we use the pair $AA$ at the far end. For an exceptional end as in [07, §4](07-acute-checks.md), we use the registration vacancy of §5. The group leaves and degree-two targets used by the surviving paths are all distinct, and the intermediate fans used here differ from the targets deleted earlier.

More precisely, let $n_-,n_+$ count the nondesignated vertices $AAB,AAE^4$, respectively, used as witnesses from §3 up to this point. Let $s$ count all original vacancies claimed separately, including the short perpendicular positions outside the target set in §4. Section 5 ensures that

$$
 u\ge n_-+s,\qquad B_+\ge2(H_E+n_+).
$$

Hence the number of remaining paths with terminal vertices at both ends is at least

$$
 3J+u+\Gamma+H_E-n_--n_+-s
 \ \ge\ 6+3b+6n_{E^8}+\Gamma+4H_E+5n_+\ \ge\ 6 . \tag{5}
$$

**Yet neither type of terminal vertex can lead to such a path.** Starting at a terminal vertex, the first edge must lead to a three-term group with a leaf. Consecutive groups meet at targets with no registration and two comparisons, until the next double mark is reached. The argument in [07, §§4–5](07-acute-checks.md) need only follow the path that far.

* If the terminal vertex comes from a short-arm leaf $S$, the first group must have its leaf at an interior T-junction. There are only fifteen states on entering the next position. Continuing through groups preserves the T-leaf condition and gives a closure of eighteen states. The reciprocal ratios required at two ends of type $S$ are impossible. The first group from a full leaf, on the other hand, must have a full-vertex leaf. We must therefore first encounter a leafless double mark whose two positions $W$ must be compatible. Section 5 of [07](07-acute-checks.md) excludes all twenty-six final equations.
* If the terminal vertex comes from a full leaf $M$, only twenty-four records remain for the first group, including positions other than $\mathrm S$ at covered full leaves. No second group can follow, and the group cannot connect directly to another full-leaf end. After the exceptional end is removed, the same compatibility check for the two positions $W$ at a leafless double mark leaves only thirty-seven equations for the other twenty-three records. All are impossible.

This contradicts (5). Thus $\Delta\ge1$ in the acute case. $\square$
