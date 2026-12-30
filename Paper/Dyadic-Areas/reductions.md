# Shorter finite checks for the acute and seven cases

[Main theorem](00-theorem.md) · [Common argument](03-quadrilaterals.md) · [Reproduction guide](../../Code/Dyadic-Areas/Reductions/README.md)

Two changes in the order of the argument reduce the finite part of the proof of $\Delta\ge1$. In the acute case we charge two kinds of deletions **before** bounding the degrees of the double marks. This makes strict inequalities available at every admissible real embedding. In the seven case we keep the arm shared by two comparisons when forming the first equation. We can then recover the possible minimal polynomials directly and test each one with a single extra position.

Both arguments assume $\Delta<1$ and retain the geometric reductions in the preceding chapters. They use finite computations. The following table specifies where each replacement begins and ends.

| Case | Inputs retained | Checks replaced |
|---|---|---|
| Acute, $6415$ | [Chapter 4](04-acute.md) through the deletion of all edges with two registrations in Step 4, its §5 on simultaneous charges, and the local tables in [Chapter 7](07-acute-checks.md) through §3.2, §4.1 and the eighteen-state closure in §5 | The test for three positions in §3.3, the adjacent-group test in §4.2, the reciprocal and terminal tests in §5 |
| Seven, $2473$ | [Chapter 5](05-seven.md), §§1–5, including the exceptions at the short end, and the degree, endpoint and real-root restrictions in [Chapter 8](08-seven-checks.md) | The first pairing in Chapter 5, §6, the recovery of factors and the selection of extra positions in Chapter 8 |

Write $c=\sqrt2$ and $K=\mathbb Q(c)$. A pair $(a,b)$ in a coefficient list means $a+bc$. Lists start with the constant coefficient. In a reduction at $(p,c_0)$ we send $c$ to $c_0\bmod p$. Irreducibility certificates always require preservation of degree.

## 1. Early edge deletions in the acute case

Use [Chapter 3, §3](03-quadrilaterals.md) to reconstruct the **whole** tiling at the least real conjugate of $h$. Only now fix the comparison groups, arm orders, leaves and registrations. In this part

$$
 1<h<c,\qquad w=h-1,\qquad \ell=c-h,\qquad
 m=\sqrt{2-c}\,h,\qquad F=1+w^2,\qquad d=\ell/w.
$$

The degree of $h$ over $K$ is even. There are at least two distinct real images of $h$, all in $(1,c)$. Subsequent real embeddings are applied to identities of the chosen diagram. They need not preserve the order of points on a seam.

### 1.1. The excess before the degree bound

Stop in [Chapter 4, §4](04-acute.md) immediately after removing all edges with two registrations. Split a double mark with a leaf into one terminal vertex of weight zero for each end of a remaining edge there. The objects of weight one are three-term groups with a leaf, of degree at most two, and leafless double marks $Y$, still of degree at most three. The degree of an object below refers to surviving edges. Target degrees are measured in the original diagram.

1. If a degree-two target with two comparisons has a static $DA$ against $DA$ in its fan, delete the edge and charge a single pair $AA$ at the far end, read in reverse. Repeatedly remove weight-one objects of degree at most one. Their weights pay for all edges removed with them.
2. Both nonleaf positions of each remaining group now meet ordinary degree-two targets. A registered term in such a group would have to join those two positions, since the leaf carries no registration. They would carry paired registrations of the same double mark. For a leafless mark this was excluded in Step 3 of Chapter 4. For a mark with a leaf use the pairing test at the start of [Chapter 7, §4](07-acute-checks.md). That test needs only the two surviving nonleaf positions. It does not require the graph to be a union of paths. Thus no term of a surviving group carries a registration.
3. Remove the edge at the short perpendicular arm of each exceptional end $X=21020$ of type MS, charging its long-arm registration as in Chapter 4, §5. Prune weight-one objects of degree at most one again and discard isolated terminals and components consisting entirely of degree-two objects of weight one. Each discarded cycle has equal weight and edge count.

The static contacts in step 1 are at targets with two comparisons, disjoint from the earlier uses of leaves and of targets with registrations. An exceptional end cannot use the same short arm as an edge with two registrations. The other possible overlaps are precisely those resolved in Chapter 4, §5. With the counting notation of its equation (5), we still have $u\ge n_-+s$ and $B_+\ge2(H_E+n_+)$. Each new charge removes a single edge, so the current excess satisfies

$$
\begin{aligned}
 \mathscr D
 &=\#\{\text{remaining edges}\}-\text{remaining weight}\\
 &\ge 3J+u+\Gamma+H_E-n_--n_+-s\\
 &\ge 6+3b+6n_{E^8}+\Gamma+4H_E+5n_+\ge6 .
\end{aligned}
$$

We will make no further charge for either deletion when we eventually count paths.

### 1.2. A sign lemma before paths are known to exist

**Lemma.** At every real embedding the three terms of each surviving group have the same sign. For a position $W$ with one registration and one active comparison, read from $W$ towards a full-vertex leaf of the group. Its leaf ratio satisfies

$$
 t<1\quad\text{if }W\text{ is at a full vertex},\qquad
 t>1\quad\text{if }W\text{ is at an interior T-junction}
$$

at every real embedding.

**Proof.** Color an unregistered term by its sign in the real image, using the normalization of Chapter 3, §3. An axial sum for equal perpendicular arms has the same color as either constituent, since their scale ratio remains positive. The color count in that section gives matching colors at every full-vertex comparison. Indeed, since all original arms of a tile have one color, each axial change at an interior T-junction needs a change on a shared ray in its fan. These exhaust the bound on end changes. At an unregistered interior T-junction joining two surviving groups, one comparison is axial and the other on a shared ray. They either both change color or both preserve it.

For a group with a T-leaf the ratio of the two smaller terms is a positive monomial in each real image. Thus these terms and their sum have one color.

Suppose a group with a full-vertex leaf has both colors. The leaf comparison preserves color. Both other comparisons must change color, so both are at interior T-junctions. Exactly one is the axial comparison of the smaller terms. Follow the other comparison, on the shared ray. If the next object is a group, its axial comparison changes color and has already been used at this junction. Its leaf is again a full-vertex leaf, and the remaining comparison again changes color on a shared ray. Every group traversed has degree two. Repetition would give an isolated cycle already discarded. We must therefore reach a double mark.

Here the only active comparison is off the axis. The axis is static, forcing a short perpendicular registration by Chapter 4, §1. Such edges at leafless marks have been deleted. We have reached an MS end, the short perpendicular position of a mark with a full leaf.

With the exceptional end removed, the MS entries of [Chapter 7, §4.1](07-acute-checks.md) are $11021$ and $11022$, with leaf ratios $d$ and $1/d$ respectively, both less than one in the chosen diagram. In the first case $d$ is strictly decreasing, so the inequality at the least root holds at every real image. In the second case $Q_{17}(h)=0$. In ascending powers of $T$ the coefficients of

$$
 [2(1+T)]^4 Q_{17}\left(\frac{1+c+2cT}{2(1+T)}\right)
$$

are

$$
 37-26c,\quad12-2c,\quad136-68c,\quad576-368c,\quad704-480c .
$$

All are positive, so every real image satisfies $h<(1+c)/2$, hence $1/d<1$. In either case the leaf terms have the same sign, and their ratio in the indicated direction remains less than one. Subtracting the smaller from the larger gives a third term of that sign, a contradiction. The inequalities for $W$ now follow by reading the two possible comparisons from $W$ to the leaf. $\square$

**Corollary.** If a leafless mark $Y$ still has three positions $W$, then $k_Y>1$ at every real embedding.

Indeed, at each position the ratio of the compared terms is positive. In the fan formula $b=z\eta_g^e$ of Chapter 7, §2 the monomial $z$ is positive and $e=\pm1$. Thus each multiplier $\eta_g$ is positive. The two axial positions give $k_Y=\eta_{\mathrm U}/(r\eta_{\mathrm O})>0$ and the long perpendicular position gives $1-1/k_Y=\eta_{\mathrm L}>0$. This conclusion uses **all three** positions after pruning. We do not impose it on two positions or in the earlier two-registration test.

