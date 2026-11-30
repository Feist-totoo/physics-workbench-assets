# Olympus 10× 平场消色差物镜

资产 ID 为 `objective`。商用参考原型为 **Thorlabs / Olympus RMS10X**。

[器材索引](../README.md) · [接入规范](../integration.md) · [单件 GLB](../../glb/objective.glb) · [单件 OpenUSD](../../usd/objective.usdc) · [Blender 可编辑总库](../../physics-lab.blend)

## 使用与验收

1. 在扫描支路旋紧物镜，调整样品到适当焦面。
2. 焦面位移改变空间分辨率，观察图像失焦后重新调节。
3. 记录器材状态、实验步骤、有效读数及单位。换装或改接后更新采样工况。

## 课程位置

- [光电流成像](../courses.md#photocurrent-imaging)

## 机械、光学与电气接口

| 语义接口 | 用途 | GLB 同名节点 |
| --- | --- | --- |
| `ANCHOR-RMS-0p800-36` | 对准或接入点 | 存在 |
| `ANCHOR-base-m6.028` | 对准或接入点 | 存在 |
| `ANCHOR-objective-front` | 对准或接入点 | 存在 |
| `ANCHOR-working-plane` | 对准或接入点 | 存在 |
| `PIVOT-objective-focus` | 可动控制件 | 存在 |

## 课程绑定

| 课程 | 运行时字段 | 目标或挂点 | 课程内范围 |
| --- | --- | --- | --- |
| 光电流成像 | `focusUm` 物镜轴向离焦 | PIVOT-objective-focus | -1000–1000 μm，步长 20μm |

## 原型规格与建模范围

| 清单规格键 | 记录值 |
| --- | --- |
| `eflMm` | 18 |
| `lengthMm` | 38.8 |
| `na` | 0.25 |
| `workingDistanceMm` | 10.6 |
| `magnification` | 10 |
| `thread` | RMS 0.800-36 |

已经实现的内容

- 真实工作距离、RMS 接合端与焦平面
- 离焦影响点扩散和边缘过渡

待补齐或实物校核的内容

- 镜组处方未公开，光强变化用高斯焦束近似

实物校准状态为待校准。质量尚无校核值。

## 参考资料

- [Thorlabs RMS10X 物镜表及外形](https://www.thorlabs.com/catalogpages/v20/804.pdf)
- [Volition RMS10X](https://www.govolition.com/product/V40-RMS10X)
- [Thorlabs TTL180-A 与 Olympus 物镜配合](https://www.thorlabs.com/catalogpages/obsolete/2018/TL200-3P.pdf)
