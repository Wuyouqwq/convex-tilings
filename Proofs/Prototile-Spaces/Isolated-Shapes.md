# Many isolated shapes in a single square layer

At fixed $N$ determine isolation in the space of congruence classes of tiles of the unit square. Then normalize each tile to diameter one for comparisons across layers. Write $I_N^{45}$ for the isolated proper right trapezoids of acute angle $45^\circ$. The [fixed-layer theorem](../../Paper/Odd-Congruent-Tilings/) gives the following test. In units of the height, if the sum of the bases is $W$ and the square side is $S$, then a realizable proper right trapezoid is nonisolated exactly when $S$ and $S/W$ are integers. Indeed the moving family is obtained by bisecting the $W\times1$ parent grid.

Use the normalized convex hull

$$
Y(y)=\operatorname{conv}\{(0,0),(1+y,0),(1-y,2y),(0,2y)\},
\qquad 0\le y\le1 .
$$

This gives the closed arc $\mathcal K$ of such trapezoids, from a segment to an isosceles right triangle. The interior parameter is height divided by base sum. The vertex coordinates after division by $\sqrt{(1+y)^2+4y^2}$ have bounded derivatives, so $Y$ is Lipschitz.

## A construction with many simultaneous adjustments

**Lemma.** Suppose $p>q$ are coprime positive odd integers, $p\mid r^2$ and $r\ge4p^{5/2}$ is an integer. A trapezoid of height $q$ and bases $(p-q)/2,(p+q)/2$ tiles a square of side $qr$ in $2qr^2/p$ copies. If $p\nmid r$ its shape is isolated at that order.

First take $q=1$ and put $a=(p-1)/2,\ b=a+1$. Two tiles form either a $p\times1$ bar by a half-turn, or an L with arms of length $b$ and width one by reflection in the sloping side. Equivalently the L is a $b\times b$ square with an $a\times a$ corner removed, split on the unit diagonal from its outer elbow to its inner elbow. If $p\mid r$, use bars. Otherwise $p$ has a square factor and $p\ge9$.

Record the filled height of each unit column modulo $p$. Consecutive columns of equal residue may be brought to their common maximum by vertical bars. A block $C$ of $p$ such columns can be adjusted to any residue by at most $p-1$ horizontal bars. Distinct occurrences of $C$ can have different residues.

Let $U_i,V_i$ denote runs of $a,b$ columns respectively of residue $bi$, with indices taken modulo $p$. Both $U_iV_i$ and $V_iU_i$ can serve as $C$. Set

$$
D_i=V_i U_{i+1},\qquad E_i=U_{i+1}V_i .
$$

On the first $b$ columns of $D_i$ put an L with horizontal arm at the bottom and elbow on the right. The first $a$ residues become $bi+1\equiv b(i+2)$ and the elbow residue becomes $b(i+1)$. Thus $D_i\to E_{i+1}$. Reflection gives $E_i\to D_{i+1}$. Since $p$ is odd, any desired $E$ is reached from any $D$ in at most $2p-1$ moves. Each raises the maximum by at most $b$.

Set $K=\lceil\sqrt p\rceil$. A group is $U_i C^K$. For $1\le s\le K$ two adjacent groups admit the operation

$$
(U_i C^K)(U_j C^K)\ \longrightarrow\
(U_{i-s} C^K)(U_{j+s} C^K)
$$

with maximum increase at most $H=3(p-1)+(2p-1)b=p^2+7(p-1)/2$. Here are the details of the regrouping.

1. Adjust the first $K$ blocks simultaneously to the residue of $U_i$. Read that group as $C^K U_i$.
2. Leave the first $K-s$ blocks untouched and set the next $s$ to $U_{i-s}V_{i-s},\ldots,U_{i-1}V_{i-1}$. Together with the following $U_i U_j$ this reads $U_{i-s}D_{i-s}\cdots D_{i-1}U_j$.
3. Run the $s$ disjoint transformations simultaneously to obtain $E_{j+s-1}\cdots E_j$ in place of the $D$ blocks. The entire pair now reads $C^{K-s} U_{i-s}U_{j+s} C^s C^K$, because the new adjacent $V_\ell U_\ell$ have equal residues.
4. Adjust the first $K-s$ blocks to the residue of $U_{i-s}$ and the middle $s$ to that of $U_{j+s}$. Moving the group boundaries now gives the claimed result.