## 2. Two common real roots at three positions

For each pair $ij$ take the three columns $\mathrm O,\mathrm U,\mathrm L$ of [Chapter 7, §3.1](07-acute-checks.md). Each record gives a fraction $k=N/D$. Preserve the positive denominators in the formulas solving for $k$. The sign lemma shows that $1\pm t$ has the required sign at every real image, and we cancel only positive monomials. Consequently each of the three representations has $D>0$ and $N-D>0$ at every such image.

First match the codes of the static terms facing the two axial arms by reversal. Use the four valuations of Chapter 7, §3.2, taken on

$$
 N,\quad D,\quad N-D,\quad
 \begin{cases}
 N+D & i=j,\\
 w^2N+D & j>i,\\
 N+w^2D & i>j .
 \end{cases}
$$

Subtract the first exact value among the first two entries from all four, retaining the distinction between exact values and strict lower bounds. Such an entry exists. The multiplier is formed from $1\pm t$ and a monomial by division and possibly inversion. Since $V(t)$ is odd, one of $N,D$ in each inverse formula is a monomial or a monomial times a binomial without cancellation at the least valuation. Group each column by the resulting four entries. For any two groups the four differences of corresponding valuations must admit a common value, since equivalent representations give proportional quadruples. Require this pairwise and order the three groups by increasing size, breaking ties in the order $\mathrm O,\mathrm U,\mathrm L$.

For two records $x,y$ form $N_xD_y-N_yD_x$ and remove all powers of $h,h-1,h-c$ if the result is nonzero. Bisect $(1,c)$ nine times. On each open interval $I=(a,b)$ use the transform

$$
 \mathcal B_I(f)=(1+T)^{\deg f} f\left(\frac{a+bT}{1+T}\right).
$$

Let $v_I(x,y)$ be the number of coefficient sign changes in the transformed cross difference, ignoring zeros and capped at two. Assign two for an identity. Override this by zero if any of $D_x,N_x-D_x,D_y,N_y-D_y$ has no positive coefficient after transformation. The necessary condition on a triple is

$$
 \sum_I \min\{v_I(x,y),v_I(y,z),v_I(z,x)\}\ge2. \tag{1}
$$

In fact two distinct real images must be roots of every cross difference, and neither can be a subdivision point in $K$. If they lie in one interval, each nonzero difference has at least two sign changes there by Descartes' rule. The positivity tests are necessary because $T>0$. Thus we can prune a parent interval as soon as positivity fails or a nonzero difference has no variation.

Take the first pair from the two smallest groups. Discard it if $\sum_I v_I(x,y)<2$. For each remaining interval try only third entries passing the two positivity tests there. The middle columns below count a pair and an interval once if an extension exists, and then count each possible third entry on that interval.

| $ij$ | Distinct first pairs | Pairs with an extendible interval, counted per interval | Extensions, counted per interval | Satisfying (1) |
|---|---:|---:|---:|---:|
| 00 | 2,416 | 0 | 0 | 0 |
| 01 | 12,542 | 471 | 8,672 | 0 |
| 10 | 4,351 | 6 | 10 | 0 |
| 11 | 5,022 | 106 | 1,056 | 0 |

Caching by ordered pair gives 26,543 cross differences including the tests against the third entry. The former test took 54,468 cross differences and 6,023 modular gcd joins. Formula (1) removes those joins and the need for a slope test at this step. The counts do not measure the cost of the interval arithmetic.

There is no remaining degree-three $Y$. Every object of weight one now has degree two. Any component without a terminal is a cycle of excess zero and may be dropped. Each other component is a path with a terminal at each end, of excess one, so there are at least six paths. Both terminals can have come from the same mark.

## 3. What can follow a terminal in the acute case?

### 3.1. Two short-arm ends

In the eighteen states of [Chapter 7, §5](07-acute-checks.md) the five ratios and their valuations are

$$
\begin{array}{c|ccccc}
 t & d & u=F/(w\ell) & s=dF/m^2 & R=m^2/(w\ell) & 2/d\\ \hline
 V(t)&1&1&-1&3&3 .
\end{array}
$$

Here $u,s$ denote ratios, independent of the earlier counts. If two short-arm ends meet through groups alone their ratios are reciprocal. Valuations leave only $us$ and $ds$. The expression $F-m^2=(c-1)h^2-2h+2$ decreases strictly to zero on $(1,c)$. Thus

$$
 us=\frac{F^2}{w^2m^2}>1,\qquad
 ds=(1+w^{-2})\frac{\ell^2}{m^2}.
$$

The latter product decreases strictly, so cannot equal one at two distinct real images. All eighteen states lead only to groups with T-leaves, whereas the first group from a full leaf has a full-vertex leaf. Hence a path starting at a short-arm end must encounter a leafless double mark before its other end.

### 3.2. A group adjacent to the first group from a full leaf

We use the twenty-four first records in [Chapter 7, §4.1](07-acute-checks.md) and remove the exceptional MS record $21020$. Keep the direct match at the start of its §4.2. For two ends in one group the reversed triple $(P^*,B^*,Q^*)$ forces $tt'=1$. The only products are $m^2/w>1$ and $wm^2/\ell^2$, the latter strictly increasing. Neither works at both real images.

For a second group take the unregistered two-comparison fans of that section with first comparison $B^*,P^*$, and omit static $DA,DA$. One comparison must be axial at an interior T-junction. Write $z$ for the product of the incoming-to-outgoing arm ratios at the angles. The two comparisons require $z=R_1R_2$, with $p=1/t$ in the first comparison and $p=t'$ in the second, where

$$
 R_j=
 \begin{cases}
 (p-1)^e&\text{axial, full-vertex leaf},\\
 (1-p)^e&\text{nonaxial, full-vertex leaf},\\
 (1+p)^e&\text{nonaxial, T-leaf}.
 \end{cases}
$$

Take $e=1$ if the common term precedes the comparison as its outgoing arm, and $e=-1$ otherwise. Try both when the codes coincide. There is no axial case with a T-leaf. Require $V(z)=V(R_1)+V(R_2)$ using $V(R_j)=e\min(0,V(p))$.

Clear denominators. No identity occurs. Besides $h,h-1,h-c$, remove all powers of

$$
 h^2-2h+2,\qquad h^2-(2+c)h+2+c ,
$$

whose discriminants are $-4,-2$. Apply the dyadic slope test of [Chapter 3, §5](03-quadrilaterals.md) and require at least two variations on the whole interval. This leaves 96 records. Whenever a first record prescribes $Q_{17}$ or $Q_{46}$, require divisibility by that polynomial.

Use §1.2 in the direction of the actual readings. At **every** real image the first ratio must satisfy $t<1$ for MS and $t>1$ for MW. With a full-vertex leaf in the second group, require $t'>1$ in an axial comparison and $t'<1$ otherwise. A second group with a T-leaf adds no inequality. Divide $(1,c)$ into 256 equal open intervals. After clearing positive monomial denominators, each required positive expression must have a positive coefficient under $\mathcal B_I$. Retain intervals with positive variation of the equation and all these sign conditions. Discard intervals before the first retained one allowing $k_X>1$. This last inequality is required only at the least root. The sum of the variation bounds over the remaining intervals must be at least two.

Four distinct polynomials survive, all from $20021$. The following are their full coefficient lists in ascending powers of $h$.

~~~text
A1  (0,-8) (24,16) (-52,-28) (48,42) (-36,-30) (6,21) (-8,-1) (1,0)
A2  (0,-16) (48,48) (-144,-96) (224,136) (-220,-142) (126,122) (-88,-42) (-16,46) (-6,-3) (1,0)
A3  (0,-16) (48,48) (-152,-92) (224,140) (-218,-146) (132,118) (-70,-55) (24,18) (-6,-3) (1,0)
A4  (0,-32) (96,128) (-384,-304) (784,512) (-1032,-652) (916,664) (-640,-476) (294,282) (-140,-90) (38,24) (-8,-3) (1,0)
~~~

