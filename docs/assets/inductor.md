# 径向引脚电感

资产 ID 为 `inductor`。商用参考原型为 **Murata Power Solutions 1410605C**。

[器材索引](../README.md) · [接入规范](../integration.md) · [单件 GLB](../../glb/inductor.glb) · [单件 OpenUSD](../../usd/inductor.usdc) · [Blender 可编辑总库](../../physics-lab.blend)

## 使用与验收

1. 按两径向脚跨接至电路节点，采集 RLC 过渡波形。
2. 将线圈直流电阻计入衰减，漏装按开路处理。
3. 记录器材状态、实验步骤、有效读数及单位。换装或改接后更新采样工况。

## 课程位置

- [RLC 串联暂态效应](../courses.md#rlc-transient)

## 机械、光学与电气接口

| 语义接口 | 用途 | GLB 同名节点 |
| --- | --- | --- |
| `ANCHOR-lead--1.002` | 对准或接入点 | 存在 |
| `ANCHOR-lead-1.002` | 对准或接入点 | 存在 |

## 课程绑定

| 课程 | 运行时字段 | 目标或挂点 | 课程内范围 |
| --- | --- | --- | --- |
| RLC 串联暂态效应 | `portL`  | ANCHOR-lead--1 | 由该步骤决定 |

## 原型规格与建模范围

| 清单规格键 | 记录值 |
| --- | --- |
| `overallWidthMm` | 25.2 |
| `bodyDiameterMm` | 24.4 |
| `bodyHeightMm` | 18.5 |
| `boreDiameterMm` | 5.5 |
| `pinPitchMm` | 23 |
| `pinDiameterMm` | 0.39 |
| `inductanceMillihenries` | 10 |
| `maxDcResistanceOhm` | 3.6 |
| `maxCurrentA` | 0.5 |
| `tolerancePct` | 10 |

已经实现的内容

- 立式骨架、中心孔和端子节距
- RLC 以 3.6 Ω 规格上限作仿真参考，区分线圈端和变阻器端电压

待补齐或实物校核的内容

- 实物直流电阻、饱和曲线与频率依赖损耗
- 内部绕组几何

实物校准状态为待校准。质量尚无校核值。

## 参考资料

- [Murata 原厂 1400 系列封装图及参数（归档）](https://www.cdiweb.com/datasheets/murata/inductor_1400_series.pdf)
- [DigiKey · 1410605C](https://www.digikey.com/en/products/detail/murata-power-solutions-inc/1410605C/5798104)
- [Murata 当前选型目录 · 直流电阻规格](https://www.murata.com/-/media/webrenewal/support/library/catalog/products/power-products/power-magnetics.ashx?la=en-us)
