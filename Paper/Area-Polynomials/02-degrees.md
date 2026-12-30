# 2. Individual lists and sign changes

[Area polynomials](README.md) · [Previous. Directions](01-directions.md) · [Next. Realizing the bounds](03-examples.md)

For the area shares $p=(p_1,\ldots,p_N)$ of a single completion write

$$
 \delta_k(p)=\min\{\deg F:F\in\mathbb Z[X_1,\ldots,X_N],\ F(p)=2^{-k}\}.
$$

Throughout, degree means total degree. For $D=2^s$ define

$$
 \beta_D(j)=\nu_2\binom{D+j-1}{j},\qquad
 b(D,k)=\max\{0\le j<k:j+\beta_D(j)<k\}. \tag{1}
$$

Here $\nu_2$ counts factors of two. We first give a way to obtain the function $b$ in both an upper and a lower bound.

## 2.1. Divisibility in a formal reciprocal

Let independent sign changes of variables $U_i$ permute a list of integral polynomials $A_\gamma$ by translations through a surjection onto a group $\Gamma$ of order $D$. Extra variables fixed by the group are allowed. Set

$$
 C(Y)=\prod_{\gamma\in\Gamma}(1-YA_\gamma)=\sum_{i=0}^D C_iY^i,
 \qquad C(Y)^{-1}=\sum_{j\ge0}G_jY^j .
$$

Both sets of coefficients are integral polynomials in the squares $U_i^2$ and the fixed variables. We claim that **every coefficient of $G_j$ is divisible by $2^{\beta_D(j)}$**.

For $0<i<D$, the stabilizer of an $i$-element subset of $\Gamma$ has order dividing $i$, since the subset is a union of its cosets. The orbit size is divisible by $2^{s-\nu_2(i)}$. All translates have the same contribution to a monomial with even exponents on the $U_i$, whence $2^{s-\nu_2(i)}\mid C_i$ coefficientwise.

Write $j=qD+r$ with $0\le r<D$. In the numerator of $\prod_{i=1}^{D-1}(j+i)/i$, when $r>0$, the residues $1,\ldots,D-1$ are present except for $r$, which is replaced by the multiple $(q+1)D$. Nonzero residues preserve their valuation. Hence

$$
 \beta_D(j)=
 \begin{cases}
  0 & r=0,\\
  s-\nu_2(r)+\nu_2(q+1) & r>0.
 \end{cases} \tag{2}
$$

For $r>0$ write $B=\sum_{0<i<D}C_iY^i$ and expand

$$
 C(Y)^{-1}=\sum_{L\ge0}(-B)^L(1+C_DY^D)^{-L-1}.
$$

Apart from sign, a contribution to $G_j$ is
$\binom{h+L}{L} C_D^h C_{i_1}\cdots C_{i_L}$, where $0<i_l<D$ and $hD+\sum i_l=j$. Thus $L\ge1$ and $h\le q<h+L$. At least one $i_l$ has valuation at most $\nu_2(r)$ and all the other middle coefficients are even. These factors supply at least $s-\nu_2(r)+L-1$ powers of two. The numerator $(h+1)\cdots(h+L)$ contains $q+1$ and $\nu_2(L!)\le L-1$. This gives the full bound (2).

## 2.2. Two uses of the last nonzero term

**Upper bound.** Suppose each $A_\gamma$ is a polynomial in the $U_i$ of degree at most $2a$, and $C(2)$ vanishes at $U_i=\sqrt{p_i}$. Set

$$
 J=\sum_{j=0}^{b(D,k)}2^jG_j .
$$

All omitted terms vanish modulo $2^k$. Thus $C(2)J\equiv1\pmod{2^k}$ and

$$
 F=\frac{1-C(2)J}{2^k}
$$

is an integral polynomial in $X_i=U_i^2$. It gives $\delta_k(p)\le aD+a\,b(D,k)$.

**Matching lower bound.** Suppose all $p_i$ are integral affine functions of a number $\theta$. Its primitive minimal polynomial $H(T)$ has constant term one and degree $aD$. Assume it is obtained from $C(2)$ by specializing the squares of the sign variables to integers, with $T$ a fixed variable and $\deg_T A_\gamma\le a$. Suppose further that replacing those integer square values by their parities, using representatives zero and one, makes every $A_\gamma$ the same degree-$a$ polynomial $P(T)$ with odd leading coefficient.

Divide $G_j$ by $2^{\beta_D(j)}$ **before** specializing. This is integral in the square parameters, so its reduction modulo two is unchanged by replacing each integer parameter by its parity. At the latter specialization $G_j=\binom{D+j-1}{j}P(T)^j$. Hence the coefficient of $T^{aj}$ in the original specialization has valuation exactly $\beta_D(j)$. Consequently the polynomial inverse of $H$ modulo $2^k$ has degree precisely $a\,b(D,k)$. The highest coefficient of the last retained term survives and earlier terms have smaller degree.

Any certificate becomes an integral polynomial $F_0(T)$ of no higher degree upon substitution of the affine shares. By Gauss's lemma

$$
 1-2^kF_0(T)=H(T)Q(T),\qquad Q\in\mathbb Z[T].
$$

The reduction of $Q$ modulo $2^k$ is that inverse. Thus $\deg Q\ge a\,b(D,k)$ and the degree of the certificate is at least $aD+a\,b(D,k)$.

## 2.3. From five directions to a sign orbit

