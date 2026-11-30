# 函数发生器

资产 ID 为 `function-generator`。商用参考原型为 **RIGOL DG822 Pro**。

[器材索引](../README.md) · [接入规范](../integration.md) · [单件 GLB](../../glb/function-generator.glb) · [单件 OpenUSD](../../usd/function-generator.usdc) · [Blender 可编辑总库](../../physics-lab.blend)

## 使用与验收

1. 选波形和频率，核对幅度与输出阻抗，接好后打开输出。
2. 50 Ω 源内阻进入 RLC 计算，区分缓冲和直出工况。
3. 记录器材状态、实验步骤、有效读数及单位。换装或改接后更新采样工况。

## 课程位置

- [RLC 串联暂态效应](../courses.md#rlc-transient)

## 机械、光学与电气接口

| 语义接口 | 用途 | GLB 同名节点 |
| --- | --- | --- |
| `ANCHOR-display-center.008` | 对准或接入点 | 存在 |
| `ANCHOR-output-1` | 对准或接入点 | 存在 |
| `ANCHOR-output-2` | 对准或接入点 | 存在 |
| `PIVOT-ampl` | 可动控制件 | 存在 |
| `PIVOT-numeric-0` | 可动控制件 | 存在 |
| `PIVOT-numeric-1` | 可动控制件 | 存在 |
| `PIVOT-numeric-10` | 可动控制件 | 存在 |
| `PIVOT-numeric-11` | 可动控制件 | 存在 |
| `PIVOT-numeric-2` | 可动控制件 | 存在 |
| `PIVOT-numeric-3` | 可动控制件 | 存在 |
| `PIVOT-numeric-4` | 可动控制件 | 存在 |
| `PIVOT-numeric-5` | 可动控制件 | 存在 |
| `PIVOT-numeric-6` | 可动控制件 | 存在 |
| `PIVOT-numeric-7` | 可动控制件 | 存在 |
| `PIVOT-numeric-8` | 可动控制件 | 存在 |
| `PIVOT-numeric-9` | 可动控制件 | 存在 |
| `PIVOT-output-1` | 可动控制件 | 存在 |
| `PIVOT-output-2` | 可动控制件 | 存在 |
| `PIVOT-power.007` | 可动控制件 | 存在 |
| `PIVOT-support-leg.002` | 可动控制件 | 存在 |
| `PIVOT-support-leg.003` | 可动控制件 | 存在 |
| `PIVOT-wave-ARB` | 可动控制件 | 存在 |
| `PIVOT-wave-BURST` | 可动控制件 | 存在 |
| `PIVOT-wave-MOD` | 可动控制件 | 存在 |
| `PIVOT-wave-NOISE` | 可动控制件 | 存在 |
| `PIVOT-wave-PULSE` | 可动控制件 | 存在 |
| `PIVOT-wave-RAMP` | 可动控制件 | 存在 |
| `PIVOT-wave-SIN` | 可动控制件 | 存在 |
| `PIVOT-wave-SQU` | 可动控制件 | 存在 |
| `PIVOT-wave-SWEEP` | 可动控制件 | 存在 |

## 课程绑定

| 课程 | 运行时字段 | 目标或挂点 | 课程内范围 |
| --- | --- | --- | --- |
| RLC 串联暂态效应 | `volts` 阶跃电压 | PIVOT-ampl | 0.1–0.9 V，步长 0.1V |
| RLC 串联暂态效应 | `sourceMode` 信号源到台面接法 | ANCHOR-output-1 | 经低阻抗缓冲、50 Ω 直出 |

## 原型规格与建模范围

| 清单规格键 | 记录值 |
| --- | --- |
| `widthMm` | 266 |
| `heightMm` | 165 |
| `depthMm` | 80 |
| `channels` | 2 |
| `maxFrequencyMHz` | 25 |
| `sampleRateMsps` | 625 |
| `outputImpedanceOhm` | 50 |
| `screenDiagonalInch` | 7 |

已经实现的内容

- 双 BNC 输出、幅值控件和 7 英寸显示区域
- RLC 可选择低阻抗缓冲或 50 Ω 直出并观察不同阻尼

待补齐或实物校核的内容

- 全功能菜单、波形边缘非理想性、实物输出测量

实物校准状态为待校准。质量尚无校核值。

## 参考资料

- [RIGOL DG800 Pro 原厂数据表](https://download.rigol.com/en/Manual/Waveform%20Generator/DG800%20Pro/DG800Pro_DataSheet_EN.pdf)
- [RIGOL DG800 Pro 用户手册图示](https://device.report/m/f7681d91814c1e1b00fb5e7ca3f58c41aba23f55d229a7b01a2e166bd286b297)
- [普源精电商城 · DG822 Pro](https://mall.rigol.com/waveform-generator/dg822-pro.html)
