# 特斯拉计、切向探头与电压表

资产 ID 为 `virtual:hall:meter`。商用参考原型为 **PHYWE 13610-93 + 13610-02 + 07122-00**。

[器材索引](../README.md) · [接入规范](../integration.md) · [单件 GLB](../../web-glb/web-hall-meter.glb) · [单件 OpenUSD](../../usd/web-hall-meter.usdc) · [Blender 可编辑总库](../../web-instruments.blend)

## 使用与验收

1. 在间隙测 B 并接横向电压，按步骤进行电流与磁场换向。
2. 用相反符号的测量组合扣除偏置，保留每次原始读数。
3. 记录器材状态、实验步骤、有效读数及单位。换装或改接后更新采样工况。

## 课程位置

- [变温霍尔效应](../courses.md#hall)

## 机械、光学与电气接口

| 语义接口 | 用途 | GLB 同名节点 |
| --- | --- | --- |
| `ANCHOR-13610-02-lead` | 对准或接入点 | 存在 |
| `ANCHOR-hall-field-display` | 对准或接入点 | 存在 |
| `ANCHOR-hall-field-probe` | 对准或接入点 | 存在 |
| `ANCHOR-hall-meter-com` | 对准或接入点 | 存在 |
| `ANCHOR-hall-meter-current` | 对准或接入点 | 存在 |
| `ANCHOR-hall-meter-red` | 对准或接入点 | 存在 |
| `ANCHOR-hall-volt-display` | 对准或接入点 | 存在 |
| `PIVOT-13610-02-probe` | 可动控制件 | 存在 |
| `PIVOT-hall-range-20` | 可动控制件 | 存在 |
| `PIVOT-hall-range-200` | 可动控制件 | 存在 |
| `PIVOT-hall-range-2000` | 可动控制件 | 存在 |
| `PIVOT-hall-range-select` | 可动控制件 | 存在 |
| `PIVOT-hall-voltmeter-selector` | 可动控制件 | 存在 |

## 课程绑定

| 课程 | 运行时字段 | 目标或挂点 | 课程内范围 |
| --- | --- | --- | --- |
| 变温霍尔效应 | `teslaRange` 13610-93 量程 | PIVOT-hall-range-select | 20 mT 量程、200 mT 量程、2000 mT 量程 |
| 变温霍尔效应 | `setup`  | PIVOT-hall-voltmeter-selector | 由该步骤决定 |
| 变温霍尔效应 | `capture`  | ANCHOR-hall-volt-display | 由该步骤决定 |

## 原型规格与建模范围

| 清单规格键 | 记录值 |
| --- | --- |
| `fieldRangesMt` | 20、200、2000 |
| `probe` | tangential |
| `connections` | UH、UP |

已经实现的内容

- 三档磁场表、可移动切向探头与独立万用表
- 超量程或拔探头后无磁场读数，横向/纵向端口各有电压

待补齐或实物校核的内容

- 面壳局部尺寸按原厂装配图估算；测量重复性待实测

实物校准状态为待校准。质量尚无校核值。

## 参考资料

- [PHYWE 13610-93 原厂量程和探头规格](https://www.phywe.com/en/equipment-accessories/measurement-devices/oscilloscopes/phywe-teslameter-digital_2108_3039/)
- [PHYWE P2530102 高校教学套件询价与元件表](https://www.phywe.com/experiments-sets/university-experiments/hall-effect-in-n-and-p-germanium-teslameter_11053_12086/)
- [PHYWE P2530102 原厂实物装配与采样手册](https://phywe-itemservice.s3.eu-central-1.amazonaws.com/sites/DMS-Phywe/PROD/de-DE/item/phy_itemtestinstruction/P2/P2530102/P2530102_en.pdf)
