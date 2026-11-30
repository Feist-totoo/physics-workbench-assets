# 半波片

资产 ID 为 `half-wave-plate`。商用参考原型为 **Thorlabs WPH10M-633 + RSP1/M**。

[器材索引](../README.md) · [接入规范](../integration.md) · [单件 GLB](../../glb/half-wave-plate.glb) · [单件 OpenUSD](../../usd/half-wave-plate.usdc) · [Blender 可编辑总库](../../physics-lab.blend)

## 使用与验收

1. 关光，插入半波片，转动快轴刻度环后再开光观察检偏曲线。
2. 把半波片拆下并回到空槽后才能采集用于马吕斯拟合的数据。
3. 记录器材状态、实验步骤、有效读数及单位。换装或改接后更新采样工况。

## 课程位置

- [光的偏振实验](../courses.md#polarization)

## 机械、光学与电气接口

| 语义接口 | 用途 | GLB 同名节点 |
| --- | --- | --- |
| `ANCHOR-base-m6.004` | 对准或接入点 | 存在 |
| `PIVOT-optic-axis.002` | 可动控制件 | 存在 |

## 课程绑定

| 课程 | 运行时字段 | 目标或挂点 | 课程内范围 |
| --- | --- | --- | --- |
| 光的偏振实验 | `plate` 波片选择 | 由工作台布置绑定 | 由该步骤决定 |
| 光的偏振实验 | `fastAxis` 快轴角 | 由工作台布置绑定 | 0–360 ° |

## 原型规格与建模范围

| 清单规格键 | 记录值 |
| --- | --- |
| `diameterMm` | 25.4 |
| `designWavelengthNm` | 633 |
| `retardationWaves` | 0.5 |
| `mountDiameterMm` | 56.4 |
| `mountDepthMm` | 15.5 |
| `tickDegrees` | 2 |

已经实现的内容

- 可更换、按快轴旋转，Jones 模型采用半波延迟

待补齐或实物校核的内容

- 内部快慢轴片厚、装配空气隙及延迟误差标定
- 支架细节及实物测量校核

实物校准状态为待校准。质量尚无校核值。

## 参考资料

- [Thorlabs · 633 nm 零级波片规格](https://www.thorlabs.de/catalogpages/V21/918.PDF)
- [Thorlabs 商城 · WPH10M-633](https://www.thorlabs.com/item/WPH10M-633)
- [RSP1/M 原厂尺寸及分度](https://www.thorlabs.com/catalogpages/V21/291.pdf)
- [MEETOPTICS · RSP1/M](https://www.meetoptics.com/optomechanics/optical-mounts-and-holders/rotation-optical-mounts/rotation-mount/s/thorlabs/p/RSP1%2FM)
- [BA1/M 与公制支架资料](https://www.thorlabs.com/images/Catalog/V21/V21_1_Optomechanics.pdf)