Put $d=2^{N-2}$ and use (1) of [Chapter 1](01-directions.md). For a single handedness assume all targets direct, changing the reference shape if needed. For mixed handedness assume $N\ge3$.

If $f$ has at most two terms take $q=1$. Otherwise let $q$ be the largest power of two dividing every difference of exponents in its support. Put $M=m/q$, $Z=X^q$, and write $f=X^b f_0(Z)$ after extracting one monomial. Then $M\ge2$. In the algebra $\Lambda_M$ with variable $Z$, **$f_0(Z)$ and $f_0(-Z)$ generate the unit ideal**. Indeed, a nonzero polynomial with at most two terms in standard degrees is a unit. At a root of $Z^M=-1$ two distinct standard powers have nonreal ratio, since every such root has order $2M$. In the other case split $f_0=g(Z^2)+Zh(Z^2)$. Both parts occur by maximality of $q$, and one of $g,h$ has at most two terms. It is a unit in $\Lambda_{M/2}$. Taking the sum and difference of the two generators proves the claim.

If $B(s,Z)f_0(Z)=0$, it follows that

$$
 B(s,Z)B(s,-Z)=0\quad\text{in }\Lambda_M, \tag{3}
$$

since this product annihilates both generators. Write $j_i=b_i+qe_i$, $0\le b_i<q$. Use $1,X,\ldots,X^{q-1}$ as a basis over $\Lambda_M$.

* With one handedness sum all components of $L_+$ to take $B(U,Z)=\sum_i U_i Z^{e_i}$.
* With both handednesses take the involution of the direction equation and eliminate $f^*$. This gives $(L_+L_+^*-L_-L_-^*)f=0$. Use the coefficient of $1$ in the basis above to take

$$
 B(U,Z)=\sum_{\epsilon=\pm1}\epsilon\sum_{b=0}^{q-1}
 \left(\sum_{i\in I_\epsilon,\ b_i=b}U_iZ^{e_i}\right)
 \left(\sum_{i\in I_\epsilon,\ b_i=b}U_iZ^{-e_i}\right).
$$

Both choices satisfy the premise of (3). Let $\Gamma_0$ be the group of independent sign changes modulo simultaneous reversal in each nonempty hand. Its order is $2d$ or $d$, respectively. The sign vector $\tau_i=(-1)^{e_i}$ sends $B(U,Z)$ to $B(U,-Z)$. If its class is nontrivial take $\sigma=\tau$. Otherwise (3) gives $B(s,Z)^2=0$, hence $B(s,Z)=0$ since $Z^M+1$ is squarefree. In that case take any nontrivial class $\sigma$.

Let $\mathcal R$ first take the standard remainder modulo $Z^M+1$ and then evaluate at $Z=1$. Set

$$
 E(U)=\mathcal R\big(B(U,Z)B(\sigma U,Z)\big),\qquad S=\sum_i U_i^2.
$$

Then $E(s)=0$. Changing all signs in a hand preserves $E$, as does $\sigma$ by exchange of the factors. Modulo two, $\mathcal R$ is a ring homomorphism. It gives $E\equiv S^a$ with $a=1$ for one hand and $a=2$ for two. On $\Gamma=\Gamma_0/\langle\sigma\rangle$ put

$$
 A_\gamma=(S^a-E(\gamma U))/2 .
$$

These are integral and permuted by translations. Since $S(s)=1$, the identity class gives a zero factor in $C(2)$. Section 2.2 now yields

$$
 \delta_k(p)\le
 \begin{cases}
  d+b(d,k)&\text{one hand},\\
  d+2b(d/2,k)&\text{both hands}.
 \end{cases} \tag{4}
$$

The second bound also holds when reflections are allowed but unused. Pair the $d$ single-hand factors by the cosets of any subgroup of order two and use $(1-2A)(1-2B)=1-2(A+B-2AB)$.

## 2.4. First separation and periods

For $D=2^s\ge2$ the smallest $j+\beta_D(j)$ over positive $j$ is $s+1$, attained at $j=1,2$, by (2). Also $\beta_{2D}(j)\ge\beta_D(j)$ because

$$
 \frac{\binom{2D+j-1}{j}}{\binom{D+j-1}{j}}
 =\frac{\binom{2D+j-1}{D}}{\binom{2D-1}{D}}
$$

and the last denominator is odd. Thus $b(2D,k)\le b(D,k)$. For $N\ge4$ the two bounds in (4) both equal $d$ through $k=N-2$. At $k=N-1$ they are $d,d+4$. Thereafter the second is strictly larger.

For either expression $F(k)=aD+a\,b(D,k)$ the least period of $F(k)-ak$ is $2^{D-1}$. Indeed, writing $k=qD+t$ with $1\le t\le D$, we have

$$
 b(D,k)=qD+\max\big(\{0\}\cup
 \{1\le r<t:r+s-\nu_2(r)+\nu_2(q+1)<t\}\big).
$$

For $D\ge4$ we may truncate $\nu_2(q+1)$ at $L=D-s-1$, giving period $D2^L=2^{D-1}$. The remainder $F(k)-ak$ is zero at the end of this period. Halfway through, $t=D$ and $\nu_2(q+1)=L-1$, so $r=1$ is possible and the remainder is positive. Any proper divisor of the period divides its half. The cases $D=1,2$ give periods one and two directly. The sharp examples in [Chapter 3](03-examples.md) make these facts statements about the actual maxima.

**Result references.** [T410035–T410037](../../Results/Topics/G0265.md#t410035), [D410040–D410041](../../Results/Topics/G0265.md#d410040).
