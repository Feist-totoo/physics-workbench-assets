# 精密干涉仪

资产 ID 为 `michelson-interferometer`。商用参考原型为 **PASCO OS-9255A**。

[器材索引](../README.md) · [接入规范](../integration.md) · [单件 GLB](../../glb/michelson-interferometer.glb) · [单件 OpenUSD](../../usd/michelson-interferometer.usdc) · [Blender 可编辑总库](../../physics-lab.blend)

## 使用与验收

1. 先用两枚定镜细调重合光点，再沿同向进给动镜鼓轮并观察过环。
2. 回程前先检查空程，遮住参考臂后不计干涉条纹数。
3. 记录器材状态、实验步骤、有效读数及单位。换装或改接后更新采样工况。

## 课程位置

- [迈克尔逊干涉](../courses.md#michelson)

## 机械、光学与电气接口

| 语义接口 | 用途 | GLB 同名节点 |
| --- | --- | --- |
| `ANCHOR-G1-splitter-face` | 对准或接入点 | 存在 |
| `ANCHOR-G2-compensator-face` | 对准或接入点 | 存在 |
| `ANCHOR-M2-tilt-face` | 对准或接入点 | 存在 |
| `ANCHOR-movable-mirror-seat` | 对准或接入点 | 存在 |
| `ANCHOR-optical-input` | 对准或接入点 | 存在 |
| `ANCHOR-os-9132-optical-center` | 对准或接入点 | 存在 |
| `ANCHOR-viewing-screen-seat` | 对准或接入点 | 存在 |
| `PIVOT-G1-splitter` | 可动控制件 | 存在 |
| `PIVOT-G2-compensator` | 可动控制件 | 存在 |
| `PIVOT-M2-tilt` | 可动控制件 | 存在 |
| `PIVOT-beam-spreading-lens` | 可动控制件 | 存在 |
| `PIVOT-fine-drum` | 可动控制件 | 存在 |
| `PIVOT-mirror-horizontal` | 可动控制件 | 存在 |
| `PIVOT-mirror-vertical` | 可动控制件 | 存在 |
| `PIVOT-reference-arm-blocker` | 可动控制件 | 存在 |

## 课程绑定

| 课程 | 运行时字段 | 目标或挂点 | 课程内范围 |
| --- | --- | --- | --- |
| 迈克尔逊干涉 | `travel` 鼓轮读数增量 | PIVOT-fine-drum | 0–25 μm，步长 0.1μm |
| 迈克尔逊干涉 | `mirrorYawMrad` 定镜水平细调 | PIVOT-mirror-horizontal | -22–22 mrad，步长 0.2mrad |
| 迈克尔逊干涉 | `mirrorPitchMrad` 定镜竖直细调 | PIVOT-mirror-vertical | -22–22 mrad，步长 0.2mrad |
| 迈克尔逊干涉 | `setup`  | PIVOT-reference-arm-blocker | 由该步骤决定 |

## 原型规格与建模范围

| 清单规格键 | 记录值 |
| --- | --- |
| `opticDiameterMm` | 31.75 |
| `opticThicknessMm` | 6.35 |
| `baseMassKg` | 5 |
| `mirrorTravelMicrometersPerRev` | 25 |
| `mirrorTravelMicrometersPerDiv` | 1 |
| `backlashMaxMicrometers` | 0.5 |
| `beamSplitRatio` | 0.5 |
| `mirrorReflectance` | 0.8 |
| `spreadingLensFocalMm` | 18 |
| `spreadingLensDiameterMm` | 13 |

已经实现的内容

- 一圈 25 格、每格 1 µm 的动镜位移及分束结构
- 拆装挡光片、调节镜面姿态和实时计算环纹

待补齐或实物校核的内容

- 底座尺寸依据手册投影估算
- 内置韧带支承只表现光学位移，未重建舱内全机构

实物校准状态为待校准。质量尚无校核值。

## 参考资料

- [PASCO 012-07137D 干涉仪原厂手册](https://cdn.pasco.com/product_document/Precision-Interferometer-OS-9255A-Manual.pdf)
- [PASCO OS-9255A 产品及采购](https://www.pasco.com/products/lab-apparatus/light-and-optics/advanced-optics/precision-interferometer)
- [PASCO OS-9132 双凸透镜](https://www.pasco.com/products/lab-apparatus/light-and-optics/advanced-optics/double-convex-lens-18-mm)
