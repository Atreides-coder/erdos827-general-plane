# Erdős 827 七模长上界的内核证书

本目录保存截至 2026-12-02 的核验入口。父目录中的五个 Lean 源文件已经包含首个困难分区的全部自然演绎证明。重编这些文件不需要 Z3、cvc5、CaDiCaL 或用于找 Farkas 系数的求解器。

## 重编已经完成的 Lean 模块

在本目录运行以下命令。把输出目录设为单独的临时目录即可。

```sh
python3 build_lean.py \
  --formal-conjectures $HOME/Documents/ChatGPT/formal-conjectures-9097e2f90e66 \
  --output /private/tmp/e827-lean-replay
```

固定工具链为 Lean 4.33.1。生成的五个 `.olean` 全部保存在指定输出目录。

| 模块 | 已验证的结论 |
|---|---|
| `E827UpperAnalytic` | 正平方模长上的对数边权分解、严格 Monge 不等式、共边换点恒等式以及正负两个方向 |
| `E827UpperOrderChains` | 16 组明确的四乘积不等式分别推出所给五模长的十个得分互异 |
| `E827UpperLinearBranches` | 困难分区 34293612544 的九种剩余见证选择分别导出显式整数线性矛盾 |
| `E827UpperChamberSAT` | 对 510 条命题子句的反驳，由普通 Lean 自然演绎重放反向单位传播 |
| `E827UpperChamber` | 480 个有向严格环和九条线性矛盾与命题覆盖对接，得到该分区的 `no_model` 和 `exists_good_window` |

`exists_good_window` 的假设是实边权模型的 `HasBase`，结论是在 21 个五子集中有一个无法选出该分区允许的碰撞见证。它没有断言其他九个困难分区已经在 Lean 排除。最后两个模块打印依赖公理，结果仅含 `propext`、`Classical.choice` 和 `Quot.sound`。

## 重新生成另外 342 个四和分区的统一命题覆盖

Python 脚本使用标准库。下例使用固定工具链自带的 CaDiCaL。

```sh
python3 check_order.py \
  --output /private/tmp/e827-order-replay \
  --cadical $HOME/.elan/toolchains/leanprover--lean4---v4.33.1/bin/cadical
```

脚本枚举有序七元组的 352 个四和符号上闭集。对十个列明的困难分区之外的每个分区，它检查等式和严格不等式形成的有向环，再把各分区使用的条件合并。它输出可读 DIMACS、LRAT 和逐条来源 JSON，其中记录每个严格环的全部顶点、顺序及来源。四和的编号按 `itertools.combinations(range(7), 4)` 的字典序。实际校验得到 2162 个不同的环冲突和 2883 条总子句。DIMACS 的 SHA-256 为 `d49f5749fc292a17d63ec98128dc4b3043e52c7f42baf31e7e90b08ced34e631`。

这一步依赖共边交换顺序、固定四条腿时碰撞值相对于顶点的符号传播，以及一个五元组的全部四和同号时的内外配对限制。当前重放命令产出 SAT 不可满足证书。要完成全部 342 个分区的内核定理，还须把这些具体环的来源与几何假设在 Lean 中连起来。

## 尚待完成的上界

整个十三点定理还有两项待核工作。第一项是把上述 342 个分区的统一覆盖接入 Lean；第二项是将另外九个困难分区中的真实边权和四和约束排除并核验几何到证书的接口。只看八模长脚本或两个 SMT 求解器的结论，不能替代这两个步骤。

## 困难分区 34327199744 的 954 条线性理论证书

以下记录保留了首次抽取 954 条算术引理时的状态。后续的几何输入、命题消解、实数算术与精选输入的完整 Lean 接口，以及可直接复核的源码包，见 [困难分区内核说明](HardKernel/README.md)。

压缩文件 `hard34327199744.json.gz` 包含 1820 个齐次整数线性形、954 条理论子句及各自的非负整数 Farkas 乘子，并保存 2183 个输入布尔表达式的门电路。35 个实变量依次为按字典序排列的 28 条允许重复下标的边权及 7 个对数；系数数组最后一列为恒等于零的常数项。

日常复核只运行下面的命令，使用 Python 标准库即可。验证程序从保存的整数重算每一列，并为每条子句检查加权系数非负且至少一个严格不等式带正权重。它也会重建命题覆盖的 DIMACS。这个入口不创建 SMT 实例。

```sh
python3 check_hard.py
python3 check_hard.py --output /private/tmp/e827-hard-replay \
  --cadical $HOME/.elan/toolchains/leanprover--lean4---v4.33.1/bin/cadical
```

结果有 954 条有效证书，最大整数乘子为 48。布尔问题有 8516 个变量、21641 个子句，DIMACS SHA-256 为 `76ad756ef6636ca7617424c46b8d95dc362ac45b7e603fd25167e95472419233`。CaDiCaL 返回不可满足并输出约 308 KB 的 LRAT。

要从头发现这组证书，可在包含 `z3-solver==5.4.1.0`、`scipy`、`numpy` 的 Python 环境中执行以下命令。发现阶段由 Z3 给出搜索轨迹，由 SciPy 查找候选乘子。归整为整数后，每一列均重新精确核验。使用同一文件夹作为四个步骤的工作输出目录即可。

```sh
python3 extract_hard_smt.py --output /private/tmp/e827-hard-discovery
python3 extract_hard_clauses.py /private/tmp/e827-hard-discovery
python3 make_hard_multipliers.py /private/tmp/e827-hard-discovery
python3 pack_hard.py /private/tmp/e827-hard-discovery
python3 check_hard.py --certificate /private/tmp/e827-hard-discovery/hard34327199744.json.gz
```

要把 954 条证书逐一转成实数上的 Lean 引理并用固定内核检查，运行下列命令。生成的 Lean 源与编译文件只保存在指定输出目录。每条引理使用 `linear_combination` 给出普通代数证明。其输入是相应子句被否定时必须同时成立的不等式，其结论是 `False`。即使全部编译通过，也仍须把 2183 个几何模型输入、布尔覆盖及其与实际对数和边权的对应接入 Lean，才能宣称整个困难分区定理已经核验。

```sh
python3 build_hard_lean.py \
  --formal-conjectures $HOME/Documents/ChatGPT/formal-conjectures-9097e2f90e66 \
  --output /private/tmp/e827-hard-lean
```

**本轮实际记录。** 完整发现流程在新目录中重新执行，打包结果与保存的 68,814 字节证书逐字节相同，压缩文件 SHA-256 为 `c02a2d06e3a4da3a7a2c71110a2ddc298eac2c8dcb62251515dbae4e4666ed46`。从该证书生成的 `conflict0` 至 `conflict953` 已分十个模块通过 Lean 4.33.1；十个模块均产生了 `.olean`，十次进程退出码均为 0。每批最后一条定理打印的公理均为 `propext`、`Classical.choice` 和 `Quot.sound`。该分区的整体几何命题仍须完成上一段所述连接。
