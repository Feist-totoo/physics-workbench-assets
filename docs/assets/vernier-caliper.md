# 游标卡尺

资产 ID 为 `vernier-caliper`。商用参考原型为 **Mitutoyo 530-122**。

[器材索引](../README.md) · [接入规范](../integration.md) · [单件 GLB](../../glb/vernier-caliper.glb) · [单件 OpenUSD](../../usd/vernier-caliper.usdc) · [Blender 可编辑总库](../../physics-lab.blend)

## 使用与验收

1. 合拢检查零位，松锁后平移外测爪，夹到摆锤两侧再读主尺和游标。
2. 同时保留几何开度和 0.02 mm 量化，外测流程单独验收。
3. 记录器材状态、实验步骤、有效读数及单位。换装或改接后更新采样工况。

## 课程位置

- [单摆的运动特性](../courses.md#simple-pendulum)

## 机械、光学与电气接口

| 语义接口 | 用途 | GLB 同名节点 |
| --- | --- | --- |
| `ANCHOR-fixed-measurement-face` | 对准或接入点 | 存在 |
| `ANCHOR-moving-measurement-face` | 对准或接入点 | 存在 |
| `PIVOT-slide-lock` | 可动控制件 | 存在 |
| `PIVOT-sliding-jaw` | 可动控制件 | 存在 |

## 课程绑定

| 课程 | 运行时字段 | 目标或挂点 | 课程内范围 |
| --- | --- | --- | --- |
| 单摆的运动特性 | `jaw` 卡尺开度 | PIVOT-sliding-jaw | 0–150 mm，步长 0.02mm |

## 原型规格与建模范围

| 清单规格键 | 记录值 |
| --- | --- |
| `capacityMm` | 150 |
| `resolutionMm` | 0.02 |
| `maxErrorMm` | 0.03 |
| `totalMassKg` | 0.143 |
| `closedLengthMm` | 229 |
| `beamWidthMm` | 16 |
| `outsideJawReachMm` | 40 |

已经实现的内容

- 闭合长度与主尺宽度
- 外测爪伸长
- 0–150 mm 滑移
- 0.02 mm 游标刻线

待补齐或实物校核的内容

- 同型号实物的计量校核
- 内测爪和零件厚度的完整制造尺寸
- 分部件质量和摩擦
- 深度与内测接触判定

实物校准状态为待校准。质量记录为 0.143 kg。

## 参考资料

- [Mitutoyo 530 系列游标卡尺产品规格](https://mitutoyo.com/products/small-tool-instruments-and-data-management/calipers/vernier-calipers/vernier-scale-caliper/)
- [Mitutoyo 量具目录 D 章与 530 系列外形图](https://www.mitutoyo.com/webfoo/wp-content/uploads/D_section.pdf)
- [MonotaRO · Mitutoyo 530-122](https://www.monotaro.com/g/02028612/)
