# 光功率表及硅探测头

资产 ID 为 `virtual:lcd:meter`。商用参考原型为 **Thorlabs PM100D2 + S120C**。

[器材索引](../README.md) · [接入规范](../integration.md) · [单件 GLB](../../web-glb/web-lcd-meter.glb) · [单件 OpenUSD](../../usd/web-lcd-meter.usdc) · [Blender 可编辑总库](../../web-instruments.blend)

## 使用与验收

1. 接好硅探头，盖暗帽校零后开光读出功率。
2. 暗帽、断线与偏振消光在数据中保留为不同输入状态。
3. 记录器材状态、实验步骤、有效读数及单位。换装或改接后更新采样工况。

## 课程位置

- [液晶电光效应](../courses.md#lcd)

## 机械、光学与电气接口

| 语义接口 | 用途 | GLB 同名节点 |
| --- | --- | --- |
| `ANCHOR-lcd-console-detector` | 对准或接入点 | 存在 |
| `ANCHOR-lcd-detector-axis` | 对准或接入点 | 存在 |
| `ANCHOR-lcd-power-display` | 对准或接入点 | 存在 |
| `ANCHOR-lcd-sensor-cable` | 对准或接入点 | 存在 |
| `PIVOT-lcd-dark-cap` | 可动控制件 | 存在 |
| `PIVOT-lcd-zero-key` | 可动控制件 | 存在 |
| `PIVOT-pm-function-0` | 可动控制件 | 存在 |
| `PIVOT-pm-function-1` | 可动控制件 | 存在 |
| `PIVOT-pm-function-2` | 可动控制件 | 存在 |
| `PIVOT-pm-function-3` | 可动控制件 | 存在 |
| `PIVOT-pm-function-4` | 可动控制件 | 存在 |
| `PIVOT-pm-function-5` | 可动控制件 | 存在 |
| `PIVOT-pm-function-6` | 可动控制件 | 存在 |
| `PIVOT-pm-function-7` | 可动控制件 | 存在 |

## 课程绑定

| 课程 | 运行时字段 | 目标或挂点 | 课程内范围 |
| --- | --- | --- | --- |
| 液晶电光效应 | `capture`  | ANCHOR-lcd-power-display | 由该步骤决定 |

## 原型规格与建模范围

| 清单规格键 | 记录值 |
| --- | --- |
| `consoleMm` | 163、98.4、35 |
| `darkBaselineUw` | 0.02 |
| `wavelengthNm` | 632.8 |

已经实现的内容

- 功率屏、DE-9、探头遮光盖
- 遮光、无光及暗基线对原始读数和归一化的影响

待补齐或实物校核的内容

- 暗背景为教学设定，需用当前实机暗读数校准

实物校准状态为待校准。质量尚无校核值。

## 参考资料

- [原厂 PM100D2 机械图与面板手册](https://media.thorlabscms.cn/globalassets/items/p/pm/pm1/pm100d2/doc-102793.pdf?v=0116021237)
- [EMIN · PM100D2](https://emin.vn/ko/thorlabspm100d2-bo-dieu-khien-cong-suat-nang-luong-quang-hoc-thorlabs-pm100d2-10809894/pr.html)
- [原厂光电探头规格](https://www.thorlabs.us/catalogpages/Obsolete/2025/PM100D.pdf)
- [Volition · S120C](https://www.govolition.com/product/V40-S120C)
