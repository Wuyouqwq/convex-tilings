# Convex Tilings

**You Wu** · [English](#english) · [中文](#中文) · [Papers](Paper/README.md) · [Proofs](Proofs/README.md) · [Results](Results/README.md) · [Code](Code/README.md) · [BibTeX](citation.bib)

## English

Can a rectangle be tiled by an odd number of congruent convex pieces that are not rectangles? **No.** In fact, every side of every tile is parallel to a side of the frame. The same conclusion holds for a parallelogram, with the obvious change of shape.

Two questions remain if copies of different sizes are allowed. How close can the largest and smallest areas be? What can the denominators of the areas tell us?

![Five parallel strips, a square cut into three triangles and an oblique parallelogram cut into three triangles.](Figures/three-tilings.svg)

*From left to right, an odd congruent tiling and the equality examples for the real and dyadic bounds.*

### Three main results

In the last two rows, $p_i$ is the fraction of the frame covered by tile $i$. The tiles are similar convex sets other than parallelograms. Reflections and partial side contacts are allowed throughout.

| Question | Result | Proof |
| --- | --- | --- |
| What does an odd count force? | In a parallelogram tiled by an odd number of congruent convex sets, all pieces are parallelograms with sides parallel to the frame. | [Rectangle](Paper/Odd-Congruent-Tilings/odd-rigidity.md) · [Parallelogram](Paper/Odd-Congruent-Tilings/parallelograms.md) |
| How close to equal can the areas be? | For $N=2m+1\ge3$ tiles in any parallelogram, $\max p_i/\min p_i\ge 1+1/m^2$. Equality forces three isosceles right triangles. | [Bound and equality](Paper/Area-Gaps/README.md) · [Constructions](Paper/Area-Gaps/09-staircases.md) |
| How large a power of two is unavoidable? | In a nonrectangular parallelogram, $\Delta=-\min_i\nu(p_i)\ge1$ for every valuation of the area field with $\nu(2)=1$. The bound is sharp for every $N\ge2$. | [Proof by hand](Paper/Dyadic-Areas/Hand/README.md) · [Computer-assisted proof](Paper/Dyadic-Areas/00-theorem.md) |

For rational shares the last statement forces an even denominator in lowest terms, whether the number of tiles is odd or even. For a **rectangle** tiled by similar nonrectangles the sharp bound changes to $1/2$, or $3/4$ if the aspect ratio belongs to $\mathbb Q(\sqrt2)$. See [rectangular frames](Paper/Dyadic-Areas/rectangular-frames.md).

### Further results

- **Which shapes tile a square?** Up to similarity the [closure of the prototile space](Paper/Odd-Congruent-Tilings/closure.md) consists of a sphere, an arc attached at two points and an isolated quadrilateral. That last tile, due to Reid, [first tiles a square in 126 copies](Paper/Odd-Congruent-Tilings/reid.md).
- **Why twelve?** Allow the parallelogram to depend on the tile. Every convex shape that tiles some parallelogram can do so in exactly twelve copies. Twelve is the least common order. The [classification](Paper/Odd-Congruent-Tilings/oblique-frames.md) uses a [pentagon exclusion](Paper/Odd-Congruent-Tilings/oblique-pentagons.md) and [finite checks](Code/Oblique-Frames/README.md).
- **Odd area and the triple angle.** Count designated similar pieces by their integer areas and allow additional pieces. Even a [pentagon cut from a regular hexagon](Paper/Odd-Area/triple-angle.md) can be allowed on its own. For a hexagon of fixed size, [just one tile works for both four and six copies](Paper/Odd-Area/hexagon.md). Compare [one centrally symmetric filler](Paper/Odd-Area/One-Filler.md), [four triangular holes](Paper/Odd-Area/triangular-holes.md) and [the other odd multipliers](Proofs/Polygon-Constraints/Odd-Multipliers.md).
- **Two sizes.** For ratios $1:2$, $1:3$ and $1:5$, the [possible multiplicities](Paper/Area-Gaps/two-sizes.md) can be determined exactly. For isosceles right triangles the equality orders in the [sharp area bound](Paper/Area-Gaps/pell.md) are $3,17,99,577,\ldots$. A Pell equation explains the sequence. The case of a [fixed right triangle](Paper/Area-Gaps/refinements.md) leads to different asymptotic questions.

### Can you recover the seams?

![Two tilings of a square by 27 congruent rectangles with the same multiset of distances between tile centers.](Figures/same-distances.svg)

Each tiling has 27 centers. Knowing **where the centers are** recovers the entire square and every seam. Knowing all **351 distances**, even with their multiplicities, does not distinguish these two tilings. The central three tiles have turned through a right angle.

[Reconstruction](Paper/Odd-Squares/Centers.md) · [The two distance lists](Paper/Odd-Squares/Distances.md) · [Why 27 is first](Paper/Odd-Squares/Grids.md) · [Why 135 is different](Paper/Odd-Squares/Turns.md)

### Reading and verification

[Five papers](Paper/README.md) give extended proofs. [Seven groups of shorter arguments](Proofs/README.md) cover individual questions. The [catalogue](Results/README.md) has 14 overlapping subject guides and 308 topics. It records 7,118 statements and examples, 4,130 proof ideas and intermediate steps, and 377 questions and verification tasks. Some questions have answers. A catalogue entry may state a conditional result or describe a calculation whose certificates still need checking.

The [programs](Code/README.md) reproduce specific constructions and exclusions, including [shorter checks for the dyadic bound](Paper/Dyadic-Areas/reductions.md). The [scope notes and corrections](Guide/Scope-and-corrections.md) identify outstanding dependencies. These are research manuscripts. The longer arguments have not all been checked independently. AI tools assisted in the research, preparation of the English text and verification code.

For prior and related work see the [references](Paper/Odd-Congruent-Tilings/references.md). The work on odd rectangle tilings with Yubei Xiang is acknowledged in the [triple-angle chapter](Paper/Odd-Area/triple-angle.md). To cite a particular result, use [the paper's entry](citation.bib) or give the catalogue identifier and the commit hash.

---

## 中文

把矩形分成奇数个全等凸块，能不能有一块不是矩形？**不能。** 每块的边还必须与外框平行。把外框换成平行四边形，得到的也都是与外框同向的平行四边形。

如果只要求各块相似，大小可以不同，问题就变了。最大块和最小块的面积能有多接近？把外框的面积记作一，各块面积的分母又有什么限制？

### 三个主结果

下表后两行中，$p_i$ 表示第 $i$ 块占外框的面积比例，各块是彼此相似的凸集，且都不是平行四边形。全文允许翻面、局部共边和 T 形接缝。

| 问题 | 结论 | 证明 |
| --- | --- | --- |
| 奇数块全等分割 | 平行四边形分成奇数个全等凸块，每块必为与外框同向的平行四边形。 | [矩形短证](Paper/Odd-Congruent-Tilings/odd-rigidity.md) · [一般平行四边形](Paper/Odd-Congruent-Tilings/parallelograms.md) |
| 面积相差多少 | 对任意平行四边形，若 $N=2m+1\ge3$，则 $\max p_i/\min p_i\ge 1+1/m^2$。只有三块等腰直角三角形才可能取等。 | [下界与等号](Paper/Area-Gaps/README.md) · [逼近等面积的构造](Paper/Area-Gaps/09-staircases.md) |
| 二进面积界 | 外框为非矩形的平行四边形时，对面积比例所生成的域上每个满足 $\nu(2)=1$ 的赋值，都有 $\Delta=-\min_i\nu(p_i)\ge1$。每个 $N\ge2$ 都可取等。 | [纯手证](Paper/Dyadic-Areas/Hand/README.md) · [计算机辅助证明](Paper/Dyadic-Areas/00-theorem.md) |

最后一条对块数没有奇偶限制。特别地，如果各块面积比例都是有理数，至少有一个最简分母是偶数。若改用矩形外框，砖为相似的非矩形凸块，则锐界降到 $1/2$。框比属于 $\mathbb Q(\sqrt2)$ 时，包括正方形在内，锐界为 $3/4$。见[矩形情形](Paper/Dyadic-Areas/rectangular-frames.md)。

### 从主问题往下读

- **什么形状能铺正方形？** 按相似归类，所有可铺原型的[闭包](Paper/Odd-Congruent-Tilings/closure.md)由一个球面、一条两端接在球面上的弧和一个孤立点组成。孤立点是 Reid 四边形，它铺正方形[最少需要 126 块](Paper/Odd-Congruent-Tilings/reid.md)。
- **为什么是十二块？** 凡是能全等铺成某个平行四边形的凸块，都能用十二块铺成某个平行四边形。允许每种砖另选外框，十二是最小的统一块数。见[四边形分类与一般凸块推论](Paper/Odd-Congruent-Tilings/oblique-frames.md)、[斜框五边形排除](Paper/Odd-Congruent-Tilings/oblique-pentagons.md)和[复算程序](Code/Oblique-Frames/README.md)。
- **奇数面积与三倍角。** 只要求指定相似砖的整数面积之和为奇数，还可以允许额外的补片。把正六边形分成三个全等五边形，[单取其中一枚](Paper/Odd-Area/triple-angle.md)也能作补片。给定一个完整的正六边形，[能分别用四块和六块补成矩形的砖只有一种](Paper/Odd-Area/hexagon.md)。另见[单枚中心对称补片](Paper/Odd-Area/One-Filler.md)、[四个正三角形内孔](Paper/Odd-Area/triangular-holes.md)和[其余奇数倍角](Proofs/Polygon-Constraints/Odd-Multipliers.md)。
- **两种大小。** 面积比为 $1:2$、$1:3$ 或 $1:5$ 时，可以[完整刻画两种砖各能取多少块](Paper/Area-Gaps/two-sizes.md)。换成等腰直角三角形，[锐界的等号块数](Paper/Area-Gaps/pell.md)依次为 $3,17,99,577,\ldots$，由佩尔方程给出。另见[固定直角三角形后的估计](Paper/Area-Gaps/refinements.md)。

### 擦掉接缝，还能复原吗？

![两幅正方形分割，中央三块砖转过了直角。](Figures/same-distances.svg)

两幅图各有 27 块。知道所有重心的位置，就能复原整个正方形和每一条接缝。只知道全部 351 个重心间距离，连同每个距离出现的次数，却分不清这两幅图。

[重心复原](Paper/Odd-Squares/Centers.md) · [等距多重集](Paper/Odd-Squares/Distances.md) · [为何首次非网格是 27 块](Paper/Odd-Squares/Grids.md) · [为何到 135 块才可能转不回去](Paper/Odd-Squares/Turns.md)

### 查阅与复算

英文正文分为[五篇长文](Paper/README.md)和[七组专题证明](Proofs/README.md)。[成果总表](Results/README.md)按十四个方向组织 308 个专题，共收录 7,118 条陈述与例子、4,130 条证明思路与中间步骤、377 个研究或核验问题。表中包含条件结论、计算记录和已有答案的问题。

[程序与复算说明](Code/README.md)列出各项计算的范围，包括[二进面积界的缩短计算](Paper/Dyadic-Areas/reductions.md)。[勘误与适用范围](Guide/Scope-and-corrections.md)说明哪些结论仍需补证或复核。这些研究稿中的长证明尚未全部独立通核。研究、英文整理与核验程序的编写使用了 AI 工具。

[参考文献](Paper/Odd-Congruent-Tilings/references.md)列出相关工作。与 Yubei Xiang 合作的矩形奇数分割研究见[三倍角一章](Paper/Odd-Area/triple-angle.md)的说明。引用时可使用[各篇的 BibTeX](citation.bib)，或注明条目编号和提交版本。
