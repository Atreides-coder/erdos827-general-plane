# 七模长困难分区的实数不可满足定理

对每个已编译分区，模块 `HardKernel<mask>` 公开如下定理。命名空间是 `E827Hard.M<mask>`。

```lean
theorem no_inputs (v : E827Hard.Vars) (h : ∀ i, Input v i) : False
```

`Vars` 是 `Fin 35 → ℝ`。前 28 项为按字典序排列的无序边权（允许两个端点相同），末 7 项为对数模长。`HardInput<mask>.lean` 列出原始几何命题，配套 JSON 标记每一行的类型和顶点。每个分区恰有 2183 行，之后的下标按定义取 `True`。

证明将严格比较解释为齐次线性形的正、负性。原始比较与其归一化形式的等价性由 Lean 的有序实数算术验证。每个采用的门子句由合取、析取和否定的规则证明。每项算术冲突均有整数非负乘子，其加和产生严格不可能式 `(0 : ℝ) < 0`。布尔搜索产生的 RUP 轨迹被翻译为 Lean 中逐步的反证与单位传播。最终定理的前提是原始几何行；从实际双曲线点构造该前提由外层几何模块完成。

直接从双曲线几何应用时，可只提供最终推导实际调用的原始行。模块 `HardUsed<mask>` 公开升序数组 `used : Fin N → Nat`；模块 `HardSelected<mask>` 提供如下定理。

```lean
theorem no_selected_inputs (v : E827Hard.Vars)
    (h : ∀ i : Fin N, Input v (used i)) : False
```

| 分区 | 倒数对称分区 | 原始行 | 选用行数 N | 整数冲突证书 |
|---:|---:|---:|---:|---:|
| 34293612544 | 34352391040 | 2183 | 100 | 710 |
| 34327166976 | 34352390912 | 2183 | 74 | 518 |
| 34327199744 | 34352390656 | 2183 | 125 | 954 |
| 34343976960 | 34352382464 | 2183 | 48 | 57 |
| 34352390144 | 34327200256 | 2183 | 110 | 1616 |

## 从整数重新生成并编译

在父目录 `E827UpperCertificates` 运行。下面命令只依赖 Python 标准库、固定 Mathlib 环境和 Lean 所带的 CaDiCaL。

```sh
python3 hard_package.py 34327199744 \
  --formal-conjectures $HOME/Documents/ChatGPT/formal-conjectures-9097e2f90e66 \
  --output /private/tmp/e827-hard-replay --workers 1 --check
```

省略整数参数会依次处理五个倒数对称代表。`--output` 的每个分区子目录包含纯 Lean 源、编译产物、DIMACS、文本 LRAT 和各模块日志。每个最终模块均执行 `#print axioms no_inputs`。

## 复核已编译的实际源码

`verified/HardKernel<mask>.lean.tar.gz` 仅在该分区的最终模块通过 Lean 后保存。压缩包包含这次实际编译的全部本地 Lean 源、按依赖顺序排列的 `modules.txt` 和 `axioms.txt`。将其解压到独立文件夹后，可以完全跳过 Python、CaDiCaL 及证书发现步骤。使用固定 FormalConjectures 文件夹作为当前目录，并设置解压文件夹的绝对路径。

```sh
proofdir=/private/tmp/e827-extracted
export LEAN_PATH="$proofdir:$(lake env printenv LEAN_PATH)"
while IFS= read -r module; do
  lean -j1 -R "$proofdir" -o "$proofdir/$module.olean" "$proofdir/$module.lean" || exit 1
done < "$proofdir/modules.txt"
```
