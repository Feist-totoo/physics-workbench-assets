# 单摆力学架

资产 ID 为 `pendulum-rig`。商用参考原型为 **PASCO ME-9506 + ME-8752 + ME-8735 + ME-8741**。

[器材索引](../README.md) · [接入规范](../integration.md) · [单件 GLB](../../glb/pendulum-rig.glb) · [单件 OpenUSD](../../usd/pendulum-rig.usdc) · [Blender 可编辑总库](../../physics-lab.blend)

## 使用与验收

1. 测悬点到摆锤质心的摆长，拉到小角度后放手，移动光电门到经过位置。
2. 光电门偏离轨迹时应等待有效遮光，不使用理论周期代替读数。
3. 记录器材状态、实验步骤、有效读数及单位。换装或改接后更新采样工况。

## 课程位置

- [单摆的运动特性](../courses.md#simple-pendulum)

## 机械、光学与电气接口

| 语义接口 | 用途 | GLB 同名节点 |
| --- | --- | --- |
| `ANCHOR-RJ12-head` | 对准或接入点 | 存在 |
| `ANCHOR-bob-center` | 对准或接入点 | 存在 |
| `ANCHOR-ir-beam-center` | 对准或接入点 | 存在 |
| `ANCHOR-leveling-foot` | 对准或接入点 | 存在 |
| `ANCHOR-leveling-foot.001` | 对准或接入点 | 存在 |
| `ANCHOR-string-clip-0` | 对准或接入点 | 存在 |
| `ANCHOR-string-clip-1` | 对准或接入点 | 存在 |
| `ANCHOR-string-clip-2` | 对准或接入点 | 存在 |
| `PIVOT-base-clamp` | 可动控制件 | 存在 |
| `PIVOT-cord-length` | 可动控制件 | 存在 |
| `PIVOT-pendulum` | 可动控制件 | 存在 |
| `PIVOT-photogate-height` | 可动控制件 | 存在 |

## 课程绑定

| 课程 | 运行时字段 | 目标或挂点 | 课程内范围 |
| --- | --- | --- | --- |
| 单摆的运动特性 | `angle` 初始摆角 | PIVOT-pendulum | 1–75 °，步长 1° |
| 单摆的运动特性 | `gateOffset` 光电门高度偏移 | PIVOT-photogate-height | -0.06–0.06 m，步长 0.001m |
| 单摆的运动特性 | `motion`  | ANCHOR-bob-center | 由该步骤决定 |

## 原型规格与建模范围

| 清单规格键 | 记录值 |
| --- | --- |
| `standRodDiameterMm` | 12.7 |
| `standRodLengthMm` | 1200 |
| `baseFootSpanMm` | 250 |
| `baseSideSpanMm` | 260 |
| `baseMassKg` | 4 |
| `bobLengthMm` | 30 |
| `bobDiameterMm` | 25 |
| `minEffectiveLengthMm` | 200 |
| `maxEffectiveLengthMm` | 1000 |

已经实现的内容

- 三联摆夹、A 型底座和 1.2 m 立杆，V 形悬线与圆柱黄铜摆锤
- 悬线与摆锤位置随摆长改变，独立滑动光电门；移动出摆锤遮光范围时不产生计时脉冲

待补齐或实物校核的内容

- 摆锤外形根据原厂图片估算，少量毫米级尺寸需实测
- 现有课程采用黄铜摆；其他配套材料和阻力参数待验证

实物校准状态为待校准。质量尚无校核值。

## 参考资料

- [PASCO ME-9506 三联摆夹原厂手册](https://cdn.pasco.com/product_document/Pendulum-Clamp-Manual-ME-9506.pdf)
- [PASCO ME-8752 摆锤原厂手册](https://cdn.pasco.com/product_document/012-07569C.pdf)
- [PASCO ME-8735 底座与原厂夹脚间距](https://www.pasco.com/products/lab-supplies/clamps-rods-and-stands/me-8735)
- [PASCO ME-8741 立杆原厂尺寸](https://www.pasco.com/products/lab-supplies/clamps-rods-and-stands/stainless-steel-rod-120-cm)
- [PASCO 教学器材商店 · ME-8752](https://www.pasco.com/products/sensors/photogates/photogate-pendulum-set)
