# Local Checks for the Acute Case

[Degree-two paths](04-acute.md) · [Common argument for quadrilaterals](03-quadrilaterals.md) · [Combined verification script](../../Code/Dyadic-Areas/acute.py)

We use the notation of [04](04-acute.md). Section 1 proves uniqueness of the leaf for each of two kinds of objects. Section 2 gives the general equation for a registration meeting a group with a leaf and completes the check for equal perpendicular arms. Section 3 treats two registrations and the possibility of three positions $W$ at one double mark. Sections 4 and 5 apply only to the remaining paths with terminal vertices at both ends. Each record expresses necessary conditions, so the lists may include impossible cases.

## 1. Angle fans and two uniqueness assertions for leaves

**Arm codes.** Number the arms $AB,AD,BA,BE,DA,DE,EB,ED$ by $0,\ldots,7$, respectively. Represent each term by the two codes at its near and far ends. Reversal, denoted by a star, interchanges the codes. The ordinary codes comprise $02,14,20,36,41,57,63,75$ for the original edges and $00,06,60$ for combined terms, with respective multipliers $2,F/w^2,F$ for the latter three.

For $ADD,DDDE,AEE,DE^3$, enumerate the distinct permutations, both directions of entry at each angle and the allowed multipliers on every unregistered arm. Write the two arms of each angle in the order of traversal, indexing the first arm by zero. Let $z$ be the product, over the angles, of the label of the incoming arm divided by that of the outgoing arm. The scale of each tile cancels. At a static comparison the outgoing arm of one angle and the incoming arm of the next have equal labels. Thus if the only active comparison is at the cut, $z$ is the label of the first arm divided by that of the last. For a registered arm, first compute $z$ with multiplier one, then incorporate its actual multiplier. The total number of angles $D,E$ in each of these fans is even, so only even powers of $m$ occur in the product.

**Arithmetic conventions throughout.** Represent a monomial by its five integer exponents in $w,\ell,m,2,F$. Remove the common minimum power in each coordinate and substitute $m^2=(2-c)h^2$ to obtain a polynomial over $\mathbb Z[c]$. A nonzero polynomial must pass the slope test of [03, §5](03-quadrilaterals.md) and have at least two distinct real roots in $(1,c)$. On an open interval $(a,b)$ we bound the number of roots above by the number of sign changes in the coefficients of

$$
 (1+T)^d f\left(\frac{a+bT}{1+T}\right),
$$

ignoring zeros. The subdivision points lie in $K=\mathbb Q(c)$ and cannot equal the actual parameter $h$. We frequently divide $(1,c)$ into eight equal subintervals. Overcounting at endpoints is harmless. All sign tests and divisions are exact in the quadratic field.

For a candidate minimal polynomial over $K$ we may remove powers of $h,h-1,h-c$. To certify irreducibility by reduction without loss of degree at a prime $p$ with $c_0^2\equiv2\pmod p$, first check that the leading coefficient remains nonzero. Then check coprimality with $T^{p^j}-T$ for $1\le j\le\lfloor d/2\rfloor$. Monic normalization and local integrality give irreducibility over $K$ as well. Either odd degree or a real root in a forbidden region then suffices for exclusion. To detect the latter it suffices to find opposite signs at consecutive points $j/8$, $-64\le j\le64$. For the positive embedding of the base field we skip $8\le j<12$ and make no comparison across the gap. For the negative embedding there is no such restriction. Failure to find a sign change gives no conclusion about the absence of roots. Throughout, we handle identities before testing nonzero polynomials.

**Three-term groups.** If a group has two leaves, every term is incident with a leaf, so the group contains no registered sum or difference term. Take the common term as denominator and let the two leaf fans give ratios $a,b$. If the common term is the largest, then $a+b=1$, and the far endpoints of the other two terms meet at the same interior T-junction, with angles totaling at most eight units. If the common term is one of the smaller terms, we may order the ratios so that $a-b=1$. The codes at opposite ends of the common term must be reverses of each other. At a designated $AAB$, the sole active comparison can only be $BA$ or $BE$ against $AD$, since the two arms $AB$ of the angles $A$ have equal lengths. Starting with the arm at $B$ gives ratios $w,1/w$, respectively. Reversing the order gives their reciprocals.

First require the minimum of $0,V(a),V(b)$ to occur at least twice. Count unordered pairs for addition and ordered pairs for subtraction. The function `highcheck()` in the [basic arithmetic script](../../Code/Dyadic-Areas/acute_base.py) gives the following counts.

| Relation | Pairs of ratios | Distinct nonzero polynomials | After slope and whole-interval tests | After subdivision into eighths |
|---|---:|---:|---:|---:|
| $a+b=1$ | 273 | 273 | 6 | 2 |
| $a-b=1$ | 788 | 715 | 0 | 0 |

There are no identities. Both final polynomials remain irreducible without loss of degree at $(p,c_0)=(7,3)$, and each has a real root in a forbidden region.

**Double marks.** Write $\langle U\rangle_{\pm}=U\cup\{u^{-1}:u\in U\}$. A product of sets denotes the set of all products obtained by choosing one element from each set. Put

$$
 H_0=\ell/w,\qquad
 \mathcal A=\langle I_A/H_0\rangle_{\pm},\quad
 \mathcal E=\langle I_E/m\rangle_{\pm},\quad
 \mathcal D=\{m/\ell,\ell/m\}.
$$

With ordinary values on the other arms, set the fan product equal to one and solve for the multiplier of the registered arm. Grouping the candidates by the angle at the far endpoint gives only

$$
\begin{array}{c|cc}
  & A & E\\ \hline
  \mathrm S &
        Y_A=H_0\mathcal E^2 &
        Y_E=m(\mathcal A\mathcal E\cup\mathcal D\mathcal E^2)\\
  \mathrm L,\mathrm U,\mathrm O &
        Z_A=H_0\mathcal D^2 &
        Z_E=m\mathcal D^3 .
\end{array}
$$