Only three rounds adjust $C$ blocks, and the central transformations occupy disjoint columns. This proves the height bound.

Take $1\le n<p$ with $n\equiv-2r\pmod p$ and start with $n$ groups $U_0 C^K$. Their total width $w=n(a+Kp)$ is congruent to $r$ modulo $p$. Across the boundary between groups $i,i+1$ transfer $t_i$ units, where $0\le t_i<p$ and $t_i\equiv-2ri\pmod p$. Use $t_0=t_n=0$, valid because $p\mid r^2$. Process odd boundaries simultaneously, then even boundaries simultaneously. Each boundary takes at most $K$ batches of size at most $K$. The resulting group index is $t_{i-1}-t_i\equiv2r$, hence its marked run has residue $r$. Adjust all remaining blocks to residue $r$. For $p\ge9$,

$$
K\le4\sqrt p/3,\qquad H\le25p^2/18,\qquad
w<2p^{5/2},\qquad 2KH+p-1<4p^{5/2}.
$$

Fill the columns to height $r$ by vertical bars and the remaining width $r-w$ by horizontal bars.

Finally scale by $q$. Each scaled bar splits into $q$ rectangles $p\times q$. In each scaled L place a smaller L with arm width $q$ and external length $(p+q)/2$, then append $(q-1)/2$ rectangles to each arm, since

$$
q(p+1)/2=(p+q)/2+p(q-1)/2.
$$

Bisect all these pieces. Nonisolation would require $p\mid qr$, equivalent to $p\mid r$. This proves the lemma. $\square$

## A lower bound at every odd square multiple

Fix positive odd $A$ and put $N=2AR^2$. Then as $R\to\infty$,

$$
\# I_N^{45}\gg_A N^{1/8}.
$$

Indeed, for odd $t,u$ set $p=At^2,\ q=u^2,\ r=AtR/u$. If $u\mid R$, $\gcd(u,At)=1$, $At^2>u^2$ and

$$
4A^{3/2}ut^4\le R,\qquad t\nmid R/u,
$$

then $p\mid r^2$, $p\nmid r$ and the construction yields $Y(u^2/(At^2))$ at the required count. Use $u=1$ and all odd $t$ from three to $(R/(4A^{3/2}))^{1/4}$ except the divisors of $R$. The discarded number is $R^{o(1)}$. Distinct $t$ give distinct shapes. Here and below $\tau(n)=n^{o(1)}$ follows by bounding $j+1\le2^j\le p^{\epsilon j}$ for all large primes and absorbing each of the finitely many smaller primes into a constant.

## Divergence of the component count forces a whole limit arc

Now assume $R$ odd too. Put $v=\max\{d:d\mid R,\ d\le R^{1/6}\}$. When $v\to\infty$,

$$
d_{\mathrm H}(I_N^{45},\mathcal K)\ll_A v^{-1/2},\qquad
\#(I_N^{45}\cap Y(J))\gg_{A,J,\epsilon}v^{1-\epsilon}
$$

for every fixed nonempty open interval $J\subset(0,1)$ and every $\epsilon>0$.

Write $A=A_0A_1$ where $A_1$ consists of the full prime powers of $A$ supported on the primes of $v$. Set $\alpha=\sqrt{A_1/A_0}$ and $T=v^{5/4}/(2A^{3/8})$. For

$$
\alpha v<t\le T,\qquad \gcd(t,2A_1v)=1,\qquad t\nmid R/v
$$

take $p=A_0t^2,\ q=A_1v^2,\ r=A_0tR/v$. These are admissible since $r^2/p=A_0(R/v)^2$, $r/p=R/(vt)$ and $4A_0^{3/2}vt^4\le v^6/4\le R$. They give $Y(\alpha^2v^2/t^2)$.

In any subinterval of length $h\ge\sqrt v$, inclusion-exclusion counts $h\varphi(m)/m+O(\tau(m))$ integers coprime to $m=2A_1v$. As $m/\varphi(m)\le\tau(m)$ this leaves at least $h v^{-o(1)}$. If $v\le R^{1/14}$, a divisor $t\mid R/v$ would give the larger divisor $vt\le v^{9/4}<R^{1/6}$, impossible. Otherwise at most $\tau(R)=v^{o(1)}$ choices are lost.

