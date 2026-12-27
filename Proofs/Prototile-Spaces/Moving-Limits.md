# Every limit of the nonisolated part

Fix an even integer $N_0=2B$. At order $N=N_0L^2$, where $L$ is odd, let $\mathcal A_L$ be all nonisolated square prototiles scaled individually to diameter one. Write $\Phi(t,z)=T(e^{2t},z)$ in the [sphere coordinates](Joint-Approximation.md), and for a closed set $E\subset\mathbb R$ put

$$
\mathcal S(E)=\Phi(E\times[0,1])\cup\{\sigma\}.
$$

Here $\sigma$ is the unit segment. Let $J_0=J$ if $N_0$ is a square and $J_0=\varnothing$ otherwise. Define the finite symmetric set

$$
C_B=\{\tfrac12\log B-\log d:d\mid B\}.
$$

**Theorem.** As $L\to\infty$ through odd integers the possible Hausdorff subsequential limits are precisely

$$
\mathcal S(C_B+F)\cup J_0,\qquad
F\subset\mathbb R\text{ closed},\qquad F=-F,\qquad 0\in F .
$$

Every such limit can be attained with strictly increasing, pairwise coprime squarefree $L$, even with least prime factor tending to infinity. Its Hausdorff dimension in the quotient metric is $1+\dim_{\mathrm H} F$.

## Exact layer parameters

Write $D_L$ for all sums $\sum_{p\mid L}b_p\log p$ over the distinct prime divisors with integers $|b_p|\le\nu_p(L)$. Use $D_1=\{0\}$. By the [fixed-square classification](../../Paper/Odd-Congruent-Tilings/square-space.md),

$$
\mathcal A_L=\Phi((C_B+D_L)\times[0,1])\cup J_0 .
$$

Indeed a rectangular parent has dimensions $1/i,1/j$ with $ij=BL^2$, giving $t=\tfrac12\log B+\log L-\log i$. Every $i\mid BL^2$ splits as $ds$ with $d\mid B,s\mid L^2$, by distributing prime exponents even if $B,L$ share primes. The additional arc occurs exactly at counts $4m^2$. The classification is used here only to know that these families exhaust the moving shapes.

The normalized area of $\Phi(t,z)$ is comparable to $e^{-2|t|}$ uniformly in $z$. Its distance to $\sigma$ is bounded by twice its area, by the diameter argument. The reverse bound up to a constant follows because the area of the $\delta$-neighborhood of a unit segment is $2\delta+\pi\delta^2$. In particular adding $\sigma$ to $\mathcal A_L$ changes it by $O_B(L^{-2})$, using the largest parameter $\tfrac12\log B+\log L$.

## Necessity by compactness

Adjoin one point $\infty$ to the real line, identifying the two escapes to infinity. On this compact metric space extract a Hausdorff convergent subsequence of $D_L\cup\{\infty\}$. Its finite part $F$ is closed, symmetric and contains zero. Translations by constants in $C_B$ extend continuously fixing $\infty$, and $\Phi$ extends continuously by sending $\{\infty\}\times[0,1]$ to $\sigma$. Taking products with a fixed interval, finite unions, and continuous images respects Hausdorff convergence on compact sets. This proves the necessary form of every limit.

## Prescribing the bounded sums of logarithms

It suffices to approximate any finite symmetric target $\{0,\pm s_1,\ldots,\pm s_k\}$ in a bounded window containing it, while all other sums escape the window. For $k=0$ choose one large prime. Otherwise take a $d\times k$ matrix $A$, $d=2k^2$, whose rows are all $\pm e_i$ and all $\pm e_i\pm e_j$ for $i<j$ with independent signs. Denote its columns by $v_i$. Then

$$
\operatorname{col}(A)\cap\{-1,0,1\}^d=\{0,\pm v_1,\ldots,\pm v_k\}.
$$

If $Aa$ belongs to the cube, the single-coordinate rows force each $a_i$ to be $0,1$ or $-1$. Two nonzero entries would give a row of value two. The converse follows directly.

The all-ones vector lies in $\ker A^{\mathsf T}$. For any other cube vector $b$ outside the column space, $b\cdot w=0$ cuts out a proper hyperplane in this kernel. A finite union of proper hyperplanes cannot fill a relatively open neighborhood of the all-ones vector. Choose $w$ in the kernel with all coordinates positive avoiding them, and choose $a\in\mathbb R^d$ with $A^{\mathsf T}a=(s_1,\ldots,s_k)^{\mathsf T}$ using full column rank.

