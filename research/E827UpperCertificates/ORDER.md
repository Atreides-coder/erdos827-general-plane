# 七参数次序证明的重放

`E827Upper.Ordinary.hard_of_no_selection` 证明，对严格递增的七个正实数，若任意四个不同下标的对数和均非零，而且没有一个五元子序列的十个三角形得分两两不同，则实际符号必与 `hardMasks` 中十个掩码之一完全一致。`selection_of_ordinary` 给出其余分区中保序选取五个指标的结论。Lean 还核验了普通符号集合恰有 342 个，并可直接从正号列表成员关系选出五个指标，见 [E827UpperOrderGlobalCounts.lean](../E827UpperOrderGlobalCounts.lean)。真实几何模型见 [E827UpperOrderGlobalGeometry.lean](../E827UpperOrderGlobalGeometry.lean)，定理见 [E827UpperOrderGlobalReal.lean](../E827UpperOrderGlobalReal.lean)。

在已构建的 formal-conjectures 固定检出旁执行以下命令，用 Python 3.10 或更高版本重建证书并核验 Lean 源码。脚本从该检出的 Lean 工具链取 CaDiCaL，将生成的文件和编译对象写入指定输出目录。

```sh
python3 E827UpperCertificates/build_order_global.py \
  --formal-conjectures /path/to/formal-conjectures \
  --output /tmp/erdos827-order-replay --jobs 2 --geometry
```

1. `check_order.py` 枚举 352 个四项和正号上闭集，针对十个例外之外的每个分区寻找严格环。合并后，2,883 条 CNF 子句包含 60 条次序单调条件、21 条五元组选择条件、630 条同号剪枝条件、10 条例外掩码排除条件和 2,162 条环条件。
2. `export_order_global.py` 生成有序三角形、四元组、见证、严格转移边的编号表及每条子句的依据。Lean 检查每个环的相邻端点、每条边使用的假设、其中的严格边和闭合条件。其余四类子句的几何来源由 `World` 四个字段及掩码排除假设直接证明。
3. `export_order_rup.py` 从 CaDiCaL 的 LRAT 日志追踪空子句实际依赖的子句，用普通 Lean 证明项重建 647 条派生子句，共 14,529 次单位传播推理。每个输入子句的真值与这些证明项的柯里化前提逐项对应。
4. 脚本逐字节比对仓库和重新生成的 Lean 文件，随后调用 Lean 内核编译。附加 `--geometry` 时，验证包括真实得分、圆几何桥梁和最终七参数陈述。标准输入 CNF 的 SHA-256 为 `d49f5749fc292a17d63ec98128dc4b3043e52c7f42baf31e7e90b08ced34e631`。
