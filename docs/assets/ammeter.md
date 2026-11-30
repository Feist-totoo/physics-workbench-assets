# 直流指针电流表

资产 ID 为 `ammeter`。商用参考原型为 **Simpson Electric 27A / 00260**。

[器材索引](../README.md) · [接入规范](../integration.md) · [单件 GLB](../../glb/ammeter.glb) · [单件 OpenUSD](../../usd/ammeter.usdc) · [Blender 可编辑总库](../../physics-lab.blend)

## 使用与验收

1. 把直流指针电流表串入待测支路，核对量程与极性后读指针。
2. 在有内阻的工况保留串联压降，误并联不能显示正常电流。
3. 记录器材状态、实验步骤、有效读数及单位。换装或改接后更新采样工况。

## 课程位置

- [双臂电桥测低电阻](../courses.md#kelvin-bridge)
- [非线性电路的混沌现象](../courses.md#nonlinear-chaos)

## 机械、光学与电气接口

| 语义接口 | 用途 | GLB 同名节点 |
| --- | --- | --- |
| `ANCHOR-positive.002` | 对准或接入点 | 存在 |
| `ANCHOR-return.002` | 对准或接入点 | 存在 |
| `PIVOT-needle` | 可动控制件 | 存在 |

## 课程绑定

在课程中使用整件器材或被动光路、机械或电气关系。挂点连接见上节。

## 原型规格与建模范围

| 清单规格键 | 记录值 |
| --- | --- |
| `fullScaleA` | 3 |
| `inputOhms` | 0.0166 |
| `bodyWidthMm` | 76.2 |
| `bodyHeightMm` | 79.248 |
| `scaleLengthMm` | 63.5 |
| `dialSweepDeg` | 82 |
| `mountCutoutDiameterMm` | 69.85 |
| `terminalPitchMm` | 38.1 |
| `totalMassKg` | 0.23 |

已经实现的内容

- 0–3 A 指针与刻度，后部两个 1/4-28 接线柱和法兰安装端
- 电桥台表头取换向前电流；按分流阻值给出表头的串联负担电压

待补齐或实物校核的内容

- 透明窗局部尺寸和刻线外观按原厂图与照片比例重建
- 指针瞬态与回差待测
- 混沌课程为归一化数据，未换算到该表的安培读数

实物校准状态为待校准。质量尚无校核值。

## 参考资料

- [Simpson Electric 矩形指针表原厂规格与尺寸图](https://simpsonelectric.com/wp-content/uploads/2020/06/rectangular_datasheet100725.pdf)
- [Instru-Measure · Simpson 00260](https://instru-measure.com/simpson-00260-model-27a-style-rectangular-0-3dca-3-5-ul-rect/)
