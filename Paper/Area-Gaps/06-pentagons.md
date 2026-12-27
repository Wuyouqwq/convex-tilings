# 7. The exceptional pentagons

[Contents](README.md) · [Previous — Sixteen directions](05-sixteen-directions.md) · [Next — Equality](07-equality.md)

We treat $(a,b,c,d,e)=(2,4,5,6,7)$ in units of $\pi/8$, with uppercase letters for vertices. The acute and right positions are adjacent by Part 3. Straight groups can only be $aaaa,aab,ad,bb$. Thus $C,E$ cannot lie on the boundary or end inside another tile edge. We call such ends protected. Two edges facing from a common start with protected far ends must end together. Even one protected end prevents the opposite edge from passing it.

Three tiles are excluded by the triple count in [Part 8](07-equality.md). Suppose $N\ge5$ odd and $1\le s_i\le K$, $K^2\le1+4/(N-1)^2$. Write

$$
\delta=K-1<2/(N-1)^2,\quad \eta=\delta/(K+1)<1/(N-1)^2,\quad
K<1.12,\quad \eta<.056,
$$

and $u=1/\sqrt2$, $C_0=\cos(\pi/8)$, $S_0=\sin(\pi/8)$, $g=C_0+S_0$.

## 7.1. Oblique frames

The acute frame angle is $2$ and its tile uses both neighbors of $A$ on the boundary. They must be $B,D$. The orders are $abced,abecd$. The first is impossible by the following propagation. Here $AB$ and $DE$ have the same directed sense. Follow a wall $AD$ from the acute corner. The $D$ cannot occupy the obtuse frame corner by itself since $DE$ would lie on a wall. Thus it meets an $A$. If another $AD$ follows, continue. Eventually an $AB$ must follow. The new $AD$ runs along the preceding $DE$ toward $E$. It cannot pass $E$ and cannot meet it since $d+e=13$ leaves three, so it stops inside. At this new $D$ the supplementary $A$ has both arms directed toward protected ends along the old and new $DE$ directions, say $v,w$. Its $AD$ must again stop strictly inside. The pair of directions is preserved since $AB$ and $DE$ have the same sense. Projection on $v+w$ strictly increases at each step, impossible in a finite tiling.

For $abecd$ set $BE=1$, $EC=r$, $CD=s$, $AB=w$, $AD=\ell$. Projection gives $w=1+s+gr$, $\ell=\sqrt2+gr$. Only $AB,AD$ lie on walls. Give each wall edge $+1$ at $A$ and $-1$ at the other end. The sum is zero. The two acute frame corners contribute $+4$, and obtuse ones contribute nonnegatively since $D$ cannot occupy one alone. Only $bb$ can contribute negatively at a straight boundary joint. Thus there is such a joint, with two equal inward $BE$ ending together at $E$. The remaining $A$ of scale $a_0$ at this point places both its incident edges against equal $EC$ of length $rb_0$, where $b_0$ is the scale of the pair. If $w>\ell$, its $AD$ stops first inside $EC$ and needs another $A$, whose next edge cannot pass $C$. Thus $rK\ge rb_0\ge\ell(a_0+1)>2gr$. If $w\le\ell$, then $s\le\sqrt2-1$. At the acute frame tile's wall $D$ the supplement $A$ sends an edge of length at least $w$ along $DC$. Hence $Ks\ge w>1+s$ and $K>2+\sqrt2$. Both cases even imply $R>4+2\sqrt2$.

## 7.2. Rectangular frames and angle weights

Read the cycle starting along $AB$ to the right, second edge upward. Write the five lengths in order as $w,h,r,s,\ell$. Projection gives

| Order | $w$ | $h$ |
|---|---|---|
| $abcde$ | $C_0(r+s)+u\ell$ | $S_0(s-r)+u\ell$ |
| $abedc$ | $S_0r+C_0s+u\ell$ | $u\ell-C_0r-S_0s$ |
| $abdce$ | $u(r+\ell)+C_0s$ | $u(\ell-r)+S_0s$ |
| $abdec$ | $u(r+\ell)+C_0s$ | $u(\ell-r)-S_0s$ |
| $abecd$ | $S_0r+s+u\ell$ | $u\ell-C_0r$ |
| $abced$ | $C_0r+s+u\ell$ | $u\ell-S_0r$ |

Apart from unions of two straight groups, full-turn groups are $ccd,bdd,bce,aee,abcc,aace,aaacc$, by filling 16 with zero or two odd entries. The following weights sum to zero on each tile, are nonnegative on straight groups and have exactly the indicated negative full turns.

| Weights in order $a,b,c,d,e$ | Negative groups | Weight |
|---|---|---:|
| $(2,0,1,-2,-1)$ | $bdd$ | $-4$ |
| $(2,4,1,-2,-5)$ | $aee$ | $-8$ |
| $(1,0,0,0,-1)$ | $aee,bce$ | $-1$ |

In uses of the first and third rows $B$ adjoins a protected position, so all corners are $aa$. In each use the frame corners give strictly positive total weight.

