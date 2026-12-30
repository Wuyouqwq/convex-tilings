# 9. The exact degrees of uniform polynomials

[Area polynomials](README.md) · [Previous. Realizing open sets](08-realization.md) · [Next. A hand calculation for four targets](10-four-by-hand.md)

For an ordered list of $N$ target shares, let $U_N(k)$ be the least total degree of **one** integer polynomial giving $2^{-k}$ on every list in the model, for $k\ge1$. The formulas below are unchanged if we restrict to rational actual target areas.

## 9.1. All certificates from one inverse

Use the homogeneous product $\mathcal H$ of [Chapter 7](07-components.md) with degree $h$. Write an overbar for $X_N=1-\sum_{i<N}X_i$ and set $H=\overline{\mathcal H}$. No factor of $\mathcal H$ is associated to $S$. Indeed each retained factor has positive real zeros. On changing coordinates from $X_N$ to $S$, each homogeneous factor thus has a nonzero part independent of $S$. Consequently its degree survives setting $S=1$. Factorization or association after this substitution would homogenize back to the original one. Hence $H$ is squarefree with degree $h$, $H(0)=\pm1$, and $H\equiv1\bmod2$.

If $P$ is a uniform polynomial, $1-2^k\bar P$ vanishes on a dense subset of each factor by [Chapter 8](08-realization.md). It is divisible by their product, and by primitivity and Gauss's lemma we obtain

$$
 1-2^k\bar P=H R,\qquad R\in\mathbb Z[X_1,\ldots,X_{N-1}].
$$

In particular $R\equiv H^{-1}\bmod 2^k$. The inverse exists as a polynomial since $1-H$ is nilpotent modulo $2^k$. Conversely any such lift $R$ gives the integral polynomial $(1-HR)/2^k$ and it works by coverage. Eliminating the last variable never raises degree, and a polynomial in the remaining variables is already allowed. Choosing a lift with no unnecessary monomials proves

$$
 U_N(k)=h+\deg\big(H^{-1}\bmod 2^k\big). \tag{1}
$$

The degree on the right counts only coefficients nonzero modulo $2^k$. This is also a construction of an optimal polynomial for each $k$.

In particular $U_N(1)=h$. All degree-$h$ half-value certificates after elimination have the form $(1-cH)/2$ with $c$ an odd integer. For five targets the lower bound 2888 uses only density and the distinct factor degrees. The upper bound uses the coverage argument, including the contact enumeration. Every particular list still admits its own certificate of degree at most eight.

## 9.2. The smaller cases

Two targets have equal shares, so $U_2(k)=k$. For three write $e_j$ for the elementary symmetric functions of $X_1,X_2,X_3$. Up to sign the signed linear product is $S^2-4e_2$ and the other three factors multiply to $-S(S^2-4e_2)-8e_3$. At $S=1$ take

$$
 H=(1-4e_2)(1-4e_2+8e_3).
$$

For example $4e_2-8e_2^2-4e_3+16e_2e_3$ is a degree-five half-value certificate. In general

$$
 U_3(k)=
 \begin{cases}
  5&k=3,\\
  k+3&k\in\{2,8\}\cup\{2^r-5:r\ge4\},\\
  k+4&\text{otherwise}.
 \end{cases} \tag{2}
$$

Indeed

$$
 H^{-1}=\sum_{a,b\ge0}(-1)^b 2^{2a+3b}
 \binom{a+b+1}{a}e_2^a e_3^b
$$

as a series truncated modulo $2^k$. At $X_1=x,X_2=y$, the top terms of $e_2,e_3$ modulo two are $x^2+xy+y^2$ and $xy(x+y)$. For fixed weight $j=2a+3b$ the lexicographically leading monomials $x^{2a+2b}y^b$ are distinct. The inverse reaches degree $k-1$ exactly when $j=k-1$ can be written in this form with disjoint binary supports of $a$ and $b+1$. This is the odd binomial criterion, obtained by expanding $(1+z)^n$ modulo two as a product over set bits of $n$.

Equivalently $j+3=\sum d_i2^i$ with digits $0,2,3$ and at least one three. Without the last requirement every even number works. For an odd number the last digit is forced to be three, so failures are one and its iterates under $m\mapsto2m+3$, precisely $2^r-3$, $r\ge2$. Requiring a three keeps the odd failures and adds zero. A positive even number $2m$ now fails exactly when both $m,m-1$ fail, by its two possible last digits. The failure set is therefore

$$
 \{0,2,4,10\}\cup\{2^r-3:r\ge2\}.
$$

Its only consecutive pairs are $(0,1),(1,2),(4,5)$, verifying the recurrence by induction. If weight $k-1$ fails, its terms vanish modulo $2^k$. Weight $k-2$ then works except at $k=3$ when the inverse is constant. Adding five proves (2).

## 9.3. Extracting the highest degree for four and five

Here $b=N-3$, so $b=1$ or $2$. We will prove

$$
 \boxed{U_4(k)=175+2(k-1),\qquad
 U_5(k)=2888+4\left\lfloor\frac{k-1}{2}\right\rfloor.}
$$

Return to the homogeneous square-root variables $X_i=s_i^2$. For each retained quadratic type let $E$ be the set of same-group pairs of labels whose line indices differ by an odd number. If $E\ne\varnothing$, pair the $d=\deg F_q$ sign translates under $\sqrt2\mapsto-\sqrt2$. The resulting $d/2$ factors have the form

$$
 (S+2W)^2-2Z^2=S^2-2A,\qquad
 A=Z^2-2SW-2W^2,\qquad Z=\sum_{\{i,j\}\in E}\pm s_i s_j
