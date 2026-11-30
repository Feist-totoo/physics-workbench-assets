# 无焊面包板

资产 ID 为 `breadboard`。商用参考原型为 **BusBoard Prototype Systems BB830**。

[器材索引](../README.md) · [接入规范](../integration.md) · [单件 GLB](../../glb/breadboard.glb) · [单件 OpenUSD](../../usd/breadboard.usdc) · [Blender 可编辑总库](../../physics-lab.blend)

## 使用与验收

1. 按孔排的内部连接拓扑插元件，确认相邻排与电源母线。
2. 只在同一电气节点内导通，松脱、误跨孔和短接进入电路状态。
3. 记录器材状态、实验步骤、有效读数及单位。换装或改接后更新采样工况。

## 课程位置

- [RLC 串联暂态效应](../courses.md#rlc-transient)

## 机械、光学与电气接口

| 语义接口 | 用途 | GLB 同名节点 |
| --- | --- | --- |
| `ANCHOR-power-rail-1` | 对准或接入点 | 存在 |
| `ANCHOR-power-rail-2` | 对准或接入点 | 存在 |
| `ANCHOR-power-rail-3` | 对准或接入点 | 存在 |
| `ANCHOR-power-rail-4` | 对准或接入点 | 存在 |
| `ANCHOR-terminal-bank-A1` | 对准或接入点 | 存在 |
| `ANCHOR-terminal-bank-F1` | 对准或接入点 | 存在 |

## 课程绑定

| 课程 | 运行时字段 | 目标或挂点 | 课程内范围 |
| --- | --- | --- | --- |
| RLC 串联暂态效应 | `breadboardLayout` 电容两脚的面包板孔位 | ANCHOR-terminal-bank-A1 | 分插两组孔、误插同组孔 |

## 原型规格与建模范围

| 清单规格键 | 记录值 |
| --- | --- |
| `lengthMm` | 165.1 |
| `widthMm` | 54.6 |
| `heightMm` | 8.5 |
| `holePitchMm` | 2.54 |
| `tiePoints` | 830 |
| `terminalStrips` | 126 |
| `busRails` | 4 |
| `powerRailPoints` | 50 |

已经实现的内容

- 830 插孔图样、四母线与两排五点连通组
- 在 RLC 实验选择同组时，电容等电位，波形改为 RL 响应

待补齐或实物校核的内容

- 插孔深度和弹片力
- 三维逐孔插拔与完整拓扑校核

实物校准状态为待校准。质量尚无校核值。

## 参考资料

- [BusBoard Prototype Systems · 原厂规格与图纸](https://busboard.com/BB830)
- [BB830 · 商家商品页](https://www.digikey.com/en/products/detail/busboard-prototype-systems/BB830/19200392)
