# What can follow a band of two congruent tiles?

**You Wu**

Cut a band off a square tiled by congruent orthogonal polygons. Suppose two tiles fill the band. The width of the remaining rectangle, the bounding box of a tile and the two lengths touching the long walls of the band are then closely related. The following obstruction applies at every odd count in the critical case.

All polygons below are closed polygonal disks with nonempty interior. Reflections, partial side contacts and T-junctions are allowed. An orthogonal polygon has its edges in two perpendicular directions. Write $p>q>0$ for the dimensions of its bounding box in those directions.

**Theorem.** Let $p<W\le p+q$. Suppose the prototile has box $[0,p]\times[0,q]$, contains the whole left side, meets the bottom and top in single intervals of lengths $a,b$ starting at that side, and satisfies

$$
a+b=W,\qquad |P|=Wq/2.
$$

The rectangle $W\times p$ cannot admit an odd number $k\ge5$ of congruent copies. When $W=p+q$ the exclusion holds for **every** odd $k$.

The area forces $k=2p/q$. In particular, after removing a band of height two from an $n\times n$ square, the case $p=n-2,\ q=2$ is impossible for every odd $n\ge5$. The count in the theorem refers to the remaining rectangle.

## A full wall from a spanning tile

The frame fixes the axes by propagation across contacts of positive length. The contact of a tile with a wall is connected by the [boundary arc argument](Foundations.md#boundary-geometry). On an axis-parallel supporting line an orthogonal polygon has contact of positive length. We call a tile horizontal or vertical according as its box has width $p$ or $q$.

**Lemma.** In a $W\times p$ rectangle, suppose $p<W<2p$, the box is $p\times q$ and the area is $Wq/2$. If one vertical tile occurs, some vertical wall is supplied by one vertical tile alone.

**Proof.** If a vertical wall meets only vertical tiles, their boxes all coincide. Since $Wq>pq$, two cannot fit. Suppose instead that horizontal tiles meet both vertical walls.

In a vertical tile of box $[d,d+q]\times[0,p]$, join the bottom to the top by a simple arc open in the tile interior. Its two endpoints can be chosen inside the respective contact intervals, so its entire horizontal projection lies strictly inside $(d,d+q)$. Horizontal tiles on the left and right walls must stay on their respective sides of the arc. Thus

$$
p<d+q,\qquad p<W-d.
$$

Put $r=W-p$. All vertical boxes start in $(p-q,r)$. If this interval is nonempty its length $L=r-p+q$ is less than $q$. Two such boxes with starting points $\delta$ apart would have union of area $p(q+\delta)<p(q+L)$, too small since

$$
Wq-p(q+L)=(p-q)(p-r)>0.
$$

Thus there is only one vertical tile and it meets neither vertical wall. The two bottom corners now have distinct horizontal tiles, both contained in the bottom $W\times q$ band. Their areas add to its full area, leaving no room for the vertical tile to reach the bottom. This proves the lemma. $\square$

## The odd-count obstruction

If all copies are horizontal, the bottom two corner tiles fill one whole band by the same area argument. Remove it and repeat. If all are vertical, the lemma supplies a full edge of length $p$ on the prototype. Now cut along every such spanning edge. Each tile lies in one band and occupies an entire side of it. Each band therefore contains at most two tiles. A singleton would be rectangular, impossible because $Wq/2<pq$. In both cases the count is even.

Assume both orientations occur and put $s=W-p$, so $0<s\le q$. By the lemma one of the two long contacts is full. Hence $\{a,b\}=\{p,s\}$. A vertical copy has one short contact of length $q$ and the other of length $c$ with $0<c<q$. Positivity follows at the end of the full long edge. If both short sides were full, both ends of the other long side would belong to the tile, contradicting its specified contact. Both short contacts are connected because they actually occur on walls.

A vertical copy's edge of length $p$ cannot be internal. It would divide the rectangle into two parts. One contains a horizontal tile and so has width at least $p$. The other has width at most $s\le q$, hence exactly $q$ by the minimum span. Its required tile count $2p/W$ lies strictly between one and two. Thus all vertical copies have their full edges on the walls, and there are one or two of them.

For $k\ge5$ we have $p>2q$. Each horizontal wall meets a horizontal tile. Its contribution is $p$ or $s$. Two segments of length $p$ cannot fit and $p+s$ leaves no room for a vertical tile. Two segments of length $s$ would put two edges of length $p$ at the same depth $q$, with overlapping interiors of the corresponding tiles on the same side of this line. Thus each wall meets exactly one horizontal tile. Its contribution must be $p$, since the vertical tiles together cannot supply $W-s=p>2q$. Each wall needs the remaining $s$. A single vertical tile supplies unequal lengths $q,c$ on the two walls, and two vertical tiles supply $2(q+c)>2s$ altogether. Both are impossible.

For $k=3$ assume $s=q$. Since $2q<W$, each horizontal wall still requires a horizontal tile, and these are distinct. The single vertical tile must supply at least $2W-2p=2q$ on the two walls together. It supplies only $q+c$. This proves the theorem. $\square$

## When the remaining height exceeds the long span

A second observation makes the band argument useful away from the critical dimensions. Suppose the remaining frame has dimensions $W\times H$ with

$$
W>H>p>q,\qquad p+q<W,\qquad |P|=Wq/2 .
$$

Either another horizontal two-tile band can be removed, or at least six tiles remain, with two vertical corner tiles diagonally opposite one another.

Indeed, all four corner tiles are distinct. If the two corners of a horizontal wall have horizontal tiles, they fill a band. Otherwise each horizontal wall has a vertical corner tile. Two such tiles on one vertical wall would have total area $Wq$ inside a strip of area $Hq$. Thus the vertical corner tiles are a diagonal pair. On each horizontal wall the two corner tiles cover at most $p+q<W$. Another tile is needed there. It cannot be an opposite corner tile, and the two additional tiles are distinct since all heights are below $H$.

For $n=5,7$, a first two-tile band of height two with $n/2<p<n$ in the $n\times n$ square leaves a frame of height $n-2$. If $p>n-2$ only horizontal tiles fit, and bands come in pairs of tiles. Equality is excluded by the theorem when the two contact intervals start at the same full short side. For $p<n-2$ the preceding observation applies. At five there are only three tiles left. At seven the next band leaves height three, smaller than $p>7/2$, forcing horizontal tiles again.

## An obstruction from solid rectangles

Suppose the boxes of the original two tiles in the band start at 0 and $W-p$ respectively, with $W/2<p<W$. Set $r=W-p$. Each tile contains a full $r\times q$ rectangle at its outside end because the other box cannot reach this part of the band. This observation needs no assumption about the shape of the seam.

Suppose $p<W-q$ and examine the $W\times(W-q)$ remainder. A vertical tile carries a solid $q\times r$ rectangle at its lower or upper end. Count the two possibilities by $u,d$, choosing one end if necessary. The bottom coordinates of the lower ones range from 0 to $r-q$, so they all cover every level in $(r-q,r)$. The upper ones similarly cover $(p-q,p)$.

* If $p<(W+q)/2$ the intervals overlap and $(u+d)q\le W$.
* If $p>W-2q$ and horizontal tiles meet both horizontal walls, each indicated interval overlaps the corresponding horizontal tile's full height range. Its solid rectangle occupies length $r$ there, giving $uq+r\le W$ and $dq+r\le W$.

In particular, after removing such a band from a square of side nine with $q=2$, two horizontal tiles meeting the opposite horizontal walls and five vertical tiles require $p\ge6$. For $p<11/2$ the first bound gives $10\le9$. For $11/2\le p<6$ the second allows only four vertical tiles in total. This is a restriction on that configuration, leaving the general nine-tile question open.

[Small counts](README.md) · [Real sections](Real-Sections.md) · [Record G0137](../../Results/Topics/G0137.md#t260051)