For the short perpendicular arm we need only check $AEE,DE^3$, and for the other three arms only $ADD,DDDE$. Put $r=w^{2(j-i)}$. Writing $y$ for a multiplier in the table, we recover $k$ at $\mathrm S,\mathrm L,\mathrm U,\mathrm O$, respectively, as

$$
 1+y,\quad \frac1{1-y},\quad
 \frac{y-1}{r},\quad\frac1{r(y-1)} .
$$

Every candidate multiplier has odd valuation, so the denominators are nonzero. For the two choices of each of $i,j$, equate the expressions for $k$ at two different positions by cross multiplication. The function `rtest()` in the [same script](../../Code/Dyadic-Areas/acute_base.py) checks 1,184 pairs, giving 1,081 distinct nonzero polynomials and no identities. None passes both the slope test and the sign-change test on the whole interval. This proves both uniqueness assertions.

## 2. A registration meeting a group with a leaf

**Sources of registrations.** The positions and multipliers are

$$
\begin{array}{c|cccc}
g&0=\mathrm S&1=\mathrm L&2=\mathrm U&3=\mathrm O\\ \hline
\text{Angle code }(A=1,\ E=0)&j&i&1-j&1-i\\
\eta_g&k-1&1-1/k&1+rk&1+1/(rk).
\end{array}
$$

The position paired with $g$ is $g\oplus1$, where $\oplus$ denotes bitwise exclusive or. Call the unique registration of a double mark that gives a leaf its **critical registration**, and write $f$ for its position and $y=\eta_f$.

1. **Equal perpendicular arms.** Use an angle $E$ with multiplier two. The other endpoint is also $E$.
2. **Critical registration at the short perpendicular arm.** Here $f=0$. Take an interior T-junction $AEE$ or $DE^3$ with all comparisons static. Start with the registered short perpendicular arm and temporarily set its multiplier to one. If $z_0$ is the product of the incoming-to-outgoing ratios over the angles, then $y=1/z_0$. The reverse of the last arm code must be the arm facing the registration at $\mathrm L$.
3. **Critical registration at a full vertex.** Here $f=1,2,3$. Starting from the registered arm, read the $n$ successive angles $D$ in the full fan, entering $a$ of them along $DA$ and the rest along $DE$. The fan product gives

$$
 y=\begin{cases}
 (\ell/w)(\ell/m)^{2a-2}&n=2,\ ADD,\\
 m(\ell/m)^{2a-3}&n=3,\ DDDE .
 \end{cases}
$$

Write $X=(f,i,j,n,a)$. For a double mark with a full leaf $M$, denote a connection to a group at the short perpendicular position by MS and one at any other position by MW. For MW we need only the following four elementary restrictions, leaving twenty-one possibilities for $X$.

* For $f=1$ we need $y<1$, hence $a\ge n-1$. If $j=1$ we also need $a<n$. Otherwise the first $D$ is entered along $DA$, and reading back to $\mathrm S$ gives two angles $A$, already exceeding a straight angle.
* For $n=3,\ f>1$ we need $y>1$, hence $a<2$.
* For $f=2,\ i>j$ we need $y>1+w^{-2}$, hence $a=0$.
* For $f=3,\ i\ge j$ we need $y<2$, hence $a>0$.

These deductions use only $m^2>\ell$, $m^2>2w\ell$, $m^4>2\ell^3$ and $w\ell<1$. For MS the full leaf must also be uncovered. By [04, §3](04-acute.md), there is then no adjacent pair $-+$, so the first $a$ angles are all entered along $DA$, and if $a>0$ the paired endpoint cannot be $A$. This restriction alone reduces the list to thirteen types.

Solve for $k$ from $y$ and evaluate $\eta_g$ for $g\ne f$. In both cases with a critical registration, $v=V(y)$ is odd. Put

$$
 a_0=\min(0,v),\qquad
 b_0=\begin{cases}
 \min(v,4)&i=j,\\
 \min(v,2)&i\ne j.
 \end{cases}
$$

The valuations at the other three positions are given uniformly by

$$
 V(\eta_g)=
 \begin{cases}
 v-a_0&f\oplus g=1,\\
 b_0&f\oplus g=2,\\
 b_0-a_0&f\oplus g=3 .
 \end{cases} \tag{1}
$$

Indeed, for $f=0,1,2,3$ we have $k=1+y,\,1/(1-y),\,(y-1)/r,\,1/(r(y-1))$, respectively, and $V(1+r)$ is four or two. After substitution the two valuations whose minimum is taken at each step have opposite parity.

The five-digit codes for the thirteen types are

$$
 \{11021,11022,10032,10033,20020,21020,20130,
   21130,21131,30120,30121,30122,31131\}.
$$

Throughout, a five-digit code denotes a full leaf. The two-digit code $Y=ij$ specifies only the angle codes of the long and short perpendicular arms.

**Equation for the first group.** Call a degree-two target with one registration and one active comparison a *low fan*, and the unregistered leaf at the other end a *leaf fan*. To distinguish the position $P$ on an edge with two registrations in [04](04-acute.md), we use $P,Q,B$ in this section solely as names of terms in a three-term group. Cut each target fan at its active comparison and read the incoming and outgoing arms of each angle in order. Denote the term exclusive to the low fan, the common term and the term exclusive to the leaf fan by $P,Q,B$, respectively. Read the low fan from $P$ to $Q$ and the leaf fan from $B$ to $Q^*$. Here $B$ denotes a term. The sole registration in the low fan cannot be on $Q$, since the leaf has no registration. Let $z$ be the product of the incoming-to-outgoing ratios with the registered multiplier temporarily set to one. Put $e=1$ for a registered incoming arm and $e=-1$ for a registered outgoing arm. Then

$$
 b=|P|/|Q|=z\eta_g^e,\qquad t=|B|/|Q|.
$$

Assign a minus sign to a comparison of terms with the same sign and a plus sign to one with opposite signs. For the leaf take a minus sign at a T-junction and a plus sign at a full vertex. The same rule holds for the low fan except that $g=0$ always takes a plus sign. Indeed, in the axial comparison the difference term at the short perpendicular arm has its sign reversed, whereas the two arms in a comparison internal to the fan retain their signs. At any other interior T-junction without a short perpendicular registration, if there is only one comparison in a group with $q_G>0$, it must be axial, by [04, §1](04-acute.md). The signed sum of the three terms is zero precisely when

