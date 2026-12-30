# 5. Five explicit tilings

[Theorems and contents](README.md) · [The exceptional angles](04-right-triangles.md)

All five examples use the same operation on a directed segment. We give the coordinates of the resulting regions, including the pieces needed to turn them into rectangles. The notation is that of §4, with $s=\sin\alpha$, $\ell=\cos\alpha$, $t=\ell/s$ and $z=s+\mathrm i\ell$.

## 5.1. Two paths of binomial lengths

Start with the directed unit segment $OT$ from $0$ to $1$. On each current segment $XY$ insert the point

$$
 J=X+sz(Y-X).
$$

Then $1-sz=-\mathrm i\ell z$, so the ordered triangle $(J,X,Y)$ is a direct copy of $(0,1,\mathrm i t)$, with short leg vector $-sz(Y-X)$. After replacing all the segments by the corresponding two legs, merge consecutive segments pointing in the same direction.

After $n$ steps the path $C_n$ consists of the $n+1$ vectors

$$
 \binom nj(sz)^{n-j}(-\mathrm i\ell z)^j,\qquad 0\le j\le n . \tag{25}
$$

Indeed, the second part of one old vector and the first part of the next have the same direction. Adding them gives Pascal's recurrence, including the two unpaired end terms. The successive directions are $n\beta-j\cdot90^\circ$. The steps have used $1,2,\ldots,n$ triangles.

Take a second path $C_k$ and reflect both the path and its triangles across $OT$. At every step the old segment vectors sum to one. Before any rotation of the figure this gives

$$
 U(1)=-nsz,\qquad V(1)=-ks\bar z,\qquad
 \Delta=(n^2-k^2)s^2. \tag{26}
$$

Rotating the figure leaves $\Delta$ unchanged. To verify that the triangles really tile the region, orient all their boundaries counterclockwise. For the direct triangles of one step their sum is the old path minus the new path. Reflection reverses the sign. The sum for all the triangles is therefore $\overline{C_k}-C_n$. If the two paths bound a simple polygon after any common initial segment is cancelled, its winding number at every point off the edges equals the number of triangles covering that point. This number is nonnegative everywhere and positive somewhere. It must be one in the interior and zero outside. Taking closures proves the tiling, without any disjointness assumption about intermediate steps.

For each row of the table rotate both paths by the indicated unit multiplier. The initial directions differ by $(n+k)\beta$. The direct path turns right at each step and the reflected path turns left.

| $\alpha$ | $(n,k)$ | Multiplier | Direct path | Reflected path | Triangles |
|---|---|---|---|---|---:|
| $30^\circ$ | $(1,2)$ | $\mathrm i\bar z$ | ↑ → | ↓ → ↑ | 4 |
| $22.5^\circ$ | $(3,1)$ | $-\bar z^3$ | ← ↑ → ↓ | ↓ → | 7 |
| $18^\circ$ | $(2,3)$ | $\mathrm i\bar z^2$ | ↑ → ↓ | ↑ ← ↓ → | 9 |
| $36^\circ$ | $(3,2)$ | $-\bar z^3$ | ← ↑ → ↓ | ↓ → ↑ | 9 |
| $270^\circ/7$ | $(3,4)$ | $-\bar z^3$ | ← ↑ → ↓ | ← ↓ → ↑ ← | 16 |

The first row already bounds a rectangle. Its width is $\ell=2s\ell$, and its height is $s+s^2=\ell^2$. Thus four triangles suffice for $\alpha=30^\circ$, with $\Delta=-3s^2$.

![The five tilings in physical coordinates. The first four contain only triangles. The last has two rectangular fillers.](exceptional-tilings.svg)

*Figure 3.* Blue and gold distinguish the direct and reflected triangles from the paths. Pale triangles are added in half-turn pairs. Hatching marks the only two rectangular fillers.

## 5.2. Completing three concave regions with triangles

For the next three rows we use auxiliary coordinates $(X,Y)$ which divide horizontal distances by an extra factor $t$. All the aspect ratios in this subsection are in these coordinates until we restore the physical dimensions. Put

$$
 g=t^{-2},\qquad b=\cos(2\alpha)=\frac{1-g}{1+g}.
$$

With the reentrant corner as origin, the region of the two paths is

$$
 [-D,A]\times[-G,H]\quad\text{with the part }X<0,\ Y<0\text{ removed},
 \qquad A+D=1.
$$

**Angles $22.5^\circ$ and $36^\circ$.** The direct path goes left, up, right, down by $s^3,3s^2\ell,3s\ell^2,\ell^3$, respectively. From $O$ the other path descends by $s$ or $s^2$, respectively, and goes right to the vertical line of the endpoint. In the $36^\circ$ case it then goes up. In each case its initial descent is $s\sin4\alpha$. Set $B=3s^2\ell$, $X=x/(tB)$ and $Y=y/B$. The total width before this change is $3s\ell^2=tB$, and

$$
 D=\frac{s^3}{tB}=\frac g3,\qquad
 H=1,\qquad
 G=\frac{s\sin4\alpha}{B}=\frac{4b}{3}.
$$

**Angle $18^\circ$.** The direct path goes up $s^2$, right $2s\ell$ and down $\ell^2$. The other path goes up $s^3$, left $3s^2\ell$, down $3s\ell^2$ and right $\ell^3$. Cancel their common initial interval to obtain the reentrant corner $(0,s^3)$. Put $B=s\ell^2$, $X=x/(tB)$ and $Y=(s^3-y)/B$. The reversal of the vertical coordinate will be undone when returning to the actual tiling. The total width is $\ell^3=tB$. Since $s=(\sqrt5-1)/4$ and $5g^2-10g+1=0$,