| Polynomial | Degree | $(p,c_0)$ for irreducibility |
|---|---:|---|
| $A_1$ | 7 | $(23,5)$ |
| $A_2$ | 9 | $(23,5)$ |
| $A_3$ | 9 | $(31,23)$ |
| $A_4$ | 11 | $(31,23)$ |

For each reduction $f$ of degree $n$ one may verify $X^{p^n}\equiv X\bmod f$ and $\gcd(f,X^{p^{n/q}}-X)=1$ for every prime $q$ dividing $n$. All four irreducible degrees are odd, contrary to the even relative degree of $h$. Thus a second group is impossible.

### 3.3. The first leafless double mark

Suppose that a path reaches its first leafless mark $Y$. It uses one position $W$ there, and a different position $W$ must be available. At the first position use the eighteen states for the approach from a short-arm end. The leaf is a T-leaf and $(1/t,P,Q)$ in the arrival reading must be a reachable state. From a full-leaf end reverse the first group by

$$
 (t,\text{type},P,Q,B)\longmapsto
 (1/t,\text{opposite type},P^*,B^*,Q^*),
$$

interchanging the axial and nonaxial full-leaf types. For the second position take the whole single column of Chapter 7, §3.1. Number $\mathrm L,\mathrm U,\mathrm O$ by $g=1,2,3$.

**Prescribed minimal polynomial.** For the full-leaf sources prescribing $Q_{17}$ or $Q_{46}$ use $p=131071$, $c_0=512$ and respectively $h_0=24688,97068$. The indicated polynomial vanishes at this image and its leading coefficient is a unit. Equality of two real fractions implies that their cross difference is divisible by the prescribed relative minimal polynomial. Division by a polynomial with unit leading coefficient commutes with reduction here. Thus the two projective points $[N:D]$ must agree at the given image, even if one denominator vanishes. No coordinate pair is $(0,0)$.

We can take the union of the two other columns without matching axial codes. The table gives the cardinalities of the image sets. Every intersection is empty.

| Polynomial | $i_Yj_Yg$ | First column | Union of the other columns |
|---|---|---:|---:|
| $Q_{17}$ | 001 | 14 | 480 |
| $Q_{17}$ | 012 | 15 | 774 |
| $Q_{17}$ | 103 | 15 | 520 |
| $Q_{17}$ | 112 | 15 | 780 |
| $Q_{17}$ | 113 | 15 | 1,063 |
| $Q_{46}$ | 001 | 1 | 494 |

**One exclusion by reversal.** Suppose the first group from a full leaf has $PQB=147557$ and $t=d$. Its last arm $Q^*$ is $DE$. In the leaf fan the first and last $D$ ratios cancel and the formal ratio $d$ forces entry at the middle $A$ through $AD$. Thus the fan reads $54,10,45$ in the arm codes of Chapter 7, §1. The tile $C$ at the term $B$ is entered through $DE$, and $C.DA$ faces $AD$ statically. Reading backwards gives a $D$ adjacent to $C.A$. If the opposite end meets $Y$ at a full vertex, $B^*=ED$ already accounts for its unique $E$, namely $C.E$. A registration at $Y.\mathrm U$ would make $C.A=Y.\mathrm S$ an interior T-junction containing $A,D$, whose sum exceeds a straight angle. Exclude this registration.

**Remaining sources.** For two axial positions require reversed codes on the statically opposing terms. Apply the four-valuation test. Before cross multiplication, divide $(1,c)$ into eighths and require a common interval on which both representations of $k_Y$ and any required $k_X$ can exceed one. Test $D,N-D$ for positive coefficients after transformation. Cross multiply, remove the three linear and two quadratic factors of §3.2, and apply the slope and whole-interval tests. There are no identities.

Finally use 128 equal intervals. On each interval with positive variation each column separately must have at least one source allowing the inequality of §1.2, tested on the numerator of $1-t$ or $t-1$ after clearing a positive monomial. T-leaves impose no such test. Begin summing at the first admissible interval also allowing all the required $k>1$. The sum of variation bounds there and on later admissible intervals must reach two. Again, the $k$ inequalities apply only at the least root.

| Approach | After four valuations | Cross differences | After slope test | After whole interval | Distinct final polynomials |
|---|---:|---:|---:|---:|---:|
| Short-arm end | 1,686 | 1,558 | 694 | 27 | 3 |
| Full-leaf end | 1,670 | 994 | 523 | 32 | 0 |

The three coefficient lists are

~~~text
B1  (0,8) (-24,-16) (52,20) (-84,18) (14,-22) (96,-15) (-136,46) (99,-45) (-28,13) (4,-2)
B2  (8,8) (-40,-32) (96,50) (-120,-42) (28,53) (88,-73) (-115,67) (62,-33) (-16,8) (2,-1)
B3  (0,-4) (4,12) (4,-22) (2,10) (28,-24) (6,-3) (14,-10)
~~~

The two nonics remain irreducible at $(7,4)$ and $(41,24)$ respectively and have odd degree. The sextic $B_3$ remains irreducible at $(127,16)$, but

$$
 2^6 B_3(1/2)=346-256c<0,\qquad
 8^6 B_3(5/8)=2681710-1886546c>0 .
$$

It has a forbidden real root. Neither approach can reach $Y$, and §§3.1–3.2 excluded reaching the other terminal through groups alone. This contradicts the six paths of §2 and proves the acute case.

With the two-registration test unchanged, the four batches of cross differences total $37,557+26,543+1,558+994=66,652$. This convention excludes the first-group and adjacent-group checks.

## 4. Matching the shared arm in the seven case

There are two independent allocations of credit. In this section we restrict the five designations to marks with all four endpoints in use. This gives a nonidentity equation satisfied by every tiling of the given type. Only in §5 do we need $\Delta<1$ to limit the possible relative minimal polynomials. In §6 we return to the original five designations and add one position for each candidate. Credits from the two arguments are never added.

### 4.1. Conventions and the first allocation

Reset the notation as in [Chapter 5](05-seven.md). In this case the angles $A,B,E,D$ measure $2,4,7,3$ units of $\pi/8$. Put

$$
\begin{gathered}
 z>0,\quad w=1+z,\quad\ell=c+z,\quad m=\sqrt{2-c}\,z,\quad
 M=m^2,\quad S=1+w^2,\quad s=S/w^2,\\
 h=\ell/w,\quad d=\ell/m,\quad
 (W_0,W_1,W_2)=(u,h,v)=(h/d^2,h,hd^2),\\
 W=\{u,h,v\},\qquad Z=\{md^j:j=-3,-1,1,3\}.
\end{gathered}
$$

Targets are full vertices $AEE,DDDE$ and interior T-junctions $ADD$. Let $P$ count targets, $R$ interior T-junctions other than $BB$, and $Q$ double marks. A comparison group $G$ has $q_G+2$ terms after contraction, where $q_G$ counts the non-$BB$ division points left over after accounting for the differences. Thus $\sum_G q_G=R-Q$. Call the group positive if $q_G>0$, and static otherwise. At an ordinary $ADD$, one without a short perpendicular arm, the axial comparison belongs to a positive group.

The short perpendicular arm at a double mark is $BA$. Write $i=0,1$ for long arm $BA,BE$, respectively, and $k>1$ for the ratio of the long perpendicular length to the short one. The following table gives the far endpoints, multipliers and inverse formulas. In its last column $x$ is the multiplier.

| Position | Endpoint for $i=0,1$ | Multiplier | Recovered $k$ |
|---|---|---|---|
| Short perpendicular $\mathrm S$ | $A,A$ | $k-1$ | $1+x$ |
| Long perpendicular $\mathrm L$ | $A,E$ | $1-1/k$ | $1/(1-x)$ |
| Axial, short-arm tile $\mathrm E$ | $E,E$ | $1+kw^{2i}$ | $(x-1)/w^{2i}$ |
| Axial, long-arm tile $\mathrm O$ | $E,A$ | $1+1/(kw^{2i})$ | $1/[w^{2i}(x-1)]$ |

