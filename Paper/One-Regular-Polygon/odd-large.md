# Odd orders from eleven onward, without parity

[Odd orders](odd-orders.md) · [Previous. Pentagonal tiles](odd-pentagon-tiles.md) · [Next. Two right angles](odd-right-angles.md)

## 5. The proof of Theorem 2

Return directly to the [angular restriction](odd-orders.md) and drop the parity hypothesis. For odd $n\ge11$, only one quadrilateral order and eleven triangle orders remain. We are free to choose a new length unit. Let $L$ be the side of the regular polygon.

### 5.1. A short inward edge at the regular 13-gon

The sole quadrilateral order occurs at $n=13$. In units of $\pi/26$ its cyclic angles are

$$
 A,R,B,D=6,13,10,23.
$$

Assume the tiles are congruent. Write $E_0,E_1,E_2,E_3$ for $DA,AR,RB,BD$ and $\ell_j$ for their lengths. Orient $E_1$ to the right and $E_2$ upward. Closure gives

$$
 \ell_1=\ell_0\cos A+\ell_3\sin B,\qquad
 \ell_2=\ell_0\sin A+\ell_3\cos B .
$$

Thus $\ell_1>\ell_2>\ell_0/2$, since $\pi/6<A<\pi/4<B<\pi/2$. When $\ell_0=\ell_3$ we also have $\ell_2>\ell_0$. Indeed $x=3\pi/26$ satisfies $9/25<x<1/2$ and

$$
 \sin A+\cos B=\sin(2x)+\sin x>3x-\tfrac32x^3>1,
$$

using monotonicity of the cubic on that interval.

A frame corner can contain only one $R$. The only half turns are $R+R$ and $A+2B$. The polygon angle is 22, so it cannot lie on the frame, nor can $D$ occur at any half turn. Only $E_1,E_2$ appear on the frame. The first whole edge from a frame corner ends at an $A+2B$ point.

**Claim.** The two boundary angles there are $A,B$ and $\ell_2=\ell_0$.

On a common ray from the junction, if one edge is shorter than the other, its far angle must fit into a half turn. In particular two edges with far ends $D$ must have equal length.

* If the boundary angles are both $B$, the middle angle is $A$. Two inward edges of type $E_3$ meet $E_0,E_1$ of the middle tile. The first match forces $\ell_0=\ell_3$. In the second, $\ell_1>\ell_2>\ell_3$ puts $D$ inside a longer side, impossible.
* Otherwise the boundary angles are $A,B$ and the middle angle is $B$. The inward edges $E_0,E_3$ meet $E_2,E_3$ of the middle tile. Matching $E_0$ to $E_3$ forces $\ell_0=\ell_3$ and again the other match is impossible. Matching $E_0$ to $E_2$ requires $\ell_2\le\ell_0$. If the inequality is strict, the $R$ endpoint of $E_2$ must be supplemented by another $R$. The new side along the remainder of $E_0$ has length $\ell_1$ or $\ell_2$, each greater than $\ell_0-\ell_2$. This again makes $D$ terminate inside an edge.

This proves the claim. Consequently the $A$ ends of $E_1$ and $B$ ends of $E_2$ on each frame side are paired. Using $A+B=\pi-B$ and the two closure equations, normalize to

$$
 \ell_0=\ell_2=\cos B,\qquad \ell_3=1-\sin A,\qquad
 \ell_1=\sin B-\cos B.
$$

Both frame dimensions $W,H$ are positive integral multiples of $\sin B$. Cutting along $AB$ gives twice the tile area

$$
 2\Delta=\ell_1\ell_2+\ell_0\ell_3\sin D
         =\cos B(\sin B-\cos B\sin A).
$$

In the last equality we used $\sin D=\cos B$, since $D=23\pi/26$ and $B=10\pi/26$.

The polygon side $L$ is an integer combination of tile lengths. Sum directed lengths on the line direction of one polygon edge, with opposite orientations carrying opposite signs. All internal subsegments cancel, opposite frame sides cancel, and the regular polygon has no second parallel side. Thus $L$ lies in the real subfield of $\mathbb Q(\zeta_{52})$. Under $\zeta_{52}\mapsto-\zeta_{52}$, $\cos B$ is fixed, while $\sin A,\sin B,\cot(\pi/13)$ change sign. In

$$
 WH=N\Delta+\frac{13}4\cot(\pi/13)L^2
