# Trapezoid dimensions at twice an odd prime or its square

Use height one, bases $a<b$, $d=b-a$, $W=a+b$, sloping length $L=\sqrt{1+d^2}$ and square side $S$. At count $2M$ we have $S^2=MW$. For $M=P^h$, $P$ an odd prime and $h=1,2$, the dimension restriction is

$$
S\in\{1\}\cup\{jP:1\le j\le P^{h-1}\}.
$$

Thus $W\in\{1/P,P\}$ for $h=1$ and $W\in\{P^{-2},1^2,2^2,\ldots,P^2\}$ for $h=2$. These are necessary conditions. [Twice a prime](Twice-a-Prime.md) uses the first one.

**Geometric inputs to this reduction.** The first and third results are proved in [Two square-tiling criteria](Two-Trapezoid-Lemmas.md), and the second in [Arithmetic at 45 degrees](Forty-Five-Degrees.md). The direction indices used in the third proof are constructed below without any pairing assumptions.

* At $60^\circ$ a square tiling has a half-turn pairing into $W\times1$ rectangles.
* At $45^\circ$ the [pairing theorem](Forty-Five-Degrees.md) gives axial $W\times1$ bars or L pieces with unit-width arms of length $(W+1)/2$.
* In the balanced case with rational $W,L$ but irrational $d$, the two divisibilities $S,S/W\in\mathbb Z$ hold.

Only the consequences stated here are required. No assertion about the arrangement of an arbitrary balanced tiling is needed.

## The side of a balanced tiling

Call a tiling balanced if every vertex has equally many acute and obtuse angles, ignoring straight passages. Otherwise some vertex has an excess of $j$ obtuse angles, $1\le j\le3$, and $j$ times the acute angle $\alpha$ is a multiple of a right angle. Three $150^\circ$ angles do not fit. This leaves only $45^\circ$ or $60^\circ$.

In a balanced tiling every corner has one right angle and wall junctions have two right angles or one acute and one obtuse. Scoring acute, obtuse, right by $1,-1,0$ shows that each wall has equal numbers of long and short bases, giving

$$
S=mW+j+kL,\qquad m,j,k\in\mathbb Z_{\ge0}.
$$

We first prove the useful additive restriction

$$
S\in H=\mathbb Z+\{rL+sd:r,s\in\mathbb Z,\ rd+sL\in\mathbb Z\}.
$$

At each vertex sweep counterclockwise and increase a local ray index by one across an acute angle, decrease it by one across an obtuse angle and leave it unchanged across all other sectors. Balance makes the indices consistent locally. On a small edge take the difference of its two endpoint indices. Around each tile these differences sum to zero since each tile has one angle of each nonright kind. Tile boundaries generate the cycle space, so constants at the vertices can be chosen to make the two indices agree on each edge, with the frame at zero. Whole edges have constant indices. Ordinary edges of each tile share an index and its slope differs by one.

Rotate each directed edge of index $k$ by $-k\alpha$. Acute angles become zero, obtuse angles become straight, and all new directions are axial. In $C=\mathbb R/H$ let $f_0$ be the quotient map and prescribe

$$
f_1(1)=0,\qquad f_1(d)=[L],\qquad f_1(L)=[d].
$$

The definition of $H$ makes these additive prescriptions consistent. Extend to all needed lengths one generator at a time. If a least positive multiple of the next generator lies in the old group, take a corresponding root in the divisible group $C$. Otherwise assign zero. Read lengths by $f_{k\bmod 2}$ along the new directions. Each face closes in $C^2$ since the perpendicular leg reads zero and the difference of the base readings is the special edge reading with the other parity. Thus vertex coordinates exist in $C^2$.

Assign zero to horizontal directions and one to vertical directions, irrespective of sign. Around each oriented face record outgoing minus incoming value at each new vertex position. Only the two right corners contribute, with opposite signs at coincident positions since the leg reads zero. Internal seam contributions cancel. The frame would contribute alternating unit signs at four distinct positions if $[S]\ne0$, impossible. This proves the restriction.

Write $S=n+q$, $q=rL+sd$, $z_0=rd+sL\in\mathbb Z$, with integer $n,r,s$. Then

$$
Q=q^2=z_0^2+r^2-s^2\in\mathbb Z.
$$

In particular rational $S$ is integral. Suppose $S$ is irrational. Then $Q$ is a nonsquare positive integer, $r\ne\pm s$, and $L,d,W\in\mathbb Q(q)$. Write $[q]L$ for the coefficient of $q$ and a prime for conjugation. Comparing coefficients in the wall equation gives $1=2mn/M+k[q]L$. Since $M$ is odd, each wall has a sloping edge and $[q]L\ne0$. Each wall also has a base, since otherwise all its edges would be perpendicular legs by induction from a corner. At least one wall has a perpendicular leg.

## Two monochromatic strings and a conjugate

Color first the sloping legs black and all else white, then repeat with perpendicular legs black. Each coloring has a mixed wall. Split straight seams at simultaneous whole-edge endings. Count a mismatch at each end with unlike colors, and a change wherever the string on one side changes color inside a seam. At a two-right or acute-obtuse junction, a change on the straight string forces a mismatch on the inward ray. This follows because the two angles have the same color-switch behavior between their own arms. Different changes give different mismatches, and a wall change supplies an extra mismatch. Along each segment the match status flips exactly at changes. A strict excess of mismatches therefore forces a segment with two mismatched ends and no changes. Its two strings are purely opposite in color.

The first coloring gives

$$
tL=(cW+\delta d)/2+j_0,\qquad t\ge1,\quad c,j_0\ge0,\quad |\delta|\le2 .
$$

