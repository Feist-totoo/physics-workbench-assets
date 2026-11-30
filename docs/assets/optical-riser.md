# 激光调平台

资产 ID 为 `optical-riser`。商用参考原型为 **PASCO OS-9172**。

[器材索引](../README.md) · [接入规范](../integration.md) · [单件 GLB](../../glb/optical-riser.glb) · [单件 OpenUSD](../../usd/optical-riser.usdc) · [Blender 可编辑总库](../../physics-lab.blend)

## 使用与验收

1. 把激光器装上 OS-9172，再调高度使两镜返回束可合并。
2. 调高或调低后查看重合变化，回到标定位置再计数。
3. 记录器材状态、实验步骤、有效读数及单位。换装或改接后更新采样工况。

## 课程位置

- [迈克尔逊干涉](../courses.md#michelson)

## 机械、光学与电气接口

| 语义接口 | 用途 | GLB 同名节点 |
| --- | --- | --- |
| `ANCHOR-laser-deck` | 对准或接入点 | 存在 |
| `ANCHOR-os-9103-coupler` | 对准或接入点 | 存在 |
| `PIVOT-laser-level-stage` | 可动控制件 | 存在 |
| `PIVOT-level-adjustment` | 可动控制件 | 存在 |
| `PIVOT-level-adjustment.001` | 可动控制件 | 存在 |
| `PIVOT-level-adjustment.002` | 可动控制件 | 存在 |
| `PIVOT-level-adjustment.003` | 可动控制件 | 存在 |

## 课程绑定

| 课程 | 运行时字段 | 目标或挂点 | 课程内范围 |
| --- | --- | --- | --- |
| 迈克尔逊干涉 | `benchHeightMm` 激光台调平偏差 | PIVOT-laser-level-stage | -12–12 mm，步长 0.2mm |

## 原型规格与建模范围

| 清单规格键 | 记录值 |
| --- | --- |
| `couplerCount` | 2 |

已经实现的内容

- 带调平螺钉的承托导轨及独立激光承托位置
- 同步调整激光架高度和光路重合度

待补齐或实物校核的内容

- 平台外形尺寸由原厂图片推估，调平有效行程采用教学范围
- 搭配已有 HNL020LB 光源

实物校准状态为待校准。质量尚无校核值。

## 参考资料

- [PASCO 012-07137D 干涉仪原厂手册](https://cdn.pasco.com/product_document/Precision-Interferometer-OS-9255A-Manual.pdf)
- [PASCO OS-9255A 产品及采购](https://www.pasco.com/products/lab-apparatus/light-and-optics/advanced-optics/precision-interferometer)
- [PASCO OS-9172 产品及采购](https://www.pasco.com/products/lab-apparatus/light-and-optics/light-sources-and-lasers/laser-alignment-bench)
