# Turning smaller squares

[Contents](README.md) · [Grids](Grids.md) · [Next: finding the square](Centers.md)

A move consists of turning a **proper** subsquare tiled by whole tiles through $90^\circ$. We ask whether some sequence of moves produces a grid.

**Theorem.** For an odd integer $N$, the following are equivalent.

1. Some tiling of a square by $N$ congruent convex tiles cannot be turned into a grid.
2. Some such tiling uses both orientations of a nonsquare rectangle and admits no move at all.
3. We can write $N=k^2pq$ with $k>1$, $1<p<q$ and $\gcd(p,q)=1$.

In particular, the smallest odd order is $3^2\cdot3\cdot5=135$. The equivalence concerns existence at a given order. It does not say that every tiling that resists straightening has no move.

## Reduction to integer sides

By the [grid argument](Grids.md) we may scale the nonsquare tile to have coprime integer sides $p<q$. Both divide the side of the frame, which is therefore $kL$ with $L=pq$. By area, $N=k^2pq$. All tile corners have integer coordinates. For instance, a generic horizontal line through the interior of a given tile reaches its left edge after crossing widths $p$ and $q$. Use vertical lines for the heights.

The same divisibility argument applies to any square made up of whole tiles. Its sides follow tile edges, and its side length is a multiple of $L$. A square of side $L$ is necessarily a grid by coprimality. Thus $k=1$ leaves nothing to do.

## Straightening bars

Suppose $p=1$ and $k>1$. Call a tile of width $q$ horizontal. If there are any horizontal bars, take the leftmost unit column that meets one in its interior. Every horizontal bar met there starts at this column. Their number is a positive multiple of $q$, since the remaining height is accounted for by vertical bars of height $q$.

Consider all columns in which $q$ successive horizontal bars met in the column start at that column. Among all such groups choose one of minimum vertical span. Look at a gap between two consecutive bars of the group, across their common width $q$. Its height is divisible by $q$ by inspection of the first column.

If a horizontal bar enters this gap, consider the leftmost column in the gap meeting one. The enclosing bars bound the column above and below. Within the gap there must again be a positive multiple of $q$ horizontal bars in that column. Each starts there, since none crosses the first column of the gap and we took the leftmost possible column. They may extend to the right of the gap. Taking the first $q$ of them contradicts minimality of the span.

Every gap is therefore made up of vertical bars. Turn the $q\times q$ squares in the gaps to make the entire stack horizontal. Now turn the stack back to vertical, $q$ rows at a time starting at the bottom. The net effect is to remove exactly $q$ horizontal bars. Iteration gives a vertical grid. This proves that 1 implies 3.

## A tiling with no first move

Assume 3. Since $N$ is odd, $p\ge3$, $q\ge5$, and $k=3+2t$ for some $t\ge0$. Split the square into $k$ vertical strips of width $L$. In a strip let $A$ stand for a layer of vertical tiles of height $q$, and $B$ for a layer of horizontal tiles of height $p$. Read the layers from bottom to top.

Alternate the words $AUB$ and $BUA$ in successive strips. Take

$$
U=A^{p-2}BA^{p-1}B^{q-3}ABA
   (B^{q-1}A^{p-1}BA)^t .
$$

Including the two end letters, the initial part has $2p$ letters $A$ and $q$ letters $B$. Each repetition adds $p$ letters $A$ and $q$ letters $B$. This gives height $kL$. Neither word contains $A^p$ or $B^q$.

A square entirely in a single strip would have side $L$ and would have to be a grid. This would require one of the forbidden runs. A square crossing from one strip to the next would have to put both horizontal sides at common layer boundaries. Any common interior boundary would give two prefixes of $U$ whose heights differ by $q-p$. The intervening segment cannot contain an $A$, and $q-p$ is not divisible by $p$. Only the top and bottom of the whole frame are common boundaries. Thus no proper square crosses the seam.

![Three strips of width fifteen, filled with alternating layers of 3 by 5 rectangles. No horizontal layer boundary continues across a seam.](../../Figures/locked-135.svg)

For $p=3$, $q=5$, $k=3$ the picture uses a shorter description, $(BA)^5A$ and its reverse. The two words differ only by the exchange of their first and last letters, so the same proof works. There are 45 tiles in each strip. [Check the picture by enumerating all candidate squares.](../../Code/Square-Tilings/README.md)

We have proved 3 implies 2. A mixed tiling with no move cannot be straightened, which gives 2 implies 1.
