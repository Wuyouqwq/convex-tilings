# 凸分割与相似铺砌

**Wuyouqwq** · [English](README.md) · [三篇论文](Paper/README.md) · [专题索引](Proofs/README.md) · [复算说明](Code/Dyadic-Areas/README.md) · [引用](citation.bib)

把矩形分成奇数个全等凸块，每块还能是什么形状？如果放宽为相似，允许各块大小不同，面积又能接近到什么程度？

![从左到右依次为五个全等矩形、达到面积比下界的三个等腰直角三角形、达到二进界的三块斜框铺法。](Figures/three-tilings.svg)

## 一、奇数个全等凸块的刚性

**任意矩形分成奇数个全等凸块，每块都是边平行于外框的矩形。** 允许翻面、部分共边和 T 形接缝。

先读[方向标号短证](Paper/Odd-Congruent-Tilings/odd-rigidity.md)。[完整论文](Paper/Odd-Congruent-Tilings/README.md)还刻画了固定块数下正方形原型空间的连续分支。若允许更换矩形外框，凡能全等铺成某个矩形的凸砖，都能用十二块全等副本铺成某个矩形，且十二是最小的通用块数。

[问题背景与文献](Paper/Odd-Congruent-Tilings/references.md) · [原型空间与连续选铺](Proofs/Prototile-Spaces/README.md) · [可铺块数与尺寸](Proofs/Tiling-Spectra/README.md)

## 二、奇数块相似铺砌离等面积有多远

设一个平行四边形由 $N$ 个相似凸块铺成，原型不是平行四边形。外框可以是矩形。记面积份额为 $p_i$，最大与最小面积之比为 $R$。对任意块数都有 $1/2\in\mathbb Z[p_1,\ldots,p_N]$。若 $N\ge3$ 为奇数，则

$$
R-1\ge\frac4{(N-1)^2}.
$$

等号恰在三块等腰直角三角形、面积份额为 $1/2,1/4,1/4$ 时成立。能否进一步给出统一的 $c/N$ 正下界？[镜像阶梯实铺](Paper/Area-Gaps/09-staircases.md)给出否定答案。矩形和非矩形平行四边形中分别存在奇数块数序列，使 $N(R-1)\to0$，每幅铺法只需两种面积。最优渐近阶仍然未知。

[主定理](Paper/Area-Gaps/00-theorem.md) · [证明目录](Paper/Area-Gaps/README.md) · [固定框、薄框与特定原型](Proofs/Area-Refinements/README.md)

## 三、非矩形平行四边形的二进面积界

沿用第二篇的原型条件，限定外框为非矩形平行四边形。对面积份额域上任一满足 $\nu(2)=1$ 的加法赋值，均有

$$
\Delta=-\min_i\nu(p_i)\ge1.
$$

每个 $N\ge2$ 均可取等。若面积份额全为有理数，至少一个最简分母为偶数。固定 $N$ 后，对所有可实现面积清单用同一个整系数多项式表示 $2^{-n}$，所需最小总次数为 $n+O_N(1)$。

[主证明](Paper/Dyadic-Areas/README.md)将问题归约到三种角序，两种四边形使用[精确有限计算](Code/Dyadic-Areas/README.md)。其中[五边形禁铺](Paper/Dyadic-Areas/02-pentagons.md)有独立几何证明，适用于包括矩形在内的所有平行四边形。

[赋值定理](Paper/Dyadic-Areas/00-theorem.md) · [最佳次数](Paper/Dyadic-Areas/06-degree.md) · [同一原型的两幅十块铺法](Proofs/Area-Refinements/Area-Contrasts.md)

## 专题与边界

还有[面积域与分母谱](Proofs/Area-Fields/README.md)、[小块数条带](Proofs/Small-Counts/README.md)、[多边形限制](Proofs/Polygon-Constraints/README.md)及[其他推广](Proofs/Extensions/README.md)。其中五块一般多边形和七块正交多边形给出完整条带证明。七块非正交和九块部分收录已证的必要条件。各文中的条件命题保留所需前提。
