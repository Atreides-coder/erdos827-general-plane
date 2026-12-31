# Erdős 827 五锚十三点的 Lean 形式化

目标是 `E827.FiveAnchor.FiveAnchorThirteen`。固定 $P(t)=(t,1/t)$ 在 $t=1/2,1,2,3,-3$ 的五点，证明任何包含它们的十三点一般位置集有一个五点子集，其十个三角形外接圆半径两两不同。一般位置与外接圆半径沿用原题定义。[现有计算机辅助证明](../Erdos827-固定五锚排除十三点.md)

## 已通过的 Lean 模块

| 模块 | 核验内容 |
| --- | --- |
| `Geometry`、`Finite`、`Scale` | 欧氏半径与共线、共圆恒等式，五组计数及整数坐标归一化 |
| `WindowCheck`、`WindowGuards`、`SupportCheck` | 两窗口 90 个因式分解及 13 个禁因子，公共因子分裂为 18 条实支撑 |
| `ProjectionBatch0`–`ProjectionBatch71`、`ProjectionCover`、`Reduction` | 1,430 个因子对全部覆盖，两向共 2,860 条 Bézout 等式。任一坏集的新增点落在支撑曲线或统一的有限投影集上 |
| `Conic`、`SupportChart`、`SupportPairs`、`SupportWindow` | 18 条支撑的完整有理参数化与圆、直线的占用界，同组约化为 31 种曲线配对，双活动点的窗口等式与一般位置条件 |
| `RootIsolation`、`RootBatch0`–`RootBatch23` | 185 个整系数多项式的完整实根覆盖，815 个隔离区间各含一个根。空隙及两条无界尾部也核验 |
| `RootPairCover`、`SupportPairRoots` | 499 个点对候选的根索引、参数唯一性、齐次分母非零及实际落在指定支撑上。第三点重复已有圆或直线支撑的 733 种情形可由一般位置排除 |
| `CurveWeights` | 若坏集有额外的 $xy=1$ 点，其参数平方来自 24 个隔离区间。全体实际曲线候选至多 48 点 |
| `JoinedRadicals` | 把支撑方程的两个根式表示到同一个至多四次的系数域所需的精确恒等式 |
| `ModularProjection` | 用原始次数的 Sylvester 矩阵和经核验的模逆矩阵排除共同实根 |
| `SupportCircleLine` | 支撑 10 与 17 配对的九个非恒等窗口已核验 405 条因式分解和 39 条禁因子整除等式，另一个窗口已核验恒等碰撞。九个窗口的零因子约束已接回几何 |
| `SupportProjectionCover`、`RationalFiber` | 每个首窗因子可使用各自的第二窗口进行消元。有理参数可通过两个完整实根盖互不相交来排除 |
| `SupportCircleLineFiberData` | 在支撑 10 与 17 的配对中，固定圆的弦斜率参数为 $-7/6$，用两个窗口核验共 80 条有理消元等式。其 59 与 50 个实根区间互不相交，排除此参数 |
| `CircleLineProjectionBatch0`–`CircleLineProjectionBatch39`、`SupportCircleLineProjection` | 支撑 10 与 17 的两个非恒等窗口共有 1,560 个交叉因子对。3,120 条精确投影等式给出这组曲线配对的完整有限参数盖 |
| `WindowIntersection`、`ModularWindowCut` | 从各窗口提取单坐标多项式，对两整批因子在有限域上核验 Bézout 等式，并检查原始次数保持，从而在实数域排除共同根 |
| `CircleLineCut0`–`CircleLineCut45`、`SupportCircleLineExcluded` | 4,593 行单轴消元与 67 次因子集合分离。直线参数只能取 $36,12/7,11,-4,-9,-54,6,-6$。前六个值被其它窗口排除，最后两个值落在原双曲线上。完整排除曲线对 $(10,17)$ |
| `CircleLineThirdTargets` | 这项排除在 499 对候选中增加 13 个第三支撑禁例，连同已证的占用界共 746 项 |
| `DiagonalWindows`、`DiagonalCircle11`、`DiagonalCircle12`、`DiagonalCircleDegeneracies` | 两个邻近配对各有九个窗口、405 个碰撞因式分解、37 个禁因子。核验了后续筛选用到的三个点重合等式 |
| `RadicalNorm`、`RadicalBlocks` | 一个或两个平方根的系数范数能将消元化为整系数等式。31 种起始配对中 23 种有理，另 8 种的两条曲线使用同一平方根 |

