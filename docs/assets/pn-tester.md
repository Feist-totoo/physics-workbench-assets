# Keithley 2450 · 恒流读压

资产 ID 为 `pn-tester`。商用参考原型为 **Keithley 2450**。

[器材索引](../README.md) · [接入规范](../integration.md) · [单件 GLB](../../glb/pn-tester.glb) · [单件 OpenUSD](../../usd/pn-tester.usdc) · [Blender 可编辑总库](../../physics-lab.blend)

## 使用与验收

1. 选择恒流读压，确认正确前后端子和极性，再打开输出。
2. 反接、松接或输出关闭显示各自状态，结温与电压同时间记录。
3. 记录器材状态、实验步骤、有效读数及单位。换装或改接后更新采样工况。

## 课程位置

- [PN 结温度特性](../courses.md#pn-junction)

## 机械、光学与电气接口

| 语义接口 | 用途 | GLB 同名节点 |
| --- | --- | --- |
| `ANCHOR-display-center.005` | 对准或接入点 | 存在 |
| `ANCHOR-ethernet` | 对准或接入点 | 存在 |
| `ANCHOR-force-HI` | 对准或接入点 | 存在 |
| `ANCHOR-force-LO` | 对准或接入点 | 存在 |
| `ANCHOR-front-usb` | 对准或接入点 | 存在 |
| `ANCHOR-interlock` | 对准或接入点 | 存在 |
| `ANCHOR-output-status` | 对准或接入点 | 存在 |
| `ANCHOR-sense-HI` | 对准或接入点 | 存在 |
| `ANCHOR-sense-LO` | 对准或接入点 | 存在 |
| `ANCHOR-tsp-link` | 对准或接入点 | 存在 |
| `ANCHOR-usb-b` | 对准或接入点 | 存在 |
| `PIVOT-encoder` | 可动控制件 | 存在 |
| `PIVOT-enter` | 可动控制件 | 存在 |
| `PIVOT-exit` | 可动控制件 | 存在 |
| `PIVOT-front-rear` | 可动控制件 | 存在 |
| `PIVOT-function` | 可动控制件 | 存在 |
| `PIVOT-help` | 可动控制件 | 存在 |
| `PIVOT-home` | 可动控制件 | 存在 |
| `PIVOT-menu` | 可动控制件 | 存在 |
| `PIVOT-output` | 可动控制件 | 存在 |
| `PIVOT-power.003` | 可动控制件 | 存在 |
| `PIVOT-quick` | 可动控制件 | 存在 |
| `PIVOT-trigger` | 可动控制件 | 存在 |

## 课程绑定

| 课程 | 运行时字段 | 目标或挂点 | 课程内范围 |
| --- | --- | --- | --- |
| PN 结温度特性 | `current` 恒流源设定电流 | PIVOT-encoder | 0.05–2 mA，步长 0.05mA |
| PN 结温度特性 | `smuOutput` 源表输出 | PIVOT-output | 输出关闭、输出开启 |
| PN 结温度特性 | `smuSide` 源表端子选择 | PIVOT-front-rear | 前面板、后面板 |
| PN 结温度特性 | `setup`  | ANCHOR-force-HI | 由该步骤决定 |
| PN 结温度特性 | `capture`  | PIVOT-trigger | 由该步骤决定 |

## 原型规格与建模范围

| 清单规格键 | 记录值 |
| --- | --- |
| `widthMm` | 213.9 |
| `depthMm` | 403.8 |
| `heightMm` | 88.1 |
| `touchscreenInches` | 5 |
| `currentSourceMaxA` | 1 |
| `voltageSourceMaxV` | 200 |
| `measurementResolutionA` | 1e-14 |
| `measurementResolutionV` | 1e-08 |

已经实现的内容

- 拆柄机身尺寸、独立 FORCE / SENSE 四孔、控制编码器和输出键
- 恒流测电压或源压测光电流，根据接线和输出状态计算有效读数

待补齐或实物校核的内容

- 面板按钮重复三维尺寸依据照片估计
- 实验限制采用软件合规值，未复刻全部固件菜单或原厂仪器误差

实物校准状态为待校准。质量尚无校核值。

## 参考资料

- [Tektronix Keithley 2450 原厂规格与购买](https://www.tek.com/en/products/keithley/source-measure-units/2400-graphical-series-sourcemeter)
- [2450-901-01 Rev E 外形图与接线](https://download.tek.com/manual/2450-901-01E_Sept_2019_Ref.pdf)
