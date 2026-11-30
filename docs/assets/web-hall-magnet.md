# 层叠铁芯、励磁线圈和磁极

资产 ID 为 `virtual:hall:magnet`。商用参考原型为 **PHYWE 06501-00 + 2×06514-01 + 06489-00**。

[器材索引](../README.md) · [接入规范](../integration.md) · [单件 GLB](../../web-glb/web-hall-magnet.glb) · [单件 OpenUSD](../../usd/web-hall-magnet.usdc) · [Blender 可编辑总库](../../web-instruments.blend)

## 使用与验收

1. 把样品放到磁极间隙内，按规定线圈极性励磁并测磁场方向。
2. 换向须在读数中保留磁场符号，探头移出间隙须改变有效 B。
3. 记录器材状态、实验步骤、有效读数及单位。换装或改接后更新采样工况。

## 课程位置

- [变温霍尔效应](../courses.md#hall)

## 机械、光学与电气接口

| 语义接口 | 用途 | GLB 同名节点 |
| --- | --- | --- |
| `ANCHOR-coil-A-positive` | 对准或接入点 | 存在 |
| `ANCHOR-coil-A-return` | 对准或接入点 | 存在 |
| `ANCHOR-coil-B-positive` | 对准或接入点 | 存在 |
| `ANCHOR-coil-B-return` | 对准或接入点 | 存在 |
| `ANCHOR-gap-center` | 对准或接入点 | 存在 |
| `ANCHOR-probe-seat` | 对准或接入点 | 存在 |

## 课程绑定

| 课程 | 运行时字段 | 目标或挂点 | 课程内范围 |
| --- | --- | --- | --- |
| 变温霍尔效应 | `hallProbe` 切向探头 | ANCHOR-probe-seat | 探头插入 HU 2 导槽、拔出切向探头 |

## 原型规格与建模范围

| 清单规格键 | 记录值 |
| --- | --- |
| `turnsEach` | 600 |
| `coilCount` | 2 |
| `coilResistanceOhm` | 2.5 |
| `coilMaxA` | 2 |
| `poleMm` | 30、30、48 |
| `labBMaxMt` | 300 |

已经实现的内容

- 双线圈、叠片、磁极、磁隙和独立 4 mm 线圈口
- 串联励磁、掉线与极性改变磁场

待补齐或实物校核的内容

- 磁路有限饱和以手册的 300 mT 范围设定；未实测磁滞和漏磁

实物校准状态为待校准。质量尚无校核值。

## 参考资料

- [PHYWE P2530102 高校教学套件询价与元件表](https://www.phywe.com/experiments-sets/university-experiments/hall-effect-in-n-and-p-germanium-teslameter_11053_12086/)
- [PHYWE P2530102 原厂实物装配与采样手册](https://phywe-itemservice.s3.eu-central-1.amazonaws.com/sites/DMS-Phywe/PROD/de-DE/item/phy_itemtestinstruction/P2/P2530102/P2530102_en.pdf)
- [PHYWE 06514-01 线圈规格](https://www.phywe.com/equipment-accessories/electrical-magnetic-components/coils-iron-cores/coil-600-turns_1020_1951/)
