# 凸分割

**You Wu** · [English](README.md#english) · [成果总表](Results/README.md) · [论文](Paper/README.md) · [复算程序](Code/README.md)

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

### 另外四个问题

| 问题 | 结论 |
|---|---|
| [允许翻面，面积能接近多少？](Paper/Filled-Area-Gaps/README.md) | 正方形里放奇数 $N$ 块相似的非矩形凸砖，空余处用矩形补齐。记目标砖的最大与最小面积之比为 $R$。只允许保向相似时，$R-1$ 的下确界为 $\Theta(N^{-2})$。允许翻面后降到 $\Theta(N^{-4})$。 |
| [多枚中心对称补片何时仍有刚性？](Paper/Central-Fillers/README.md) | 限制奇数块全等凸砖的角均为 $90^\circ/q$ 的整数倍。对任意中心对称凸补片都能保证全图为框向矩形，当且仅当 $q$ 的奇部不超过七。九是第一个例外。 |
| [次数为何从 8 跳到 2888？](Paper/Area-Polynomials/README.md) | 五块相似非矩形凸砖与矩形补片铺满矩形。用五块砖各自占五砖总面积的份额，以整系数多项式表示 $1/2$。逐图选公式，最坏只需八次。要用同一公式覆盖所有图，最低为 2888 次。 |
| [全等矩形能配出多少对？](Paper/Rectangle-Pairing/README.md) | 选互不重复的砖对，每对合成矩形，各对合成的矩形全等。固定砖的长短比，除 $2:1$ 外总能配出正比例。用 $2\times1$ 骨牌铺边长 $L$ 的正方形，最坏铺法下能配出的最多对数为 $\Theta(L\log L)$。 |

### 单独放一枚正多边形

一枚正六边形和四个全等直角三角形恰好能拼成矩形。如果要求其余的全等凸片有奇数块，哪种正多边形还能做到？[只有正方形](Paper/One-Regular-Polygon/README.md)，而且每块都得是与外框同向的矩形。五边以上的奇数边情形可以一起处理，[正三角形](Paper/One-Regular-Polygon/triangle-case.md)需要单独证明。

把外框固定为正方形，再允许多枚补片，结论会随补片形状改变。

* [两枚中心对称凸补片](Paper/Central-Fillers/contact-perimeters.md)可以互相接触，也可以碰到外框。其余奇数块全等凸片仍迫使整图都是框向矩形。
* 若用一个或多个正三角形作补片，其余奇数块蓝砖全等且凸，[总共最少八块](Paper/Odd-Area/Blue-Minimum.md)。等号图在正方形对称下唯一，五块蓝砖都是 $15^\circ,15^\circ,150^\circ$ 三角形。去掉全等条件，另一个[极值问题](Paper/Odd-Area/Blue-Angles.md)也会得到 $150^\circ$。

### 从主问题往下读

- **什么形状能铺正方形？** 按相似归类，所有可铺原型的[闭包](Paper/Odd-Congruent-Tilings/closure.md)由一个球面、一条两端接在球面上的弧和一个孤立点组成。孤立点是 Reid 四边形，它铺正方形[最少需要 126 块](Paper/Odd-Congruent-Tilings/reid.md)。
- **为什么是十二块？** 凡是能全等铺成某个平行四边形的凸块，都能用十二块铺成某个平行四边形。允许每种砖另选外框，十二是最小的统一块数。见[四边形分类与一般凸块推论](Paper/Odd-Congruent-Tilings/oblique-frames.md)、[斜框五边形排除](Paper/Odd-Congruent-Tilings/oblique-pentagons.md)和[复算程序](Code/Oblique-Frames/README.md)。
- **奇数面积与三倍角。** 只要求指定相似砖的整数面积之和为奇数，还可以允许额外的补片。把正六边形分成三个全等五边形，[单取其中一枚](Paper/Odd-Area/triple-angle.md)也能作补片。给定一个完整的正六边形，[能分别用四块和六块补成矩形的砖只有一种](Paper/Odd-Area/hexagon.md)。另见[单枚中心对称补片](Paper/Odd-Area/One-Filler.md)、[四个正三角形内孔](Paper/Odd-Area/triangular-holes.md)和[其余奇数倍角](Proofs/Polygon-Constraints/Odd-Multipliers.md)。
- **两种大小。** 面积比为 $1:2$、$1:3$ 或 $1:5$ 时，可以[完整刻画两种砖各能取多少块](Paper/Area-Gaps/two-sizes.md)。换成等腰直角三角形，[锐界的等号块数](Paper/Area-Gaps/pell.md)依次为 $3,17,99,577,\ldots$，由佩尔方程给出。另见[固定直角三角形后的估计](Paper/Area-Gaps/refinements.md)。
- **补片的两个计数问题。** 正三角形作补片时，[五块蓝砖之后的下一个奇数是十七](Paper/Odd-Area/Blue-Triangles.md)。改为一枚正六边形，允许自选相似砖形状，[五砖只有七幅图](Paper/Odd-Area/hexagon-counts.md)。
- **原问题的三个延伸。** [任意凸三角形或四边形外框的五边砖排除](Proofs/Polygon-Constraints/All-Quadrilaterals.md)、[佩尔取等数以外的精确下极限](Paper/Area-Gaps/beyond-pell.md)、[斜平行四边形内两种线尺度的次数限制](Paper/Dyadic-Areas/two-scales.md)。

### 擦掉接缝，还能复原吗？

![两幅正方形分割，中央三块砖转过了直角。](Figures/same-distances.svg)

两幅图各有 27 块。知道所有重心的位置，就能复原整个正方形和每一条接缝。只知道全部 351 个重心间距离，连同每个距离出现的次数，却分不清这两幅图。

[重心复原](Paper/Odd-Squares/Centers.md) · [等距多重集](Paper/Odd-Squares/Distances.md) · [为何首次非网格是 27 块](Paper/Odd-Squares/Grids.md) · [为何到 135 块才可能转不回去](Paper/Odd-Squares/Turns.md)

丢失或错放重心时，[唯一复原的锐界](Paper/Odd-Squares/Errors.md)由块数的最小素因子决定。另一道问题要求同时避开贯缝和十字点，奇数块大于一时[最少需要 75 块](Paper/Odd-Squares/Seams.md)。

用 27 根 $1\times3$ 长条铺满 $9\times9$ 正方形，共有 37,160 幅图。每次把若干整砖拼成的真子正方形转过直角，[最远的一对图需要转二十次](Paper/Odd-Squares/Turn-Graph.md)，最短路径却有 4,263,837,488 条。若外框未知、排除平行分条，再擦掉五个重心，[最多有八幅原图](Paper/Odd-Squares/Recovery-Lists.md)与剩余数据相符。

另见[无平行对边四边形在四十块以内的完整谱](Paper/Odd-Congruent-Tilings/ten-tiles.md)、[两幅斜缝方图的全部闭合倍数](Proofs/Polygon-Constraints/Five-Nine-Other-Frequencies.md)。允许凹角的[五块和七块分条](Proofs/Small-Counts/README.md)已列出完整候选证明，仍待独立核读。

### 查阅与复算

想按问题挑选证明，可以从[百条结果选读](Guide/Main-Theorems.md)开始。英文正文分为[十篇长文](Paper/README.md)和[七组专题证明](Proofs/README.md)。[成果总表](Results/README.md)按十四个方向组织 308 个专题，共收录 7,118 条陈述与例子、4,130 条证明思路与中间步骤、377 个研究或核验问题。表中包含条件结论、计算记录和已有答案的问题。

[程序与复算说明](Code/README.md)列出各项计算的范围，包括[二进面积界的缩短计算](Paper/Dyadic-Areas/reductions.md)。[勘误与适用范围](Guide/Scope-and-corrections.md)说明哪些结论仍需补证或复核。这些研究稿中的长证明尚未全部独立通核。研究、英文整理与核验程序的编写使用了 AI 工具。

[参考文献](Paper/Odd-Congruent-Tilings/references.md)列出相关工作。与 Yubei Xiang 合作的矩形奇数分割研究见[三倍角一章](Paper/Odd-Area/triple-angle.md)的说明。引用时可使用[各篇的 BibTeX](citation.bib)，或注明条目编号和提交版本。