$$
 \pm b\ \pm t=1. \tag{2}
$$

Omit the case of two minus signs. With two plus signs the far angles of the two noncommon terms total at most eight units. Using (1), require that the minimum of $0,V(b),V(t)$ occur at least twice.

We also impose the following restrictions from reading in reverse.

* If the registration is on $P$, then the far code of $P$ is the arm code of the paired registration. Otherwise the comparison at the registration is static. If $g$ is paired with $f$, the comparison must be static. For $M$ the arm facing the registration must then be the reverse of the incoming arm of the first $D$. Code $14$ requires $a>0$, and $75$ requires $a<n$. For MS the order in [04, §3](04-acute.md) determines the first angle. Such a low fan already has two angles in $\{A,E\}$ and can only be a T-junction.
* If $g=1,\ j=1$, the interior T-junction at the paired position $\mathrm S$ already has an angle $A$. The far endpoint of a term facing the registration in a static comparison must therefore be $E$. If the registration is on $P$, then $B^*$ must begin with $E$. For $M$ we also discard records in which the term statically facing $\mathrm L$ has far endpoint $B$, as in [04, §4](04-acute.md).
* For $M$ the position where $P^*,B^*$ meet must still be a target, so neither reverse code can begin at an angle $B$. For a critical registration at the short perpendicular arm we defer this restriction, retaining fifteen states. In the check for equal perpendicular arms we discard no static contacts or designated leaves in advance. The registered angle is $E$, as is the angle at the opposite endpoint.

The script checks (2) record by record using polynomials in $h$. For each polynomial it retains all distinct sources, positions and arm codes. In the table the identities column counts records, and the last two columns count polynomials. Section 4 treats the last two rows.

| Source | Records | Identities | Nonzero polynomials | After slope and eight-subinterval tests |
|---|---:|---:|---:|---:|
| Equal perpendicular arms | 1,789 | 0 | 318 | 0 |
| Critical registration at the short perpendicular arm | 164,737 | 24 | 36,774 | 0 |
| Critical registration at a full vertex | 23,221 | 32 | 6,293 | 75 |
| Next group from a full-leaf end | 2,220 | 0 | 1,359 | 21 |

The first row allows all ordinary leaves and designated $AAB$ leaves. The multiplier two in [04, §1](04-acute.md) can be encoded by the axial arms with $i=j=1$. We use $V(2)=4$ directly in this row in place of (1). Consequently, once edges with two registrations have been shown unable to reach objects with equal perpendicular arms, we can immediately delete those objects and the designated vertices.

The rows for short-arm and full leaves apply only to the paths retained in [04, §6](04-acute.md). In these two rows, a static $DA$ against $DA$ in either fan, or a registered axial sum statically facing $DA$ with $A$ at the other axial endpoint, has already been accounted for in [04, §§3–4](04-acute.md). When forming the fan words we first discard these raw records, then merge by ratio and endpoint codes. The fourth row checks the second group, as detailed in §4.

## 3. Two registrations and three positions at one double mark

In this section $P$ again denotes the registration other than the short perpendicular one on an edge with two registrations. We first check whether $P$ can occur at an object with equal perpendicular arms, at a double mark with a leaf or at a double mark receiving another $P$. Only then do we apply the deletions of Steps 3 and 4 in [04, §4](04-acute.md) to treat $P,W$ and three positions $W$. None of the restrictions used in the second part enters the first.

### 3.1. Possible positions $P$ and $W$

Take all thirteen uncovered types of $X$. Consider a target T-junction at $X.\mathrm S$ with all comparisons static, starting at the short perpendicular arm. With both registration multipliers removed, the product $z_0$ of incoming-to-outgoing ratios gives the multiplier on arm $p>0$ as

$$
 \eta_P=[z_0(k_X-1)]^{-(-1)^p}.
$$

When the critical registration is at $X.\mathrm L$, the last code must be the reverse of the first arm facing the critical registration. For equal perpendicular arms we need only test $\eta_P=2$ at a registered angle $E$. For uniformity we can recover $\eta_P$ using $Y=00,\mathrm L$. Otherwise assign $\eta_P$ to each position of $Y$ other than $\mathrm S$ with the required angle code, and solve for $k_Y$. For the other position take, in turn, all critical registrations at full vertices, all critical registrations at short perpendicular arms, another $P$, or a $W$ subject to the reductions below. When testing compatibility with a full leaf we allow all $a=0,\ldots,n$ in (4) of [04, §3](04-acute.md). For compatibility with a short-arm leaf we use all T-fans read from the registered short perpendicular arm. The two positions must be distinct.

For $W$ use $\eta_W=[\sigma(1-\tau t)/z]^e$, with the signs $\sigma,\tau$ of the two fans positive at full vertices and negative at interior T-junctions, and $e$ the exponent determined by entry or exit at the registration. As for $P$, express $\eta=u/v$ using two quantities positive at the actual root. Solving at $\mathrm L,\mathrm U,\mathrm O$, respectively, gives

$$
 k=N/D=v/(v-u),\quad (u-v)/(rv),\quad v/[r(u-v)].
$$

Thus for each expression for $k$ we may separately require $D>0,N-D>0$. When we derive $P$ from $X$, the numerator and denominator of $k_X-1$ already satisfy the corresponding positivity conditions. We cancel only positive monomials.

**Both axial arms in the same group.** Consider a three-term group with a leaf, with the two axial registrations at its two nonleaf comparisons. The common sum term is the sum of the actual lengths of the axial arms. Write $p,q$ for the other terms and $t=p/q$ for the leaf ratio. Reading from the registered arm to the other term and temporarily omitting the registration multipliers gives fan ratios $a,b$, so the actual axial lengths are $ap,bq$. The three terms include no difference term, and exactly one of the three positions is an interior T-junction. At the two registered endpoints take signs $\sigma,\tau$ positive at full vertices and negative at interior T-junctions. Necessarily