$$
 D=\frac{3s^2\ell}{tB}=3g,\qquad H=3,\qquad
 G=\frac{s^2-s^3}{B}=\frac{s}{1+s}=\frac{1-5g}{2}.
$$

These descriptions verify simplicity in all three cases. We now put each region in a larger rectangle $[-u,w]\times[-v,h]$. Its complement, up to shared boundaries, consists of five rectangles in the following order.

| Region | Horizontal interval | Vertical interval | Width divided by height |
|---|---|---|---|
| 1 | $[-u,0]$ | $[-v,0]$ | $u/v$ |
| 2 | $[0,w]$ | $[-v,-G]$ | $w/(v-G)$ |
| 3 | $[A,w]$ | $[-G,h]$ | $(w-A)/(h+G)$ |
| 4 | $[-u,-D]$ | $[0,h]$ | $(u-D)/h$ |
| 5 | $[-D,A]$ | $[H,h]$ | $1/(h-H)$ |

One can check the partition in the four horizontal bands separated by $Y=-G,0,H$. Choose the outer dimensions as follows.

| $\alpha$ | $u$ | $v$ | $w$ | $h$ | Five aspect ratios |
|---|---|---|---|---|---|
| $22.5^\circ,\ 36^\circ$ | $11g/6$ | $11/6$ | $11/3-2G$ | $3/2$ | $g,2,2g,g,2$ |
| $18^\circ$ | $5+3g$ | $u/g$ | $(3+5g)/2$ | $10$ | $g,g/3,g,1/2,1/7$ |

In both rows $u>D$, $w>A$, $v>G$ and $h>H$. In the first row the identity $w-A=2g(h+G)$ follows from $G=4(1-g)/(3+3g)$. In the second row $3w=u-gG$ and $w-A=g(h+G)$ follow on reducing with $5g^2-10g+1=0$.

Partition each rectangle into equal subrectangles of aspect ratio $1$ or $g$. For a ratio $j$ times the desired one, divide the width into $j$ equal parts. For $1/j$ times the desired ratio, divide the height instead. Restoring the original coordinates changes the two resulting ratios to $t$ and $1/t$. A diagonal of each such rectangle gives two copies of the required triangle related by a half-turn. Their short leg vectors sum to zero in the same handedness class. These additions preserve both vector sums in (26).

| $\alpha$ | Triangles between the paths | Triangles added in pairs | Total | $\Delta$ |
|---|---:|---|---:|---|
| $22.5^\circ$ | 7 | $2(1+2+2+1+2)$ | 23 | $8s^2$ |
| $36^\circ$ | 9 | $2(1+2+2+1+2)$ | 25 | $5s^2$ |
| $18^\circ$ | 9 | $2(1+3+1+2+7)$ | 37 | $-5s^2$ |

These are upper bounds on the counts required for imbalance.

## 5.3. Two rectangular fillers for the extra angle

For $\alpha=270^\circ/7$ we have $\beta=360^\circ/7$. In the rotation of the last row put

$$
 p=3s\ell^2-s^3=s(3-4s^2)>0,\qquad
 q=3s^2\ell-\ell^3=\ell(4s^2-1)>0 .
$$

The endpoints agree at $(p,q)$. The complete vertex lists from (25) are

$$
 \begin{aligned}
 (0,0)&\longrightarrow(-s^3,0)\longrightarrow(-s^3,3s^2\ell)
 \longrightarrow(p,3s^2\ell)\longrightarrow(p,q),\\
 (0,0)&\longrightarrow(-s^4,0)\longrightarrow(-s^4,-4s^3\ell)\\
 &\longrightarrow(p+\ell^4,-4s^3\ell)
 \longrightarrow(p+\ell^4,q)\longrightarrow(p,q).
 \end{aligned}
$$

Here $p+\ell^4=6s^2\ell^2-s^4$ and $q=4s\ell^3-4s^3\ell$ by equality of the endpoints. Cancelling the common initial interval leaves a simple boundary in the frame $[-s^3,p+\ell^4]\times[-4s^3\ell,3s^2\ell]$. The only missing parts are the lower left and upper right rectangles

$$
 [-s^3,-s^4]\times[-4s^3\ell,0],\qquad
 [p,p+\ell^4]\times[q,3s^2\ell].
$$

Adding them gives $6+10=16$ triangles and two frame-parallel fillers, with $\Delta=-7s^2$. By §4.3 no triangle-only tiling at this angle can give an imbalance. Together with §4.2 and the preceding four constructions, this proves Theorem E.

## 5.4. The smallest examples without fillers

Among all scalene right triangles, four is the minimum number giving unequal tables in a pure tiling of a rectangle. At four the smaller angle must be $30^\circ$.

Indeed, by §§4.1–4.2 an imbalance requires a vertex with an excess of the larger acute angle. For at most four triangles a full turn of true corners would require four right angles. The only possible excess in the table of §4.2 is therefore three angles $\beta=60^\circ$ filling a half-turn. This already excludes one and two tiles.

With three triangles that half-turn cannot occur at an interior T-junction, which would require a fourth tile to supply the straight angle. It occurs on a side of the rectangle. The total of the triangle angles is $3\pi$, of which the frame corners account for $2\pi$ and this half-turn accounts for the rest. Hence the three triangles form a fan from that point to the two endpoints of the opposite side. The middle triangle has acute angles at both of those endpoints, so its angle at the fan vertex would have to be right, a contradiction. The four-tile construction of §5.1 attains the bound.

For the isosceles right triangle the correspondence of the two equal legs must be fixed for each tile. The three-tile example in [§1](01-directions.md) gives an imbalance. Two triangles can only split a square along its diagonal. In the same handedness class they form a half-turn pair. In opposite classes each table has just the diagonal contribution from one of two equal scales. Thus three is sharp in this case.

[Theorems and contents](README.md)
