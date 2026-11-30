# PASCO 加速、遏止、灯丝与 G1 电源

资产 ID 为 `virtual:franck:voltages`。商用参考原型为 **PASCO SE-9644 + SE-6615**。

[器材索引](../README.md) · [接入规范](../integration.md) · [单件 GLB](../../web-glb/web-franck-voltages.glb) · [单件 OpenUSD](../../usd/web-franck-voltages.usdc) · [Blender 可编辑总库](../../web-instruments.blend)

## 使用与验收

1. 依次设灯丝、G1、加速和遏止电势，扫加速电压。
2. 各端电势作为独立状态采样，留存影响峰位的其他条件。
3. 记录器材状态、实验步骤、有效读数及单位。换装或改接后更新采样工况。

## 课程位置

- [弗兰克–赫兹实验](../courses.md#franck)

## 机械、光学与电气接口

| 语义接口 | 用途 | GLB 同名节点 |
| --- | --- | --- |
| `ANCHOR-accel-display` | 对准或接入点 | 存在 |
| `ANCHOR-accel-hi` | 对准或接入点 | 存在 |
| `ANCHOR-accel-lo` | 对准或接入点 | 存在 |
| `ANCHOR-grid-one-display` | 对准或接入点 | 存在 |
| `ANCHOR-grid-one-hi` | 对准或接入点 | 存在 |
| `ANCHOR-grid-one-lo` | 对准或接入点 | 存在 |
| `ANCHOR-heater-display` | 对准或接入点 | 存在 |
| `ANCHOR-heater-hi` | 对准或接入点 | 存在 |
| `ANCHOR-heater-lo` | 对准或接入点 | 存在 |
| `ANCHOR-retard-display` | 对准或接入点 | 存在 |
| `ANCHOR-retard-hi` | 对准或接入点 | 存在 |
| `ANCHOR-retard-lo` | 对准或接入点 | 存在 |
| `PIVOT-fh-supplies-output` | 可动控制件 | 存在 |
| `PIVOT-virtual-accel` | 可动控制件 | 存在 |
| `PIVOT-virtual-grid-one` | 可动控制件 | 存在 |
| `PIVOT-virtual-heater` | 可动控制件 | 存在 |
| `PIVOT-virtual-retard` | 可动控制件 | 存在 |

## 课程绑定

| 课程 | 运行时字段 | 目标或挂点 | 课程内范围 |
| --- | --- | --- | --- |
| 弗兰克–赫兹实验 | `voltage` G2 加速电压 | PIVOT-virtual-accel | 0–100 V，步长 0.1V |
| 弗兰克–赫兹实验 | `retard` A–G2 遏止电压 | PIVOT-virtual-retard | 0–4 V，步长 0.1V |
| 弗兰克–赫兹实验 | `filamentV` 灯丝加热电压 | PIVOT-virtual-heater | 0–6.3 V，步长 0.1V |
| 弗兰克–赫兹实验 | `gridOneV` G1 偏置 | PIVOT-virtual-grid-one | 0–3 V，步长 0.1V |
| 弗兰克–赫兹实验 | `fhSource` 直流输出 | PIVOT-fh-supplies-output | 切断输出、接通输出 |

## 原型规格与建模范围

| 清单规格键 | 记录值 |
| --- | --- |
| `supplyIIHighVoltageRanges` | 100、200 |
| `supplyIIIndependentLowMaxV` | 12 |
| `configuredAccelerationMaxV` | 100 |

已经实现的内容

- 两层浮地供电箱以及独立灯丝、第一栅极、G2 和收集偏压旋钮
- 电源输出开闭实时影响电流和电压读数

待补齐或实物校核的内容

- 参考原厂装置照片重建外壳比例
- 气压和阴极功率未做逐台实测，电流绝对值使用教学近似

实物校准状态为待校准。质量尚无校核值。

## 参考资料

- [PASCO SE-9639 套件与部件](https://www.pasco.com/products/lab-apparatus/modern-physics/quantum-physics/franck-hertz-system)
- [PASCO SE-9639 原厂结构与接线](https://cdn.pasco.com/product_document/012-14264B.pdf)
- [PASCO SE-9644 电源原厂规格与采购](https://www.pasco.com/products/lab-apparatus/instrumentation/power-supplies/dc-power-supply-ii-constant-voltage)