[499 对原始候选](./same_group_candidate_data.json)以支撑编号、多项式系数、实根索引记录。Python、FLINT、SymPy 提出证书，Lean 用精确整数等式和实数不等式核验。表中实根与几何坐标的核验给出了候选表示。证明表覆盖所有同组点对、以及排除其它第三支撑，仍需下面的证书。

在原始坐标下，`circle_diagonal_forces_good_five` 给出以下七点结论。在五锚和两个不同新增点组成的一般位置集合中，若新增点都在 $xy=1$ 外，一点在 $(x-3/4)^2+(y+3/4)^2=25/8$ 上，另一点在 $y=x$ 上，则这七点中有五点的十个外接圆半径两两不同。

## 完整定理尚需的证书

- 从已经排除的支撑配对 $(10,17)$ 继续，对其它 30 种同组曲线配对完成消元和必要的几何排除。进一步把这些有限覆盖接到 499 对候选的完备性证明，再核验其它第三支撑上的联合相容条件。
- 从精确曲线外候选核验一般位置排除及剩余七条相容边，证明无新增双曲线点时最多只有一个新增点离开全部支撑。
- 对原双曲线上有新增点的情况，把已核验的参数候选与全平面的有理和无理参数扩张证书连接，证明十二点上界。

## 本地复核

使用 `E827Submission` 固定的 Lean 4.35.0 和 Mathlib。构建只写临时目录。

```sh
sh E827FiveAnchorLean/replay.sh all
```

`core` 构建通用模块、曲线参数证书与支撑 10、17 的窗口证书，`roots` 添加 499 对的实根与几何表示，`projections` 添加两窗口有限投影盖及支撑 10、17 的联合投影盖。可用 `circle-line` 单独复核圆与对角线的消元。可通过环境变量 `E827_JOBS` 设定并行批次数，默认四个。

数据生成入口为 `generate_windows.py`、`generate_supports.py`、`generate_projections.py`、`generate_root_covers.py`、`generate_curve_weights.py`、`generate_support_window_example.py --all`、`generate_circle_line_fiber.py` 、`generate_circle_line_projection.py`、`generate_circle_line_cuts.py` 等。它们需要 python-flint 0.9.0，部分还需要 SymPy 1.14。已保存的数据可直接给 Lean 重放。

## 12 月 3 日暂停位置

本轮本地验证队列已停止。固定五锚十三点定理尚未完成 Lean 核验，尚未送审。

- 已核验支撑对 (10,17) 的完整排除，以及七个支撑点在五组中强制出现三个不同的同组点对端点（见 `SevenSupportReduction.lean`）。
- 原始候选表共 499 行、825 个不同端点引用。独立的整数区间检查 `check_finite_endpoint_compatibility.py` 把 339900 个无序端点配对压到 437 条可能边；39 个剩余的行与第三端点组合全部含同一几何点的两个表示。此整表检验尚未在 Lean 中完成。
- 支撑对 (0,5) 的十行已有 Lean 核验的实根配对和对应平移等式。该支全部 51 份消元中已完成 8 份。支撑对 (11,17)、(12,17) 分别完成 30/49、27/48 份消元，各自总定理仍待验证。
- 下次优先单进程续验已有证书。局部 Lean 构建缓存在系统临时目录，源文件及生成入口已保存在本目录。
