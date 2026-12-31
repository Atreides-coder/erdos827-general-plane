# Erdős #827 · 平面五点问题

**研究进行中。本项目尚未证明一般平面上的 $n_5=13$。** 本仓库收录部分结果、条件性归约、验证程序和研究记录。数学推导及代码使用了 AI 辅助，欢迎逐项复核。

Given 13 points in the Euclidean plane, with no three collinear and no four concyclic, must some five determine ten triangles with pairwise different circumradii? This archive studies the five-point case of [Erdős problem 827](https://www.erdosproblems.com/827). The unrestricted upper bound of 13 remains a target. The special case on a rectangular hyperbola has a separate verified proof. Most notes are in Chinese.

## 结论与证据

| 范围 | 已有材料 | 核验边界 |
| --- | --- | --- |
| 同一直角双曲线 | [独立 Lean 证明](research/E827Submission/README.md) 给出精确阈值 13。十二点反例也给出一般平面的下界 $n_5\ge13$ | [Palomar 登记](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-04-000003&version=1) 与 [已合并 PR #9179](https://github.com/google-deepmind/formal-conjectures/pull/9179) 仅覆盖这个变体。evstki 先前已公布相同结论 |
| 共边碰撞 | [方向、六点禁构型](research/E827Direction.lean) 和 [垂心系统](research/E827Orthocentric.lean) | 局部 Lean 定理。[方向定理的公理记录](research/E827DirectionAxioms.txt) |
| 固定五锚 | [计算辅助论证](research/Erdos827-固定五锚排除十三点.md) 及 [形式化进度](research/E827FiveAnchorLean/README.md) | 499 对候选的整表相容性尚未完全接入 Lean |
| 低重数 | [每个半径至多出现三次的分支](research/Erdos827-平面四点固定后的维数归约.md#低重数分支的排除) | 纸笔及计算辅助证明。末步检查不覆盖全部上游推导 |
| 跨秩必要条件 | [七锚至多八行](research/Erdos827-十一点两层替换与八行恢复.md)、[至少七十项跨点命中](research/Erdos827-七锚六候选的七十条跨点命中.md) | 固定坐标、表和所选顺序后的上界。未排除第一套可行坐标 |
| 最后三点 | [先恢复，再查 45 组](research/Erdos827-保留四十五组的末三点恢复.md)、[三表的共同半径检验](research/Erdos827-三张删点表与末三点的共同半径.md) | 恢复顺序对所有假想反例成立。拒绝判据有额外前提 |
| 高重数 | [全局分支表](research/Erdos827-平面四点固定后的维数归约.md#一般平面十三点的全局分支表)、[四秩复核范围](research/Erdos827-四秩旧链复查记录.md)、[三秩联立](docs/rank-three.md)、[共享三个单点的四边环排除](research/Erdos827JointCFClosure.md) | 尚未排除全部反例。有限候选、有限域样本和部分投影都不能单独证明不存在 |

## 阅读和重跑

- [Dot 的研究资料](research/dot/2026-12-31/README.md) 收录极大半径、外心反射和仅交一点的比较等条件性结果。
- [复核指南](docs/verification.md) 说明如何区分已验证的结论、局部证书和探索性计算。
- [研究索引](docs/index.md) 按主题列出手稿。源文件在 [research](research) 下保留相对路径和同名输出。旧文中的进度和待审状态对应撰写时的记录。
- [文件清单](SHA256SUMS) 记录公开版的 SHA-256。可用 Python 3.10 以上版本从仓库根目录运行下面两行。

~~~sh
python3 tools/check_files.py
python3 tools/replay.py
~~~

## 来源与范围

双曲线证明取自 [Atreides-coder/erdos827-hyperbola 的送审提交](https://github.com/Atreides-coder/erdos827-hyperbola/tree/f8dae5ac66cf171d1511e239230d5eef4aa01fbc)，保留其 [许可](research/E827Submission/LICENSE) 和 [来源记录](research/E827Submission/formalization.yaml)。该子目录的工作流链接指回上游。本仓库未复制其自动送审工作流。引用外部成果时请保留原有作者和出处。
