# BE02-05-A 可变倍率扩束器

资产 ID 为 `beam-expander`。商用参考原型为 **Thorlabs BE02-05-A**。

[器材索引](../README.md) · [接入规范](../integration.md) · [单件 GLB](../../glb/beam-expander.glb) · [单件 OpenUSD](../../usd/beam-expander.usdc) · [Blender 可编辑总库](../../physics-lab.blend)

## 使用与验收

1. 在出光端插入扩束器，先调 2–5 倍倍率，再重新校焦准直。
2. 拆除后恢复原始束径，倍率和焦点分别建档。
3. 记录器材状态、实验步骤、有效读数及单位。换装或改接后更新采样工况。

## 课程位置

- [阿贝成像与空间滤波](../courses.md#abbe-imaging)

## 机械、光学与电气接口

| 语义接口 | 用途 | GLB 同名节点 |
| --- | --- | --- |
| `ANCHOR-base-m6.020` | 对准或接入点 | 存在 |
| `ANCHOR-m4-expander-saddle` | 对准或接入点 | 存在 |
| `ANCHOR-optical-input-sm1` | 对准或接入点 | 存在 |
| `ANCHOR-optical-output-sm2` | 对准或接入点 | 存在 |
| `PIVOT-expander-axis` | 可动控制件 | 存在 |
| `PIVOT-expander-focus` | 可动控制件 | 存在 |
| `PIVOT-expander-output-slide` | 可动控制件 | 存在 |
| `PIVOT-expander-zoom` | 可动控制件 | 存在 |

## 课程绑定

| 课程 | 运行时字段 | 目标或挂点 | 课程内范围 |
| --- | --- | --- | --- |
| 阿贝成像与空间滤波 | `beamZoom` 扩束倍率 | PIVOT-expander-zoom | 2–5 ×，步长 0.05× |
| 阿贝成像与空间滤波 | `beamFocus` 扩束器调焦环 | PIVOT-expander-focus | -1–1，步长 0.01 |

## 原型规格与建模范围

| 清单规格键 | 记录值 |
| --- | --- |
| `zoomMin` | 2 |
| `zoomMax` | 5 |
| `housingMinMm` | 188 |
| `housingMaxMm` | 195 |
| `inputApertureMm` | 8 |
| `maximumInputBeamMm` | 4 |
| `saddleDiameterMm` | 50.8 |
| `inputThread` | SM1 1.035-40 |
| `outputThread` | SM2 2.035-40 |
| `arMinNm` | 400 |
| `arMaxNm` | 650 |
| `zoomRotationDegrees` | 360 |

已经实现的内容

- 一圈覆盖 2–5 倍，入口独立调焦，SM1/SM2 光学接口
- 倍率改变束径，重新调焦改变输出汇聚和靶面照明

待补齐或实物校核的内容

- 原厂于 2022 年停产，链接指向第三方在售型号页
- 镜片处方与调焦环标定未公开，调焦行为采用近轴教学参数

实物校准状态为待校准。质量尚无校核值。

## 参考资料

- [Thorlabs BE02-05-A original specifications and operation](https://www.thorlabs.com/catalogpages/Obsolete/2022/BE02-05-A.pdf)
- [SPW Industrial · BE02-05-A](https://spwindustrial.com/new-thorlabs-be02-05-a-optical-beam-expander/)