For this first allocation, designate a position **only if** $\mathrm S$ is an entirely static target and all four endpoints are targets. In that event use the following list.

| $i$ | $k$ | Designation |
|---|---|---|
| 0 | $1+u$ | $\mathrm L$ |
| 0 | $1+h$ | $\mathrm O$ |
| 1 | $1+u,1+h,1+v$ | $\mathrm O$ |

The short fan gives $k-1\in W$ if $\mathrm S$ is entirely static. In the missing case $i=0,k=1+v$, the last $D$ is entered along $DE$ and the opposite end of the static difference gives a second $A$ at $\mathrm L$, precluding a target.

Use the regular multipliers

$$
\begin{gathered}
 a_y=1+\frac{1}{w^2(1+y)},\qquad e_h=1+\frac1{1+h},\\
 I'_A=\{1,2,s,a_u,a_h,a_v\},\qquad I_A=I'_A\cup\{u/(1+u)\},
 \qquad I_E=\{1,2,S,e_h\}.
\end{gathered}
$$

For sets take products and quotients elementwise and put $D^\pm=D\cup D^{-1}$. The dangerous multipliers from [Chapter 5, §3](05-seven.md) are $W$ at $\mathrm S$ and, according to the endpoint angle, $X_A$ or $X_E$ elsewhere, where

$$
 V=I_E\cup M/I_E,\qquad X_A=hV^2/M,\qquad X_E=Z\cup V(h/I_A)^\pm .
$$

Here $V$ is a set. Solving for $k$ with the table above gives a dangerous key $(i,k)$ only for a defined value $k>1$. Retain the twelve tests for the same key at different positions, one for each choice of $i$ and unordered pair of positions. Retain every source of a rational expression.

Designated positions and nontargets receive zero credit. Give one unit to an entirely static short endpoint and to a position $M_*$ that is the unique undesignated double-mark position at an entirely static full vertex. All other undesignated target positions receive half a unit each. In the absence of a dangerous-key coincidence at distinct positions, at most one position at the mark receives a full unit. With at most three targets, expenditure is at most $1+2/2=2$. With four targets, if $\mathrm S$ receives one unit there is a designation. The sole remaining possibility of an excess occurs with four targets, one $M_*$ and a short endpoint that is not entirely static. Change the credit at $\mathrm S$ to zero in this case. This cannot change any full vertex defining an $M_*$.

Two geometric restrictions follow from the new rule.

* A designated $\mathrm L$ is an $A$ in an $AEE$ and its difference term is static. The $AB$ at this $A$ must face $ED$. Its opposite arm comes from the outgoing edge of the last $D$ at the short end, and the other choice would supply a second $A$.
* The other end $\mathrm E$ of the axial sum at a designated $\mathrm O$ is a target containing an $E$. If this comparison at $\mathrm O$ is static, its opposite term cannot be an unchanged $AB$ or $EB$. Such an edge would deliver $B$ to $\mathrm E$, whereas no target contains $B$. The target hypothesis matters here, since $E$ and $B$ alone could occur together at $ABDE$.

### 4.2. Ordered arm pairs for a full charge

Order a comparison as the preceding outgoing arm and the following incoming arm. When this is the only comparison belonging to a positive group, the product around the fan in this direction is the first label divided by the second. Use the following symbols. The symbols in the second column are labels for arms, distinct from the numerical multipliers.

| Arm or pair of endpoints | Symbol |
|---|---|
| $AD,ED,DA,DE$ | $\mathtt a,\mathtt e,\mathtt A,\mathtt E$ respectively |
| Unchanged $AB$ or $EB$ | $-$ |
| Axial sum with equal perpendicular arms | $(\mathtt{a2},\mathtt{a2}),(\mathtt{as},\mathtt{eS}),(\mathtt{e2},\mathtt{e2})$ and their reversals |
| Designated long perpendicular or axial endpoint of the long-arm tile | $\mathtt{aL}$ or $\mathtt{aO},\mathtt{eO}$ |
| Short perpendicular at a fully charged short end | $l_0=\mathtt{lA},\ l_1=\mathtt{lE}$ |

In a sum the first letter names the angle and the suffix its multiplier. The multiplier of $\mathtt{aL}$ is $u/(1+u)$, that of $\mathtt{eO}$ is $e_h$, and $\mathtt{aO}$ retains all three sources $a_u,a_h,a_v$. The multiplier of $l_i$ is $k-1$.

**Full vertices and tests against one.** Enumerate the fans $AEE,EDDD$. At every angle independently allow either direction and choose multipliers from $I_A,I_E$. In the forward direction use

$$
 AB\longrightarrow AD,\qquad EB\longrightarrow ED,\qquad DE\longrightarrow DA
$$

with factors $h/\alpha,m/\beta,d$, respectively, for multipliers $\alpha,\beta$. Reverse the factors in the reverse direction. Read all consecutive arm pairs cyclically. Reject a fan if $\mathtt{aL}$ does not face $\mathtt e$, or if $\mathtt{aO}$ or $\mathtt{eO}$ faces $-$. These restrictions hold for static comparisons. For the active comparison of a group exceeding its budget, the second restriction follows separately from the fact that all its positions are targets.

Test the resulting full-fan products against one. At an ordinary $ADD$ test $W/I'_A$ against one. If a short end given zero credit because of $M_*$ had unit product, then $k=1+y$ for $y\in W$, already covered by the coincidence test at different positions.

Suppose none of these tests gives a nonidentity equality. Every entirely static target then has at least one unit. At a target with less than a unit, charge half a unit for each comparison in a positive group, increasing it to a *full charge* of one unit if there is just one such comparison and the target has zero credit. The total charge $C$ satisfies

$$
 P\le 2Q+C .
$$

Groups with at least four terms cost at most $q_G+2\le2q_G$. A three-term group exceeding its budget of two has charges at all three positions, at least two of them full. In particular all three positions are targets. As in Chapter 5, §4, the unique like-sign comparison lies on the axis of an ordinary $ADD$, denoted by $C_0$. The other two comparisons each involve a small term and the large term.

For a full charge at a full vertex of such a group, take the smaller term first and record the directed ratio $x$ in a column $\mathcal H$ indexed by its ordered arm pair. Neither arm can be $-$, since the other end would supply a $B$ to a target. Neither can be $\mathtt{aL}$, since the designated difference is static.

**Short ends.** A full charge at an ordinary $ADD$ must be on its axis. Thus an opposite-sign comparison with full charge at an $ADD$ must lie at a short endpoint whose credit was changed to zero. All four endpoints of this mark are targets. To find $M_*$, take the full fans above, replace one $AB$ or $EB$ multiplier by an unknown, and solve for it by setting the fan product equal to one. Invert the resulting multiplier by the table in §4.1 and require $k>1$. Keep two additional restrictions.

1. If $M_*$ is at $\mathrm L$, the difference is static and the long end is an $AEE$. The unknown arm faces $\mathtt e$ or $\mathtt a$, giving respectively $\epsilon_2=0$ or $1$ from the outgoing arm of $D_2$ at the short end.
2. If $M_*$ is at $\mathrm E$ or $\mathrm O$, the other endpoint of the axial sum is a target, so a static opposite term cannot be $-$. For $i=1$ and $M_*$ at $\mathrm E$, it also cannot be $\mathtt A$ (the arm $DA$). Otherwise $\mathrm O$ receives an $A$ from the end of $DA$ in addition to the long-arm tile's $A$.

Let $\epsilon_j=0,1$ mean that the traversal enters $D_j$ through $DA,DE$ respectively. Put $p_0=\mathtt A,p_1=\mathtt E,q_0=\mathtt E,q_1=\mathtt A$. The three possible pairs and the forward product are