For $y\in[0,1]$ put $x=\min(T/2,\alpha v/\sqrt y)$, interpreting division by zero as infinity. Choose an admissible $t$ in $(x,x+\sqrt v]$. If the second expression gives $x$, the parameter error is at most $2\sqrt v/x$. Otherwise both parameters are $O_A(v^2/T^2)$. Lipschitz continuity proves the Hausdorff estimate. For $[c,d]\subset J$ with $0<c<d<1$, the interval $(\alpha v/\sqrt d,\alpha v/\sqrt c]$ has length comparable to $v$, proving the count.

The number of nontrivial components is $b_N=\lceil\tau(AR^2)/2\rceil$ by the [square classification](../../Paper/Odd-Congruent-Tilings/square-space.md). For any $\eta>0$, $b_N\ll_{A,\eta} v^\eta$. If $R<v^{42}$ this is the divisor bound. Otherwise every prime $\ell\mid R/v$ satisfies $\ell>R^{1/6}/v\ge R^{1/7}$ by maximality of $v$. At most six prime factors with multiplicity remain in $R/v$, so $\tau(AR^2)\le\tau(A)\tau(v^2)3^6$. Thus $b_N\to\infty$ forces $I_N^{45}\to\mathcal K$, even without convergence of the nonisolated shapes.

## The same moving limit and different isolated limits

For $N=2R^2$ and odd $R$ the moving shapes are precisely the arcs $T(R^2/d^2,z)$ with $d\mid R^2$ in the [normalized coordinates](Joint-Approximation.md). If $R=P$ runs through odd primes or if $R=uV$ with $u$ an increasing odd prime and $128u^6<V<256u^6$ prime, every ratio except one escapes to zero or infinity. Both moving sets therefore tend to the arc $T(1,[0,1])$ together with $\sigma$.

For the first sequence use the [minimum square count](Forty-Five-Degrees.md). In height-one units the base sum is a reduced rational $p/q>1$, the square side $r$ is integral and $r\ge p$. Then $P^2=qr^2/p$, so $q\mid P^2$ and $q<p\le P^2/q$, forcing $q=1$. Thus $p$ is a square. Every isolated limit belongs to the countable closed set $\{\sigma\}\cup\{Y(1/t^2):t\ge2,\ t\in\mathbb Z\}$. Conversely each fixed odd $t\ge3$ occurs eventually by the construction.

For the second sequence approximate any $y\in[1/u,1]$ by choosing the first odd $t>u/\sqrt y$ not divisible by $u$. Then $t\le u/\sqrt y+4\le2u^{3/2}$ for large $u$, $4t^4<V$ and $t\nmid V$. The construction with $A=1$ gives parameter error at most $8/u$. For smaller $y$ use the point approximating $1/u$. Consequently $I_N^{45}$ approaches the entire arc at distance $O(N^{-1/14})$. The two sequences have respectively two and five nontrivial components.

## An upper estimate at every order

Complete pairing excludes odd orders. Put $M=N/2$, $h=p$ for odd $p$ and $h=2p$ for even $p$, $e=\operatorname{dist}(2r,h\mathbb Z)$. The [diagonal sum over unit cells](Forty-Five-Degrees.md) gives $M\ge pe^2/12$. The following counting argument yields $\# I_N^{45}\le N^{1/6+o(1)}$.

For each $q\mid M$ write $M/q=BH^2$ with $B$ squarefree. Then $p=Bt^2,\ r=BHt$ with $H\ge t$. Set $\delta=2p/h$ and take $k$ nearest to $\delta H/t$. For $j=kt-\delta H$ we have $e=2Bt|j|/\delta$. Since $\gcd(t,\delta)=1$, the equality $j=0$ would imply $t\mid H$, contradicting isolation. The seam estimate gives

$$
1\le |j|\le\frac{\sqrt{12M}}{B^{3/2}t^2}.
$$

Count $t\le M^{1/6}$ directly. Every larger $t$ divides one of the $O(M^{1/6})$ positive integers $\delta H+j$ with $0<|j|\le\sqrt{12} M^{1/6}$. They are at most $6\sqrt M$. The divisor bound, first for these integers and then for the choices of $q$, proves the estimate.