**Orders $abcde,abedc$.** The first weight forces $bdd$. The edge $BA$ faces an edge from $D$ to a protected end, giving $w\le K\max(r,s)$. For $abedc$, $w=h+g(r+s)$ contradicts this. For $abcde$, $w>gr$ gives $w\le Ks$. Only $AB$ can lie on a wall. The two inward $AE$ at a double corner coincide, with $ee$ at the far end needing $a$. Its $AE$ faces $ED$ and cannot stop early, giving $s\le K\ell$. Now $w\ge(C_0+u/K)s>Ks$.

**Orders $abdce,abdec$.** Here $w>\sqrt2 r$. We claim $1/K\le r/\ell\le K$. Otherwise $r,\ell$ edges can never match. A wall $D$ would need $A$, forcing just such a match of the inward edges with protected tips. Thus only $AB$ occurs on walls and every corner is $aa$. With $M$ wall edges their $M$ right endpoints lie at $M-4$ ordinary wall points, so some $bb$ occurs. If the two inward $BD$ end at different times, the first $D$ needs $A$. Against its next $r$ edge only an $\ell$ edge can run since $AB$ is too long to fit before the protected end. The two protected tips must then match. If the inward edges finish together, $dd$ needs $b$ or $aa$. In the former $BA$ is too long and in the latter the same $r,\ell$ matching is forced. This proves the claim.

For $abdce$, $w/\ell\ge u(1+1/K)>K^2$ and $h<w/2$ by $S_0<C_0/2$ and $|\ell-r|/(\ell+r)\le\eta$. Every $AB$ is longer than every $EA,BD,DC$. Use the second weight. We match each negative $aee$ to a different positive interior joint of weight eight.

From $aee$ find a T-junction whose $A$ points back along $AE$. If central $AB$ runs against $EA$, the latter ends first at $A$. Otherwise $AB$ runs against $EC$. Central $AE$ cannot also run against $EC$, since their protected tips would coincide while the other $EC$ is at least as long as central $AB$, forcing a scale ratio at least $w/\ell>K$. Thus central $AE$ faces the other $EA$. The outer edge cannot be longer by protection. If shorter, use its $A$. If equal, let their common scale be $v$ and the remaining scale $z$. Then $sz\ge wv$ and the two edges between the $E$ tiles have $sv/(\ell z)\ge(w/\ell)(v/z)^2>1$. Again take the shorter $EA$ end.

A resulting $aab$ or $aaaa$ receives the weight directly. In $ad$, the $AB$ faces the shorter $DB$ since $DC$ ends protected too early. Use its $B$ at a $bb$ or $aab$ T-junction. For direct receipts the unique through edge $AB,AE,EC$ leads back toward $A,A,E$ respectively to the source. For delayed receipts the through edge is $AB$ and its $A$ is the intermediate $ad$, whose $AE$ leads back. These recoveries are disjoint and unique. All negative weight is covered while positive corner weight remains, impossible.

**Orders $abecd,abced$.** Now $w=h+gr+s$. For $abecd$, if $w>K\max(h,r)$, each negative $aee$ for the second weight sends its $AB$ against the shorter $EB$ because $EC$ has a protected end. The resulting $bb$ or $aab$ T-junction has weight eight and its through $AB$ recovers the source at $A$. This is impossible. Since $w>gr$, we have $h\ge w/K$.

For $abced$ we claim $w\le K\max(h,r,s)$. If false, use the third weight. From $aee$ follow $AB$ and from $bce$ follow $BA$. The shorter facing edge cannot end at $C,E$, so it is $ED$ or $CB$. At $ED$ receive the unit at the $ad$ T-junction. At $CB$ ending in $aab$ do the same. The unique $d$ or $b$ points back along $DE$ or $BC$.

If $CB$ ends at a $bb$ joint $W$, the source was $bce$. Both inward edges at $W$ must be $BA$, since a $BC$ would stop too soon at $C$. Follow the opposite chain along the original long edge, regardless of equality of these inward edges. It continues with $BC$. If the original length is $X$ and the sum of $CB,BC$ is $H$, protection gives $X\le H$.

* For $X<H$ the original $A$ ends on the second $BC$, with positive weight. Its through edge $BC$ is different from the direct receipts. Retrace to $W$, then along the through $AB$ toward $B$ to recover the source.
* For $X=H$ the joint contains adjacent $a,c$, hence is a full turn. The possibilities $aace,abcc,aaacc$ have weights $1,1,3$. Each arrival uses a distinct $a,c$ pair pointing back along $AB,CB$, so at most $1,1,2$ arrivals are possible respectively.

All receipts are interior and the positive corner contribution is left over. This proves the claim.

Normalize $w=1$. The last two orders have eight distinct acute-corner tiles, so $N\ge9$. The only possibility left besides $h\ge1/K$ is $abced$ with $s\ge1/K$. Then $h+gr\le\delta$. The vertices are $(0,0),(1,0),(1,h),(1-C_0r,h+S_0r),(u\ell,u\ell)$ with $u\ell=h+S_0r\le\delta$. At least one $AB$ is on a wall since each wall $AD$ needs a distinct ordinary wall $D$. Thus frame length is at least one and width at most