For large $\lambda$ choose distinct odd primes such that

$$
\log p_\ell=\lambda w_\ell+a_\ell+o(1),\qquad 1\le\ell\le d .
$$

The only prime-distribution input is the prime number theorem in the form that every fixed relative interval $[x,(1+\epsilon)x]$ contains arbitrarily many primes for all sufficiently large $x$. First fix the required accuracy and choose $\lambda$ large enough for every coordinate, excluding earlier choices even for coincident targets.

For $L=\prod_\ell p_\ell$ the possible sums are exactly $b\cdot(\log p_\ell)_\ell$ for cube vectors $b$. The columns and their negatives give the desired targets within arbitrarily small error. Every other nonzero cube vector has a nonvanishing coefficient of $\lambda$, so all such values leave the window. Finiteness gives simultaneous control.

For step $j$ take a finite symmetric $1/j$-net of $F\cap[-j,j]$ containing zero. Perform this construction in the window $[-j-1,j+1]$ to accuracy $1/j$, with all new primes greater than $j$ and the preceding product. Each point of $F$ is approximated along the sequence. Any bounded convergent choice of sums has limit in $F$. Together these give convergence after adjoining $\infty$, completing the realization.

## Testing a proposed limit

For a compact candidate $K$ read off the slice

$$
E=\{t:\Phi(t,1/2)\in K\},\qquad
F_*=\bigcap_{c\in C_B}(E-c).
$$

It is necessary and sufficient that

$$
K=\mathcal S(E)\cup J_0,\qquad E=-E,\qquad C_B\subseteq E,\qquad E=C_B+F_*.
$$

The interior slice is injective, disjoint from $J$, and its inverse image of $K$ is closed in the line. If $E=C_B+F$ then $F\subseteq F_*$ and $C_B+F_*\subseteq E$ by definition. Conversely symmetry of $E,C_B$ gives symmetry of $F_*$, and $C_B\subseteq E$ gives $0\in F_*$. The theorem applies. This also proves that $F_*$ is the largest possible choice. For $B=2$, writing $a=(\log2)/2$, the slice $\{-6a,-a,a,6a\}$ is impossible because $6a$ has no companion at distance $2a$.

## Dimension in the shape metric

On $[-R,R]\times[\eta,1-\eta]$ with $0<\eta<1/2$, the map $\Phi$ is bi-Lipschitz. Bounded derivatives of the normalized vertices give the forward estimate, even up to the endpoints in $z$. For the reverse estimate align two shapes at Hausdorff distance $\delta$. At each vertex $P$ of the first polygon the bisector $n$ of its outer normal cone satisfies $n\cdot(P-Y)\ge\gamma\|P-Y\|$ for every point $Y$ of the polygon, with $\gamma>0$ uniform on the compact parameter window. Take an extreme vertex $Q$ of the other polygon maximizing $n\cdot Q$. Its support value differs by at most $\delta$ and some $Y$ lies within $\delta$ of $Q$. Hence $\|Q-P\|\le(1+2/\gamma)\delta$. For small $\delta$ these four matches are distinct. The two legs remain uniformly away from parallelism, so the matched bases are recognized. Their lengths and height vary by $O(\delta)$, recovering $t,z$ to the same precision. Compactness handles pairs at larger distances.

For a bounded nonempty subset $E'$ of the line and a nontrivial bounded interval $I$, $\dim_{\mathrm H}(E'\times I)=1+\dim_{\mathrm H}E'$. For the upper bound subdivide each covering interval of length $l$ into a strip of $O_I(1/l)$ squares of side $l$ along $I$. For the lower bound slice a cover of diameters $d_i\le\delta$ at each coordinate of $I$ and integrate. This gives $\sum_i d_i^{s+1}\ge |I|\mathcal H^s_\delta(E')$ for $s<\dim_{\mathrm H}E'$. A single vertical interval supplies the zero-dimensional case. Apply these estimates to countably many bounded parameter windows. Finite translates preserve dimension, $\sigma$ is one point and $J_0$ contributes at most one dimension. The formula follows.

For example $F=\{0\}$ gives dimension one. For $0<s<1$ take the two-end Cantor set in $[0,1]$ with contraction ratio $2^{-1/s}$ together with its negative, giving dimension $1+s$. Taking $F=[-1,1]$ gives dimension two without filling the sphere.
