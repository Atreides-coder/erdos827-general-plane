# 三秩反例的相容性问题

相似归一两个点后，剩余坐标对有理数域的超越次数称为形状秩。它与同半径的三角形数量是两个不同的量。四点内出现同半径三角形称为该面有标记。五点组可以没有标记而仍然坏，例如两枚等半径三角形恰好共用一个顶点。

## 已用的归约

这里假设十三点一般位置、每个五点组都坏、形状秩三，并附加两个限制。

1. 不存在五个四点面都带标记的五点组。
2. 任意五枚按公共点连通的同半径三角形，至少使用十个点。

在这些假设下，[分散取等排除](../research/Erdos827EqualityClosure.md) 和 [五枚共点归约](../research/Erdos827EqualityJoint.md) 迫出共点结构。其九个用满五点的比较都在零标记窗口里。[动点论证](../research/Erdos827WingMotion.md) 给出局部形状秩条件。[全局联动](../research/Erdos827WingBudget.md) 迫使出现下列情形之一。

- 同一个半径分量从一条恰含五个给定点的直角双曲线和一条恰含六个给定点的直角双曲线各获得一枚翼。
- 五人曲线与不同的半径分量交替成环。沿环，同一曲线使用不同的单点和它的中心对称点对组成被动三角形。

## 怎样检验剩下的五点组

[联合计数](../research/Erdos827JointBudget.md) 指出，若涉及五人曲线的原始正得分分量有 $N^+$ 个，至少 $\lceil N^+/5\rceil$ 个需要由其它分量提供的混合比较。这个计数允许分量之间彼此补足。具体八个点上还有[覆盖费用界](../research/Erdos827JointCycleCover.md)。

最短的交替环中，同两条五人曲线向两个不同分量供翼。[中心约束](../research/Erdos827JointCycle.md) 排除了共用同一个反足端点作中心的情形。若还共享第三个单点，先看[三处匹配](../research/Erdos827Junction.md)、[奇异线性系统](../research/Erdos827SingularCenters.md)、[两张旧表](../research/Erdos827JointCross.md) 和 [45 种比较的穷尽划分](../research/Erdos827JointLast.md)。

**共享三个单点的四边环已排除。** [六锚限制](../research/Erdos827JointCFGeometry.md) 把二十枚三角形的十六个值固定为四对重复及十二个单值。由此将第五窗剩余的八种比较与各自用到的窗口联立。[共同半径的两个二次式](../research/Erdos827JointCFClosure.md) 排除了最后两类命中。该局部证明是计算辅助结果。[独立小核验](../research/Erdos827JointCFCheck.py) 检查标签与 32 个测试点，完整分解需另行运行。

只共享两名单点时，[同一动点的五窗检验](../research/Erdos827JointSSCore.md)也迫使六锚恰有十六个半径。两条曲线各剩九扇必须用到各自第三单点的窗口。

## 恰共两个单点的短环

[Dot 的研究资料](../research/dot/2026-12-31/README.md)提供了圆盘、中垂弦及外心反射的比较。这里先将其用于[非极大半径的圆弧计数](../research/Erdos827JointDisk.md)和[共用两位标记者的方向约束](../research/Erdos827JointCone.md)。六锚本身可以同时实现全坏与两个被动半径恰为最大、次大。还须加入曲线上各自的第三单点。

取六锚的归一实坐标域 $K$。由[非直角检验](../research/Erdos827JointSSAngle.md)、[次数上界](../research/Erdos827JointSSDegree.md)及[三次排除](../research/Erdos827JointSSCubic.md)，任一第三单点 $u$ 对 $K$ 的次数属于 $\{1,2,4\}$。三次排除覆盖该环的两种参数投影。它不需要把早期[正则特化](../research/Erdos827JointCycleSS.md)的所有边界当作已排除。

四次时，[六条曲内边不能命中旧值](../research/Erdos827JointSSPure.md)。[九窗与共同外心](../research/Erdos827JointSSFour.md)迫使对应的扩张由两个独立平方根生成。只有三或四条跨边命中旧值，每个端点至多参与两条。各对相接命中边给出的四个共轭点必须一致，而且都落在同一条曲线上。

**仍待解决。** 上述四个共轭点的相容性，以及一次和二次补点都未判定。更长的环、混合供给和本页两项附加限制以外的三秩情形也仍需处理。