$$
 (a-\sigma)t+(b-\tau)=0,\qquad
 \min(V(a),0)+V(t)=\min(V(b),0).
$$

The second equality follows from the first since $V(a),V(b)$ are odd. Read the endpoint codes of the two other terms in reverse, allowing the leaf to be a designated vertex. None of the resulting 244 equations is an identity. Of these, 88 pass the slope test and none then passes the whole-interval sign-change test. Thus in the checks for $W$ below the registration is no longer on the active comparison.

**Necessary conditions after the deletions.** For leafless $Y$ only, first delete the objects with equal perpendicular arms and the designated vertices, the marks with $Y.\mathrm S$ outside the target set, the groups of degree at most one and the groups or edges covered by static contacts, as in [04, §4](04-acute.md). The third position of a three-term group must still be an ordinary target, so neither of the two noncommon terms may have far endpoint $B$. Use the low and leaf fans of §2, allowing all four ordinary fans and excluding static $44$ within a word. Apply the following checks to each source separately before merging identical fractions.

* If an axial sum at $P$ or $W$ statically faces $DA$, the other axial endpoint cannot be $A$. The term statically facing the long perpendicular arm cannot have far endpoint $B$, and for $j_Y=1$ it must have far endpoint $E$, since $Y.\mathrm S$ is still a target.
* If $P=Y.\mathrm L$ is on the last arm, the opposite end gives the other comparison between the two difference terms for the perpendicular arms, so $j_Y+i_X<2$. If $P$ is not on the last arm, $i_X=1$ and the full leaf is not at the long perpendicular position, then Step 4 of [04, §4](04-acute.md) has already removed the cases in which the last arm of the fan at $X.\mathrm S$ has far code $0,1,3$.
* If both axial positions are occupied, the near and far codes of the two statically opposing terms must be reverses of each other. If $P$ is on the last arm, it faces another difference term and cannot pair with the unregistered term opposing a $W$ at the other axial position.

### 3.2. Four valuations and the compatibility table

Represent each candidate by $k=N/D$. Divide both parts by the coordinatewise minimum powers of the monomials to obtain polynomials $N,D$ in $h$. Form the four quantities

$$
 N,\qquad D,\qquad N-D,\qquad
 \begin{cases}
 N+D& i=j,\\
 w^2N+D& j>i,\\
 N+w^2D& i>j.
 \end{cases}
$$

If two candidates represent the same $k>1$, all four quantities are nonzero and the two columns are proportional. The four differences between corresponding valuations must therefore admit a common value.

Let $c=\sqrt2$ and $T_0=h^2-(2-c)$. By [03, §1](03-quadrilaterals.md), $V(h)=1,V(c)=2,V(2)=4,2<V(T_0)<4$. Expand any one of the four quantities as

$$
 \sum_{j\ge0,\ e=0,1}(a_{je}+b_{je}c)h^e T_0^j .
$$

For each term put $m_{je}=\min(4v_2(a_{je}),4v_2(b_{je})+2)+e+2j$, taking infinity for a zero term. Let $a$ be the minimum for $j=0$ and $b$ the minimum for $j>0$. If $a\le b$, the valuation of the original quantity is exactly $a$, since the components with $j=0$ have distinct residues modulo four and the remaining terms have valuations strictly greater than $b$. If $a>b$, we record only that the valuation is strictly greater than $b$. Use the equalities and open intervals at these four positions to test whether a common difference is possible. The inputs to `vmatch` are the two representations of $k$ before cross multiplication.

First screen each positivity condition by the whole-interval sign test. Except in the case of equal perpendicular arms, group the candidates by the four valuations above before cross multiplication. For each nonzero polynomial check the slope in the open interval as in §1 and require at least two sign changes on the whole interval.

| Comparison with $P$ | Cross multiplications | Nonzero polynomials passing the slope test | Also passing the sign-change test |
|---|---:|---:|---:|
| Equal perpendicular arms | 136 | 3 | 0 |
| Full leaf | 344 | 129 | 26 |
| Short-arm leaf | 1,609 | 696 | 0 |
| Another $P$ | 3,534 | 1,542 | 383 |
| $W$ | 31,934 | 13,937 | 2,894 |

There is a single identity. It has $Y=01,\ P=\mathrm U,\ W=\mathrm O,\ X=21020$, with fan $67,67,10$ at $X.\mathrm S$, $p=2$ and opposing term $75$. Let $C$ be the tile with the short perpendicular arm of $X$. The word at the full vertex $C.A$ is $--$. The arm $DA$ of the last $D$ statically faces $C.AD$, so $C.D$ is adjacent to an angle $A$. On its other side $C.ED$ faces the axial sum, and reading back to $Y.\mathrm O$ gives another $A$. But $5+6+6>16$.

For the remaining polynomials remove all powers of $h,h-1,h-c$, obtaining 2,386 distinct coefficient lists. Then remove all powers of

$$
 h^2-2h+2,\qquad h^2-(2+c)h+2+c ,
$$

whose discriminants are $-4,-2$, respectively. Repeat the slope test. Bisect $(1,c)$ recursively to depth eight. On each interval $(a,b)$ count sign changes in $(1+T)^d f((a+bT)/(1+T))$. The interval containing the actual root must have a sign change, and the total number of sign changes there and in all intervals to its right must be at least two, since we chose the smallest real root and all subdivision points lie in the base field. For the upper bound on the right we may use entire intervals split off earlier in the bisection tree. On the interval containing the root, the transform of each $D,N-D$ from the two sources must have a positive coefficient. This also applies to every $k_X$ giving rise to $P$.

There remain 436 polynomials. Each has a certificate of irreducibility without loss of degree at a split prime at most 311. Removing polynomials of odd degree and those with a forbidden real root leaves just one polynomial of each of degrees four, six and ten. The [two-registration script](../../Code/Dyadic-Areas/acute_pairs.py) retains the source of every record.