$$
NK^2\delta<2N(1+4/(N-1)^2)/(N-1)^2\le153/512<\sin(\pi/8).
$$

Every $AB$ must be parallel to the long wall on the $\pi/8$ lattice. The $CE$ edges are now on axes distinct from all other edge types. On some axis their count is odd. Signed lengths cancel there, so replacing scales by one gives $N\delta\ge1$, impossible.

## 7.3. Two direction classes

Only three orders remain. Separate directions by parity of their $\pi/8$ index. Classify tiles by the direction $z_i$ of the specified reference edge, read counterclockwise. Relative directions in units of $\pi/8$ are negated on reflection.

| Order | Reference | Relative directions | Lone opposite-class edge and length $f$ |
|---|---|---|---|
| $abdec$ | $AB$ | $0,4,6,7,10$ | $EC,s$ |
| $abecd$ | $DA$ | $-10,-6,-5,-2,0$ | $EC,r$ |
| $abced$ | $DA$ | $-10,-6,-3,-2,0$ | $CE,r$ |

Both classes contain tiles. Otherwise in the other class only the lone edges occur, forcing $N\delta\ge1$ as above. In a class $I$ of size $n$ put $X_I=\sum_{i\in I} z_i$ and $Y_I=\sum_{i\in I}z_i^3$. After a common rotation to eighth roots the squared moduli are conjugates $A\pm B\sqrt2$, with $A,B$ integral and $A\equiv n\bmod2$ by expanding pairwise cosines. Thus either both sums vanish and $n$ is even, or

$$
|X_I||Y_I|\ge1. \tag{1}
$$

Also $|X_I|\le .83 n+1.2|Y_I|$. Indeed in these rotated coordinates $X+\overline Y$ and $X-\overline Y$ double the even and odd exponent sums, so

$$
2n\ge\|X+\overline Y\|_1+\|e^{-i\pi/4}(X-\overline Y)\|_1
\ge(1+\sqrt2)|X|-2\sqrt2|Y|,
$$

where the last inequality follows by concavity on the sector between adjacent eighth roots.

Put $t_i=2s_i/(1+K)\in[1-\eta,1+\eta]$. For the four same-class edges sum their lengths times the cubes of their relative directions, obtaining $\alpha+i\varepsilon_i\beta$ with orientation sign $\varepsilon_i=\pm1$. Summing the actual third powers weighted by length on that direction class cancels each internal and opposite boundary segment. The two components of $(t_i-1)+i\varepsilon_i t_i\beta/\alpha$ are orthogonal, hence

$$
|Y_I|\le n\sqrt{\eta^2+(1+\eta)^2(\beta/\alpha)^2}
+(N-n)(1+\eta)f/\alpha. \tag{2}
$$

For $abecd,abced$, $w=1$, $h\ge1/K$, and the table gives

$$
\alpha=\ell+u(1+h-s)\ge2\sqrt2 h,\qquad
\beta=u(1-h-s)=ugr.
$$

Thus $|\beta|/\alpha\le\delta/4$ and $f/\alpha\le\delta/(2\sqrt2 g)$. Since $N\ge9$, $\eta\le1/64$ and $\eta\le\delta/2$, (2) gives $|Y_I|\le[.57n+.28(N-n)]\delta$. Choose the odd class, with $n\le N-2$. Then $|Y_I|<1.14/(N-1)$ and $|X_I|\le.83(N-2)+1.2|Y_I|<.83(N-1)$, contradicting (1).

For $abdec$ set $\ell=1$, $z=1-r$. We have $h=uz-S_0s>0$, $r\ge1/K$ and

$$
\alpha=w+u(1+r)\ge\sqrt2(1+r),\quad
\beta=-h-uz,\quad |\beta|/\alpha\le\eta,\quad f/\alpha\le\eta/(2S_0).
$$

Both classes satisfy $|Y_I|\le1.46\eta N$. In the smaller class $J$ the product is at most $.73 N/(N-1)<1$. Thus $X_J=0$ and the larger class $I$ has odd size. First powers now give one more constraint. Each tile's four same-class edges sum to the negative of the fifth. Summing over the direction class shows the two lone-edge totals agree. Dividing by $f$ gives in common coordinates

$$
\sum_{i\in I}t_i z_i(-C_0+i\varepsilon_i S_0)
=\sum_{j\in J}t_j z_j(-C_0+i\varepsilon_j S_0).
$$

Replacing all factors $t_i$ by one costs at most $\eta N$. Since $X_J=0$ this gives $|X_I|\le(\sqrt2-1+\eta/C_0)N$. The product in (1) is at most $1.46(\sqrt2-1+\eta/C_0)\eta N^2$, below $.98$ at five by $\eta<.056$ and below $.89$ thereafter by $\eta\le1/36$, $\eta N^2\le49/36$. This finishes every pentagon order.
