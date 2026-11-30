# 可调电阻箱

资产 ID 为 `resistance-box`。商用参考原型为 **Extech 380400**。

[器材索引](../README.md) · [接入规范](../integration.md) · [单件 GLB](../../glb/resistance-box.glb) · [单件 OpenUSD](../../usd/resistance-box.usdc) · [Blender 可编辑总库](../../physics-lab.blend)

## 使用与验收

1. 先根据实验置安全负载，再逐档拨动十进滑块并查看总负载。
2. 从滑块组合计算电阻，超出允许条件时按仪表工况显示。
3. 记录器材状态、实验步骤、有效读数及单位。换装或改接后更新采样工况。

## 课程位置

- [太阳能电池特性](../courses.md#solar-cell)
- [非线性电路的混沌现象](../courses.md#nonlinear-chaos)

## 机械、光学与电气接口

| 语义接口 | 用途 | GLB 同名节点 |
| --- | --- | --- |
| `ANCHOR-R-A` | 对准或接入点 | 存在 |
| `ANCHOR-R-B` | 对准或接入点 | 存在 |
| `ANCHOR-case-earth` | 对准或接入点 | 存在 |
| `ANCHOR-decade-0` | 对准或接入点 | 存在 |
| `ANCHOR-decade-1` | 对准或接入点 | 存在 |
| `ANCHOR-decade-2` | 对准或接入点 | 存在 |
| `ANCHOR-decade-3` | 对准或接入点 | 存在 |
| `ANCHOR-decade-4` | 对准或接入点 | 存在 |
| `ANCHOR-decade-5` | 对准或接入点 | 存在 |
| `ANCHOR-decade-6` | 对准或接入点 | 存在 |
| `PIVOT-switch-0-1` | 可动控制件 | 存在 |
| `PIVOT-switch-0-2` | 可动控制件 | 存在 |
| `PIVOT-switch-0-3` | 可动控制件 | 存在 |
| `PIVOT-switch-0-4` | 可动控制件 | 存在 |
| `PIVOT-switch-1-1` | 可动控制件 | 存在 |
| `PIVOT-switch-1-2` | 可动控制件 | 存在 |
| `PIVOT-switch-1-3` | 可动控制件 | 存在 |
| `PIVOT-switch-1-4` | 可动控制件 | 存在 |
| `PIVOT-switch-2-1` | 可动控制件 | 存在 |
| `PIVOT-switch-2-2` | 可动控制件 | 存在 |
| `PIVOT-switch-2-3` | 可动控制件 | 存在 |
| `PIVOT-switch-2-4` | 可动控制件 | 存在 |
| `PIVOT-switch-3-1` | 可动控制件 | 存在 |
| `PIVOT-switch-3-2` | 可动控制件 | 存在 |
| `PIVOT-switch-3-3` | 可动控制件 | 存在 |
| `PIVOT-switch-3-4` | 可动控制件 | 存在 |
| `PIVOT-switch-4-1` | 可动控制件 | 存在 |
| `PIVOT-switch-4-2` | 可动控制件 | 存在 |
| `PIVOT-switch-4-3` | 可动控制件 | 存在 |
| `PIVOT-switch-4-4` | 可动控制件 | 存在 |
| `PIVOT-switch-5-1` | 可动控制件 | 存在 |
| `PIVOT-switch-5-2` | 可动控制件 | 存在 |
| `PIVOT-switch-5-3` | 可动控制件 | 存在 |
| `PIVOT-switch-5-4` | 可动控制件 | 存在 |
| `PIVOT-switch-6-1` | 可动控制件 | 存在 |
| `PIVOT-switch-6-2` | 可动控制件 | 存在 |
| `PIVOT-switch-6-3` | 可动控制件 | 存在 |
| `PIVOT-switch-6-4` | 可动控制件 | 存在 |

## 课程绑定

| 课程 | 运行时字段 | 目标或挂点 | 课程内范围 |
| --- | --- | --- | --- |
| 太阳能电池特性 | `ohms` 负载电阻 | ANCHOR-decade-1 | 0–11111110 Ω，步长 1Ω |
| 太阳能电池特性 | `load+` 电阻端 1 | ANCHOR-R-A | 电气连接 |
| 太阳能电池特性 | `load-` 电阻端 2 | ANCHOR-R-B | 电气连接 |

## 原型规格与建模范围

| 清单规格键 | 记录值 |
| --- | --- |
| `widthMm` | 117 |
| `lengthMm` | 147 |
| `caseHeightMm` | 33 |
| `terminalHeightMm` | 51 |
| `residualOhm` | 0.3 |
| `decades` | 7 |
| `switchCount` | 28 |
| `elementPowerW` | 0.3 |

已经实现的内容

- 7 个十进位、28 个滑块和独立机壳地端
- 太阳能电池负载功率计算采用滑块阻值与 0.3 Ω 残余电阻

待补齐或实物校核的内容

- 电阻漂移及各档功率实测
- 混沌课程的无量纲参数仍按教学推导

实物校准状态为待校准。质量尚无校核值。

## 参考资料

- [Extech 原厂规格及手册下载](https://www.extech.com/products/380400/?model=380400)
- [Extech 面板图与参数表](https://res.cloudinary.com/iwh/image/upload/q_auto%2Cg_center/assets/1/26/Documents/Extech/380400/380400_doc_1.pdf)
- [JJS Technical Services · 380400](https://www.jjstech.com/ext-380400.html)