$$

the left side therefore remains positive and the right becomes strictly negative. This contradiction uses congruence in the short-edge argument.

### 5.2. Eleven triangles, one linear test

For similar triangles of commensurable scales choose the unit so that their circumdiameters are positive integers $\lambda_j$. The reference triangle of circumdiameter one has sides $a,b,c$ equal to the sines of its angles, and area $abc/2$. Set

$$
 S=\sum_j\lambda_j^2,\qquad
 s=\sin(\pi/n),\qquad u=\cos(\pi/n),\qquad
 P=(a^2,ab,b^2,ac,bc,c^2).
$$

The directed length sum just used gives $L$ as an integer combination of $a,b,c$. Of each parallel pair of frame sides, one is free of whole polygon edges. Thus $W,H$ are also integer combinations of $a,b,c$. The area equation is

$$
 sWH=\frac S2 sabc+\frac n4 uL^2 . \tag{6}
$$

Seek a rational-linear functional $f$ on $\mathbb Q(\zeta_d)$ such that

$$
 f(sP)=0,\qquad f(sabc)=v,\qquad f(uP)=q.
$$

For each order below the angle indices are in units of a full turn divided by $d$. The symbol $*$ denotes $v=0$ and $q=(1,0,1,0,0,2)$.

| $n$ | $d$ | Angle indices | $v$ | $q$ | Rank |
|---:|---:|---|---:|---|---:|
| 11 | 44 | $(2,7,13)$ | 1 | $(0,0,0,0,0,2)$ | 9 |
| 11 | 88 | $(7,11,26)$ | 0 | $*$ | 10 |
| 13 | 52 | $(1,10,15)$ | 0 | $*$ | 12 |
| 13 | 52 | $(3,10,13)$ | 0 | $*$ | 8 |
| 15 | 60 | $(1,12,17)$ | 7 | $(7,0,66,-18,0,87)$ | 8 |
| 15 | 60 | $(3,7,20)$ | 0 | $(-1,2,8,0,0,9)$ | 8 |
| 15 | 60 | $(3,10,17)$ | 1 | $(1,0,21,4,0,24)$ | 8 |
| 15 | 120 | $(3,17,40)$ | 0 | $*$ | 11 |
| 21 | 84 | $(7,12,23)$ | 0 | $*$ | 11 |
| 25 | 100 | $(5,18,27)$ | 0 | $*$ | 12 |
| 35 | 140 | $(5,28,37)$ | 0 | $*$ | 12 |

To check existence, write the thirteen numbers $sP,sabc,uP$ as columns in the power basis. The indicated rank is unchanged when the row $(0,0,0,0,0,0,v,q)$ is appended. Thus the desired row is a linear combination of the coordinate rows. [areas.py](../../Code/Regular-Polygon/areas.py) checks this by replacing each cosine by $(X^r+X^{-r})/2$, using complementary angles for the sines and reducing first by $X^d=1$ and then by $\Phi_d(X)$. The ranks are over the rationals.

For $L=xa+yb+zc$ the value $f(uL^2)$ is the quadratic form whose symmetric matrix has entries $q$ in positions $aa,ab,bb,ac,bc,cc$ in that order. Except for the first row and $(3,7,20)$ it is positive definite, as its three leading principal minors show. In the first row the value is $2z^2$ and $v>0$.

For $(3,7,20)$ all directions lie in $\mu_{60}$. Use even and odd direction indices as the two classes, with opposite signs for residues differing by two modulo four, as in [§2](odd-lengths.md). The sides $a,b$ meet at $120^\circ$, so their counterclockwise direction indices differ by ten. They occupy the same class with opposite signs, and $c$ is in the other class. The regular 15-gon's indices advance by four, so all its sides have one class and sign. The signed sum in that class gives $15L$ as an integral combination of $a-b,c$. Thus we can use rational $x,y,z$ with $y=-x$. The quadratic form reduces to $3x^2+9z^2>0$.

In every case applying $f$ to (6) gives zero on the left and a strictly positive value on the right. This excludes triangles without a parity assumption, including at $n=13$. The angular table excludes every other shape except the quadrilateral of §5.1. Together these results prove Theorem 2.

**Result entries.** [T250165](../../Results/Topics/G0095.md#t250165), [D250086](../../Results/Topics/G0095.md#d250086), [T250162](../../Results/Topics/G0095.md#t250162).