**Degree four.** Only $P+M$ occurs, with $Y=00$, $P=\mathrm O$, $M=\mathrm U$. An unmodified $EB$ faces the axial sum, giving a $B$ at the other endpoint, incompatible with $ADD$.

**Degree six.** Denote the two types of $P$ by $a,b$. The receiving double mark is $Y=10$. Their respective sources $X$ are $11021,11022$, with registrations at $\mathrm L,\mathrm U$. Both fans are $67,76,01$ with index four and opposing term $60$. The only combinations are $a+b$, $a+W_{\mathrm U}$ and $b+W_{\mathrm L}$. Both types of $W$ are at interior T-junctions connected to full-vertex leaves, with $z=w/(\ell F),e=1$ and respective leaf ratios $wm^2/\ell^3,w/\ell$. The latter has opposing term $60$ or $75$.

Consider the two rows $a+W_{\mathrm U}$ and $b+W_{\mathrm L}$ in that order. In both rows $Y=10$. Write $R$ for its tile with the short perpendicular arm, so $Y.\mathrm S=R.E,\ Y.\mathrm U=R.A$. Tracing the term statically facing $Y.\mathrm L$ back to $Y.\mathrm S$, code $60$ gives an $A$ and code $75$ a $D$.

In the first row $Y.\mathrm L=P$ with code $60$, so at $R.E$ there is already an $A$ on one side along the through axis. In the fan of $W$ at $R.A$ the ratio with the registration omitted is $w/(\ell F)$, the registered arm is incoming and the leaf ratio is $wm^2/\ell^3$. This is a formal record obtained from the exponent vectors. The exponent two of $m$ and the remaining multipliers force the leaf fan to be $ADD$, with $A$ read as $01$ and both angles $D$ read as $54$. The low fan is $AEE$ and cannot end with $DA$, so the leaf fan cannot end with $01$. Thus the last arm of the leaf fan is $DA$ and the last arm of the low fan is $R.AD$. The last angle of the leaf fan is precisely $R.D$, whose $DE$ statically faces $AD$ or $DA$ of the preceding angle. Tracing these coincident original edges to the far end gives a $D$ or an $A$ on the other side of $R.E$.

In the second row $Y.\mathrm U=P$. The last angle of the fan $67,76,01$ at $X.\mathrm S$ is $R.A$, whose $AD$ faces the difference term of $X$. Thus $R.D$ is the first $D$ read from the registered arm at the full vertex $X.\mathrm L$. The word there is $++$, so $R.DE$ coincides along its entire length with $DA$ of the next $D$, giving an $A$ on this side of $R.E$. On the other side the term $60$ or $75$ facing $Y.\mathrm L$ gives an $A$ or a $D$.

In both rows $1+6+5>8$. The tiles on the two sides are distinct, since a single convex tile cannot share segments of positive length with $R$ along two noncollinear edges. The argument for the second row also excludes $a+b$, without requiring $Y.\mathrm S$ to be a target.

**Degree ten.** The sole possibility is $Y=01,X=21130,P=\mathrm U,W=\mathrm L$. In the fan $01,76,67$ the arm at index three faces $63$, or in the fan $01,67,76$ the registration is on the last arm at index five. The position $W$ is at an interior T-junction connected to a full-vertex leaf, with $z=F/\ell,e=-1,t=\ell F/(wm^2)$.

Consider the registration at $x=Y.\mathrm O$, where the angle is $A$. If $P$ is on the last arm, then $x=X.\mathrm L$, and the two angles $A$ meet along $AB,AB$, both registered. If $P$ is on the arm at index three, it statically faces an unmodified $EB$, so the arm $AB$ at $x$ faces the arm $BE$ of an angle $B$. In either case we have a full vertex outside the target set. In the first case neither an axial contact nor a pair of coincident edges $AD,AD$ can claim this vacancy. In the second case an axial contact would give a separate axial registration. It remains to show that in the second case, at an $AAB$ with coincident edges $AD,AD$, this registration cannot be the only vacancy in the original tiling at that vertex.

Put $d=\ell/w,\ F=1+w^2,\ t=dF/m^2$. In this row $Y=01$ and $W$ is at $\mathrm L$. Solving with the above $z,e$ gives

$$
 y_L=\frac{F}{\ell(t-1)},\qquad y_O=1+\frac{1-y_L}{w^2}.
$$

If the original vertex has only this one vacancy, the two tiles with angles $A$ have equal scales, and as before $w y_O=I\in\{1,2,F/w^2\}$. But $w y_O<F/w<F/w^2$. The two remaining possibilities give

$$
 \frac{F}{\ell(t-1)}=F-Iw,\qquad I=1,2 .
$$

The right side is positive at every real image, so $t>1$. On this interval $t=(w+1/w)\ell/m^2$ is strictly decreasing, the left side is strictly increasing and the right side is strictly decreasing, since $0<w<c-1<1/2$. This precludes the two real images required by [03, §3](03-quadrilaterals.md). We need neither the coefficients of the degree-ten polynomial nor root isolation.

### 3.3. Excluding three positions $W$

For the remaining leafless double marks, merging the records $W$ of §3.1 by $(i,j,g)$ and identical fractions for $k$ gives 6,430 records. Use the axial position $\mathrm O$ of the tile with the long perpendicular arm as the common column of two tables. For $j=0$ pair $\mathrm{OU}$ first, and for $j=1$ pair $\mathrm{OL}$ first. Pair the other column only with records $\mathrm O$ surviving the first table. Always match $\mathrm{OU}$ by reversed codes before removing duplicates. When joining the tables, require exactly the same fraction at $\mathrm O$.

Test the four valuations before cross multiplication. Retain identities, and require nonzero polynomials to pass the slope and whole-interval sign-change tests. Remove all powers of $h,h-1,h-c$ from each of the two polynomials in a joined pair, leaving identically zero polynomials unchanged. No pair consists of two identities. Put $p=2^{31}-1$ and take $c=2^{16}$ modulo $p$. Verify primality by trial division through $46340$ and check that the leading coefficient of each nonzero polynomial remains nonzero modulo $p$. For a genuine solution both polynomials would have the monic minimal polynomial of $h$ as a factor. In the local ring at this prime place, each nonzero polynomial can be made monic. By Gauss's lemma its monic factors are also integral, so reduction preserves a common factor of the same degree. By [03, §3](03-quadrilaterals.md) this degree is at least two.

