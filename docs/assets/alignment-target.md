# 对准板

资产 ID 为 `alignment-target`。商用参考原型为 **Thorlabs VRC2SM1**。

[器材索引](../README.md) · [接入规范](../integration.md) · [单件 GLB](../../glb/alignment-target.glb) · [单件 OpenUSD](../../usd/alignment-target.usdc) · [Blender 可编辑总库](../../physics-lab.blend)

## 使用与验收

1. 在待校器件前固定对准板，通过中心标记调整束高与入射方向。
2. 核对对中后移出靶板再采集，留在光路上会挡光。
3. 记录器材状态、实验步骤、有效读数及单位。换装或改接后更新采样工况。

## 课程位置

- [光电流成像](../courses.md#photocurrent-imaging)

## 机械、光学与电气接口

| 语义接口 | 用途 | GLB 同名节点 |
| --- | --- | --- |
| `ANCHOR-base-m6.008` | 对准或接入点 | 存在 |
| `ANCHOR-view-center` | 对准或接入点 | 存在 |
| `PIVOT-optic-axis.015` | 可动控制件 | 存在 |

## 课程绑定

在课程中使用整件器材或被动光路、机械或电气关系。挂点连接见上节。

## 原型规格与建模范围

| 清单规格键 | 记录值 |
| --- | --- |
| `workingVisibleMinNm` | 400 |
| `workingVisibleMaxNm` | 640 |
| `clearDiameterMm` | 20 |
| `threadOuterDiameterMm` | 26.289 |

已经实现的内容

- 可见区圆盘、引导线及中心定位锚点

待补齐或实物校核的内容

- 靶片厚度和荧光转换效率实测
- 支架细节及实物测量校核

实物校准状态为待校准。质量尚无校核值。

## 参考资料

- [原厂可见光对准盘资料](https://www.thorlabs.com/catalogpages/V21/466.pdf)
- [Thorlabs 商城 · VRC2SM1](https://www.zyyiqi.com/shop/detail/7411.html)
- [BA1/M 与公制支架资料](https://www.thorlabs.com/images/Catalog/V21/V21_1_Optomechanics.pdf)
