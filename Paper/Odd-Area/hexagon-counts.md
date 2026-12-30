# A regular hexagon in a prescribed rectangle

**You Wu**

Fix a rectangle of long-to-short ratio $\rho\ge1$. One piece is a regular hexagon $H$. The remaining $N$ pieces are similar copies of a single nonrectangular convex tile. We may choose the size and position of $H$ and the shape of the tile. Reflections, partial side contacts and contact with the frame are allowed.

| Number of tiles besides $H$ | Exactly when possible |
|---|---|
| At most three | Never |
| Four | $4\sqrt3\,\rho\ge8$ |
| Five | $4\sqrt3\,\rho\in\{8,9,10,15,18\}$ |
| Six or more | Always |

For a square the first count is six. With five tiles there are just seven drawings up to similarities and reflections. In the figure the labels give $4\sqrt3\,\rho$, with letters distinguishing the three drawings for 10.

![Seven five-triangle tilings](../../Figures/hexagon-counts.svg)

For the different problem of **congruent** tiles see [A regular hexagon](hexagon.md). In the three drawings labeled 10 the scales are $1,1,1,1,2$. There are five tiles, yet the sum of their areas in smallest-tile units is eight.

## Four tiles and the two side regions

A tile touching the relative interior of a side of $H$ along a segment cannot contain any point of $H$ off that side. Otherwise a chord enters the interior of $H$. Each exposed side needs its own tile, and at most two sides of $H$ can lie on the frame. Thus $N\ge4$. With four, two opposite sides must lie on the frame. Set the side of $H$ equal to 1, put $h=\sqrt3/2$, and take its vertices to be $(\pm1,0),(\pm1/2,\pm h)$.

The region on either side needs two tiles. If the tip touches the wall these are the two corner triangles. Otherwise a seam runs from the tip to the frame. For two triangles the seam would have to end at a corner and continue one sloping hexagon side through the tip. One triangle would be equilateral and the other right. For equal side counts the only remaining possibility is two quadrilaterals with the seam ending inside the vertical wall. If the seam slopes at angle $\theta$ to the horizontal, the angles left after removing $60^\circ,90^\circ$ on each side are

$$
\{120^\circ-\theta,90^\circ+\theta\},\qquad
\{120^\circ+\theta,90^\circ-\theta\}.
$$

Equality forces $\theta=0$. Both tiles are right trapezoids with oblique leg 1, height $h$ and bases $s,s+1/2$. Similarity forces the same $s$ on the other side, since both oblique legs are unit. Conversely every $s>0$ works. Including the limiting tight rectangle gives $\rho\ge2/\sqrt3$.

## Why five tiles must be triangles

At least one whole hexagon side lies on the frame. Consider first the case of two such sides. The two regions use two and three tiles. If either tip touches the frame, a corner region is a single triangle. Otherwise the two-tile side forces the right trapezoid just found.

Reflect the three-tile region to the right. Its upper and lower shoulders have gaps of $60^\circ$, filled by the only acute angles of two distinct trapezoids $U,V$. Call the third $W$. If the oblique leg of $U$ lay along the upper wall, its $120^\circ$ endpoint would need the $60^\circ$ of $W$. The perpendicular leg of $U$ makes an angle of $30^\circ$ with the horizontal, so neither frame nor hexagon can support it. Neither placement of $V$ (long base horizontal or on the lower slope) has this direction. Nor can $W$ touch $U$ at that endpoint and also along the nonincident perpendicular leg, by convexity. Thus $U,V$ have horizontal bases. All sides of $W$ have directions among the two axes and $\pm60^\circ$. Its perpendicular pair must be axial and its bases horizontal, since vertical bases require a $30^\circ$ leg.

Suppose the oblique leg of $W$ is parallel to that of $U$. Only $V$ can cover the lower slope, and its leg cannot extend beyond the tip since no other tile has this direction to meet the extension. So $V$ has scale one. If the leg of $U$ exceeds one it runs into $V$. If shorter, $W$ must finish the upper slope, between $U$ and $V$, with neither base on the top or bottom wall. The equal wall lengths would then be supplied by the unequal long bases of $U,V$. At length one, $U,V$ leave either nothing or a rectangle. All possibilities fail.

Now suppose only the top side lies on the frame. Label the tiles $Q_1,\ldots,Q_5$ along the exposed chain from upper left to upper right. Each takes exactly one entire side. A tip touching a wall leaves a single upper triangle, so assume both tips interior. At each of the four intervening vertices only consecutive tiles can arrive, filling $240^\circ$ between them, possibly with a straight angle.

If nonconsecutive tiles shared a segment, choose a pair of smallest index difference. A path from the interior of one hexagon edge through the interiors of the two tiles and their common seam to the other edge cuts the intervening tiles off from the frame. By minimality each of them has only its two neighbors and the hexagon to share sides with, hence at most three sides. Thus for a nontriangular prototile only consecutive tiles can share a seam. No seam can stop in the interior, since the cyclic adjacencies there would require a nonconsecutive pair, even at a T-junction. Each tile must meet the frame along a segment or have at most three sides. Consequently the four seam endpoints on the frame are distinct.

