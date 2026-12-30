# Width divisibility and two examples at the exceptional ratios

[Wall pairing](triangle-pairing.md) · [Main theorem](triangle-case.md)

Keep the quadrilateral $RABC$ from the [pairing argument](triangle-pairing.md#1-geometry-and-notation), with side lengths

$$
 RA=s,\quad AB=d=t-s,\quad BC=e=t+s,\quad CR=q=\sqrt3\,t,\qquad 0<s<t .
$$

In this supplement a rectangle is tiled by $N>0$ congruent copies of this quadrilateral and any number of equilateral triangles of sides $h_i$. There are no further pieces. Two features of this problem already appear without assuming $N$ odd. Commensurability constrains the frame, and both exceptional ratios in the pairing lemma admit examples defeating its conclusion.

## 1. A width divisible by the length of the side $CR$

**Proposition.** Suppose $s,q$ and all $h_i$ are rational in a common unit. After interchanging the frame dimensions if necessary, we have

$$
 W=kq,\qquad H=H_0+bt,\qquad 2kH_0=Ns,
 \qquad k,b\in\mathbb Z_{>0},\quad H_0\in\mathbb Q .
 \tag{1}
$$

If all the given rational lengths are integers in this unit, $H_0$ is integral. In particular odd $N$ forces $s$ even.

**Proof.** The directions are on the thirty-degree grid relative to the frame. Color the directions $0,120,240$ positive horizontal and their reverses negative horizontal. Color $90,210,330$ positive vertical and their reverses negative vertical. These names refer to classes of directions. On each tile $s,d,e$ belong to one class, with $d,e$ having opposite signs, and $q$ to the other.

Since $t=q/\sqrt3$ is irrational, we may choose a rational-linear function $F$ on the span of all lengths, including subdivisions, with $F(1)=0$ and $F(t)=1$. For a directed step of length $\ell$ assign the vector $(\pm F(\ell),0)$ in the horizontal class and $(0,\pm F(\ell))$ in the vertical class. On whole sides the only nonzero steps are $d,e$, which cancel on each tile. All piece boundaries close, all straight subdivisions are collinear in the new plane and every piece has zero area. Thus [additivity of signed area](triangle-case.md#3-subdivisions-in-area-arguments) gives $F(W)F(H)=0$.

Every wall is a chain of whole sides. Its length is rational plus a nonnegative integral multiple of $t$, and this multiple counts the sides $d,e$ there. We may take $W$ rational, then $H=H_0+bt$. The tile area from its [coordinates](triangle-pairing.md#1-geometry-and-notation) is $sq/2+\sqrt3(t^2-s^2)/4$. Separating the two rational components of the total area gives

$$
 WH_0=Nsq/2,\qquad
 Wbt=\frac{\sqrt3}{4}\left(N(t^2-s^2)+\sum_i h_i^2\right)>0 .
$$

Thus $b>0$ and both vertical walls contain exactly $b$ sides of type $d,e$.

To recover $k$, give a point the color

$$
 \chi(x,y)=x+\sqrt3 y\pmod{q\mathbb Z+\sqrt3\mathbb Q}.
$$

Whole sides in the vertical class have equally colored ends. Indeed the increments per unit length along $90,210,330$ are respectively $\sqrt3,-\sqrt3,0$, and $\sqrt3 t=q$. This includes the rational sides of the triangles.

Traverse the pieces counterclockwise. Count only the sides $d,e$ in the vertical class, recording $+1$ or $-1$ at the color of their ends according to their directed sign. Each tile contributes zero to each color, since $d,e$ share a vertex and have opposite signs.

For an inner straight seam split it wherever the pieces on both sides change simultaneously. Each resulting interval consists of whole sides on each bank. Indeed at an end of a maximal contact along the line, a side continuing past the end would force a further contact on the opposite bank as well. A simultaneous change is possible at a subdivision vertex, while a one-sided change leaves the seam intact. Thus on a vertical-class interval all end colors agree by following either bank. Comparing the coefficients of $t$ in the two expressions for the length shows that the two banks have equal counts of $d,e$. They cancel with opposite signs at that color. This reasoning allows T-junctions along either bank.

The remaining two vertical walls contribute $b$ and $-b$, each at a single color. Since $b>0$ the colors are equal. Comparing the lower corners gives $W\in q\mathbb Z+\sqrt3\mathbb Q$. Rationality gives $W=kq$ for a positive integer $k$. This proves (1). When $q,s,h_i$ are integers the rational component of every side is integral, proving the last assertion. $\square$

## 2. Why the two exceptional ratios are needed

The [pairing lemma](triangle-pairing.md#2-a-pairing-lemma-for-a-wall-using-only-two-side-types) assumes $d\ne s,2s$. For each exception we give a rectangle whose bottom consists of just two sides of type $q$. Its entire closed strip of height $e/2$ above the bottom misses all the equilateral triangles. Here $s$ and $q$ are incommensurable, and each example uses ten quadrilaterals.

Put $s=1$ and take $t=2$ or $3$. Use the notation

$$
 [a,b]=(\sqrt3\,a/2,b/2),\qquad M=[0,0],\quad A=[0,2],\quad O=[0,4t+2] .
$$

The rectangle is $[-\sqrt3\,t,\sqrt3\,t]\times[0,2t+1]$. For each $\epsilon=\pm1$ define

$$
 \begin{array}{lll}
 L_\epsilon=[2\epsilon t,0],& B_\epsilon=[\epsilon d,e],& S_\epsilon=[\epsilon t,3t],\\
 D_\epsilon=[\epsilon d,3t-1],& G_\epsilon=[\epsilon e,3t+1],& U_\epsilon=[\epsilon d,3e],\\
 E_\epsilon=[2\epsilon t,2e],& J_\epsilon=[2\epsilon t,4t],& K_\epsilon=[2\epsilon t,4t+2].
 \end{array}
$$

Each four-letter word below lists the points corresponding to $R,A,B,C$, in that order, with reflections permitted. Put the following pieces on each side of the vertical axis, suppressing their common subscript $\epsilon$.

| Four quadrilaterals | Two triangles |
| --- | --- |
| $MABL,\ SDBL,\ SGEL,\ KJGO$ | $DGU$ of side $2$ and $EJG$ of side $d$ |

This leaves the hexagon $AB_+U_+OU_-B_-$. Put $T=[1,3]$ and use the quadrilateral $TAB_-U_-$.

* For $t=2$, we have $T=B_+$. Complete the dissection by $U_-OU_+T$. There are four triangles, two of each size. Their minimum height above the bottom is $5/2>e/2$.
* For $t=3$, the point $T$ bisects $AB_+$. Insert $TB_+D_+U_-$. Let $V=[0,10]$, the midpoint of $U_-D_+$. Fill the remainder with $U_-OV$, $VOU_+$ and $VU_+D_+$. All seven triangles have side two. Their minimum height is $4>e/2$.

### Verification

The squared norm of $[a,b]$ is $(3a^2+b^2)/4$. For each listed quadrilateral the four side squares and the diagonal squares $RB^2,AC^2$ are

$$
 1,\quad d^2,\quad e^2,\quad 3t^2,\quad t^2-t+1,\quad 3t^2+1 .
$$

These six distances identify the model up to isometry. The same norm formula gives the stated equilateral side lengths. On each outer part the triples $D,S,G$ and $G,U,O$ are collinear in the indicated order, as are $B,D,U$ and $L,E,J,K$ vertically. Subdividing there leaves just the rectangular boundary and the central hexagon. The first central dissection cuts along $B_+U_-$. The second uses $TU_-$ and $D_+U_-$ to give two quadrilaterals, then $VO,VU_+$ to divide the remaining region.

Equivalently one can orient every piece counterclockwise, add the clockwise frame and split every side at all listed points lying on it. To check with integer coordinates, a point lies on $XY$ precisely when its difference from $X$ has zero determinant with $Y-X$ and both its distances to $X,Y$ are at most $|XY|$. Sort these points by squared distance from $X$. The directed subsegments occur once each way, giving 34 opposite pairs for $t=2$ and 39 for $t=3$. The sum of winding numbers is consequently one inside the frame away from all sides. This verifies coverage and disjoint interiors. The examples concern the several-triangle version of the pairing lemma.
