# Keithley 2450 · 源压读流

资产 ID 为 `source-meter`。商用参考原型为 **Keithley 2450**。

[器材索引](../README.md) · [接入规范](../integration.md) · [单件 GLB](../../glb/source-meter.glb) · [单件 OpenUSD](../../usd/source-meter.usdc) · [Blender 可编辑总库](../../physics-lab.blend)

## 使用与验收

1. 选择源压读流，接好样品端并校零，再启用扫描采样。
2. 超量程、前后端不一致与样品离焦分别影响读数或图像。
3. 记录器材状态、实验步骤、有效读数及单位。换装或改接后更新采样工况。

## 课程位置

- [光电流成像](../courses.md#photocurrent-imaging)

## 机械、光学与电气接口

| 语义接口 | 用途 | GLB 同名节点 |
| --- | --- | --- |
| `ANCHOR-display-center.009` | 对准或接入点 | 存在 |
| `ANCHOR-ethernet.001` | 对准或接入点 | 存在 |
| `ANCHOR-force-HI.001` | 对准或接入点 | 存在 |
| `ANCHOR-force-LO.001` | 对准或接入点 | 存在 |
| `ANCHOR-front-usb.001` | 对准或接入点 | 存在 |
| `ANCHOR-interlock.001` | 对准或接入点 | 存在 |
| `ANCHOR-output-status.001` | 对准或接入点 | 存在 |
| `ANCHOR-sense-HI.001` | 对准或接入点 | 存在 |
| `ANCHOR-sense-LO.001` | 对准或接入点 | 存在 |
| `ANCHOR-tsp-link.001` | 对准或接入点 | 存在 |
| `ANCHOR-usb-b.001` | 对准或接入点 | 存在 |
| `PIVOT-encoder.001` | 可动控制件 | 存在 |
| `PIVOT-enter.001` | 可动控制件 | 存在 |
| `PIVOT-exit.001` | 可动控制件 | 存在 |
| `PIVOT-front-rear.001` | 可动控制件 | 存在 |
| `PIVOT-function.001` | 可动控制件 | 存在 |
| `PIVOT-help.001` | 可动控制件 | 存在 |
| `PIVOT-home.001` | 可动控制件 | 存在 |
| `PIVOT-menu.001` | 可动控制件 | 存在 |
| `PIVOT-output.001` | 可动控制件 | 存在 |
| `PIVOT-power.004` | 可动控制件 | 存在 |
| `PIVOT-quick.001` | 可动控制件 | 存在 |
| `PIVOT-trigger.001` | 可动控制件 | 存在 |

## 课程绑定

| 课程 | 运行时字段 | 目标或挂点 | 课程内范围 |
| --- | --- | --- | --- |
| 光电流成像 | `bias` 样品反偏 | PIVOT-encoder | 0–10 V，步长 0.05V |
| 光电流成像 | `smuOutput` 源表输出 | PIVOT-output | 输出关闭、输出开启 |
| 光电流成像 | `smuSide` 源表端子选择 | PIVOT-front-rear | 前面板、后面板 |
| 光电流成像 | `capture`  | PIVOT-trigger | 由该步骤决定 |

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
