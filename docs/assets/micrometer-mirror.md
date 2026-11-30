# PASCO 独立移动反射镜组件

资产 ID 为 `micrometer-mirror`。商用参考原型为 **PASCO OS-9255A · Mounted Movable Mirror**。

[器材索引](../README.md) · [接入规范](../integration.md) · [单件 GLB](../../glb/micrometer-mirror.glb) · [单件 OpenUSD](../../usd/micrometer-mirror.usdc) · [Blender 可编辑总库](../../physics-lab.blend)

## 使用与验收

1. 把独立动镜装到干涉仪动镜位，确认镜面沿移动轴随鼓轮移动。
2. 漏装时失去双束叠加，倒转后按已配置空程模型处理。
3. 记录器材状态、实验步骤、有效读数及单位。换装或改接后更新采样工况。

## 课程位置

- [迈克尔逊干涉](../courses.md#michelson)

## 机械、光学与电气接口

| 语义接口 | 用途 | GLB 同名节点 |
| --- | --- | --- |
| `ANCHOR-M1-carrier-face` | 对准或接入点 | 存在 |
| `ANCHOR-movable-mirror-mount` | 对准或接入点 | 存在 |
| `PIVOT-M1-carrier` | 可动控制件 | 存在 |
| `PIVOT-M1-travel` | 可动控制件 | 存在 |

## 课程绑定

在课程中使用整件器材或被动光路、机械或电气关系。挂点连接见上节。

## 原型规格与建模范围

| 清单规格键 | 记录值 |
| --- | --- |
| `mirrorDiameterMm` | 31.75 |
| `mirrorThicknessMm` | 6.35 |
| `systemTravelUmPerRev` | 25 |

已经实现的内容

- 可装入基座安装位的移动镜、支座和定位螺钉
- 漏装移动镜时不形成干涉条纹

待补齐或实物校核的内容

- 组件随 OS-9255A 供货，外观底座比例由图片测算

实物校准状态为待校准。质量尚无校核值。

## 参考资料

- [PASCO 012-07137D 干涉仪原厂手册](https://cdn.pasco.com/product_document/Precision-Interferometer-OS-9255A-Manual.pdf)
- [PASCO OS-9255A 产品及采购](https://www.pasco.com/products/lab-apparatus/light-and-optics/advanced-optics/precision-interferometer)
