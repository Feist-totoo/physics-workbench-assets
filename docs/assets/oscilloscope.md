# 双通道示波器

资产 ID 为 `oscilloscope`。商用参考原型为 **RIGOL DHO802**。

[器材索引](../README.md) · [接入规范](../integration.md) · [单件 GLB](../../glb/oscilloscope.glb) · [单件 OpenUSD](../../usd/oscilloscope.usdc) · [Blender 可编辑总库](../../physics-lab.blend)

## 使用与验收

1. 将 CH1/CH2 接到目标节点，调整垂直档位和时基，再选择合适显示模式。
2. 探头悬空无有效波形，X–Y 同节点时观察退化轨迹。
3. 记录器材状态、实验步骤、有效读数及单位。换装或改接后更新采样工况。

## 课程位置

- [RLC 串联暂态效应](../courses.md#rlc-transient)
- [非线性电路的混沌现象](../courses.md#nonlinear-chaos)

## 机械、光学与电气接口

| 语义接口 | 用途 | GLB 同名节点 |
| --- | --- | --- |
| `ANCHOR-CH1` | 对准或接入点 | 存在 |
| `ANCHOR-CH2` | 对准或接入点 | 存在 |
| `ANCHOR-EXT-TRIG` | 对准或接入点 | 存在 |
| `ANCHOR-display-center.007` | 对准或接入点 | 存在 |
| `PIVOT-horizontal-position` | 可动控制件 | 存在 |
| `PIVOT-power.006` | 可动控制件 | 存在 |
| `PIVOT-run-stop` | 可动控制件 | 存在 |
| `PIVOT-softkey-0` | 可动控制件 | 存在 |
| `PIVOT-softkey-1` | 可动控制件 | 存在 |
| `PIVOT-softkey-2` | 可动控制件 | 存在 |
| `PIVOT-softkey-3` | 可动控制件 | 存在 |
| `PIVOT-softkey-4` | 可动控制件 | 存在 |
| `PIVOT-softkey-5` | 可动控制件 | 存在 |
| `PIVOT-support-leg` | 可动控制件 | 存在 |
| `PIVOT-support-leg.001` | 可动控制件 | 存在 |
| `PIVOT-timebase` | 可动控制件 | 存在 |
| `PIVOT-vertical-position` | 可动控制件 | 存在 |
| `PIVOT-volts-div` | 可动控制件 | 存在 |

## 课程绑定

| 课程 | 运行时字段 | 目标或挂点 | 课程内范围 |
| --- | --- | --- | --- |
| RLC 串联暂态效应 | `time` 时间游标 t | PIVOT-timebase | 0–15 ms，步长 0.05ms |
| RLC 串联暂态效应 | `rlcProbe`  | ANCHOR-CH1 | 由该步骤决定 |
| RLC 串联暂态效应 | `capture`  | PIVOT-run-stop | 由该步骤决定 |
| 非线性电路的混沌现象 | `scopeMode`  | PIVOT-softkey-0 | 由该步骤决定 |
| 非线性电路的混沌现象 | `ch1`  | ANCHOR-CH1 | 由该步骤决定 |
| 非线性电路的混沌现象 | `ch2`  | ANCHOR-CH2 | 由该步骤决定 |
| 非线性电路的混沌现象 | `scopeX` X 轴灵敏度 | PIVOT-vertical-position | 0.15–1 /格，步长 0.05/格 |
| 非线性电路的混沌现象 | `scopeY` Y 轴灵敏度 | PIVOT-volts-div | 0.04–0.6 /格，步长 0.02/格 |
| 非线性电路的混沌现象 | `scopeT` 扫描时基 | PIVOT-timebase | 1–8 /格，步长 0.5/格 |
| 非线性电路的混沌现象 | `scopeRun`  | PIVOT-run-stop | 由该步骤决定 |
| 非线性电路的混沌现象 | `capture`  | PIVOT-softkey-5 | 由该步骤决定 |

## 原型规格与建模范围

| 清单规格键 | 记录值 |
| --- | --- |
| `widthMm` | 265.36 |
| `heightMm` | 161.75 |
| `depthMm` | 77.38 |
| `analogChannels` | 2 |
| `adcBits` | 12 |
| `bandwidthMHz` | 70 |
| `sampleRateGsps` | 1.25 |
| `screenDiagonalInch` | 7 |

已经实现的内容

- 双通道 BNC、独立时基、量程旋钮与波形渲染
- RLC 暂态与混沌实验可采集、切换通道和模式

待补齐或实物校核的内容

- 完整触发菜单、探头衰减与 ADC 误差

实物校准状态为待校准。质量尚无校核值。

## 参考资料

- [RIGOL DHO800 原厂用户指南](https://rigoltechnologies.com/wp-content/uploads/2026/07/DHO800_UserGuide_EN.pdf)
- [DigiKey · DHO802](https://www.digikey.com/en/products/detail/rigol-technologies/DHO802/21421246)
