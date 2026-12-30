# How many independent areas can a rectangle have?

**You Wu**

Tile a rectangle of aspect ratio $\rho$ by $N$ similar convex polygons, allowing reflections, and write $x_i$ for the fraction of its area covered by tile $i$. Then

$$
\operatorname{trdeg}_{\mathbb Q(\rho)}\mathbb Q(\rho,x_1,\ldots,x_N)\le1,\qquad
\operatorname{trdeg}_{\mathbb Q}\mathbb Q(\rho,x_1,\ldots,x_N)\le2.
$$

For every $N\ge5$ the second bound is attained, even if we drop $\rho$ from the list. Here the frame is allowed to vary in the examples.

## At most one free angle

Measure angles in right angles, omit straight corners, and let $\theta$ be the ordered list of $n$ prototile angles. At each junction record the row $v$ counting the occurrences of the $n$ positions there. Then

$$
v\cdot\theta=r\in\{1,2,4\},\qquad \sum_v v=N\mathbf1 .
$$

A straight sector at a T-junction is omitted, leaving $r=2$. For a row of weight $b$ the exterior turns sum to $2b-r\ge2b/3$, strictly at a frame corner. Indeed the minimum possible weights for $r=1,2,4$ are $1,2,3$. Summing gives $4N>2nN/3$, hence $n\le5$.

We show that the rows have rank at least $n-1$. They span $\mathbf1$ and a frame corner row $c$ with both a zero and a positive entry, since $\mathbf1\cdot\theta=2n-4>1$. This settles triangles.

For $n\ge4$, suppose the rank were two. Write $s=2n-4$. Every row would have the form

$$
v=\alpha\mathbf1+\beta c,\qquad
\alpha\in\mathbb Z_{\ge0},\qquad \beta=r-s\alpha ,
$$

where integrality follows at a zero coordinate of $c$. If $\alpha\ge1$, a coordinate with $c_j\ge1$ gives $v_j\le r-(s-1)\alpha$. For $n=5$ this is negative. For $n=4$ only $\alpha=1,r=4$ survives, giving $v=\mathbf1$. In either case the rows cannot sum to $N\mathbf1$, since all the remaining rows are positive multiples of $c$ and include $c$ itself.

For pentagons we need one more independent row. Call a junction with $r=4,b=3$ a triple point. Let $T$ count these, and let $h$ count frame corners shared by several tiles. Since $\sum_v(r-b)=N$ and only triple points contribute positively, $T-N\ge h$.

Mark any two positions on the pentagon and the same positions on every copy. A tile occupying $k>0$ frame corners alone has $k\le3$. At each such corner its two neighbors on the tile also lie on the frame. In a five-cycle these $k$ positions and their neighbors include at least $k+2$ positions. At least $k$ of them are unmarked. Thus at least $4-h$ unmarked occurrences are unavailable for the triple points. The number of marked occurrences there is at least

$$
3T-(3N-4+h)\ge4+2(T-N)\ge4.
$$

In particular there must be two distinct triple rows $v,w$, since one row uses at most three positions. Both have weight three and inner product four with $\theta$. Comparing these two quantities shows that $\mathbf1,v,w$ are independent. If the rank were three, write $c=\alpha\mathbf1+\beta v+\gamma w$ and let $b$ be its weight. Then

$$
b=5\alpha+3(\beta+\gamma),\qquad 1=6\alpha+4(\beta+\gamma),
$$

so $\alpha=2b-3/2$. No coordinate can be absent from both $v,w$, since that would give a nonintegral entry of $c$. Their combined weight is six, hence $v+w=\mathbf1+e_j$. Taking the inner product with $\theta$ forces $\theta_j=2$, impossible.

## From angles to areas

In radians all angles consequently have the form $a_j\pi+b_j t$ with rational $a_j,b_j$. If $d$ clears their denominators, the sines and cosines are algebraic over $\mathbb Q(e^{it/d})$. The real field $K$ they generate has transcendence degree at most one. By the [shape field theorem](Shape-Fields.md) all relative scales are algebraic over $K(\rho)$. So are $x_i=s_i^2/\sum_j s_j^2$, proving both bounds.

These are also dimension bounds in the usual semialgebraic sense. For fixed $N$ there are finitely many choices of polygon size, incidences and reflection data. Vertex coordinates, similarity matrices, disjoint interiors and coverage can all be specified by polynomial conditions with quantifiers over the reals. Elimination gives a semialgebraic set over $\mathbb Q$ in the area and aspect coordinates. A projection containing an open set in three coordinates would contain an algebraically independent triple.

## A two-parameter family for every $N\ge5$

Put $k=N-2$. Choose $r>1,c>0$ freely, and set

$$
S=\sum_{i=0}^{k-2}r^i,\quad h=\frac{c(r+1)}S,\quad H=Sh,\quad W_0=rS+1,\quad W=W_0+ch.
$$

The prototile $P$ has vertices $(0,0),(r,0),(1,h),(0,h)$. Place $SP$ in the lower left corner of $[0,W]\times[0,H]$. Along its sloping edge stack the $k-1$ copies

$$
(x,y)\longmapsto (W_0-r^jx,H_j-r^jy),\qquad
H_j=h\sum_{i=0}^j r^i,\quad 0\le j\le k-2.
$$

At the bottom and top of layer $j$ the sloping side of the large copy has abscissas $W_0-r^j$ and $W_0-r^{j+1}$, just those of the half-turned tile. The stack ends at the wall $X=W_0$.

Two further copies fill the strip on the right, by

$$
(x,y)\longmapsto(W-cy,cx),\qquad
(x,y)\longmapsto(W_0+cy,H-cx).
$$

Their common side runs from $(W_0,c)$ to $(W,cr)$. The scales are $S,1,r,\ldots,r^{k-2},c,c$, all attained without reflections. Area ratios recover $r^2,c^2$. Taking algebraically independent parameters proves sharpness, and varying them over the indicated open set gives dimension two.

[Area fields](README.md) · [Record G0019](../../Results/Topics/G0019.md)
