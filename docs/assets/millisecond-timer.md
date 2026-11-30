# 毫秒计

资产 ID 为 `millisecond-timer`。商用参考原型为 **PASCO ME-9215B**。

[器材索引](../README.md) · [接入规范](../integration.md) · [单件 GLB](../../glb/millisecond-timer.glb) · [单件 OpenUSD](../../usd/millisecond-timer.usdc) · [Blender 可编辑总库](../../physics-lab.blend)

## 使用与验收

1. 插入光电门 GATE，清零并选择遮光事件数与时间分辨率，再释放摆锤。
2. 缺触发时为等待，记录时明确事件是遮光时长、半周期还是周期。
3. 记录器材状态、实验步骤、有效读数及单位。换装或改接后更新采样工况。

## 课程位置

- [单摆的运动特性](../courses.md#simple-pendulum)

## 机械、光学与电气接口

| 语义接口 | 用途 | GLB 同名节点 |
| --- | --- | --- |
| `ANCHOR-DC-7V5` | 对准或接入点 | 存在 |
| `ANCHOR-GATE1` | 对准或接入点 | 存在 |
| `ANCHOR-GATE2` | 对准或接入点 | 存在 |
| `ANCHOR-display-center.003` | 对准或接入点 | 存在 |
| `PIVOT-reset` | 可动控制件 | 存在 |
| `PIVOT-start` | 可动控制件 | 存在 |
| `PIVOT-timer-memory` | 可动控制件 | 存在 |
| `PIVOT-timer-mode` | 可动控制件 | 存在 |
| `PIVOT-timer-resolution` | 可动控制件 | 存在 |

## 课程绑定

| 课程 | 运行时字段 | 目标或挂点 | 课程内范围 |
| --- | --- | --- | --- |
| 单摆的运动特性 | `setup`  | ANCHOR-GATE1 | 由该步骤决定 |
| 单摆的运动特性 | `timerMode` 光电门计时档 | PIVOT-timer-mode | Pendulum · 完整周期、Pulse · 相邻遮光、Gate · 单次遮光 |
| 单摆的运动特性 | `timerResolution` 计时分辨力 | PIVOT-timer-resolution | 0.1 ms、1 ms |
| 单摆的运动特性 | `motion`  | PIVOT-start | 由该步骤决定 |
| 单摆的运动特性 | `resetTiming`  | PIVOT-reset | 由该步骤决定 |
| 单摆的运动特性 | `capture`  | ANCHOR-display-center | 由该步骤决定 |

## 原型规格与建模范围

| 清单规格键 | 记录值 |
| --- | --- |
| `fineResolutionS` | 0.0001 |
| `coarseResolutionS` | 0.001 |
| `timingBlocksForPendulumMode` | 3 |
| `nominalAccuracyPercentFullScale` | 0.05 |
| `batteryCount` | 4 |

已经实现的内容

- 独立光电门输入、电源及精度开关，面板操作复位和选择三种计时模式
- Gate 按单次遮光宽度计时、Pulse 按相邻两次、Pendulum 按第一次至第三次；等待时显示计时状态

待补齐或实物校核的内容

- 外壳尺⼨以原厂图比例建模，具体机壳尺寸待实测
- 记忆功能与实际光电门的电子延迟未校准

实物校准状态为待校准。质量尚无校核值。

## 参考资料

- [PASCO ME-9215B 原厂计时与操作手册](https://cdn.pasco.com/product_document/Photogate-Timer-Manual-ME-9215B.pdf)
- [PASCO 教学器材商店 · ME-9215B](https://www.pasco.com/products/lab-apparatus/mechanics/timers/photogate-timer)
