# 四端 1 mΩ 标准电阻

资产 ID 为 `kelvin-standard`。商用参考原型为 **IET Labs SRX-0.001**。

[器材索引](../README.md) · [接入规范](../integration.md) · [单件 GLB](../../glb/kelvin-standard.glb) · [单件 OpenUSD](../../usd/kelvin-standard.usdc) · [Blender 可编辑总库](../../physics-lab.blend)

## 使用与验收

1. 把 1 mΩ 标准电阻的两端电流端串入电流回路，两个内测压端接比率臂。
2. 使用独立的电流和电压点，混接后按错误拓扑显示异常。
3. 记录器材状态、实验步骤、有效读数及单位。换装或改接后更新采样工况。

## 课程位置

- [双臂电桥测低电阻](../courses.md#kelvin-bridge)

## 机械、光学与电气接口

| 语义接口 | 用途 | GLB 同名节点 |
| --- | --- | --- |
| `ANCHOR-current-hi` | 对准或接入点 | 存在 |
| `ANCHOR-current-lo` | 对准或接入点 | 存在 |
| `ANCHOR-earth` | 对准或接入点 | 存在 |
| `ANCHOR-sense-hi` | 对准或接入点 | 存在 |
| `ANCHOR-sense-lo` | 对准或接入点 | 存在 |

## 课程绑定

| 课程 | 运行时字段 | 目标或挂点 | 课程内范围 |
| --- | --- | --- | --- |
| 双臂电桥测低电阻 | `ratio` 桥臂比 r | PIVOT-bridge-decade-5 | 0.1–16，步长 0.01 |
| 双臂电桥测低电阻 | `bridgeStage` 电桥检流按钮 | PIVOT-balance-fine | 保护、粗调、细调 |
| 双臂电桥测低电阻 | `setup`  | ANCHOR-unknown-common | 由该步骤决定 |

## 原型规格与建模范围

| 清单规格键 | 记录值 |
| --- | --- |
| `widthMm` | 105 |
| `depthMm` | 127 |
| `heightMm` | 86 |
| `bindingPostPitchMm` | 19.05 |
| `resistanceOhms` | 0.001 |
| `maxCurrentA` | 14 |
| `maxPowerW` | 0.2 |
| `tempcoPpmPerC` | 20 |
| `nominalAdjustmentPpm` | 200 |

已经实现的内容

- 原厂外廓与 3/4 英寸接线柱间距，分设电流端、电压端及保护接地
- 标称 1 mΩ 进入电桥求解

待补齐或实物校核的内容

- 实际校准值和工厂面板小件的位置需实测
- 网页按标称 23°C 低功率处理

实物校准状态为待校准。质量尚无校核值。

## 参考资料

- [IET Labs SRX-SRC 原厂规格](https://ru.ietlabs.com/pdf/Datasheets/SRX_SRC.pdf)
- [IET Labs · SRX-0.001 原厂询价](https://jp.ietlabs.com/srx-0-001-resistance-standard.html)