$$
 (\mathtt a,p_{\epsilon_1}),\qquad
 (q_{\epsilon_1},p_{\epsilon_2}),\qquad
 (q_{\epsilon_2},l_i),\qquad
 J=\frac{W_{\epsilon_1+\epsilon_2}}{k-1}.
$$

If the unique full charge occurs at either of the first two pairs, the difference is static, forcing $\epsilon_2=0$ when $i=0$. If it occurs at the third, $M_*$ cannot be at $\mathrm L$. Enter the permitted pair with ratio $J$, and its reversal with $1/J$, in the column $\mathcal Y$.

**Like signs.** Suppose the two small terms on the axis at $C_0$ have lengths $r,b$ and use the ratio $r/b$. Here the order of the pair is **denominator first**, numerator second. For $\alpha\in I'_A$ let $b_A$ be the corresponding $AB$ symbol. According as $AB$ is exterior, $AD$ is exterior, or $A$ is in the middle, record

$$
 (b_A,q_{\epsilon_2}),\qquad
 (p_{\epsilon_1},\mathtt a),\qquad
 (p_{\epsilon_2},q_{\epsilon_1}),\qquad
 \frac{W_{\epsilon_1+\epsilon_2}}{\alpha}.
$$

Reject a pair containing $-$ and include each remaining reversal with reciprocal ratio. This gives $\mathcal C$. The two comparisons off the axis may still contain $-$.

### 4.3. Matching the two ends of one term

Let $\mathcal P$ consist of the following pairs and their reversals.

$$
 (\mathtt a,\mathtt A),\quad(\mathtt e,\mathtt E),\quad
 (\mathtt{a2},\mathtt{a2}),\quad(\mathtt{as},\mathtt{eS}),\quad
 (\mathtt{e2},\mathtt{e2}).
$$

**Claim.** The term shared by two fully charged comparisons has its endpoints in $\mathcal P$.

An original uncontracted edge cannot have a $B$ endpoint here. Contraction with equal perpendicular arms gives exactly the last three possibilities. At a double mark, the two ends of an axial sum cannot both receive zero credit. Nor can both ends of a perpendicular difference have zero credit at fully charged comparisons. A designated long perpendicular occurs only in a static difference, while a short end changed to zero credit has no designation elsewhere at that mark. This proves the claim.

There are now just two pairings to make.

* **One comparison of each sign type.** The shared small term has length $b$ and the large term has length $r+b$. Take $c_0\in\mathcal C$ and $x\in\mathcal H\cup\mathcal Y$ only if their first arms form a pair of $\mathcal P$. Test $1/x=1+c_0$, since $c_0=r/b$ and $x=b/(r+b)$.
* **Two opposite-sign comparisons.** Take $x,y\in\mathcal H\cup\mathcal Y$. Their second arms, on the common large term, must form a pair of $\mathcal P$. Of their first arms one must be in $\{\mathtt a,\mathtt e\}$ and the other in $\{\mathtt a,\mathtt e,\mathtt A,\mathtt{a2},\mathtt{eS},\mathtt{lA}\}$. Test $x+y=1$.

For the second restriction, both small terms have their other ends at $C_0$. At least one axial arm there starts at $D$, sending $\mathtt a$ or $\mathtt e$ to its other end. If the other arm starts at $A$, the original $AD$ sends $\mathtt A$, an equal-arm axial sum sends $\mathtt{a2}$ or $\mathtt{eS}$, and an unchanged $AB$ sends an inadmissible $B$. An axial sum at a double mark with an $A$ at $C_0$ has its other endpoint at the undesignated position $\mathrm E$, which cannot receive zero credit here. A difference can only have its long end at the $A$ of $C_0$, sending $\mathtt{lA}$ to the other end.

If both full charges are at short ends, the only pairing left is $(\mathtt a,\mathtt A)$ with $(\mathtt A,\mathtt a)$. At each end the comparison is $A.AD$ against $D_1.DA$, so $\epsilon_1=0$ and the difference is static. These are precisely the restrictions needed for the $G$ test of Chapter 5, §3.

### 4.4. Identities and the number of pairs

For each rational function take the union of the permitted arm pairs over **all** its sources. The full-fan records are a restriction of the original ones. For an axial $M_*$ the original table allows all of $W$. At $\mathrm L$ solving for the multiplier gives the following possibilities, with $\alpha\in I_A$ and $e,g\in I_E$.

| $i$ | Opposite arm | $\epsilon_2$ | Multiplier at $\mathrm L$ |
|---|---|---:|---|
| 0 | $ED$ | 0 | $hM/(eg),he/g$ |
| 1 | $ED$ | 0 | $hM/(\alpha e),M\alpha/(he)$ |
| 1 | $AD$ | 1 | $hM/(\alpha e),he/\alpha$ |

Thus the source checks and the far-endpoint arguments in [Chapter 5, §§4–5](05-seven.md) apply. There are no identities for two full vertices or two short ends. The three mixed identities have the following allowed pairs, with $x$ the small-to-large ratio at the full vertex.

| $x$ | Pair at the full vertex | Pair at the short end |
|---|---|---|
| $u$ | $(\mathtt e,\mathtt a)$ | $(\mathtt a,\mathtt A)$ |
| $s/h$ | $(\mathtt e,\mathtt a)$ | $(\mathtt A,\mathtt A)$ |
| $h/e_h$ | $(\mathtt a,\mathtt e)$ or $(\mathtt e,\mathtt e)$ | $(\mathtt a,\mathtt E)$ |

The first two rows give the far-endpoint contradictions in Chapter 5, §5. In the last row the short end already has $(\epsilon_1,\epsilon_2)=(1,0)$, so only the $i=0$ long-end source of that chapter remains. Let $b$ count groups actually exceeding their budget by this last possibility, each by at most one. The shared $AA$ edge can be followed back to its unique short end. At a point with $n_A$ angles of type $A$, at most $\lfloor n_A/2\rfloor$ groups can use these pairs. The weight count of Chapter 5, §5, including the unused units at the two acute corners, now gives

$$
 2R+b<P\le 2Q+C\le 2Q+\sum_G2q_G+b=2R+b .
$$

This contradiction proves that some **nonzero** cross difference in the reduced lists vanishes at $z$. The proof so far in the seven case uses no assumption on area fractions.

For the count, identify rational functions by exact cross multiplication with their representatives. Reduce the fractions in $\mathcal H,\mathcal Y$ and discard those unable to lie in $(0,1)$ by the coefficient sign tests of Chapter 8, §1. Retain both directions for $\mathcal C$. The numbers of distinct forms in $\mathcal H,\mathcal Y,\mathcal C$ change from $422,1244,36$ to $294,1144,36$. Group by the set of allowed ordered arm pairs. Take the product of two groups only if some pair of arm types is admissible. For a column paired with itself take group indices in nondecreasing order, still taking the ordered product within a group.

| Equation family | Pairs |
|---|---:|
| Same dangerous key at different positions, twelve lists | 11,804 |
| Against one, 426 full-fan and 18 ordinary $ADD$ expressions | 444 |
| Difference one | 28,605 |
| Sum one, two full vertices | 6,091 |
| Sum one, full vertex and short end | 127,277 |
| Sum one, two short ends | 62,776 |
| **Total** | **236,997** |

The original lists had 1,044,974 pairs. The decrease includes the tests of real ranges on individual columns and the identification of exchanged groups as well as the common-arm restrictions.

## 5. Recovering proper factors from two finite-field images

Now assume $\Delta<1$. The parameter $z$ is algebraic by §4.4. By [Chapter 8, §1](08-seven-checks.md) its relative degree over $K$ is at least three, and

$$
 V(2)=4,\quad V(z)=1,\quad 2<V(z^2-(2-c))<4,\qquad
 v(w)=v(\ell)\le0\quad(v\text{ over an odd prime}),\qquad
 \sigma z>\sqrt{2-\sigma c}-\sigma c
$$

for every real embedding $\sigma$. Here $V$ again denotes the chosen valuation above two.

### 5.1. The input polynomials

