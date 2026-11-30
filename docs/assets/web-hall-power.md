# 高校教学交直流电源

资产 ID 为 `virtual:hall:power`。商用参考原型为 **PHYWE 13506-93**。

[器材索引](../README.md) · [接入规范](../integration.md) · [单件 GLB](../../web-glb/web-hall-power.glb) · [单件 OpenUSD](../../usd/web-hall-power.usdc) · [Blender 可编辑总库](../../web-instruments.blend)

## 使用与验收

1. 按直流励磁、样品供电或交流端口标记接入对应回路，再使能输出。
2. 接错端子或输出关闭时保持可诊断状态。
3. 记录器材状态、实验步骤、有效读数及单位。换装或改接后更新采样工况。

## 课程位置

- [变温霍尔效应](../courses.md#hall)

## 机械、光学与电气接口

| 语义接口 | 用途 | GLB 同名节点 |
| --- | --- | --- |
| `ANCHOR-ac-12v` | 对准或接入点 | 存在 |
| `ANCHOR-ac-com` | 对准或接入点 | 存在 |
| `ANCHOR-dc-negative` | 对准或接入点 | 存在 |
| `ANCHOR-dc-positive` | 对准或接入点 | 存在 |
| `PIVOT-hall-coil-polarity` | 可动控制件 | 存在 |
| `PIVOT-hall-source-power` | 可动控制件 | 存在 |
| `PIVOT-virtual-coilV` | 可动控制件 | 存在 |

## 课程绑定

| 课程 | 运行时字段 | 目标或挂点 | 课程内范围 |
| --- | --- | --- | --- |
| 变温霍尔效应 | `coilV` 线圈电源 DC 设定 | 由工作台布置绑定 | 0–12 V，步长 0.1V |
| 变温霍尔效应 | `hallPower` 12 V AC 与励磁输出 | PIVOT-hall-source-power | 开启 PHYWE 电源、关闭 PHYWE 电源 |
| 变温霍尔效应 | `fieldSign` 励磁接线极性 | PIVOT-hall-coil-polarity | 励磁线 正接、交换励磁正负线、拔下励磁线 |

## 原型规格与建模范围

| 清单规格键 | 记录值 |
| --- | --- |
| `dcRangeV` | 0、12 |
| `dcMaxA` | 2 |
| `acVoltageV` | 6、12 |
| `acMaxA` | 5 |
| `housingMm` | 194、140、130 |

已经实现的内容

- 独立 DC 励磁端和 AC 供电端
- 换线反向、限流、断励磁与关总电源分别影响磁场或样品

待补齐或实物校核的内容

- 电源内部纹波和过流恢复的瞬态未标定

实物校准状态为待校准。质量尚无校核值。

## 参考资料

- [PHYWE 13506-93 原厂面板与电源数据](https://repository.phywe.com/v1/get-file/?path=bedienungsanleitungen%2F13506.93%2F1350693e.pdf)
- [PHYWE 13506-93 询价和外廓](https://www.phywe.com/fr/equipement-et-accessoires/alimentations-electriques/alimentation-electrique-stabilisee-ou-regulee/phywe-alimentation-cc-0-12-v-2-a-ca-6-v-12-v-5-a_31486_33737/)
- [PHYWE P2530102 原厂实物装配与采样手册](https://phywe-itemservice.s3.eu-central-1.amazonaws.com/sites/DMS-Phywe/PROD/de-DE/item/phy_itemtestinstruction/P2/P2530102/P2530102_en.pdf)
