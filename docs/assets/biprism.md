# 菲涅耳双棱镜

资产 ID 为 `biprism`。商用参考原型为 **PHYWE 08556-00**。

[器材索引](../README.md) · [接入规范](../integration.md) · [单件 GLB](../../glb/biprism.glb) · [单件 OpenUSD](../../usd/biprism.usdc) · [Blender 可编辑总库](../../physics-lab.blend)

## 使用与验收

1. 将两个楔面的棱线对准单缝方向，沿光轴微移并调整滚转角。
2. 挡住一侧后双束干涉消失，移开遮挡并重新调到重叠区。
3. 记录器材状态、实验步骤、有效读数及单位。换装或改接后更新采样工况。

## 课程位置

- [双棱镜干涉](../courses.md#biprism)

## 机械、光学与电气接口

| 语义接口 | 用途 | GLB 同名节点 |
| --- | --- | --- |
| `ANCHOR-base-m6.023` | 对准或接入点 | 存在 |
| `ANCHOR-prism-datum` | 对准或接入点 | 存在 |
| `ANCHOR-prism-ridge` | 对准或接入点 | 存在 |
| `PIVOT-biprism-blocker` | 可动控制件 | 存在 |
| `PIVOT-optic-axis.004` | 可动控制件 | 存在 |
| `PIVOT-prism-roll` | 可动控制件 | 存在 |
| `PIVOT-prism-slide` | 可动控制件 | 存在 |

## 课程绑定

| 课程 | 运行时字段 | 目标或挂点 | 课程内范围 |
| --- | --- | --- | --- |
| 双棱镜干涉 | `distance` 狭缝至棱镜 a | PIVOT-prism-slide | 0.08–0.38 m，步长 0.01m |
| 双棱镜干涉 | `prismRoll` 棱镜绕轴转动 | PIVOT-prism-roll | -15–15 °，步长 1° |

## 原型规格与建模范围

| 清单规格键 | 记录值 |
| --- | --- |
| `widthMm` | 40 |
| `heightMm` | 30 |
| `thicknessMm` | 4 |
| `prismAngleDeg` | 0.75 |
| `effectiveIndex` | 1.515 |

已经实现的内容

- 整体玻璃折角，中央折脊，独立可移与滚转装夹
- 固定真实棱角，在给定钠光波长和屏距下计算虚源与干涉间距

待补齐或实物校核的内容

- 有效折射率 1.515 作为冠玻璃教学参数，原厂页面未公布材料牌号
- 支座根据教学图形近似建模

实物校准状态为待校准。质量尚无校核值。

## 参考资料

- [PHYWE 08556-00 双棱镜及标称尺寸](https://www.phywe.de/physik/licht-und-optik/welleneigenschaften-des-lichts/biprisma-nach-fresnel_1460_2391/)
- [PHYWE 菲涅耳双棱镜教学套装](https://www.phywe.ch/versuche-sets/schuelerversuche/fresnelscher-biprismaversuch_9397_10328/)