Use the sign test on a reduced fraction $N/D$ to exclude positivity if $N=0$ or the two polynomials have coefficients of opposite uniform signs, ignoring zeros. Apply this test to the fraction itself for a positive value, to $(N-D)/D$ for a value greater than one, and to both $N/D,(D-N)/D$ for a value in $(0,1)$. Require the respective ranges for the unit tests, for the dangerous-key and difference-one comparisons, and for the sum-one comparisons.

Retain the endpoint indices of Chapter 8, §2. For $X=z^2-(2-c)$ and $P=\sum_j(a_j+b_jz)X^j$ put $h_j=\min(V(a_j),1+V(b_j))$. Compute the lexicographic minima

$$
 E_2(P)=\min_j(h_j+2j,j),\qquad E_4(P)=\min_j(h_j+4j,-j).
$$

For a nonzero cross difference the two second coordinates must have positive sum. This is the condition that the minimum of $h_j+\alpha j$ can change slope for $2<\alpha<4$. Require a sign change in the ordinary coefficients for a positive root. Remove all powers of $z,z+1,z+c$, multiply by the conjugate of the leading coefficient, and cancel the common integer divisor of the coordinates, choosing positive leading coefficient. Write the resulting polynomial, with indeterminate $Z$, as

$$
 P(Z)=\sum_{j=0}^{n}(a_j+b_jc)Z^j,\qquad a_n=A>0,\quad b_n=0 .
$$

Test $P$ itself as a possible constant multiple of the minimal polynomial. Independently cover all proper factors of degree at least three. A forbidden root of $P$ could belong entirely to a cofactor.

### 5.2. A bound for the scaled monic factor

Let $f$ be a monic factor of $P$ over $K$ of degree $3\le d<n$. We need recover only $Af$. It belongs to $\mathbb Z[c][Z]$, and each integer coordinate of each coefficient has absolute value at most

$$
 B_d=\binom{d}{\lfloor d/2\rfloor}\sum_{j=0}^n\bigl(\lvert a_j\rvert+2\lvert b_j\rvert\bigr). \tag{2}
$$

**Proof.** At any finite place the least coefficient valuation is additive under multiplication. Divide each polynomial by a coefficient of least valuation and reduce. The two reductions have nonzero product. Both monic factors of $P/A=f\cdot(P/(Af))$ have nonpositive least coefficient valuation, and the sum of the two minima is at least $-v(A)$. Thus $Af$ is integral at every finite place, proving the assertion of integrality.

For either real embedding of $K$, factor the image of $P$ over $\mathbb C$. Replace each factor $Z-\rho$ with $\lvert\rho\rvert>1$ by $1-\overline\rho Z$. On the unit circle this leaves the modulus unchanged. The **leading coefficient** of the resulting degree-$n$ polynomial $Q$ has modulus $A\prod_\rho\max(1,\lvert\rho\rvert)$. It is bounded by the maximum of $\lvert P\rvert$ on the circle, since

$$
 [Z^n]Q=\frac{1}{n+1}\sum_{\zeta^{n+1}=1}Q(\zeta)\zeta^{-n}.
$$

Every product of a subset of the $d$ roots of $f$ therefore has modulus at most $\sum_j(\lvert a_j\rvert+2\lvert b_j\rvert)/A$. Taking elementary symmetric sums proves the bound for both real images of each coefficient of $Af$. Taking their half-sum and their difference divided by $2c$ gives (2) for the two coordinates. $\square$

### 5.3. Recovery and coverage

One can first intersect the possible proper-factor degrees with those in the two images $c\mapsto\pm r_0$ for each of

$$
 (p_0,r_0)=(7,3),(17,6),(23,5),(31,8),
$$

skipping any $p_0$ dividing $A$. This only omits empty lists. For the actual recovery take $p=2^{61}-1$ and $r=2^{31}$. The Lucas–Lehmer sequence starting at four reaches zero after 59 steps modulo $p$, and $r^2\equiv2\bmod p$. For each input with a remaining degree $d$ check

$$
 p\nmid A N_{K/\mathbb Q}(P(0)),\qquad 2B_d<p .
$$

In the two images $c\mapsto r,-r$ list every monic degree-$d$ divisor of the reduction, allowing each possible multiplicity of repeated factors. Pair the two lists. For corresponding coefficients $u,v$ of a pair take the centered representatives modulo $p$ of

$$
 \left(\frac{A(u+v)}2,\frac{A(u-v)}{2r}\right). \tag{3}
$$

Both monic factors of $P/A$ reduce without loss of degree, since $A$ is a unit and the integrality argument of §5.2 applies to both. Consequently one pair of divisors recovers **all** coefficients of the actual $Af$ simultaneously. The bound $2B_d<p$ makes (3) unique within the allowed range. Reject out-of-range coefficients and require exact divisibility over $K$.

For clarity, the finite-field enumeration takes gcds with $Z^{p^j}-Z$ in order of increasing $j$, removing every multiplicity of lower degrees before proceeding. An equal-degree part $D$ is square-free. For a trial polynomial $a$ split it recursively by a proper nonconstant gcd with $a^{(p^j-1)/2}-1$. Repeated exact division records the multiplicities in the original polynomial. Accumulate divisor products by degree, including the empty product of degree zero. The implementation stops on a failed division, unsuccessful split or failed assertion. None of these failures is evidence against a candidate.

Test every recovered factor by the same conditions as the entire input, now treating the **current polynomial** $F$ as a possible constant multiple of the minimal polynomial.

1. At each of $b=-1,-c$ require $F(Z)/F(b)\in\mathbb Z[c,1/2][Z]$. Equivalently the odd part of the absolute norm of $F(b)$ must divide both coordinates of every coefficient of $F(Z)\overline{F(b)}$. This follows by expanding $\prod_\beta(1+(Z-b)/(b-\beta))$ over the roots $\beta$, since $v(b-\beta)\le0$ at all odd places.
2. Apply the dyadic endpoint test of §5.1 to $F$.
3. Use the exact Sturm test of [Chapter 8, §4](08-seven-checks.md). Exclude repeated roots and real roots in the forbidden region $\sigma z\le\sqrt{2-\sigma c}-\sigma c$ under either embedding. Require a positive root for $c=\sqrt2$. The implementation counts positive roots on the two sides of $c$ and uses the union. The degree bound rules out the sought root being $c$.

Thus a factor that could be the minimal polynomial is retained even if its parent fails these conditions. The direct recovery replaces the earlier trial list of 44 polynomials and the norm pairing at several split primes.

| Stage | Count |
|---|---:|
| Pairs in §4 | 236,997 |
| Both entries pass the necessary tests of real range | 234,729 |
| Nonidentities allowing a change of slope | 14,763 |
| Positive-root variation, degree and removal of duplicates | 12,285 |
| Pairs of input polynomial and proper-factor degree after the four small primes | 2,377 |
| Recovered proper factors passing the preliminary tests and exact division, counted with repetitions | 499 |
| Distinct polynomials for the final test | 24 |

The 12,285 polynomials have degree at most 17. Among the final 24, the numbers of degrees $3,4,5,6,7,8,14$ are respectively $1,1,2,9,4,6,1$. Counting incidences with the intervals $0<z<c$ and $z>c$ would give nine and eighteen, respectively, with candidates 19, 20 and 21 in both. The 35 entries in [Chapter 8, §7](08-seven-checks.md) were polynomial–interval incidences for different initial lists. Neither count enumerates distinct real roots. We need no claim that all 24 polynomials are irreducible.

## 6. One extra designation per polynomial on the whole positive axis

### 6.1. A new allocation

Start afresh with the five positions of [Chapter 5, §2](05-seven.md). The designation at $i=0,k=1+u$ still requires $\mathrm S$ to be an entirely static target. The other four designations have no additional condition. In particular we no longer impose the four-target restriction of §4.1.

