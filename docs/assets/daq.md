# 数据采集器

资产 ID 为 `daq`。商用参考原型为 **NI USB-6002（782606-01）**。

[器材索引](../README.md) · [接入规范](../integration.md) · [单件 GLB](../../glb/daq.glb) · [单件 OpenUSD](../../usd/daq.usdc) · [Blender 可编辑总库](../../physics-lab.blend)

## 使用与验收

1. 连接采集传感器和目标通道，确认输入信号后采集振幅、相位或波形。
2. 采集状态和后处理参数留存，悬空信号不当成测量值。
3. 记录器材状态、实验步骤、有效读数及单位。换装或改接后更新采样工况。

## 课程位置

- [波尔共振与受迫振动](../courses.md#pohl-resonance)

## 机械、光学与电气接口

| 语义接口 | 用途 | GLB 同名节点 |
| --- | --- | --- |
| `ANCHOR-terminal-A01` | 对准或接入点 | 存在 |
| `ANCHOR-terminal-A02` | 对准或接入点 | 存在 |
| `ANCHOR-terminal-A03` | 对准或接入点 | 存在 |
| `ANCHOR-terminal-A04` | 对准或接入点 | 存在 |
| `ANCHOR-terminal-A05` | 对准或接入点 | 存在 |
| `ANCHOR-terminal-A06` | 对准或接入点 | 存在 |
| `ANCHOR-terminal-A07` | 对准或接入点 | 存在 |
| `ANCHOR-terminal-A08` | 对准或接入点 | 存在 |
| `ANCHOR-terminal-A09` | 对准或接入点 | 存在 |
| `ANCHOR-terminal-A10` | 对准或接入点 | 存在 |
| `ANCHOR-terminal-A11` | 对准或接入点 | 存在 |
| `ANCHOR-terminal-A12` | 对准或接入点 | 存在 |
| `ANCHOR-terminal-A13` | 对准或接入点 | 存在 |
| `ANCHOR-terminal-A14` | 对准或接入点 | 存在 |
| `ANCHOR-terminal-A15` | 对准或接入点 | 存在 |
| `ANCHOR-terminal-A16` | 对准或接入点 | 存在 |
| `ANCHOR-terminal-B01` | 对准或接入点 | 存在 |
| `ANCHOR-terminal-B02` | 对准或接入点 | 存在 |
| `ANCHOR-terminal-B03` | 对准或接入点 | 存在 |
| `ANCHOR-terminal-B04` | 对准或接入点 | 存在 |
| `ANCHOR-terminal-B05` | 对准或接入点 | 存在 |
| `ANCHOR-terminal-B06` | 对准或接入点 | 存在 |
| `ANCHOR-terminal-B07` | 对准或接入点 | 存在 |
| `ANCHOR-terminal-B08` | 对准或接入点 | 存在 |
| `ANCHOR-terminal-B09` | 对准或接入点 | 存在 |
| `ANCHOR-terminal-B10` | 对准或接入点 | 存在 |
| `ANCHOR-terminal-B11` | 对准或接入点 | 存在 |
| `ANCHOR-terminal-B12` | 对准或接入点 | 存在 |
| `ANCHOR-terminal-B13` | 对准或接入点 | 存在 |
| `ANCHOR-terminal-B14` | 对准或接入点 | 存在 |
| `ANCHOR-terminal-B15` | 对准或接入点 | 存在 |
| `ANCHOR-terminal-B16` | 对准或接入点 | 存在 |
| `ANCHOR-usb-host` | 对准或接入点 | 存在 |

## 课程绑定

| 课程 | 运行时字段 | 目标或挂点 | 课程内范围 |
| --- | --- | --- | --- |
| 波尔共振与受迫振动 | `monitorPower` 显示器电源 | PIVOT-monitor-power | 关机、开机 |
| 波尔共振与受迫振动 | `displayInput` 显示器输入 | PIVOT-monitor-input | DisplayPort · 采集电脑、HDMI · 未连接、VGA · 未连接 |
| 波尔共振与受迫振动 | `capture`  | ANCHOR-display-center | 由该步骤决定 |

## 原型规格与建模范围

| 清单规格键 | 记录值 |
| --- | --- |
| `lengthMm` | 86.2 |
| `bodyWidthMm` | 75.4 |
| `overallWidthMm` | 93.2 |
| `heightMm` | 23.6 |
| `analogInChannels` | 8 |
| `analogInResolutionBits` | 16 |
| `sampleRateKsps` | 50 |

已经实现的内容

- 带 DE 壳侧接线排和 USB 口
- 波尔摆的采集和模式切换从电脑面板操作

待补齐或实物校核的内容

- DAQmx 命令、实际抗混叠和完整针位布线

实物校准状态为待校准。质量尚无校核值。

## 参考资料

- [NI · 原厂规格与图纸](https://docs-be.ni.com/bundle/usb-6002-specs/raw/resource/enus/374371a.pdf)
- [USB-6002（782606-01） · 商家商品页](https://www.newark.com/ni-now-part-of-emerson/782606-01/multifunction-i-o-device-usb-6002/dp/14AJ5581)
