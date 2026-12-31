# 同一顶点的等半径三角形，圆弧相交与更大半径的代价

本篇使用 Dot 的[圆盘幂比较](https://github.com/Atreides-coder/erdos827-general-plane/blob/main/research/dot/2026-12-31/proofs/bad13_extremal_radius_acute_disk_lemma.md)和[中垂弦模型](https://github.com/Atreides-coder/erdos827-general-plane/blob/main/research/dot/2026-12-31/proofs/bad13_max_radius_odd_n_link_paths.md)，给[五枚共点分量](./Erdos827WingBudget.md)加入不要求半径全局最大的限制。所有点在欧氏平面，无三点共线、无四点共圆。前两节不要求形状秩三或全坏。第三节给出六锚可以同时实现两种局部最大值的精确对照，未排除完整三秩分支，未作 Lean 形式化。

## 1. 异翼之间的四个交叉半径

取 $R(xcd)=R(xef)=K$，$x,c,d,e,f$ 互异。假设四个交叉半径 $R(xij)$，$i\in\{c,d\},j\in\{e,f\}$ 均不等于 $K$。在[两翼所用的零标记窗](./Erdos827JointCycle.md)中该条件自动成立，例如 $xce=xcd$ 会标记 $xcde$。记 $A=cd,B=ef$。取圆 $\Gamma$ 的圆心为 $x$、半径为 $K$。对每名叶子 $i$，记
$$
 I_i=\{s\in\Gamma: |s-i|\le K\},\qquad C_i=\Gamma\text{ 所围闭圆盘与 }xi\text{ 中垂线的交段}.
$$
若 $|xi|=2K$，其余两名异翼叶子都给 $R(xij)>K$，由扩展正弦定理和交叉半径不等于 $K$ 立即得出。以下假设四个 $|xi|<2K$。$I_i$ 是小于半圆的正长闭弧，其两端就是 $C_i$ 的端点。两个中垂弦的公共端点只有在对应三角形半径等于 $K$ 时才存在。两弦在内部相交等价于半径小于 $K$，不相交等价于半径大于 $K$。这是因为两条中垂线唯一的交点就是外心。

对 $A$，$C_c,C_d$ 共端 $p$，即三角形 $xcd$ 的外心。另两端记作 $c',d'$。定义 $G_A$ 为从 $c'$ 到 $d'$ 不含 $p$ 的开弧，$\lambda_A$ 为其弧度。$B$ 同理，记公共端点 $q$。记
$$
 \sigma_A(i)=\mathbf1_{\{|p-i|<K\}},\qquad
 b_A=\mathbf1_{\{\det(p-x,c-x)\det(p-x,d-x)<0\}}.
$$
也就是当 $I_c,I_d$ 从 $p$ 沿相反方向伸出时 $b_A=1$。不要只用 $x$ 处是否钝角定义 $b_A$，锐角三角形也可能给 $b_A=1$。

**圆弧判据。** 令 $g_x(A,B)$ 为四个交叉半径中严格大于 $K$ 的个数。

1. $q\in G_A$ 当且仅当 $\sigma_B(c)\mathbin{\oplus}\sigma_B(d)\ne b_A$，这里 $\oplus$ 表示模二相加。若成立，则 $j=e,f$ 各自至少有一个 $i=c,d$ 给 $R(xij)>K$，所以 $g_x(A,B)\ge2$。交换 $A,B$ 也成立，两个下界不能直接相加。
2. 若 $G_A\cap G_B\ne\varnothing$，则 $g_x(A,B)\ge1$。
3. 总有 $\lambda_A\ge2\arcsin(|cd|/(2K))$。

**证明。** 在 $\Gamma$ 上比较点 $s$ 是否分别属于 $I_c,I_d$。避开 $p,c',d'$，这给出一对零一值。若两弧从 $p$ 反向伸出，其内部不交，$G_A$ 上的值对为 $(0,0)$，别处恰有一个 1。若同向伸出，两弧相套，$G_A$ 上恰有一个 1 且只有一种次序，别处两个值相等。因此恰在 $G_A$ 出现的那一种值对，在删去 $p,c',d'$ 的圆周上找不到逐位取反的值对。取 $s=q$ 得第一项的等价式。对任一 $j=e,f$，若弦 $C_j$ 同时穿过 $C_c,C_d$ 的内部，它的两端对 $I_c,I_d$ 的值必须逐位相反。因此只要 $C_j$ 有一端在 $G_A$，这两次相交中至少一次不成立，即有一个更大的半径。特别地，若 $q\in G_A$，这对 $e,f$ 都成立。

若 $g_x(A,B)=0$，上述论证说明 $G_A$ 不含 $C_e,C_f$ 的任何端点，反向也成立。两条开弧的四个端点互异，因此两弧不交。最后，$c',d'$ 是 $p$ 关于两条过 $x$ 的直线 $xc,xd$ 的反射。于是 $|c'd'|=2K\sin\angle cxd=|cd|$，取小弧即得第三项。证毕。

## 2. 五枚共点分量与两个相遇处

设 $M$ 是 $x$ 处若干枚等半径三角形的对边，要求不同对边彼此没有公共端点，且跨边各个交叉半径都不等于 $K$。例如对 $xya,xyb,xcd,xef,xgh$，可取 $ya,cd,ef,gh$ 或 $yb,cd,ef,gh$，不把两张表的代价相加。把 $M$ 的端点集记为 $V(M)$。在无直径例外时有
$$
 \#\{ij\in\tbinom{V(M)}2:R(xij)>K\}
 \ \ge\ \sum_{\{A,B\}\subset M}
 \max\!\left\{\mathbf1_{G_A\cap G_B\ne\varnothing},
 2\mathbf1_{p_B\in G_A\ {\rm or}\ p_A\in G_B}\right\},
$$
其中 $p_A$ 表示该翼外心，求和遍历无序异翼对。因为每对叶子确定唯一一对翼，右边没有重复扣费。若全部交叉半径小于 $K$，则
$$
 \sum_{ij\in M}\arcsin(|ij|/(2K))<\pi.
$$
这是因为各开弧互不相交，端点互异，且至少留有正长空隙。

**共边两枚的附加内外关系。** 若全点集至少有五人且 $K$ 是整套点的全局最大值，按 Dot 的[短边同钝顶点](https://github.com/Atreides-coder/erdos827-general-plane/blob/main/research/dot/2026-12-31/proofs/bad13_max_radius_barycentric_fans.md)与最长边互易性，$xya,xyb$ 或都钝于 $x$，或都不钝于 $x$。全局最大三角形严格钝，故此时 $b_{ya}=b_{yb}$，两者恰为是否钝于 $x$ 的指标。事实上，对过 $x$ 的圆，若另两顶点在过 $x$ 的直径两侧，则两处角均锐，反之亦然，这是圆周角定理。于是每枚 $A=cd,ef,gh$ 都有
$$
 \sigma_A(a)=\sigma_A(b)=\sigma_A(y)\mathbin{\oplus} b_{ya}.
$$
这个推论只在最大值假设下使用。第一节的圆弧判据无需这个假设。

**两中心。** 在[恰共两名单点的六锚表](./Erdos827JointSSCore.md)里，$x,L$ 同时使用对边 $cd,ef$，半径分别为 $K,J$，交换后可设 $K>J$。对 $z=x,L$ 分别构造上节两条弧和两组内外值，半径取 $K_z=K,J$。将第一节的右端下界，即上一求和式中的单项，记为 $h_z$，若出现直径例外直接取 $h_z=2$。六锚二十枚三角形中严格超过 $J$ 的枚数至少是
$$
 2+h_x+h_L
 +2\,\mathbf1_{R(xLc)>J}+2\,\mathbf1_{R(xLe)>J}.
$$
首项是两枚 $K$ 翼。两中心的交叉三角形用到的标签不同，既不含 $xL$ 又不含完整反足对。末两项来自 $xLc=xLd$ 和 $xLe=xLf$。同样地，严格超过 $K$ 的枚数至少为 $h_x+2\mathbf1_{R(xLc)>K}+2\mathbf1_{R(xLe)>K}$。这两个界未计纯端点三角形，也不假定 $J$ 处已经满足最大值条件。

## 3. 六锚的精确对照

以上限制不能单凭六锚表迫使出现比 $K$ 更大的三角形。甚至 $K,J$ 可以恰为这六人所给的最大和第二大半径。取
$$
 \begin{aligned}
 x&=(0,0),\qquad L=(1,0),\\
 c&=(2007706,-697818)/1463905,\qquad d=(-62,66)/205,\\
 e&=(-1323782,-688974)/10447945,\qquad f=(634,78)/505 .
 \end{aligned}
$$
二十个三角形恰有十六个半径。写 $r$ 为外接圆半径平方，仅有的重复为
$$
 \begin{aligned}
 r(xcd)=r(xef)&=4,\qquad r(Lcd)=r(Lef)=9/4,\\
 r(xLc)=r(xLd)&=205/242,\qquad r(xLe)=r(xLf)=505/338.
 \end{aligned}
$$
其余十二项各异、均小于 $505/338$。六个五点组均恰有一项重复。以下标准库代码用整数和有理数核验，四点共圆将使该四点的四个值全部相同。

~~~python
from fractions import Fraction as F
from itertools import combinations as choose
rows = [(0,0,1),(1,0,1),(2007706,-697818,1463905),(-62,66,205),
        (-1323782,-688974,10447945),(634,78,505)]
P = {i:(F(a,m),F(b,m)) for i,(a,b,m) in zip("xLcdef",rows)}
def norm(a,b):
    return sum((u-v)**2 for u,v in zip(a,b))
def rad2(t):
    a,b,c = map(P.get,t)
    D = (a[0]-c[0])*(b[1]-c[1])-(a[1]-c[1])*(b[0]-c[0])
    assert D
    return norm(a,b)*norm(b,c)*norm(a,c)/(4*D**2)
r = {"".join(t):rad2(t) for t in choose(P,3)}
assert len(set(r.values())) == 16
assert r["xcd"] == r["xef"] == 4 and r["Lcd"] == r["Lef"] == F(9,4)
assert r["xLc"] == r["xLd"] == F(205,242)
assert r["xLe"] == r["xLf"] == F(505,338)
assert sorted(set(r.values()))[-3:] == [F(505,338),F(9,4),4]
for k in (4,5):
    for S in choose(P,k):
        values = {rad2(t) for t in choose(S,3)}
        assert len(values) > 1 if k==4 else len(values)==9
~~~

**三秩也可实现同样的次序。** 上例来自 $K=2,J=3/2$ 和两个单位方向 $p=(133,156)/205,\ q=(217,-456)/505$。取 $cd$ 为圆心 $Kp$、半径 $K$ 的圆和圆心 $L-Jp$、半径 $J$ 的圆的两个交点。换 $p$ 为 $q$ 得 $ef$。上述坐标可直接代入。交点相异且横截。两组圆心关系强制主动等式 $R(xLc)=R(xLd)$ 与 $R(xLe)=R(xLf)$，说明如下。

写 $\theta_{ab}$ 为直线 $ab$ 方向模 $\pi$。过 $x,c,d$ 的圆上，圆心到 $x$ 的方向为 $\phi=\arg p$ 模 $\pi$。圆周角或切弦定理给出 $\theta_{xc}+\theta_{xd}=\theta_{cd}+\phi+\pi/2$ 模 $\pi$。过 $L,c,d$ 的圆同样使用 $\phi$，相减给
$\theta_{xc}-\theta_{Lc}+\theta_{xd}-\theta_{Ld}=0$ 模 $\pi$，即所需等半径。另两端同理。也可把平面看成复数域，曲线 $\operatorname{Im}((z-c)(z-d)/(cd))=0$ 经过 $x,L,c,d$，中心为 $cd$ 中点，$cd$ 在分母中代表复数乘积。它的二次项无迹。若退化成两条相交直线，$c,d$ 同在过中心的一条线上，故 $x,L$ 须在另一条线上，与中点纵坐标非零矛盾。$ef$ 同理。

固定 $J$，小幅改变 $K$ 和 $p,q$ 的两个有理圆参数，使三个实参数在有理数域上代数独立。这里的有理圆参数指用 $t\mapsto((1-t^2)/(1+t^2),2t/(1+t^2))$ 表示方向，$t$ 本身可为任意实数。这样的三元组在任一开盒中存在。两组交点仍存在，所有严格不等式、无三点共线和无四点共圆保持，四个重复半径关系也保持。六锚坐标代数于三个参数，反过来从外心和半径可以代数恢复它们。因 $x,L$ 已作相似归一，所得六锚恰有形状秩三。

此例只检验六锚的局部极值障碍。它没有提供第三单点 $u,v$，也没有提供剩下五人的共点分量，更不构成十三点反例。上述圆弧条件须与这些额外约束联立。