For each candidate choose one extra key $(i,k)$ and a position among $\mathrm L,\mathrm E,\mathrm O$ as in §6.4. Use the extra designation only where the expression for $k$ is defined and exceeds one. Give its position zero credit and add the position's multiplier to $I_A$ or $I_E$, also to $I'_A$ in the $A$ case. For a key that is inactive the formal extra multiplier only enlarges the lists used to exclude coincidences.

With these enlarged sets recompute the dangerous keys of §4.1 and set

$$
 U=W/I'_A,\qquad H=(X_A/I_A\ \cup\ Z/I_E)^\pm .
$$

These are the undirected tests of Chapter 5. In particular $H$ here is independent of the ordered pairs in $\mathcal H$ of §4.2. Require the following conditions.

1. If $\mathrm S$ is dangerous, no other position at that key is dangerous and the key is not the extra one. Every key other than the extra key has at most one dangerous position.
2. The designated position at the extra key is not dangerous. Its two other nonshort positions may both be dangerous.
3. For ordinary keys recover the short readings $Y,G$ from nonshort dangerous positions as in Chapter 5, §3. At the extra key with at most one dangerous position include no short reading. With two dangerous positions include **all** $W/(k-1)$ in $Y$ and $\{u,h\}/(k-1)$ in $G$, without any restriction on the source at $\mathrm L$ or on $\epsilon_2$.

More explicitly, start $G$ with $\{u,h\}/I'_A$. For an ordinary key with an axial source in the dangerous list, allow all $W$ in the numerator of $J=W_{\epsilon_1+\epsilon_2}/(k-1)$. With a long-end source use the restrictions of the first table in §4.4. Include the permitted $J$ in $Y$, and in $G$ include those readings allowing $\epsilon_1=0$ and a static difference, hence also $\epsilon_2=0$ when $i=0$.

Use the half-unit and full-unit allocations of §4.1, changing only the credit of $\mathrm S$ to zero if the total would exceed two. At the extra key $\mathrm S$ cannot be entirely static. Besides it and the designated position there are just two positions. If at most one of them is an $M_*$, the total is at most $1/2+1+1/2=2$. If both are $M_*$, changing the short credit to zero keeps the total at most two, and condition 3 has allowed all resulting ratios. The extra designation need not itself be at a target. At ordinary keys the allocation proof of Chapter 5 applies unchanged. In particular a change to zero at $\mathrm S$ there still requires four targets. Again $P\le 2Q+C$.

Put $T=H\cup U^\pm\cup Y^\pm$ and exclude the four relations

$$
\begin{gathered}
 1\in T,\qquad (1+U^\pm)\cap T\ne\varnothing,\\
 (1-G^{-1})\cap G\ne\varnothing,\qquad
 (1-H)\cap T\ne\varnothing .
\end{gathered} \tag{4}
$$

For the last relation we use the following precise restrictions on sources.

### 6.2. Far-endpoint exceptions and the common large term

If one comparison lies at a short end, the key of that short end must be an ordinary key to use any exception. In the following table let $x$ be the small-to-large ratio at the full vertex $AEE$. The second column gives the incoming arm of its $A$ and the multiplier there. The last column describes the source of the dangerous multiplier at $M_*$, with $\alpha$ an $A$ multiplier and $e,g$ multipliers at $E$.

| Required $x$ | At the full vertex | Ratio $1-x$ at the short end | $i,M_*$ | Source |
|---|---|---|---|---|
| No additional equality | $AD,s$ | $J=u/(k-1)$ | $1,\mathrm L$ | $M\alpha/(he)$ with $e=S$ |
| $s/h$ | $AD,s$ | $1/J=(k-1)/h$ | $1,\mathrm E$ | $he/\alpha$ with $(\alpha,e)=(s,S)$ |
| $h/e_h$ | $AB,1$ or $AB,2$ | $J=h/(k-1)$ | $0,\mathrm L$ | $he/g$ with $(e,g)=(e_h,2)$ |
| $h/e_h$ | $AB,1$ or $AB,2$ | $J=h/(k-1)$ | $1,\mathrm L$ | $he/\alpha$ with $(\alpha,e)=(2,e_h)$ |

The first row relaxes two conditions in Chapter 5, §4. Its endpoint proof needs neither $x=u$ nor the long-end condition $\alpha=s$. The short ratio is forward and $(\epsilon_1,\epsilon_2)=(0,0)$. The large term must be $D_1.DA$. If it were $D_2.DA$, the small term $D_1.DE$ could not reach an ordinary $ADD$ at its other end. The $AB$ multiplier at the $A$ reached by the large term is still $s$. The long-end source $M\alpha/(he)$ with $e=S$ still gives multiplier $S$ on the $EB$ of the $D_2$ tile. The static contact of $D_1.DE$ with $D_2.DA$ therefore gives angles $E,A,A,E$ totaling eighteen units at its far end. For the other rows use the endpoint arguments and the excess count of Chapter 5, §5. Distinct labels within each regular set have distinct residues in the test below, preserving the equal-arm origins of $s,S,2$.

**Two vertices of type $AEE$.** If both opposite-sign comparisons have full charges at $AEE$, the third position is an ordinary $ADD$. There is no short perpendicular arm at any of the three positions, so no difference term. An original edge joining the two $AEE$ vertices would have an endpoint $B$ or $D$. Thus the shared large term is an axial sum through an interior $BB$. Its ends cannot both receive zero credit at a double mark, so the perpendicular arms are equal. In terms of angle and multiplier only three unordered endpoint pairs are possible.

$$
 (A,2)(A,2),\qquad (E,2)(E,2),\qquad (A,s)(E,S). \tag{5}
$$

Each small term goes to an ordinary $ADD$. An $AB$ at the full vertex must therefore be an axial sum ending at another $A$, with both perpendicular arms of type $BE$, giving multiplier two. An $EB$ must end at $A$. The two axial edges are of different types and their length ratio is $w^2$ or $kw^2$, so this multiplier is neither one nor two.

Enter the $A$ along $AB$, and call an $E$ positive if entered through $EB$ and negative otherwise. With $A$ multiplier $\alpha$ and $E$ multipliers $p,q$, interchanging the two $E$ angles as needed, the product is

$$
 L=\frac h\alpha
 \begin{cases}
 M/(pq)&(+,+),\\
 p/q&(-,+),\\
 pq/M&(-,-).
 \end{cases}
$$

* When the small ratio is $L$, the large term is incoming. Each positive $E$ can supply its own axial endpoint. Also allow $(A,\alpha)$ if there is a positive $E$ or a negative $E$ of multiplier different from one and two. The reason is that the small term immediately before the incoming $AB$ must be the outgoing arm of that $E$.
* When the small ratio is $1/L$, the large term is outgoing and can only be an axial endpoint of a negative $E$. The following small term is incoming. Thus either the other $E$ is negative, or $\alpha=2$, or the other $E$ is positive with multiplier different from one and two.

Keep only endpoints appearing in (5). For two $AEE$ sources the test for a sum of one now needs to reject just the three possible endpoint pairs. Any source at another kind of full vertex, at an ordinary $ADD$, or at a short end must still be checked separately.

### 6.3. What a single modular image certifies

Fix one listed polynomial $F$, provisionally assuming it is a constant multiple of the actual minimal polynomial of $z$ over $K$. Set $t=10007$, write $F(t)=a+bc$, and choose

$$
 n>2,\qquad n\mid\lvert a^2-2b^2\rvert,\qquad
 \gcd(n,b)=1,\qquad C_0\equiv-a/b\pmod n .
$$

For example, start with the absolute norm, remove common factors with $4096!\,b$ repeatedly, and then remove common factors with the image of the leading coefficient. Verify $C_0^2\equiv2$, $F_{C_0}(t)\equiv0$, and invertibility of the leading coefficient and all modular denominators. Here $C_0$ denotes the residue of $c$, locally unrelated to the vertex in §4.

A true equality at $z$ gives, after clearing denominators, a polynomial divisible by $F$ over $K$. Pseudodivision multiplies only by a power of the leading coefficient, a unit in this image, so the equality holds modulo $n$. Thus different residues exclude equality. This reasoning needs neither a prime modulus nor an identification of the image with a particular real root. Coverage of the two base-field embeddings, the forbidden regions and proper factors was established in §5.