$$

with integral quadratics $W,Z$ in $s$. Thus

$$
 A\equiv a_E(X)=\sum_{\{i,j\}\in E}X_iX_j\pmod2 .
$$

When $E$ is empty, each translate already has the form $S-2A$ for an integral quadratic $A$ in $s$. In the linear product fix the first sign positive and pair the opposite choices of the last sign. These pairs also have the form $S-2A$.

Replace the outer $S$ or $S^2$ in each factor by one, leaving the homogeneous expression for $A$ intact, and define

$$
 \prod_A(1-TA)^{-1}=\sum_{j\ge0}B_jT^j.
$$

Sign changes permute the paired factors and the remaining single factors. Thus the $B_j$ are integral polynomials in $X$ of degree at most $2j$. Setting $S=1$ throughout gives

$$
 H^{-1}\equiv\sum_{0\le j<k}2^j\overline{B_j}\pmod{2^k}. \tag{3}
$$

Only factors with $E\ne\varnothing$ can contribute to degree $2j$. To find that part after elimination, use $S=0$ in the degree-$2j$ homogeneous part before elimination, because the highest part of $X_N$ is $-\sum_{i<N}X_i$.

In $\mathbb F_2[X_1,\ldots,X_N]/(S)$ define

$$
 D_N(T)=\prod_{E\ne\varnothing}(1+a_ET)^{d/(2b)},\qquad
 D_N(T)^{-1}=\sum_{m\ge0}C_mT^m . \tag{4}
$$

The product counts components, so $E$ can repeat. A block with an odd difference is connected, and the other block has at most two components. Therefore $d\ge2^{N-3}$ and the displayed exponents are integers. The top degree $2bm$ part of $\overline{B_{bm}}$ modulo two is precisely $C_m^b$ by the characteristic-two power identity.

When $N=5$ a little more is needed. For a nonempty $E$ the paired factors in each orbit occur an even number of times and have identical reductions. For empty $E$ the same is true of the $A$'s of the single factors, since sign changes agree modulo two and $d\ge2$. It also holds for the paired linear factors. Thus **all** coefficients of $B_j$ are even for odd $j$, by the same squaring identity applied before taking the top degree.

Assume for now that $C_m\ne0$ for every $m$. Put $m=\lfloor(k-1)/b\rfloor$. The term $j=bm$ of (3) has a nonzero coefficient in degree $2bm$ modulo $2^k$. Lower indices cannot reach this degree. The only possible larger index is $j=k-1=2m+1$ when $N=5$, and that entire term vanishes modulo $2^k$. Hence (1) gives $h+2bm$, proving both formulas.

## 9.4. A finite calculation for all exponents

Specialize the $X_i$ in order to $1,z,z^2,1+z+z^2$, with a final zero for $N=5$. Their sum is zero. Work in $\mathbb F_2[z]/(z^L)$. Write the specialized denominator as $\prod_i(1+p_iT)$ with multiplicities, and let $u$ count the $p_i$ with constant term one. For a power of two $P\ge u+L-1$ we claim

$$
 D_N(T)^{-1}=\frac{V(T)}{1+T^P},\qquad \deg V\le P-u+L-1 .
$$

Write $p_i=\epsilon_i+zq_i$ with $\epsilon_i=0,1$. Expand each inverse in $zq_iT$, with initial denominator $1+\epsilon_iT$. A term using $r$ perturbations altogether is $cT^r/(1+T)^{u+s}$, where $s\le r$ counts the perturbations from unit parameters and $z^r$ divides $c$. Only $r<L$ matter. Taking the common denominator $(1+T)^P=1+T^P$ proves the claim. For every index at least $\max(P,P-u+L)$ the coefficient is therefore equal to the coefficient $P$ positions earlier.

The [finite-ring program](../../Code/Area-Polynomials/coefficients.py) enumerates the representatives of §7.2, taking the first axis in each group to be zero and the lexicographically smaller of the remaining indices and their negatives. It evaluates $a_E$ as the sum, over the two groups, of the product of the even-index sum and the odd-index sum of $X_i$. Each nonzero parameter is counted $d/(2b)$ times. The program checks the component counts independently by the formula of §7.3.

For each occurrence of $p$ divide the series by $1+pT$ in ascending order by $q_i\gets q_i+p q_{i-1}$, starting with $q_0=1$ and all higher coefficients zero. An independent inversion first multiplies the denominator using the binary expansion of its multiplicities and then solves $D_Nq=1$ by convolution. Both methods give the following results.

| $N$ | $u$ | $L$ | $P$ | Required indices $m$ | Zeros | Largest $z$-order | Attained at |
|---|---:|---:|---:|---|---:|---:|---|
| 4 | 19 | 27 | 64 | 0–71 | 0 | 26 | 63 |
| 5 | 173 | 269 | 512 | 0–607 | 0 | 268 | 510, 511 |

The nonzero images certify that each original polynomial $C_m$ is nonzero. The propagation bound extends the finite check to every exponent. Both inverse calculations also compute one additional period as a diagnostic. [Chapter 10](10-four-by-hand.md) replaces this calculation for $N=4$ by a hand argument.

**Result references.** [T130292](../../Results/Topics/G0022.md#t130292), [T130320–T130323](../../Results/Topics/G0022.md#t130320), [T240188](../../Results/Topics/G0114.md#t240188) for square completions, [T240190–T240191](../../Results/Topics/G0114.md#t240190), [D240312–D240316](../../Results/Topics/G0114.md#d240312).