Only the endpoint angles can survive the base score, giving the bound on $\delta$. Since $W'=(n-q)^2/M>0$ and $|L'|>|d'|$, negative $L'$ would put the conjugated left side below $-|d'|$ and the right side at least there. Hence $L'>0$. The wall equation gives $S'>0$, so $n>|q|$. Also $LL'=(z_0^2+r^2)/(s^2-r^2)>0$, hence $|s|>|r|$.

Put $x=|s|-|r|,\ y=|s|+|r|,\ z=|z_0|$ and $\widetilde d=\operatorname{sgn}(s)d$. Solving gives

$$
Q=z^2-xy,\quad \widetilde d=Fq+Bz,\quad L=Fz+Bq,\quad
F=\frac{x+y}{2xy},\quad B=-\frac r{xy}.
$$

Here $B\ne0$, so $x<y$. If $B<0$ take the first coloring's pure seam. If $B>0$ take the second. The side opposite the pure leg string contains bases, since $L$ is irrational. Write their total as $(cW-e\widetilde d)/2$, where $|e|\le2$ and $e\equiv c\bmod2$. Comparing coefficients gives

$$
eF=2nc/M+2t|B|.
$$

Here $t$ counts sloping legs on the pure side if $B<0$, on the other side otherwise. Thus $e>0$, $u=c/e\ge1$ and $v=2t/e\ge0$ are integers, and $F=2nu/M+v|B|$. If $v=0$ then $B>0$ and the pure perpendicular legs face bases only. In that case $\widetilde d=uW-w$ for a positive integer $w$.

## The prime-power contradiction

If $v\ge1$,

$$
4nu=M\left(\frac{1-v}{x}+\frac{1+v}{y}\right)\le 2M/y.
$$

Multiplying by $\operatorname{lcm}(x,y)$ gives $M\mid nu\operatorname{lcm}(x,y)$ because $M$ is odd. As $M$ is a prime power this forces $M\mid nux$ or $M\mid nuy$, contradicting $0<nux<nuy\le M/2$.

For $v=0$ the positive integers $4nux-M=Mx/y$ and $4nuy-M=My/x$ have product $M^2$. Hence $y=P^\ell x$ with $1\le\ell\le h$. The equality $4nux=P^{h-\ell}(P^\ell+1)$ requires $\ell$ odd, hence $\ell=1$. We obtain

$$
Q=z^2-Px^2,\qquad 4nux=P^{h-1}(P+1),\qquad
\frac{(P-1)z+(P+1)q}{2Px}=u\frac{(n+q)^2}{P^h}-w .
$$

Comparing rational parts and eliminating $u$ gives

$$
(n+z)^2=P\big((P+1)x^2-(n-z)^2+4nxw\big).
$$

Thus $P\mid n+z$ and the parenthesis is also divisible by $P$. If either $n$ or $x$ were divisible by $P$ then so would the other, against the middle equation above. Consequently $u=P^{h-1}u_0$ and $4nu_0x=P+1$. The rational part gives $(P-1)z=2x(u_0(n^2+Q)-Pw)$. Reducing modulo $2x$ gives $x\mid z$, hence $x^2\mid Q$ and $x\le\sqrt Q<n$. It follows that

$$
2n+x^2<3nx\le3(P+1)/4\le P,\qquad
z^2=Q+Px^2<n^2+Px^2<(P-n)^2.
$$

This contradicts $P\mid n+z$ and proves that $S$ is integral.

## The integer case and the two special angles

For balanced tilings write $S=n$. A wall containing bases has $n=mW+j+kL$ with $m\ge1$. Thus $n\ge W=n^2/M$, so $n\le M$. Suppose $P\nmid n$ and $n>1$. If $k=0$ then $M\mid m$ and $n\ge n^2$, impossible. Thus $L$ is rational. For irrational $d$ the stated divisibility input gives $n/W=M/n$ integral, impossible. For rational $d$ write $L=Z/H$ in lowest terms. Then $T=Hd$ is integral and $H^2=(Z-T)(Z+T)$, with the factors having gcd at most two. Let $Q_0=M/\gcd(M,m)>1$ be the reduced denominator of $mW$. The same denominator occurs in $kL$, so $Q_0\mid H$ and $kL\ge Z/Q_0$. As $m\ge M/Q_0$,

$$
Z/Q_0\le n-n^2/Q_0\le Q_0/4.
$$

But $Q_0$ is an odd prime power, so $Q_0^2$ divides one of $Z-T,Z+T$. Then $2Z>Z+T\ge Q_0^2$, a contradiction.

At $60^\circ$ the pairing input and rectangle test give $S,S/W$ integral, hence $S\mid M$. At $45^\circ$ integrate $\exp(2\pi i(x+y))$ over the bars and L pieces. Each integral vanishes by a unit width, subtracting the elbow square once for the L. The square integral vanishes, so $S=n$ is integral. If $n>M$, bars of length $W=n^2/M$ do not fit and the $M$ L pieces leave both an uncovered height among horizontal arms and an uncovered width among vertical arms. Their intersection is impossible. Thus $n\le M$.

Choose a generic line across at least one full long arm or bar, counted as length $(W+1)/2$ or $W$ respectively. Other intersections contribute length one. Hence $2n=(2m+\beta)n^2/M+\beta+2j$ with $2m+\beta>0$. If $P\nmid n$ then $M\mid 2m+\beta$, giving $2n\ge n^2+\beta+2j$. For $n>1$ equality forces $n=2,\beta=j=0,2m=M$, contrary to oddness. This finishes the reduction.
