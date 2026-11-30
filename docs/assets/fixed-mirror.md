# 固定反射镜

资产 ID 为 `fixed-mirror`。商用参考原型为 **Thorlabs BB1-E02**。

[器材索引](../README.md) · [接入规范](../integration.md) · [单件 GLB](../../glb/fixed-mirror.glb) · [单件 OpenUSD](../../usd/fixed-mirror.usdc) · [Blender 可编辑总库](../../physics-lab.blend)

## 使用与验收

1. 在折叠光路的镜座上调整反射面方向，使光点重新落入探头。
2. 不经过折叠支路的课内步骤可按布置清单移除它。
3. 记录器材状态、实验步骤、有效读数及单位。换装或改接后更新采样工况。

## 课程位置

- [液晶电光效应](../courses.md#lcd)

## 机械、光学与电气接口

| 语义接口 | 用途 | GLB 同名节点 |
| --- | --- | --- |
| `ANCHOR-base-m6.012` | 对准或接入点 | 存在 |
| `ANCHOR-mirror-s1` | 对准或接入点 | 存在 |
| `PIVOT-optic-axis.017` | 可动控制件 | 存在 |

## 课程绑定

在课程中使用整件器材或被动光路、机械或电气关系。挂点连接见上节。

## 原型规格与建模范围

| 清单规格键 | 记录值 |
| --- | --- |
| `diameterMm` | 25.4 |
| `thicknessMm` | 6 |
| `clearDiameterMm` | 21.6 |
| `wavelengthMinNm` | 400 |
| `wavelengthMaxNm` | 750 |
| `massG` | 7 |

已经实现的内容

- 熔融石英镜片、主反射面和光路锚点
- 在液晶台按 45° 装入实际反射面，光束折转到侧面；移除后恢复直通探测

待补齐或实物校核的内容

- 支架载荷及镀层反射曲线校核
- 支架细节及实物测量校核

实物校准状态为待校准。质量尚无校核值。

## 参考资料

- [Thorlabs BB1-E02 镜片原厂图纸](https://www.thorlabs.com/item/BB1-E02)
- [MEETOPTICS · BB1-E02](https://www.meetoptics.com/mirrors/broadband-dielectric-mirror/s/thorlabs/p/BB1-E02)
- [BA1/M 与公制支架资料](https://www.thorlabs.com/images/Catalog/V21/V21_1_Optomechanics.pdf)
