# Two symmetric fillers in a square and in a rectangle

**You Wu**

[Positive winding](contact-winding.md) · [Two interior holes](touching.md) · [Main statements](README.md)

A rectangular frame contains two centrally symmetric convex fillers $P,Q$ and a nonempty family of similar convex targets. The linear scales of the targets relative to a common model are positive integers with odd sum. All pieces are compact with nonempty interior. They form a finite tiling, allowing reflections, T-junctions, contact between the fillers and contact with the frame. Write $W\ge H$ for the two dimensions and take the $x$-axis along the length $W$.

**Square theorem.** If $W=H$, every piece is a rectangle parallel to the frame.

**Separation criterion for a rectangle.** The same conclusion holds if some line weakly separating $P,Q$ has a normal $(\nu_x,\nu_y)$ with

$$
3|\nu_y|\le4|\nu_x| .
$$

Here a weak separator places the two fillers in opposite closed half-planes. A segment of contact may lie on the line. For a square there always exists such a choice of coordinates and separator. We first prove an implication from a perimeter bound, then establish the bound by an independent convex-geometric argument. At the limiting slope one more observation on direction labels is necessary.

## 1. A sufficient perimeter bound

For clarity we specify the projection used in the [positive winding theorem](contact-winding.md). Measure directed angles from east in right angles and put $B=\mathbb Z_{(2)}$. For each elementary segment of direction $\theta$ take a step of its true length in direction $j$ if $\theta-j\in4B$ for some $j=0,1,2,3$. Otherwise take a zero step. The four choices are mutually exclusive. This projection uses the actual directions, without a perturbation or a choice of approximate labels.

