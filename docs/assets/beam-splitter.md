# 分束镜

资产 ID 为 `beam-splitter`。商用参考原型为 **Thorlabs BS013**。

[器材索引](../README.md) · [接入规范](../integration.md) · [单件 GLB](../../glb/beam-splitter.glb) · [单件 OpenUSD](../../usd/beam-splitter.usdc) · [Blender 可编辑总库](../../physics-lab.blend)

## 使用与验收

1. 确认分束立方方向，依次检查透射、反射两路的去向。
2. 遮挡其中一路只能影响对应光路，不应关掉另一支路。
3. 记录器材状态、实验步骤、有效读数及单位。换装或改接后更新采样工况。

## 课程位置

- [光电流成像](../courses.md#photocurrent-imaging)

## 机械、光学与电气接口

| 语义接口 | 用途 | GLB 同名节点 |
| --- | --- | --- |
| `ANCHOR-base-m6.011` | 对准或接入点 | 存在 |
| `ANCHOR-incident` | 对准或接入点 | 存在 |
| `ANCHOR-reflected` | 对准或接入点 | 存在 |
| `ANCHOR-transmitted` | 对准或接入点 | 存在 |
| `PIVOT-optic-axis.016` | 可动控制件 | 存在 |

## 课程绑定

| 课程 | 运行时字段 | 目标或挂点 | 课程内范围 |
| --- | --- | --- | --- |
| 光电流成像 | `focusUm` 物镜轴向离焦 | PIVOT-objective-focus | -1000–1000 μm，步长 20μm |

## 原型规格与建模范围

| 清单规格键 | 记录值 |
| --- | --- |
| `cubeEdgeMm` | 25.4 |
| `designSplitPct` | 50 |
| `wavelengthMinNm` | 400 |
| `wavelengthMaxNm` | 700 |

已经实现的内容

- 两块直角棱镜构成 25.4 mm 标称立方体，带入射、透射与反射光口

待补齐或实物校核的内容

- 支架型号、电介质镀层和偏振差实测
- 支架细节及实物测量校核

实物校准状态为待校准。质量尚无校核值。

## 参考资料

- [Thorlabs 非偏振分束镜原厂选型](https://www.thorlabs.com/item/BS013)
- [Volition · BS013](https://www.govolition.com/product/V40-BS013)
- [BA1/M 与公制支架资料](https://www.thorlabs.com/images/Catalog/V21/V21_1_Optomechanics.pdf)
