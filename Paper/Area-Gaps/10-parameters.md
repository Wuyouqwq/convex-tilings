# 11. Choosing the integers

[Contents](README.md) · [Previous — Mirrored staircases](09-staircases.md) · [Main theorems](00-theorem.md)

We verify the hypotheses (1) and (2) of [Part 10](09-staircases.md). The leg ratio will first approach one member of a dense set. All constants until the final diagonal selection may depend on this member.

## 11.1. Two primes with a common quotient

Take coprime $r>d>0$ of opposite parity. Write

$$
A=2rd,\quad B=r^2-d^2,\quad C=r^2+d^2,\quad A>B.
$$

Require the products $D_1,D_2$ of odd primes occurring to odd exponent in $rd,B$, respectively, to be greater than one. These products are relatively prime. Such $A/B$ are dense in $(1,\infty)$. Indeed for $1<z<1+\sqrt2$ take $d=2^k$ and the nearest $r$ to $zd$ satisfying $r$ odd, $r\equiv3\bmod9$, $r\equiv d+5\bmod25$. The error is at most $225$. The factors $3$ in $rd$ and $5$ in $B$ have exponent one. Now $A/B\to2z/(z^2-1)$, which ranges over $(1,\infty)$.

Let $Z$ grow, let $H$ be the smallest power of two at least $\log Z$, and set $Q=2H$, $I=\lceil(\log Z)^2\rceil$. We will choose primes

$$
Z<s=1+Qni<t=1+Qnj\le2Z,\qquad I<i<j\le2I
$$

with $n,i,j$ odd. The element $r/d$ and the element $-(r+d)/(r-d)$ must both be quadratic nonresidues at both primes.

For each $D_j$ prescribe one nonzero nonresidue at one prime divisor, and residue $1$ at every other prime divisor. Combine these prescriptions with $c\equiv1+Q\bmod 2Q$ to specify an invertible class $c$ modulo $M_0=2QD_1D_2$. For primes $\ell$ in this class and sufficiently large, $-1$ and $2$ are squares modulo $\ell$. Multiplying each base by its denominator squared and using quadratic reciprocity gives the two Legendre symbols as $\prod_{l\mid D_j}(\ell/l)=-1$, where the products run over primes.

