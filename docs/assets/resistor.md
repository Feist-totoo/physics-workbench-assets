# 多圈微调电位器

资产 ID 为 `resistor`。商用参考原型为 **Bourns 3296W-1-101LF**。

[器材索引](../README.md) · [接入规范](../integration.md) · [单件 GLB](../../glb/resistor.glb) · [单件 OpenUSD](../../usd/resistor.usdc) · [Blender 可编辑总库](../../physics-lab.blend)

## 使用与验收

1. 核对 W 滑臂和两端脚，在调阻回路中旋动顶槽查看阻值。
2. UI 按行程和有效接线改变电阻，断开滑臂须保持开路行为。
3. 记录器材状态、实验步骤、有效读数及单位。换装或改接后更新采样工况。

## 课程位置

- [RLC 串联暂态效应](../courses.md#rlc-transient)

## 机械、光学与电气接口

| 语义接口 | 用途 | GLB 同名节点 |
| --- | --- | --- |
| `ANCHOR-lead--1` | 对准或接入点 | 存在 |
| `ANCHOR-lead-1` | 对准或接入点 | 存在 |
| `ANCHOR-lead-3` | 对准或接入点 | 存在 |
| `PIVOT-resistance-adjust` | 可动控制件 | 存在 |

## 课程绑定

| 课程 | 运行时字段 | 目标或挂点 | 课程内范围 |
| --- | --- | --- | --- |
| RLC 串联暂态效应 | `r` 总串联电阻 R（含线圈） | PIVOT-resistance-adjust | 6–65 Ω，步长 1Ω |
| RLC 串联暂态效应 | `portR`  | ANCHOR-lead--1 | 由该步骤决定 |

## 原型规格与建模范围

| 清单规格键 | 记录值 |
| --- | --- |
| `widthMm` | 9.53 |
| `depthMm` | 4.83 |
| `heightWithScrewMm` | 10.03 |
| `pinPitchMm` | 2.54 |
| `pinDiameterMm` | 0.51 |
| `resistanceOhm` | 100 |
| `tolerancePct` | 10 |
| `effectiveTurns` | 25 |
| `powerW` | 0.5 |
| `minimumResistanceOhmMax` | 2 |

已经实现的内容

- 顶调壳体、开槽调节轴和三脚
- RLC 串联时使用 1 脚和 2 脚滑端
- 25 圈有效行程映射至电阻

待补齐或实物校核的内容

- 阻值误差与接触电阻、回差及寿命实测

实物校准状态为待校准。质量尚无校核值。

## 参考资料

- [Bourns 3296 原厂引脚与外形图](https://www.bourns.com/docs/product-datasheets/3296.pdf)
- [DigiKey · 3296W-1-101LF](https://www.digikey.com/en/products/detail/bourns-inc/3296W-1-101LF/1088043)