| $ij$ | First cross multiplications | Retained | Second cross multiplications | Retained | Joins at the same $\mathrm O$ |
|---|---:|---:|---:|---:|---:|
| 00 | 2,416 | 103 | 7,136 | 535 | 1,205 |
| 01 | 16,857 | 1,392 | 5,254 | 191 | 2,301 |
| 10 | 4,371 | 185 | 4,999 | 272 | 430 |
| 11 | 4,474 | 459 | 8,961 | 946 | 2,087 |

There are 54,468 cross multiplications and 6,023 joins. Every modular greatest common divisor is constant, so no double mark in the remaining graph has three positions $W$.

## 4. The first group from a full-leaf end

If the registration is on $P$, the third position of the same group already carries the paired registration. The group can lie on a path with two terminal vertices only if this third position also gives an edge with one registration and one comparison at the same double mark. For a critical registration at the short perpendicular arm, all such records are at $\mathrm U$, with no matching $\mathrm O$. For a critical registration at a full vertex, under the necessary conditions retained in this section no single $X$ has such records at both $g$ and $g\oplus1$. Thus we may discard all cases with the registration on $P$. For a critical registration at the short perpendicular arm, the remaining low fans are all at full vertices and all group leaves are at T-junctions. Merging by $(t,P^*,B^*)$ gives exactly fifteen states, as in `seeds()` in the [first-group script](../../Code/Dyadic-Areas/acute_first.py).

### 4.1. Twenty-four records

Put $d=\ell/w,\ u=F/(w\ell),\ s=dF/m^2,\ R=m^2/(w\ell),\ b_1=m^2/\ell,\ G=wm^2/\ell^3$. Concatenate the five digits of $X=(f,i,j,n,a)$. Each string of six arm codes represents $P,Q,B$ in that order. The records with $g=0$ are MS and all others are MW.

| $X$ | $g$ | $t$ | $PQB$ | Additional condition |
|---|---|---|---|---|
| 11021 | 0 | $d$ | 757557 | |
| 11021 | 3 | $u$ | 067557, 751406, 751441, 757557 | |
| 11022 | 0 | $1/d$ | 757557 | $Q_{17}$ |
| 11121 | 3 | $2/d$ | 751400, 751441, 757557 | |
| 20021 | 3 | $d$ | 147557 | |
| 20021 | 3 | $G$ | 751457 | $Q_{17}$ |
| 21020 | 0 | $s$ | 147506 | |
| 21020 | 3 | $R$ | 751414, 751457 | |
| 21131 | 3 | $b_1$ | 577557, 757557 | |
| 30021 | 1 | $2/d$ | 757557 | |
| 30021 | 2 | $d$ | 147557 | |
| 30022 | 1 | $d$ | 757557 | $Q_{46}$ |
| 30120 | 2 | $R$ | 751414, 751457 | |
| 30121 | 2 | $d$ | 757557 | |
| 31131 | 2 | $b_1$ | 577557, 757557 | |

**Use of the smallest root.** List coefficients in ascending powers of $h$, with $(a,b)$ denoting $a+bc$. The subscript of each $Q_j$ is its leading coefficient.

$$
\begin{aligned}
Q_{17}&=[(20,8),(-32,-40),(64,29),(-32,-23),(17,0)],\\
Q_{46}&=[(88,56),(-304,-252),(612,402),(-662,-392),(472,200),(-188,-59),(46,0)],\\
Q_{49}&=[(88,48),(-272,-184),(440,338),(-448,-378),(330,229),(-178,-57),(49,0)] .
\end{aligned}
$$

The condition $Q_j$ means that the minimal polynomial of the actual $h$ over $K$ is an associate of $Q_j$. Indeed, after removing nonvanishing factors such as $h,h-1,h-c$, the corresponding polynomial is irreducible by reduction without loss of degree and divisible by $Q_j$. The original parameter determines this minimal polynomial, which is unchanged in the tiling obtained by choosing the root. We take the fans, the relative lengths at double marks and the data $X$ only from the chosen tiling. We do not transfer them from another real root.

* We have $Q_{49}(1)=9-4c>0$ and $5^6Q_{49}(6/5)=136504-97560c<0$. Thus in the chosen tiling $h<6/5$, so $w<\ell,\ m^2<1$. The $Q_{49}$ records for both the first and the adjacent group require $X=21020$, which would give $k=wm^2/\ell-w^2<1$, an impossibility.
* We have $Q_{17}(1)=37-26c>0$ and $10^4Q_{17}(11/10)=445377-315230c<0$, so $d>2$. Discard the $Q_{17}$ row for $30021$, since $y=d$ at $\mathrm O$ must be less than two. Discard the $Q_{17}$ row for $30122$, since here $t=1/d$ while the same-sign comparison in the low fan requires $t>1$. Retain the other two $Q_{17}$ records as in the table. The choice of root alone does not eliminate $11022$.
* The only surviving occurrence of $Q_{46}$ is the position listed for $30022$.

**The unique single group at the exceptional end.** Recover the original fans from the cut for $147506$ at $21020$. In incoming and outgoing order at each angle, the low fan is $10\ 67\ 67$ and the leaf fan is $01\ 45\ 45$. With indices starting at zero, the registration on $EB$ in the low fan can only be at index two with opposing arm $02$, or at index four with opposing arm $75$. In the latter case the last $E$ belongs to the tile $C$ with the short perpendicular arm. The unmodified common term $C.ED$ runs directly to the last $D$ of the leaf fan, so $C.DA$ faces $DE$. But at $C.A$ both angles $D$ are entered along $DE$, and the $DA$ of the last one coincides along its entire length with $C.AD$. Reading in reverse shows that $C.DA$ faces $AD$, a contradiction. At index two the arm facing the registration is an unmodified $AB$. Reading back to $X.\mathrm L$, its $AB$ must face the $BA$ of another tile. Thus this row gives precisely the exceptional end of [04, §5](04-acute.md), and we use the vacancy at its long perpendicular registration.

