# 两个相遇中心都不能看到反足对的直径

取[六锚条件](./Erdos827JointSSCore.md)下的两条五人曲线 $H_1=xLcdu,H_2=xLefv$，其中 $u\ne v$。则 $\angle exf,\angle eLf,\angle cxd,\angle cLd$ 均非直角。无需假设给定半径最大。这个排除用在[第三单点的域次数证明](./Erdos827JointSSDegree.md)中。

交换曲线及交换中心后，只需检查第一项。归一 $x=0,L=1$。依[圆心公式](./Erdos827JointCycleSS.md)，平面复坐标中两圆心为 $C_x=kq$ 和 $C_L=1+\epsilon jq$，其中 $|q|=1$，有向参数 $k,j$ 为非零实数，$\epsilon=\pm1$。若 $x$ 看到直角，$C_x$ 为 $ef$ 中点。两圆心都在 $ef$ 中垂线上，故
$$
 |C_L-C_x|^2+k^2=j^2,\qquad F=q+(\epsilon j-k)(q^2+1-2kq)=0.
$$
[双圆盘判据](./Erdos827JointDisk.md)在直径情形只给出 $|j|>|k|$。这里还须使用三秩与其它五点组。

$F$ 在 $\mathbb Q[k,p,q][j]$ 为本原一次式，因为 $q$ 和 $q^2+1-2kq$ 互素。故 $F$ 不可约。形状秩为三使它生成四参数的有理关系理想。套用[齐次公因式次数上界](./Erdos827JointSSCore.md)第 2 至 4 节，五张面 $xcef,Lcef,xdef,Ldef,cdef$ 加同一 $u$ 都必须坏。五式除掉弦距离和旧点固定因子后，仍有 $x,L$ 两个公共根。

模 $1000003$ 在 $F=0$ 上作下列核验。程序对恢复的两对端点、旧三角形及参数式的分母执行同样的非零检查，另检验 $e\cdot f=0$。

| $\epsilon$ | $(k,j,p,q)$ | 有限公因式次数 | 共同无穷远阶 |
| --- | --- | ---: | ---: |
| $1$ | $(4,785721,3,5)$ | 2 | 0 |
| $-1$ | $(4,214282,2,5)$ | 2 | 0 |

因特化不能提高齐次倍数矩阵的秩，两行均给出特征零公因式次数至多二。$x,L$ 已用尽次数，第三名实际单点无处可取。这里依靠的是在本原不可约分量上的非恒零子式，未假定有限域构型能提升到实平面。

[程序](./Erdos827JointSSAngle.py)和[输出](./Erdos827JointSSAngle.txt)使用 python-flint 0.9.0，运行时保留断言。未作 Lean 形式化。

~~~sh
python3 Erdos827JointSSAngle.py
~~~
