# 复核指南

本项目尚未解决一般平面的五点问题。文件散列确认下载内容完整。重放程序检查指定计算。数学证明还须核对输入的穷尽性、一般位置、非零分母和特征零提升。

## 从仓库根目录开始

在新的虚拟环境中用 Python 3.10 以上版本，保留断言。基础检查只需标准库。

~~~sh
python3 tools/check_files.py
python3 tools/replay.py
~~~

基础检查含十点旧构造、垂心面计数、交替环、八点窗口权重和六锚限制后的覆盖和 32 个有限域样本的独立几何复算。另含两个中心的六锚有理数对照、次数上界和四次补点的标签递归。十点构造是早期对照。证明一般平面下界 13 使用双曲线十二点构造。

基础检查也复算[末三点恢复](../research/Erdos827-保留四十五组的末三点恢复.md)和[零命中点的分色覆盖](../research/Erdos827-零命中点的共同约束.md)。加上 `--algebra` 会检验[三张删点表与共同圆心](../research/Erdos827-三张删点表与末三点的共同半径.md)的对照、整数公式及 1,600 个结式。

基础检查还复算[十一点两层替换](../research/Erdos827-十一点两层替换与八行恢复.md)和子集计数。单独使用下列选项可复算[至少七十项命中](../research/Erdos827-七锚六候选的七十条跨点命中.md)的整数穷举，需要 C++17 编译器。加上 --algebra 时也复算全坏十二点加入第十三点的区间对照。

~~~sh
python3 tools/replay.py --hits
~~~

含代数的检查采用 python-flint 0.9.0，含[两名单点的六锚限制](../research/Erdos827JointSSCore.md)所用的二十二项齐次次数检验，以及非直角、三次排除与四次曲内命中的消元计算。低重数末步另用 C++17 编译器。

~~~sh
python3 -m pip install python-flint==0.9.0
python3 tools/replay.py --algebra --low-final
~~~

[代数复跑记录](replay-algebra.txt) 对应上面的 `--algebra`。[原复跑记录](replay.txt) 另含低重数末步。低重数末步从 172 张存档表开始，两种扩张搜索均应返回零。重建这些表和更早阶段需按[低重数证明](../research/Erdos827-平面四点固定后的维数归约.md#低重数分支的排除)逐节复跑。另可加 `--large`，额外核验 JointLast 与 JointCFClosure 的两种符号下的多项式分解。该项会占用较多内存。

## Lean 与五锚

[双曲线证明](../research/E827Submission/README.md) 固定 Lean 4.35.0 和 Mathlib 版本，首次构建会下载依赖。只核对方向与垂心引理时，在安装 Elan、Lake 后从根目录执行

~~~sh
cd research/E827Submission
lake exe cache get
lake build Proof.Framework
cd ..
sh E827CheckDirection.sh
~~~

[本地复跑记录](direction.txt) 使用该环境的已有依赖构建，重新编译两个引理文件，并核对七个定理的公理输出。完整的双曲线上下界可按该子项目的说明单独构建。

[固定五锚目录](../research/E827FiveAnchorLean/README.md) 的 `replay.sh` 用上述子项目作依赖。可从 research 目录用 `E827_JOBS=1 sh E827FiveAnchorLean/replay.sh core` 核验核心部分。即使选择 all，范围也止于已实现的模块。旧版 [E827UpperCertificates](../research/E827UpperCertificates/README.md) 使用不同的工具链，应按原说明单独运行。

## 其他计算证书

- [分散半径计数](../research/Erdos827-分散半径的七点集中与替换缺口.md) 附 RUP 证明。部分早期章节还依赖 SAT 验证器、Singular、Node.js、SymPy 或 FLINT 的编译环境。历史命令中的临时目录、工具路径按本机环境调整。
- [四秩复核](../research/Erdos827-四秩旧链复查记录.md)、[三秩无紧支撑证明](../research/Erdos827-三秩混合碰撞必有八点紧支撑.md) 和[动点核验范围](../research/Erdos827WingReview.md)各有前置假设与计算入口。归档不代表本次从头重建了所有结果。
- 每份 ZIP 是独立历史快照，建议在空目录解压。不要覆盖当前研究文件。公开副本清理了归档元数据和本机用户名，已对比压缩包内实际研究文件。散列以本版清单为准。早期脚本可能读写中间数据，重建时宜使用独立工作副本。
- 数学资料按研究用途整理，未附私人交接内容、访问凭据、编译缓存、定时任务或上游投稿工作流。