### 4.2. No second group can follow

The leaves of all first groups of types MS and MW are at full vertices. The MS comparison is between terms of opposite signs and the MW comparison between terms of the same sign. If both ends of a single group are registrations from full leaves $M$, one must be MS and the other MW. The triples must satisfy

$$
 (P',Q',B')=(P^*,B^*,Q^*),\qquad tt'=1.
$$

Matching the codes gives only the products $m^2/w$ and $wm^2/\ell^2$. The first exceeds one, and the second is strictly increasing on $(1,c)$, so it cannot equal one at two distinct real images.

Now suppose that the third position is a degree-two target without a registration. Its two terms are $B^*,P^*$. Generate $ADD,DDDE,AEE,DE^3$ directly and choose one further active comparison. At an interior T-junction one of the two comparisons must be axial. Cases with $DA,DA$ among the remaining static comparisons have already been accounted for in [04, §6](04-acute.md). Here the leaf ratio of the first group is $1/t$ and the common term is $B^*$. The comparison must be axial for MS and nonaxial for MW. Allow the leaf of the second group to be at either an interior T-junction or a full vertex, and read the common term in reverse to obtain its leaf ratio $t'$. In traversing a fan, at each comparison divide the next incoming arm by the preceding outgoing arm. Thus

$$
 z=R_1R_2,\qquad R_j=
 \begin{cases}
 (p-1)^e&\text{axial comparison, full-vertex leaf},\\
 (1-p)^e&\text{nonaxial comparison, full-vertex leaf},\\
 (1+p)^e&\text{nonaxial comparison, T-leaf}.
 \end{cases}
$$

Here $z$ is the product of the incoming-to-outgoing ratios at the angles, and $p$ is $1/t$ or $t'$. Take $e=1$ if the common term is the preceding outgoing arm and $e=-1$ otherwise. If the two arm codes agree, try both directions. An axial comparison cannot connect to a T-leaf. All leaf ratios here have odd valuation, so $V(R_j)=e\min(0,V(p))$ for each $j$. Clear denominators only when the valuations of the two sides agree.

There are no identities. Of the twenty-one remaining polynomials, four arise from first groups whose sources all require $Q_{17}$, but the original polynomials have nonzero remainder modulo $Q_{17}$. Twelve are irreducible by reduction without loss of degree and have either a forbidden real root or odd degree. Three factor, and one more is $Q_{49}$ of this section. The last is

$$
 [(8,0),(-16,-8),(16,20),(-12,-24),(50,-12),(-30,10),(42,-27)].
$$

It remains irreducible without loss of degree at $(71,12)$. Its value at one is $58-41c>0$, and its value at $11/10$ multiplied by $10^6$ is $93083262-65840247c<0$. The smallest root again gives $d>2$. But this polynomial occurs only in MW rows with $t=2/d$, violating $t>1$. This exhausts the possibilities for a second group without assuming that the leaf ratios at different positions along a segment are reciprocal.

### 4.3. Certificates for the remaining polynomials of the first and second groups

Apply the arithmetic criteria of §1. Expand in powers of $h^2-(2-c)$ for the dyadic slope test, then use Descartes' rule of signs on $(1,c)$ and on its eight equal subintervals, requiring room for at least two real images. Remove powers of $h,h-1,h-c$ in the final test. Of the seventy-five first-group polynomials in §2, the cases other than the three $Q_j$ in this section are handled as follows.

* Fifty-seven are irreducible without loss of degree at one of the prime places listed in `images` in the script, and either have odd degree or have a forbidden real root. A forbidden root is a real root outside $(1,c)$ with $c$ fixed, or any real root after replacing $c$ by its negative image.
* Eleven factor. The script gives nine short factors explicitly. For each original polynomial to which one applies, divide exactly and check that the factor and the quotient each have fewer than two sign changes on $(1,c)$. The minimal polynomial over $K$ is irreducible and must divide one of them. The same nine factors also handle the three factorizations in §4.2.
* Three octics have leading coefficient $19-11c$. For constant terms $8,16,24$ take the prime places $(73,32),(7,4),(47,7)$, respectively. Each reduction is squarefree, and the degrees of its greatest common divisors with $X^{p^j}-X$ for $j=1,2,3$ are zero, zero and three, respectively. Hence the only irreducible factors have degrees three and five. The actual minimal polynomial over $K$ has even degree, so its degree must be eight. But under the negative embedding of $c$, the signs at the two endpoints differ on the respective intervals $(-46/128,-45/128)$, $(-56/128,-55/128)$ and $(-69/128,-68/128)$, a contradiction.
* The quartic $[(12,8),(-36,-20),(50,15),(-32,-5),(9,0)]$ remains irreducible without loss of degree at $(23,18)$. Its value at $h=c$ is $88-62c$, of norm $56$. Since the two coordinates of $9(88+62c)$ are not both divisible by $7$, this contradicts (6) of [03](03-quadrilaterals.md).

## 5. Reaching the first leafless double mark

**Successive groups from a short-arm end.** Denote the three ratios of §4.2 in order by type $A$ (axial, full-vertex leaf), type $C$ (nonaxial, full-vertex leaf) and type $B$ (nonaxial, T-leaf). The leaf ratio of each group is the other term divided by the common term at the leaf's unique active comparison. The fifteen states of the first group are $(t,\lambda,\mu)$, where $t$ is the leaf ratio at departure and $\lambda,\mu$ are the near and far code pairs of the long and short terms, respectively, at arrival. In the reading order of §2 they are $P^*,B^*$. Write $\lambda\mu$ as a string of four codes.

| $t$ | $\lambda\mu$ |
|---|---|
| $F/(w\ell)$ | 1406, 1436, 1457, 7557, 7560 |
| $m^2/(w\ell)$ | 4157, 7557 |
| $\ell F/(wm^2)$ | 1406, 1436, 1441 |
| $\ell/w$ | 7541, 7557 |
| $2w/\ell$ | 1406, 1436, 1457 |

Reading the same group from the other position gives leaf ratio $1/t$. If the segment has not ended, orient the traversal so that at the comparison for the incoming group the preceding outgoing arm is the short term $\mu$ and the next incoming arm is the long term $\lambda$. The first comparison thus gives $R_1=1+1/t$. Try both kinds of interior target by the following procedure.

1. Enumerate permutations, incoming arms and unregistered multipliers for $ADD,DDDE,AEE,DE^3$. Match the ordered codes of the incoming group. For the other active comparison take any remaining comparison, necessarily the axial one at an interior T-junction. Cases with $44$ among the unused comparisons have already been accounted for.
2. Try each of the two terms of the outgoing group as the common term. Match its reverse code to the last arm of every possible leaf fan, denoting the first arm by $b$. Classify as in §4.2. For type $C$ the far angles of the two smaller terms must total at most eight units.
3. For type $B$, if $p=t,e=-1,z=1/t$ hold at the level of exponent vectors, the other term is the long term. Denote it by $a$ and add the next state $(t,a^*,b^*)$. In all other cases retain the record $(\text{type},t,p,e,z)$ for exclusion. Continue the expansion only from new states added in this step.

The resulting set has eighteen states with five distinct values of $t$. We still have to prove that this set is closed. For the records to be excluded, the initial condition

$$
 \min(0,-V(t))+e\min(0,V(p))=V(z)
$$

retains 1,266 records. All leaf ratios have odd valuation, so no cancellation between terms of equal valuation occurs here. Check $(1+1/t)R_2=z$. Clearing denominators and removing common monomials produces no identities and 1,213 distinct nonzero polynomials. Change basis using $U=h^2-(2-c)$ as in [03, §5](03-quadrilaterals.md). The weight of a term $U^jh^a$ is the valuation of its coefficient plus $jV(U)+a$, where $a=0,1$. For 385 polynomials two or more terms can attain the minimum weight for some $2<V(U)<4$. On the entire interval $(1,c)$ none has at least two sign changes in the Descartes test. Since [03, §3](03-quadrilaterals.md) requires at least two distinct admissible real roots, all the exclusions are valid.

This proves closure. The outgoing group again has a T-leaf, with reading direction and leaf ratio as in Step 3. The segment ends with $B(1/t)$. Even the records in which only the exponent vector of $z$ fails to match were included in the exclusion list, so no separate check for accidental equality of $z$ is needed.

If both ends were short-arm leaves, the corresponding values of $t$ would have to be reciprocal. For any two entries $t,t'$ in the table, $tt'-1$ is nonzero as a formal expression and fails at least one of the slope, whole-interval and eight-subinterval sign-change tests. Thus the segment cannot end in this way. Since the first group from a full-leaf end has no leaf at an interior T-junction, we must encounter a leafless double mark before reaching the other end.

**Only one group from a full-leaf end.** Removing the exceptional end from the twenty-four records of §4 leaves twenty-three. Reading from the opposite side gives

$$
 (t,\text{type},P,Q,B)\ \longmapsto\
 (1/t,\text{opposite type},P^*,B^*,Q^*),\qquad A\leftrightarrow C .
$$

The other term of the original leaf now becomes the common term, so the ratio must be inverted.

**A common test at the end of the segment.** The double mark $Y$ reached from either kind of end must have two distinct positions $W$. The incoming segment restricts the records at the first position. At the other position take all records allowed by §3.1. From a short-arm end the first position must connect to a T-leaf, and the reciprocal of its leaf ratio together with the two term codes $(P,Q)$ must form a reachable state above. If both positions are axial, the codes of their statically opposing terms must be reverses of each other. After the four-valuation test of §3.2, cross multiply and first remove all powers of $h,h-1,h-c$. There are no identities.

| Source | Pairs | After four valuations | After slope test | After whole-interval test | Distinct after subdivision into eighths | Final treatment |
|---|---:|---:|---:|---:|---:|---|
| Short-arm leaf | 13,267 | 1,686 | 750 | 29 | 26 | 25 irreducibility certificates and one factorization |
| Full leaf | 49,008 | 6,013 | 2,665 | 788 | 438 | 37 irreducibility certificates |

For the full-leaf row impose the following additional restrictions. Let $p$ denote the polynomial obtained by cross multiplication. If the first group requires $Q_{17}$ or $Q_{46}$, that irreducible polynomial must divide $p$. For each of the eight equal subintervals of $(1,c)$, let $v_i(p)$ be the sign-change bound. The subinterval containing the actual root must satisfy $v_i(p)>0$ and $\sum_{j\ge i}v_j(p)\ge2$. Indeed, $h$ is the smallest real root and has a larger real conjugate. The subdivision points lie in $\mathbb Q(c)$ and cannot equal $h$. On the same subinterval apply the same transformation to $D,N-D$ for $k_X$ and for both expressions for $k_Y$. Each transform must have at least one positive coefficient. Recover $k_X$ from the original full-vertex multiplier, choosing the positive denominator as in §3.1. Retain the entire polynomial if any source passes.

In every remaining polynomial we may first remove all powers of the two quadratic factors without real roots in §3.2. For the $25+37$ polynomials in the table, try in order the primes

$$
 7,17,23,31,41,47,71,79,127,137,191,239
$$

and both images of $c$ at each prime. Each polynomial remains irreducible without loss of degree at one of these prime places and either has odd degree or has a forbidden real root. The last polynomial for a short-arm end factors exactly as

$$
 \frac{5-3c}{7}\big[h^2-(4+2c)h+4+2c\big]
 \big[-7h^3+(20-2c)h^2-(2+11c)h+2+4c\big].
$$

The cubic factor remains irreducible without loss of degree modulo $17$. The sum of the two roots of the quadratic factor exceeds $2c$, so it cannot supply the two required real images. Thus neither kind of end can reach such a $Y$. See the [path verification script](../../Code/Dyadic-Areas/acute_paths.py).