Retain the following information during the calculation.

* For a dangerous position at $A$ the three sources are $hM/(pq),hp/q,hpq/M$ with $p,q\in I_E$. At $E$ use $Z$ and $hM/(\alpha e),M\alpha/(he),he/\alpha,\alpha e/h$ for $\alpha\in I_A,e\in I_E$. Solve for $k$ by the inverse formulas of §4.1 and use the coefficient sign test on $k-1$. At $\mathrm L$ omit $he/e=h>1$, impossible for a long perpendicular multiplier.
* For a proposed small ratio $N/D$ at $AEE$, test $D$ and $D-N$ in each reading. If each has coefficients of uniform sign and their signs are opposite, that reading exceeds one throughout the positive axis and cannot enter a sum of one. At least one reading remains. Restore reciprocals for the unit and difference-one tests.
* Collect all positions and **all sources** for each residue key. If the extra residue key occurs among the dangerous keys, require that for at least one of its positions every source be identically equal to the specified $k$ by exact cross multiplication. With just one dangerous position, its actual occurrence would activate the designation, so its short ratios may be omitted. With two, simultaneous actual occurrence forces activation by that same position. If another actual key has the same residue but a different value, it can have at most one of these two dangerous positions. In either case retain the whole enlarged list of short ratios in condition 3 of §6.1 for two positions, with no far-endpoint exception.

The last check avoids inferring equality of real keys from congruence. In a sum of one, every source on both sides must satisfy the relevant restrictions of §6.2. In particular an additional source with the same residue cannot inherit an exception from another source.

### 6.4. The extra positions

The numbers refer to §7. In this table only put $g=w^2$, $a=a_u$ and $b=a_h$. One row suffices for all positive roots of each polynomial listed in it. Activation still requires $k>1$.

| Candidate numbers | $i$ | $k$ | Position |
|---|---:|---|---|
| 1 | 0 | $1/(M/h-1)$ | $\mathrm L$ |
| 18 | 0 | $1/(M/h-1)$ | $\mathrm E$ |
| 2 | 0 | $hS-1$ | $\mathrm O$ |
| 10 | 1 | $(hS-1)/g$ | $\mathrm O$ |
| 3 | 0 | $1/(Mh/2-1)$ | $\mathrm L$ |
| 4, 6 | 1 | $1/(1-Ms/h)$ | $\mathrm O$ |
| 5 | 0 | $1/(2h/a-1)$ | $\mathrm L$ |
| 7 | 0 | $M/\ell-1$ | $\mathrm O$ |
| 8, 9, 15, 20 | 0 | $\ell-1$ | $\mathrm O$ |
| 11 | 1 | $1/(1-M/(hS))$ | $\mathrm O$ |
| 12 | 1 | $(2S/h-1)/g$ | $\mathrm O$ |
| 13, 14 | 1 | $1/(1-Mh/2)$ | $\mathrm E$ |
| 16 | 0 | $Ms/h-1$ | $\mathrm L$ |
| 17 | 1 | $1/(1-s/h)$ | $\mathrm E$ |
| 19 | 0 | $2h-1$ | $\mathrm O$ |
| 21 | 0 | $bS/h-1$ | $\mathrm O$ |
| 22 | 1 | $1/(1-hM/(sS))$ | $\mathrm O$ |
| 23 | 1 | $(2M/h-1)/g$ | $\mathrm O$ |
| 24 | 0 | $hM/(2a)-1$ | $\mathrm O$ |

The finite checks verify the three key conditions of §6.1 and exclude (4) except for the permitted sources in §6.2 for every row. Consequently the only groups that could exceed their budget are covered by the far-endpoint count of Chapter 5, §5. With $b$ again the number of these excess groups, the inequalities $2R+b<P\le 2Q+\sum_G2q_G+b=2R+b$ contradict each other. This excludes all candidates and proves $\Delta\ge1$ in the seven case.

## 7. Coefficients and reproduction

The following list is ordered lexicographically by the coefficient pairs in ascending powers of $z$. The $j$th pair $(a,b)$ in a row specifies the coefficient $a+bc$ of $z^{j-1}$. The numbers fix the correspondence with §6.4.

~~~text
 1  ((-24,-16),(-88,-52),(-128,-62),(-54,-46),(-16,18),(-22,49),(-2,18),(4,0))
 2  ((-16,-12),(-96,-76),(-228,-192),(-282,-218),(-112,-118),(32,31),(60,59),(24,24),(8,0))
 3  ((-16,-12),(-96,-72),(-212,-168),(-236,-184),(-110,-99),(-4,5),(27,28),(12,12),(4,0))
 4  ((-16,-12),(-72,-48),(-108,-76),(-60,-46),(40,5),(88,27),(67,16),(26,4),(5,0))
 5  ((-8,-40),(-240,-220),(-576,-332),(-352,4),(454,506),(1194,433),(876,215),(21,252),(49,0))
 6  ((-8,-6),(-28,-18),(-22,-17),(6,3),(25,8),(16,4),(5,0))
 7  ((-8,-4),(-32,-20),(-56,-38),(-54,-38),(-34,-19),(-12,-3),(-1,1),(1,0))
 8  ((-8,4),(-12,4),(6,-6),(20,-7),(0,12),(-11,17),(-6,8),(1,0))
 9  ((-8,4),(-8,4),(16,-8),(16,-6),(-8,7),(-8,6),(-1,2),(1,0))
10  ((-4,-6),(-36,-26),(-52,-43),(-26,-25),(11,-1),(20,2),(7,0))
11  ((-4,-4),(-20,-16),(-34,-24),(-26,-16),(-4,-5),(4,0),(2,0))
12  ((-4,-4),(-16,-12),(-16,-11),(-4,-3),(1,0))
13  ((-4,-2),(-10,-6),(-8,-4),(-2,2),(-2,4),(1,0))
14  ((-4,-2),(-10,-6),(-6,-4),(2,3),(-2,7),(2,0))
15  ((-4,0),(-4,-1),(-2,1),(1,0))
16  ((-2,-2),(-16,-11),(-22,-18),(-9,-8),(6,1),(7,1),(2,0))
17  ((0,-2),(-8,-8),(-10,-9),(-4,-3),(1,3),(2,2),(1,0))
18  ((0,-2),(-8,-6),(-10,-9),(-2,-5),(5,-1),(4,0),(1,0))
19  ((4,0),(-4,0),(-14,-10),(-20,-11),(-8,-7),(1,-2),(1,0))
20  ((4,0),(4,2),(-6,0),(-8,-9),(-4,-7),(-3,1),(1,0))
21  ((12,8),(24,14),(-6,-14),(-56,-43),(-32,-42),(7,-10),(20,3),(11,1),(2,0))
22  ((24,16),(64,40),(68,30),(20,-18),(-14,-43),(-12,-21),(-3,5),(2,5),(2,0))
23  ((68,48),(184,130),(174,122),(50,35),(-12,-9),(-5,-5),(1,0))
24  ((3648,2560),(24832,17536),(78544,55600),(150608,106632),(189856,134312),(156040,110076),(70360,49372),(-4452,-3052),(-30226,-20986),(-20194,-13946),(-4990,-3684),(1188,403),(967,719),(168,252),(49,0))
~~~

**Scope of the computation.** The [reproduction guide](../../Code/Dyadic-Areas/Reductions/README.md) gives the separate checks for §§2, 3.2 and 3.3 and the linked computation for §§4–6. The latter generates the pairs, recovers the candidates, compares their sorted coefficient lists with the numbered data and then verifies the extra positions. Checking the extra positions alone would leave the coverage of the candidate list unproved.

The new finite calculations were rerun with assertions enabled. The geometric arguments, the two-registration table, the first-group table and the eighteen-state closure enter as earlier results. The reruns use the original arithmetic and fan generators. They do not constitute an independent implementation of those earlier checks.
