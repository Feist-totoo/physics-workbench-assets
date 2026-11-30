# 铝电解电容

资产 ID 为 `capacitor`。商用参考原型为 **Panasonic EEUFR1E101**。

[器材索引](../README.md) · [接入规范](../integration.md) · [单件 GLB](../../glb/capacitor.glb) · [单件 OpenUSD](../../usd/capacitor.usdc) · [Blender 可编辑总库](../../physics-lab.blend)

## 使用与验收

1. 按罐体负极标识接入 RLC，保持零初态后施加激励。
2. 反接走独立异常工况，拆换元件前撤掉激励。
3. 记录器材状态、实验步骤、有效读数及单位。换装或改接后更新采样工况。

## 课程位置

- [RLC 串联暂态效应](../courses.md#rlc-transient)

## 机械、光学与电气接口

| 语义接口 | 用途 | GLB 同名节点 |
| --- | --- | --- |
| `ANCHOR-lead--1.001` | 对准或接入点 | 存在 |
| `ANCHOR-lead-1.001` | 对准或接入点 | 存在 |

## 课程绑定

| 课程 | 运行时字段 | 目标或挂点 | 课程内范围 |
| --- | --- | --- | --- |
| RLC 串联暂态效应 | `polarity` 电解电容接线 | ANCHOR-lead-1 | 按极性接入、调换正负引脚 |
| RLC 串联暂态效应 | `portC`  | ANCHOR-lead--1 | 由该步骤决定 |

## 原型规格与建模范围

| 清单规格键 | 记录值 |
| --- | --- |
| `diameterMm` | 6.3 |
| `bodyLengthMm` | 11.2 |
| `pinPitchMm` | 2.5 |
| `pinDiameterMm` | 0.5 |
| `capacitanceMicrofarads` | 100 |
| `ratedVoltageV` | 25 |
| `tolerancePct` | 20 |
| `polarized` | 是 |

已经实现的内容

- 径向罐体、负极带、异长引脚
- RLC 采用 100 μF 标称值
- 反接时显示读数无效

待补齐或实物校核的内容

- 样品的漏电流、温漂、等效串联电阻和反接损坏曲线

实物校准状态为待校准。质量尚无校核值。

## 参考资料

- [Panasonic FR 系列型号与额定值](https://industrial.panasonic.com/ww/products/pt/aluminum-cap-lead/models/EEUFR1E101)
- [Marutsu · EEUFR1E101](https://www.marutsu.co.jp/GoodsDetail.jsp?salesGoodsCode=2572090)