Let $p$ count straight angles at the four turns of the exposed chain and $r$ count seam endpoints at frame corners. Counting true tile corners at the hexagon and at the frame gives

$$
5k=(2+8-p)+(4+8-r),\qquad k=4,\quad p+r=2.
$$

The prototile has a shoulder angle $60^\circ$ and an unsplit frame angle $90^\circ$. The other two total $210^\circ$. At least two turns require a pair of true angles totaling $240^\circ$, so the lists in degrees are $(60,60,90,150)$ and $(60,90,90,120)$. Neither can split a frame corner. Thus $r=0,p=2$. The first list would require six right angles at the four corners and two turns, but supplies five.

For the second list, if $Q_1$ goes straight at the first turn, its side there continues into the seam and its three remaining sides lie on the frame. It takes two frame corners, leaving $120^\circ$ at the far end of the seam. Then $Q_2$ would use $60^\circ$ at both ends. Thus $Q_1$ takes $120^\circ$ at the turn, next to its $60^\circ$, making it a right trapezoid. The seam is horizontal, with endpoint angles $120^\circ,90^\circ$ in both tiles. This identifies their short bases uniquely, so $Q_2$ reflects $Q_1$ in the seam. The same holds at the right. These four tiles reach the line of the bottom hexagon side, leaving a rectangle for the fifth, impossible.

## Which triangles?

The following argument works up to seven triangles. In degrees the frame corners consume 360. Each hexagon vertex consumes 60 or 240 in true tile angles after straight sectors are removed. At least three consume 60, since $7\cdot180=1260$.

Let the angles be $a\le b\le c$. If $c<90$, then $a+b>90$, so each frame corner needs at least two occurrences of the smallest angle, requiring eight. If $c>90$, the four corners and three gaps of 60 must use only $a,b$. When $b=60$, $a<30$ and each corner again needs at least two copies of $a$. Otherwise each of the seven places needs at least two angles, exhausting fourteen. Then $7(a+b)=540$. Neither 60 nor 90 equals $a+b$, so each frame corner must use two copies of $b$, again impossible. Thus $c=90$. If $a<30$, then $b>60$ and the three small gaps require at least nine copies of $a$. If $a>30$, no gap of 60 can be filled. The triangle is therefore $30^\circ,60^\circ,90^\circ$.

## The seven drawings

With five triangles, subtracting the frame corners and six lots of $60^\circ$ from $900^\circ$ leaves exactly $180^\circ$. Thus either one interior hexagon vertex has no straight sector and there are no extra vertices, or all interior hexagon vertices have a straight sector and there is one extra vertex (a wall division or an interior T-junction).

With two sides of $H$ on the frame, put the two-triangle region on the right. Its tip must touch the wall, by the four-tile argument. Use the frame $[-1-u,1]\times[-h,h]$. In coordinates **relative to the left tip** write

$$
L=(0,0),\quad P=(1/2,h),\quad Q=(1/2,-h),\quad
C=(-u,h),\quad D=(-u,-h),\quad U=(-1/4,-h/2).
$$

| Left extension | Left-hand construction | Five hypotenuses |
|---|---|---|
| $0$ | Split one corner by the altitude to its hypotenuse | $1,1,1,1/2,\sqrt3/2$ |
| $1/4$ | $PCU,LQU,DUQ$ | $1,1,1,3/2,\sqrt3/2$ |
| $1/2$ | $PCD$ and any median of the equilateral $LQD$ | $1,1,1,1,2$ |
| $5/2$ | $PCU,LQU,DCQ$ | $1,1,1,3,2\sqrt3$ |

When $u=0$ a single corner is split. The two angles at the division must be right, forcing the altitude. If $u>0$ and no side passes straight through $L$, all three triangles have a vertex there and no extra vertex is available. The triangle on $CD$ would be isosceles. If a side passes through $L$ in neither slope direction, the other two tiles each take $30^\circ$ there and $60^\circ$ at their respective shoulders. These are just the tight corner triangles, leaving a rectangle.

Reflecting if necessary, some tile $F$ therefore extends $PL$ to $W=(-a/2,-ah)$ with $0<a\le1$. Let $G$ share the initial segment of $LQ$ starting at $L$. The last tile $S$ must contain $L$ or $Q$ or else $G$ would use two angles of $60^\circ$. It cannot also contain $P$, since $PL$ is taken and $PQ$ crosses $H$. Nor can $G$ contain $P$. Thus $F$ takes $60^\circ$ at $P$ and its other vertex lies on the top wall.