We use the Siegel–Walfisz estimate in the form given by Montgomery and Vaughan, [*Multiplicative Number Theory I*, Chapter 11, Corollary 11.21, equation (11.37)](https://personal.science.psu.edu/rcv4/personal/Publications/MNTI/15.0_pp_358_396_Primes_in_arithmetic_progressions_II.pdf#page=25). For each fixed $B_0$ the number of primes in $(Z,2Z]$ in any reduced class modulo $M\le(\log Z)^{B_0}$ is $\gg_{B_0}Z/(\varphi(M)\log Z)$, uniformly.

For each $I<i\le2I$ coprime to $2D_1D_2$, impose also $\ell\equiv1\bmod i$. This is one reduced class modulo $M_0i$ since $Q$ is a power of two. There are $\gg I$ eligible $i$, giving $\gg Z/(Q\log Z)$ ordered pairs $(i,\ell)$ in all. Yet $n=(\ell-1)/(Qi)$ is odd and below $2Z/(QI)$. Two pairs share the same $n$ and necessarily have different first coordinates. This gives $s,t$ as required.

Set $L_0=\operatorname{lcm}(ni,nj)$. It is odd, with $HL_0\le Hnij\le2ZI$. By Euler's criterion

$$
s\mid r^{HL_0}+d^{HL_0},\qquad
t\mid(r+d)^{HL_0}+(r-d)^{HL_0}. \tag{6}
$$

Indeed $HL_0$ is an odd multiple of $(\ell-1)/2$ for either prime and is even.

## 11.2. Two primitive linear polynomials

Take $\alpha=Bi,\ \beta=2Aj$, both coprime to $st$ for large $Z$. Impose on an odd integer $x$ the congruences

$$
Ax\equiv B+C\pmod{C^2},\qquad
a=\frac{Ax-B}{C},\quad b=\frac{Bx+A}{C},\qquad
\alpha t a\equiv\beta s b\pmod{(st)^2}. \tag{7}
$$

The primitive Pythagorean triple has pairwise coprime entries. Since $A^2+B^2=C^2$, both $a,b$ are odd integers,

$$
Ab-Ba=C,\quad a\equiv1\pmod C,\quad
\gcd(a,b)=1,\qquad D=a^2+b^2=x^2+1.
$$

In particular $b$ is also coprime to $C$. After clearing $C$, the coefficient $\alpha t A-\beta s B$ in the last congruence is invertible at both $s,t$. Thus (7) specifies one class modulo $P=2C^2(st)^2$. It forces $a=su,b=tv$ and

$$
U=\alpha u\equiv V=\beta v\pmod{st},\qquad \gcd(uv,st)=1,
$$

the latter by coprimality of $a,b$ and of $\alpha\beta,st$.

Write $x=x_0+Pk$ with $0<x_0<P$. Then $u,v$ are integral linear polynomials in $k$ with respective slopes $d_1=2CAst^2$, $d_2=2CBs^2t$. Both are primitive. Indeed $a,b$ are odd, coprime to $C$, and the determinant relation gives $\gcd(a,A)=\gcd(b,B)=1$. Their constant terms are positive and below twice their respective slopes. We will take

$$
T=Hst\max(s,t),\qquad T\le k<2T.
$$

Here $d_i=o(T)$, $\log T=O(Q)$ and $\gcd(d_i,Q)\le G$ for a fixed $G$.

## 11.3. Removing prime factors congruent to one

We claim that some such $k$ makes $uv$ free of prime divisors $\ell\equiv1\pmod Q$. Take a fixed odd squarefree $W$ coprime to $ABC$ such that $\eta=\varphi(W)/W$ is sufficiently small. This is possible by divergence of the Euler product for the harmonic series. Eventually $W$ is coprime to both slopes and all primes under consideration.

For either polynomial $f=c_0+d_0 k$, a bad prime $\ell\le T$ removes at most $T/\ell+1$ candidates by primitivity. Among $j$ in each complete period of length $W$, exactly a proportion $\eta$ have $\gcd(1+jQ,W)=1$. Summing over $\ell=1+jQ$ with this restriction bounds the loss by

$$
\eta(T/Q)\log T+O_W(T/Q).
$$

Indeed the weighted harmonic sum over those $j$ is at most $\eta\log T+O_W(1)$ by partial summation.

For $\ell>T$ put $y=f/\ell<3d_0$. Then $\gcd(y,d_0)=1$. For fixed $y$, divisibility by $y$ restricts $k$ to one class modulo $y$ and $f/y$ advances in steps of $d_0$. Imposing $f/y\equiv1\bmod Q$ increases this step to $d_0Q/\gcd(d_0,Q)$, coprime to $W$. Keeping only terms coprime to $W$ leaves at most $\eta GT/(yQ)+O(W)$ candidates. Summing over $y$ bounds the loss by

$$
\eta GT(1+\log(3d_0))/Q+O_W(d_0).
$$

For the two polynomials together these bounds are less than $T$ by taking $\eta$ small first and then $Z$ large. This proves the claim without any independence assumption on the two values.

## 11.4. A simultaneous Pell solution

Write $\operatorname{odd}(n)$ for the largest odd divisor of $n$. Put

$$
M=\frac H2L_0\,\operatorname{odd}(\varphi(uv)),\qquad
p+q\sqrt D=(x+\sqrt D)^M .
$$

The exponent is even and $x^2-D=-1$, so $p^2-Dq^2=1$. Reduce modulo $a$ by substituting $\pm b$ for $\sqrt D$, and modulo $b$ by substituting $\pm a$. The identities

$$
d(x+b)-ra=r,\qquad
(r-d)(x+a)-(r+d)b=-(r+d)
$$

give $x+b\equiv r/d\bmod a$ and $x+a\equiv-(r+d)/(r-d)\bmod b$. The denominators are units by these same identities and coprimality of the original parameters. Each pair of substituted bases has product $-1$ modulo the corresponding leg. Their $M$th powers are therefore reciprocal.

Modulo $s,t$, (6) gives $-1$ for the $2M$th power of the corresponding positive-sign base. The two $M$th powers add to zero, hence $st\mid p$. At every prime power dividing $u$ or $v$ exactly, the two-part of its Euler function is at most $H$ by the sieve, and the odd part divides $\operatorname{odd}(\varphi(uv))$. The $2M$th power is one, so the two $M$th powers are equal. Their difference is $2bq$ or $2aq$ respectively, giving $uv\mid q$. Consequently

$$
a\mid pU,\qquad b\mid pV,\qquad ab=stuv\mid q(V-U).
$$

## 11.5. The exponent and the prescribed limit

The identity $it-js=i-j$ gives

$$
\frac UV=\frac{it}{2js}\left(1-\frac C{Ab}\right)=\frac12+O(1/Z),\qquad
\frac Va+\frac Vb=O(I/Z).
$$

In particular $0<U<V$. Take $K=\lfloor Z^{1-\varepsilon}\rfloor$ with $0<\varepsilon<1$. Here $x\asymp H(st)^3\max(s,t)$, $uv\ll H^2 Z^{12}$ and $p,q$ exceed every fixed power of $Z$ as $M\to\infty$. Thus (2) of Part 10 holds. By the area bounds there and $HL_0\le2ZI$,

$$
\log N\ll M\log x\ll Z^{13}(\log Z)^5,\qquad N(R-1)\ll Z^{-1+\varepsilon}.
$$

Choosing $0<\varepsilon<1-13\kappa$ proves the desired bound for each fixed $r,d$, with $a/b\to A/B$.

Finally choose a sequence of the dense ratios $A/B$ tending to $\Lambda$. On each row apply the result with an exponent strictly between $\kappa$ and $1/13$. Take $Z$ so large that both counts increase, the ratio and the two diameter expressions are within the reciprocal of the row index of their row limits, and the spare logarithmic power absorbs the row-dependent constants. This proves Theorem 3 simultaneously for both frames. For divergent leg ratios the same diagonal choice gives the area estimate. This argument does not give the endpoint $\kappa=1/13$.