The [weighted balance lemma](contact-winding.md#1-balance-at-integer-scales) closes each target walk by repeating the signed length table of copy $i$ with its scale removed $s_i$ times, where $s_i$ is its integer linear scale. The total number of summands is odd. Symmetry closes both fillers. Thus the steps integrate to common vertex coordinates with the frame unchanged. At points off the image edges, winding numbers of the projected piece boundaries add to the winding number of the frame. If the two projected filler boxes fail to cover the frame then some target has positive winding, giving rigidity by [Theorem 2](contact-winding.md).

Let $u_i,v_i$ be the horizontal and vertical spans of each projected filler walk. Then

$$
2(u_i+v_i)\le\operatorname{per}(F_i)<2(W+H),\qquad F_1=P,\quad F_2=Q .
\tag{1}
$$

The first inequality counts the total variations of the two coordinates on the closed walk. The second is strict perimeter monotonicity for a proper convex subset, proved by integrating projection widths [at the end of the preceding proof](contact-winding.md#a-direct-way-to-find-a-positive-winding).

No single projected box can contain two opposite frame corners, by (1). For the two boxes to cover the frame, each must therefore contain two adjacent corners, and these pairs must be disjoint. Either both boxes span the full height and their widths sum to at least $W$, or both span the full width and their heights sum to at least $H$. Thus

$$
\operatorname{per}(P)+\operatorname{per}(Q)<2W+4H
\quad\Longrightarrow\quad \text{rigidity}.
\tag{2}
$$

This implication allows arbitrary placements of the two fillers. Without ordering $W,H$ its right-hand threshold is $2(W+H)+2\min(W,H)$.

## 2. The perimeter estimate from a separator

For this section we need just two centrally symmetric convex polygons in the closed rectangle, with disjoint interiors and leaving some positive area unoccupied. Write $X,Y$ for the horizontal and vertical dimensions in the chosen coordinates, with no ordering assumed. Assume a weak separator with $3|\nu_y|\le4|\nu_x|$ in these coordinates. Reflect the axes if necessary and normalize the separating function to $x+ty$, where $0\le t\le4/3$. The intervals of this function on the two polygons have disjoint interiors.

On polygon $i$ let $a_i,b_i,c_i$ be the spans of $x,y,x+ty$, respectively, and write $A,B_0,C$ for their respective sums over the two polygons. Central symmetry puts the midpoint of each interval at the value of the function on the polygon's center. Hence the absolute differences of the two center coordinates are bounded by $X-A/2$ and $Y-B_0/2$. The center values of $x+ty$ differ by at least $C/2$, giving

$$
 A+tB_0+C\le 2(X+tY).
 \tag{3}
$$

The span of a sum is at most the sum of the spans. Applying this to all three functions gives

$$
 |a_i-tb_i|\le c_i\le a_i+tb_i,\qquad
 A\le X+tY,\qquad B_0\le 2Y .
 \tag{4}
$$

Indeed $C\ge A-tB_0$ gives the bound on $A$ by (3).

### How much is saved at the two corners?

Take $t>0$. Enclose each polygon in its ordinary bounding rectangle of sides $a_i,b_i$. Intersect the rectangle with the strip between the extreme values of $x+ty$ on the polygon. By central symmetry the strip cuts off the two opposite extreme corners at equal depth

$$
e_i=\frac{a_i+tb_i-c_i}{2},\qquad
0\le e_i\le\min(a_i,tb_i).
$$

The upper bound follows from (4), so each cut replaces perpendicular lengths $e_i,e_i/t$ by their hypotenuse, even when a cut reaches a neighboring corner. Each cut saves perimeter

$$
e_i\frac{1+t-\sqrt{1+t^2}}{t}\ \ge\ \frac{e_i}{2},
$$

since $\sqrt{1+t^2}\le1+t/2$ for $0<t\le4/3$. The saving is strictly larger than $e_i/2$ if $e_i>0$ and $t<4/3$. With two cuts per polygon, perimeter monotonicity gives

$$
\begin{aligned}
 \operatorname{per}(P)+\operatorname{per}(Q)
 &\le 2(A+B_0)-\tfrac12(A+tB_0-C)\\
 &\le A+(2-t)B_0+X+tY\\
 &\le 2X+4Y .
\end{aligned}
\tag{5}
$$

The second inequality uses (3), the third uses (4).

For $0<t<4/3$ equality would require both cut depths zero as well as $A=X+tY$ and $B_0=2Y$. But then $C=A+tB_0$ violates (3). For $t=0$ the two ordinary horizontal spans have disjoint interiors, so $A\le X$. The perimeter bound follows directly from $2(A+B_0)\le2X+4Y$. Equality requires two full-height rectangles of total width $X$, leaving no area for targets. Thus the last bound in (5) is strict throughout $0\le t<4/3$.

### The endpoint $t=4/3$

Suppose equality holds in (5). We necessarily have $A=X+tY$ and $B_0=2Y$. Then (3) forces $C=A-tB_0$, hence

$$
b_i=Y,\qquad c_i=a_i-tY,\qquad e_i=tY
$$

on **each** polygon. Moreover each polygon equals its clipped bounding rectangle, by strict perimeter monotonicity. Since $c_i>0$, each is a parallelogram with two horizontal sides and two other sides parallel to $(-tY,Y)$.

With the original directions measured in the chosen frame axes, a nonhorizontal side of such a parallelogram has angle $\theta$ in radians with $2\cos\theta=\pm8/5$. This is impossible at any rational multiple of $\pi$. Indeed $2\cos\theta$ would be a sum of two roots of unity, hence an algebraic integer, and a rational algebraic integer is integral. Equivalently the recurrence $p_0=2$, $p_1(x)=x$, $p_{k+1}(x)=x p_k(x)-p_{k-1}(x)$ gives monic integer polynomials for $k\ge1$ with $p_k(2\cos\theta)=2\cos(k\theta)$. A rational multiple of $\pi$ would give a monic equation $p_k(x)=2$ for some positive $k$.

These nonhorizontal directions therefore have none of the four frame labels and their projected steps vanish. Both fillers project into horizontal lines. Their projected boxes leave an open part of the frame uncovered, so the positive winding criterion still applies.

## 3. Conclusions and sharpness

Take $X=W$, $Y=H$ in (5). For a weak separator satisfying the stated condition we may use $t=|\nu_y/\nu_x|$. Reflections of the axes preserve the hypotheses. For $t<4/3$ we have (2), and at $t=4/3$ Section 2 also disposes of equality. This proves the separation criterion.

Convex sets with disjoint nonempty interiors admit a weak separating line, by separation of the two open interiors followed by closure. In a square we can exchange the axes so the larger absolute component of its normal is first. Thus $t\le1$, and (5) gives the strict perimeter bound. The square theorem follows. $\square$

For the unit square, the strict bound of six on the combined perimeter holds even when the two fillers meet and touch the frame, provided their union leaves positive area. It is sharp already for strictly separated interior holes. For $0<\delta<1/4$ take

$$
[\delta,1/2-\delta]\times[\delta,1-\delta]
$$

and its mirror image in $x=1/2$. The two perimeters sum to $6-16\delta$. This is sharpness of the geometric bound, without requiring a tiling of the complement in the example.

For $W>H$ the square argument cannot freely exchange axes while retaining the smaller threshold in (2). With the coordinates exchanged, the upper bound from (5) is $4W+2H$. Two rectangles slightly inset from the two horizontal halves of the frame already have combined perimeter arbitrarily close to that larger value.

One can also see the limit of the separator estimate directly. For $t>0$ and $W>tH$, choose $tH<d<W$. In $0\le y\le H$ take the two parallelograms

$$
tH\le x+ty\le d,\qquad d\le x+ty\le W .
$$

They lie in the frame, meet along a segment, and leave two corner triangles. Their combined perimeter is

$$
2(W-tH)+4H\sqrt{1+t^2}.
$$

It equals $2W+4H$ at $t=4/3$ and exceeds it for $t>4/3$. Thus even for two parallelograms the constant $4/3$ cannot be increased in the perimeter estimate (5). These examples concern only the estimate. They give no nonrigid tiling with the prescribed odd sum of scales.

[Positive winding](contact-winding.md) · [Two holes away from the frame](touching.md) · [Main statements](README.md)