If $W=D$, then $u=1/2$, $PW=2$, and $PC=1$ forces that other vertex to be $C$. The remaining equilateral triangle splits along any of its three medians. No symmetry of the whole drawing preserving the large triangle interchanges these choices.

Otherwise $W$ is the unique extra vertex and again the top vertex is $C$. Since $W$ lies off $LQ$, $G$ now covers all of $LQ$. If $S$ contains $L$ it cannot contain $Q$ as well. Then $G$ takes $30^\circ,60^\circ$ at $L,Q$ and its third vertex $(0,-h)$ would be another extra point. Hence $G$ takes $60^\circ$ at $L$, follows $LQ$ to $Q$ and takes $30^\circ$ there. Its right vertex is $U$, forcing $W=U$. Since $PU=3/2$, the ratio of the sides at $P$ gives $PC=3/4$ or $3$, as listed.

**Only the top side lies on the frame.** Return to global coordinates and let $A=(-1/2,-h)$ and $B=(1/2,-h)$. Only the two tiles assigned to the incident sides can arrive at an interior hexagon vertex. Two true triangle angles total at most $180^\circ$, so one sector is straight and the other is $60^\circ$. The bottom tile cannot use $60^\circ$ at both ends or extend beyond both ends, which would require two extra points. Reflect so it takes $60^\circ$ at $A$ and continues past $B$ to the unique extra point $X$. Its third vertex $Z$ is the lower right corner. The right angle must be at $X$, since otherwise the foot from $Z$ to $AX$ would be interior to $AX$, contradicting maximal abscissa. With right wall $x=q$ we have

$$
X=(q,-h),\qquad Z=(q,-\sqrt3(q+1)).
$$

The lower right slope tile uses $60^\circ$ at $B$ and stays above $y=-h$. Neither upper slope tile can reach $Z$, by the exterior half-planes of its hexagon side. So the lower left tile takes the remaining $60^\circ$ at $Z$. All four slope tiles have used their $60^\circ$ angles. An interior tip would need another, forcing both tips onto the walls. Thus $q=1$ and the bottom is $y=-4h$. Retain the tight upper two triangles and lower right one and add the triangles

$$
[(-1,0),(-1,-4h),(1,-4h)],\qquad
[(-1/2,-h),(1,-h),(1,-4h)].
$$

The hypotenuses are $1,1,1,3,4$. This gives label 15. The [exact coordinate checks](../../Code/Examples/hexagon_counts.py) verify each drawing, separately from the exhaustion argument.

## Six and all larger counts

For the remaining constructions write $(x,y)$ for the actual point $(x,\sqrt3\,y)$. Double the hexagon so its vertices are $(\pm2,0),(\pm1,\pm1)$. Use right trapezoids with short base $s>0$, long base $a=s+1$, and actual height $\sqrt3$.

**Six, even with the hexagon strictly inside.** Put $\lambda=2+2/(s+1)$ and take the frame

$$
[-2-s,2+s\lambda]\times[-\lambda,\lambda].
$$

Join the left and right tips horizontally to the left and right walls, respectively. In the upper half continue the horizontal from $(-1,1)$ to the left wall and the slope from $(2,0)$ through $(1,1)$ to $(2-\lambda,\lambda)$. Reflect below. The left and right scales are $1,\lambda$. The top base at $y=1$ has length $s+3=(\lambda-1)(s+1)$, giving scale $\lambda-1$. The actual width-to-height ratio

$$
\frac{4+s(1+\lambda)}{2\sqrt3\,\lambda}
$$

ranges continuously from the limit $1/(2\sqrt3)$ to infinity. Rotate the desired rectangle so its width is at least its height.

**Bands of two and three.** Pair two opposite trapezoids on their oblique legs to make a band of height $\sqrt3$ and width $F_2=a+s$. For three use one on the left, long base above, perpendicular leg on the left. Stack two on the right, short bases above and perpendicular legs on the right, of scales $\lambda_1=s/(a+s)$ above and $\lambda_2=a/(a+s)$ below. Since $\lambda_1 a=\lambda_2 s$, the sloping legs line up. The width is

$$
F_3=a+s^2/(a+s)=s+a^2/(a+s).
$$

Put $t=s+2$. Fill $[-t,t]\times[-1,1]$ around the hexagon with four unit trapezoids by the horizontal cuts from the tips. Write $N-4=2i+3j$ with $i\ge0,j\in\{0,1\}$. For $N\ge6$ add the corresponding bands resized to width $2t$. The height-to-width ratio is

$$
\sqrt3\left(\frac1t+\frac i{F_2}+\frac j{F_3}\right).
$$

It decreases continuously from $\sqrt3(1/2+i+j)>1$ to zero. All prescribed ratios follow. For $N\ge8$ distribute bands on both sides to make the hexagon strictly interior.

[Strictly interior constructions and the triangle threshold](hexagon-interior.md) · [Odd area](README.md) · [Record G0096](../../Results/Topics/G0096.md)
